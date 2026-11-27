"""Grade 12 Business Studies - Term 2 - Topic 12: Investement Securities.
Archetype Builders 01 to 25.

Strictly compliant with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy with kind: inline_svg
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_business_studies.term_2.investment_securities_common import (
    SECURITIES_SCENARIOS,
    build_investment_risk_return_pyramid_svg,
    build_simple_vs_compound_interest_curves_svg,
    build_types_of_shares_matrix_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetypes 01 to 25 Builders
# ---------------------------------------------------------------------------

def build_01_meaning_of_investment_and_securities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed)

    prompt = (
        f"{sc['investor_name']}, an investor evaluating opportunities on the South African financial markets, "
        f"consults a registered wealth planner. In the context of Grade 12 Business Studies, which statement "
        f"accurately defines an investment and financial securities?"
    )
    options = [
        "An investment is the commitment of capital with the expectation of generating future financial returns or capital growth; securities are tradable financial instruments representing equity ownership, debt, or rights to funds.",
        "An investment is the compulsory payment of municipal property taxes to obtain free water connections.",
        "Securities refer exclusively to the physical security fences and barbed wire installed around corporate office buildings.",
        "An investment is an informal bet placed on overseas horse races that guarantees 100% tax-free profit daily.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="01_meaning_of_investment_and_securities",
        title="Meaning of Investment and Financial Securities",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "An investment involves committing money or capital into financial instruments, ventures, or assets with "
            "the expectation of earning a profit (through dividends, interest, or capital growth). Securities are negotiable, "
            "fungible financial contracts (such as shares, bonds, or debentures) traded on regulated capital markets."
        ),
        hints=[
            "Investment involves committing capital to earn future profit or growth.",
            "Securities are tradable financial instruments (shares, bonds, debentures).",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["investment_definition_confusion", "securities_meaning_error"],
        difficulty="easy",
    )


def build_02_jse_functions_capital_raising(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="high")

    prompt = (
        f"When {sc['company_name']} plans a R500,000,000 expansion program across Southern Africa, it issues new "
        f"ordinary shares on the Johannesburg Securities Exchange (JSE). Which primary function of the JSE does this represent?"
    )
    options = [
        "Mobilizing public and institutional savings to raise new primary equity capital for public companies to finance business expansion.",
        "Fixing the national price of retail consumer groceries to suppress inflation.",
        "Providing free non-repayable cash subsidies from the national fiscus to private close corporations.",
        "Printing physical banknotes on behalf of commercial retail banks during national holidays.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="02_jse_functions_capital_raising",
        title="JSE Functions: Raising Primary Capital for Enterprises",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A primary economic function of the JSE is capital formation. It provides a formal regulated platform where "
            "public companies can issue new shares and debentures to institutional investors and the general public, raising "
            "substantial primary capital to fund commercial growth, infrastructure, and job creation."
        ),
        hints=[
            "How do public companies get money to expand factories and open new divisions?",
            "They issue shares on the JSE to raise primary capital from investors.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["jse_functions_confusion", "primary_capital_formation"],
        difficulty="easy",
    )


def build_03_jse_functions_liquidity_and_trading(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="high")

    prompt = (
        f"{sc['investor_name']} owns 5,000 shares in {sc['company_name']} and instructs a stockbroker to sell them "
        f"immediately to fund a property purchase. The shares are sold and converted to cash within three business days (T+3). "
        f"Which function of the JSE is illustrated?"
    )
    options = [
        "Providing an orderly, disciplined, and liquid secondary market for the continuous buying and selling of existing securities.",
        "Guaranteeing that share prices will never drop below their original purchase price.",
        "Providing free legal representation in the Labour Court for dismissed factory workers.",
        "Collecting municipal traffic fines on behalf of provincial transport departments.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="03_jse_functions_liquidity_and_trading",
        title="JSE Functions: Secondary Market Trading and Liquidity",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The JSE acts as an efficient secondary market that provides liquidity. Investors can readily convert their shareholdings "
            "into cash, or buy shares from other investors in an orderly, transparent, and regulated electronic trading environment."
        ),
        hints=[
            "Liquidity means being able to convert an investment into cash quickly.",
            "The JSE allows existing shares to be traded continuously between buyers and sellers.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["jse_liquidity_role", "secondary_market_mechanics"],
        difficulty="medium",
    )


def build_04_jse_functions_economic_barometer(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_investment_risk_return_pyramid_svg(seed)

    prompt = (
        f"Financial journalists and economists examine the JSE All-Share Index (ALSI) daily to evaluate national "
        f"economic growth trends. How does the JSE function as an economic barometer in South Africa?"
    )
    options = [
        "Share price movements and trading volumes reflect broader investor confidence, macroeconomic health, industry vitality, and economic conditions.",
        "The JSE forecasts daily weather and rainfall patterns for agricultural farmers in the Karoo.",
        "The JSE determines the exact exchange rate of gold bullion using an automated casino roulette wheel.",
        "It sets legal limits on maximum salaries that can be paid to trade union shop stewards.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="04_jse_functions_economic_barometer",
        title="JSE Functions: Acting as an Economic Barometer",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The JSE serves as an economic barometer because daily share prices and market indices reflect the underlying "
            "health of South African and global commerce. A rising market reflects investor optimism and capital growth, while a "
            "falling market signals economic contraction, uncertainty, or inflation pressures."
        ),
        hints=[
            "A barometer measures pressure and indicates upcoming weather.",
            "An economic barometer reflects business confidence, market health, and growth prospects.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["economic_barometer_metaphor", "macroeconomic_indicator_role"],
        difficulty="medium",
    )


def build_05_jse_functions_investor_protection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed)

    prompt = (
        f"To list shares on the JSE, {sc['company_name']} must submit audited annual financial statements, adhere "
        f"to King IV governance codes, and disclose all material events to the public via SENS. How does the JSE protect investors?"
    )
    options = [
        "Enforcing strict listing requirements, continuous financial disclosure, and market surveillance to prevent insider trading, market manipulation, and fraud.",
        "Promising that the state will reimburse 100% of an investor's losses if a private company goes bankrupt.",
        "Banning all foreign investors from buying shares in South African listed corporations.",
        "Forbidding companies from declaring dividends to prevent shareholders from paying tax.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="05_jse_functions_investor_protection",
        title="JSE Functions: Investor Protection and Market Discipline",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The JSE maintains strict listing criteria and disclosure requirements. Listed companies must release audited "
            "financial results, announce material facts via the Stock Exchange News Service (SENS), and comply with governance "
            "rules, ensuring a disciplined, transparent market that protects investors against fraudulent exploitation."
        ),
        hints=[
            "Investors need accurate information to make sound decisions.",
            "The JSE enforces disclosure, audits, and rules against insider trading.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["investor_protection_misconception", "listing_regulations_enforcement"],
        difficulty="medium",
    )


def build_06_investment_factor_return_on_investment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_simple_vs_compound_interest_curves_svg(seed)

    prompt = (
        f"{sc['investor_name']} considers investing in shares of {sc['company_name']}. How is Return on Investment (ROI) "
        f"defined as a critical investment decision factor, and what is its relationship to risk?"
    )
    options = [
        "ROI is the net financial gain earned in addition to the original capital, expressed as a percentage; higher expected returns generally demand accepting higher investment risk.",
        "ROI is the penalty fee charged by commercial banks when opening a fixed deposit savings account.",
        "ROI represents the physical depreciation rate of office computer equipment over a five-year cycle.",
        "ROI is guaranteed to be 100% higher whenever an investor avoids paying personal income tax.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="06_investment_factor_return_on_investment",
        title="Investment Factor: Return on Investment (ROI) and Risk Correlation",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Return on Investment (ROI) measures the efficiency of an investment: (Net Return ÷ Initial Investment) × 100%. "
            "A foundational financial principle is that higher potential returns are intrinsically correlated with higher risk, "
            "while low-risk capital-guaranteed instruments yield modest returns."
        ),
        hints=[
            "ROI is the percentage gain on top of the original investment.",
            "Remember the core financial rule: high return = high risk; low return = low risk.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["roi_concept_confusion", "risk_return_tradeoff"],
        difficulty="easy",
    )


def build_07_investment_factor_risk(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="high")

    prompt = (
        f"In assessing investment risk, why does buying ordinary shares in {sc['company_name']} carry greater capital "
        f"risk than depositing funds into an RSA Retail Savings Bond?"
    )
    options = [
        "Share values fluctuate with market sentiment, dividends are not guaranteed, and in liquidation ordinary shareholders are paid last; whereas RSA Bonds are backed by sovereign state guarantees.",
        "Because ordinary shareholders are legally responsible for paying the company's corporate tax debt out of their private savings.",
        "Because ordinary shares expire and become completely worthless after exactly 30 days.",
        "Because the JSE is an unregulated illegal financial gambling syndicate.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="07_investment_factor_risk",
        title="Investment Factor: Evaluating Capital Risk Across Securities",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Ordinary shares carry high risk: share prices fluctuate daily, dividends depend on board discretion and profit, "
            "and in the event of insolvency, ordinary shareholders rank behind creditors and preference shareholders. "
            "Government retail bonds carry virtually zero default risk because they are backed by the South African state."
        ),
        hints=[
            "Shares fluctuate and have no guaranteed returns.",
            "Shareholders have residual claims in bankruptcy (paid last).",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["investment_risk_evaluation_error", "equity_vs_bond_risk"],
        difficulty="medium",
    )


def build_08_investment_factor_investment_period(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_simple_vs_compound_interest_curves_svg(seed)

    prompt = (
        f"{sc['investor_name']} needs capital to pay university fees in 18 months, while planning retirement in 25 years. "
        f"How does the investment period influence the choice of financial instruments?"
    )
    options = [
        "Short-term goals (<2 years) require safe, highly liquid instruments (like notice accounts or fixed deposits); long-term goals (>5 years) allow investing in equities and unit trusts to ride out short-term market volatility.",
        "All investments in South Africa must legally terminate within exactly 90 days regardless of investor goals.",
        "Long-term investments only earn returns in foreign currencies that cannot be spent in South Africa.",
        "Short-term investments carry 100 times higher risk than venture capital start-up enterprises.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="08_investment_factor_investment_period",
        title="Investment Factor: Investment Period and Horizon Matching",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The investment horizon determines asset selection. Short-term funds (<2 years) cannot risk equity market drawdowns "
            "and belong in capital-guaranteed, liquid accounts. Long-term horizons (>5 years) have the time to absorb stock market cycles "
            "and benefit from compound growth and inflation hedging."
        ),
        hints=[
            "Short-term (<2 years) needs safety and capital certainty.",
            "Long-term (>5 years) can tolerate volatility to achieve higher compounding growth.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["investment_period_matching_error", "horizon_risk_tolerance"],
        difficulty="medium",
    )


def build_09_investment_factor_inflation_rate(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_simple_vs_compound_interest_curves_svg(seed)

    prompt = (
        f"If the South African inflation rate is 6.5% per annum, and a conservative savings account yields 5.0% interest before tax, "
        f"what happens to the investor's purchasing power over time?"
    )
    options = [
        "The real purchasing power decreases because the net return on investment is lower than the rate of inflation, eroding the real value of the saved money.",
        "The purchasing power increases by 11.5% because interest and inflation add together automatically.",
        "The purchasing power remains identical because commercial banks are legally mandated to absorb all inflation.",
        "The investor receives a free inflation rebate voucher from the South African Reserve Bank.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="09_investment_factor_inflation_rate",
        title="Investment Factor: Inflation Rate and Purchasing Power Erosion",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Inflation erodes the purchasing power of money. When an investment's nominal return (5.0%) is below the inflation rate (6.5%), "
            "the investor earns a negative real return (-1.5%), meaning their savings will buy fewer goods and services in the future. "
            "Prudent investors seek real returns above the CPI inflation rate."
        ),
        hints=[
            "If prices rise faster than your interest rate, you lose buying power.",
            "5.0% return minus 6.5% inflation = -1.5% loss in purchasing power.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["inflation_purchasing_power_error", "real_vs_nominal_returns"],
        difficulty="medium",
    )


def build_10_investment_factor_taxation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed)

    prompt = (
        f"When comparing an investment yielding interest versus one paying company share dividends, what South African "
        f"tax implications must {sc['investor_name']} consider?"
    )
    options = [
        "Interest income is taxed at the investor's marginal personal income tax rate (subject to annual interest exemption thresholds), whereas local dividends are subject to a flat 20% Dividends Withholding Tax deducted at source.",
        "All investment returns in South Africa are 100% tax-free under international human rights declarations.",
        "Dividends are taxed at a punitive rate of 95% to discourage people from owning company shares.",
        "Taxation only applies if the investor holds physical paper share certificates inside a safety deposit box.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="10_investment_factor_taxation",
        title="Investment Factor: Taxation of Interest and Dividends",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A sound investment strategy accounts for net after-tax return. In South Africa, interest earned above the annual exemption "
            "is added to taxable income and taxed at marginal personal tax rates (up to 45%). Domestic dividends are subject to a flat "
            "20% Dividends Tax withheld at source, and capital gains are subject to Capital Gains Tax (CGT)."
        ),
        hints=[
            "Interest is taxed at your income tax rate above the exemption limit.",
            "Dividends are subject to a 20% withholding tax.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["investment_taxation_rules", "dividend_withholding_tax_rate"],
        difficulty="hard",
    )


def build_11_investment_factor_liquidity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="low")

    prompt = (
        f"How does CAPS Business Studies define the liquidity of an investment, and why might an investor like "
        f"{sc['investor_name']} accept a lower interest yield for higher liquidity?"
    )
    options = [
        "Liquidity is the speed and ease with which an asset can be converted into cash without significant loss of value; investors accept lower returns on liquid funds to preserve emergency financial access.",
        "Liquidity refers to whether the company manufactures liquid beverages or dry cereal products.",
        "Liquidity measures how many years a company has traded on the JSE without declaring dividends.",
        "Liquidity refers to borrowing money from loan sharks at unregulated interest rates.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="11_investment_factor_liquidity",
        title="Investment Factor: Liquidity and Emergency Access Trade-Off",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Liquidity reflects how quickly and easily an investment can be liquidated into cash at fair market value. "
            "Savings accounts and 32-day notice accounts offer high liquidity but modest interest; fixed property or 5-year fixed deposits "
            "offer higher returns but lock capital away, creating illiquidity."
        ),
        hints=[
            "Liquid assets can be turned into cash immediately without penalty.",
            "Investors keep some funds in liquid accounts for emergencies.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["liquidity_concept_confusion", "liquidity_return_tradeoff"],
        difficulty="easy",
    )


def build_12_rsa_retail_savings_bonds_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="low")

    prompt = (
        f"What are the operational mechanics of the South African Government's RSA Retail Savings Bonds scheme?"
    )
    options = [
        "A sovereign investment offered to SA citizens with fixed or inflation-linked interest options, requiring a minimum of R1,000, paying interest biannually directly into the investor's bank account.",
        "A high-risk speculative cryptocurrency token issued by municipal councils to fund street sweeping.",
        "An offshore corporate bond that pays returns in foreign Krugerrands delivered by courier.",
        "A mandatory payroll levy deducted from all Grade 12 learners during final matriculation examinations.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="12_rsa_retail_savings_bonds_mechanics",
        title="RSA Retail Savings Bonds Mechanics and Terms",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "RSA Retail Savings Bonds are issued by the National Treasury to encourage a culture of savings. "
            "They require a minimum deposit of R1,000, offer 2, 3, or 5-year terms with fixed or inflation-linked rates, "
            "and pay interest biannually (31 March and 30 September) with zero management or administration fees."
        ),
        hints=[
            "Issued by the South African Government to encourage citizen savings.",
            "Minimum investment is R1,000; interest is paid twice a year.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["rsa_retail_bonds_mechanics", "government_bond_terms"],
        difficulty="medium",
    )


def build_13_rsa_retail_savings_bonds_advantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="low")

    prompt = (
        f"Which of the following represents a major advantage (positive) of investing in RSA Retail Savings Bonds?"
    )
    options = [
        "Virtually zero capital risk due to full sovereign backing by the South African Government, zero administrative fees, and guaranteed biannual interest payouts.",
        "Investors receive full voting rights to elect the Minister of Finance at annual shareholder meetings.",
        "The bonds can be converted into luxury motor vehicles after 12 months of trading.",
        "Investors are guaranteed a 100% annual return regardless of global financial market conditions.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="13_rsa_retail_savings_bonds_advantages",
        title="Positives and Advantages of RSA Retail Savings Bonds",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Key advantages of RSA Retail Savings Bonds include: capital is completely safe as it is guaranteed by the South African state; "
            "there are no commission or management fees; interest rates are market-related and competitive; and interest is paid regularly twice a year."
        ),
        hints=[
            "Backed by the South African government = highest capital security.",
            "No broker fees or hidden administration costs.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["rsa_bonds_advantages_error", "sovereign_guarantee_benefit"],
        difficulty="easy",
    )


def build_14_rsa_retail_savings_bonds_disadvantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="low")

    prompt = (
        f"What is a recognized disadvantage or limitation of investing in RSA Retail Savings Bonds?"
    )
    options = [
        "They cannot be used as collateral or security to obtain loans from financial institutions, cannot be transferred to other individuals, and early withdrawal incurs penalty fees.",
        "The South African Police Service can confiscate the bonds without any court order.",
        "They only pay interest once every 50 years.",
        "Investors must be at least 85 years of age to purchase retail bonds.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="14_rsa_retail_savings_bonds_disadvantages",
        title="Negatives and Limitations of RSA Retail Savings Bonds",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Disadvantages include: retail bonds cannot be pledged as security or collateral for bank loans; "
            "they are non-transferable between private parties; withdrawals within the first 12 months incur penalty fees; "
            "and investors under 18 cannot purchase them directly."
        ),
        hints=[
            "Banks will not accept retail bonds as loan collateral.",
            "You cannot trade them to another person.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["rsa_bonds_disadvantages_error", "collateral_restriction_limitation"],
        difficulty="medium",
    )


def build_15_unit_trusts_pooled_funds_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="moderate")

    prompt = (
        f"How do Unit Trusts operate as a collective investment scheme for South African retail investors?"
    )
    options = [
        "Funds from numerous investors are pooled into a single portfolio managed by an expert fund manager who diversifies capital across JSE equities, bonds, and money market instruments.",
        "Investors buy physical machinery and lease it to township street markets on a daily cash rental basis.",
        "A private club where members take turns taking all the money home at the end of each work week.",
        "A government department that issues grocery coupons to all registered taxpayers.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="15_unit_trusts_pooled_funds_mechanics",
        title="Unit Trusts: Collective Investment Scheme Mechanics",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Unit trusts pool the financial resources of thousands of individual and institutional investors. "
            "A registered portfolio fund manager invests the collective capital in a diversified basket of JSE shares, "
            "bonds, and cash deposits according to predefined mandate rules, allowing small investors to own fractional units."
        ),
        hints=[
            "Pooling money from many investors into one fund.",
            "Managed by a professional fund manager across diverse securities.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["unit_trust_mechanics_confusion", "collective_investment_concept"],
        difficulty="easy",
    )


def build_16_unit_trusts_advantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="moderate")

    prompt = (
        f"What is a primary advantage (positive) of unit trusts for individual retail investors in South Africa?"
    )
    options = [
        "Instant diversification across multiple companies and sectors, professional portfolio management, easy online access, and flexible monthly contributions.",
        "A legal guarantee that the unit trust will never lose value during a global market crash.",
        "Exemption from all forms of South African income tax and capital gains tax forever.",
        "Automatic appointment of the investor to the board of directors of all companies held in the portfolio.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="16_unit_trusts_advantages",
        title="Positives and Investment Advantages of Unit Trusts",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Advantages of unit trusts: diversification reduces risk by spreading capital across diverse sectors; "
            "investments are handled by professional fund managers; individuals can start with small monthly debit orders; "
            "and units can be liquidated easily into cash if emergencies arise."
        ),
        hints=[
            "Diversification means not putting all your eggs in one basket.",
            "Managed by professional investment experts.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["unit_trust_advantages_error", "diversification_benefit"],
        difficulty="medium",
    )


def build_17_unit_trusts_disadvantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="moderate")

    prompt = (
        f"Which statement describes a recognized disadvantage or risk of investing in unit trusts?"
    )
    options = [
        "Unit values fluctuate with market share prices, returns are not guaranteed, and annual management fees can erode investment gains over time.",
        "Investors are required to work on weekends in the offices of the companies held in the trust.",
        "Unit trusts are strictly prohibited from investing in JSE-listed companies.",
        "The South African Reserve Bank confiscates all unit trust portfolios every five years.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="17_unit_trusts_disadvantages",
        title="Negatives and Market Risks of Unit Trusts",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Disadvantages include: unit trusts invest in market securities, so their value rises and falls with market volatility; "
            "capital is not guaranteed; management and performance fees reduce overall net returns; and growth depends on the "
            "continued performance of underlying companies."
        ),
        hints=[
            "Unit trusts are not risk-free because underlying share prices fluctuate.",
            "Fund managers charge ongoing management fees.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["unit_trust_disadvantages_error", "market_fluctuation_and_fees"],
        difficulty="medium",
    )


def build_18_fixed_deposits_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="low")

    prompt = (
        f"{sc['investor_name']} deposits R{sc['principal']:,.0f} into a 24-month fixed deposit at a commercial bank. "
        f"What are the core operating terms of a fixed deposit account?"
    )
    options = [
        "A conservative investment where capital is deposited for a predetermined fixed term at a fixed interest rate, and funds cannot be withdrawn before maturity without incurring penalties.",
        "An active trading account where the bank buys and sells speculative foreign currencies daily without the client's knowledge.",
        "A lottery system where the interest rate changes every 15 minutes depending on coin tosses.",
        "A revolving overdraft facility where the bank borrows money from the client to buy company cars.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="18_fixed_deposits_mechanics",
        title="Fixed Deposits Mechanics and Contractual Terms",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A fixed deposit is a conservative banking product where the investor commits a lump sum for a specified duration "
            "(e.g. 6 months, 12 months, 24 months) at an agreed fixed interest rate. The money cannot be withdrawn until maturity, "
            "providing the bank with stable funding and the client with guaranteed interest."
        ),
        hints=[
            "Fixed term + fixed interest rate.",
            "Capital is locked away until maturity.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["fixed_deposit_mechanics_confusion", "fixed_rate_commitment"],
        difficulty="easy",
    )


def build_19_fixed_deposits_advantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="low")

    prompt = (
        f"What is a primary advantage (positive) of a fixed deposit for risk-averse investors in South Africa?"
    )
    options = [
        "Guaranteed return on investment, 100% capital preservation backed by major banking institutions, and enforced financial discipline since funds cannot be accessed impulsively.",
        "Guaranteed annual capital growth of at least 50% above the inflation rate.",
        "The right to attend bank board meetings and vote on commercial lending interest rates.",
        "Complete exemption from paying all South African municipal rates and taxes.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="19_fixed_deposits_advantages",
        title="Positives and Financial Certainty of Fixed Deposits",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Advantages of fixed deposits: guaranteed return on investment because the interest rate is locked; "
            "the original capital is safe; higher returns than ordinary savings accounts; and locked funds foster financial "
            "discipline by preventing impulsive spending."
        ),
        hints=[
            "Certainty and safety: you know exactly how much interest you will receive.",
            "Original capital is fully preserved.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["fixed_deposit_advantages_error", "capital_certainty_benefit"],
        difficulty="easy",
    )


def build_20_fixed_deposits_disadvantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="low")

    prompt = (
        f"What represents a significant disadvantage (negative) of a long-term fixed deposit during periods of high economic inflation?"
    )
    options = [
        "Funds are locked away until maturity with heavy penalties for early withdrawal, and fixed interest returns may lag behind rising inflation, eroding real purchasing power.",
        "Commercial banks are legally permitted to seize 50% of the deposit to pay bonuses to bank tellers.",
        "The investor must spend 40 hours per month performing accounting audits for the bank.",
        "Fixed deposits automatically convert into foreign lottery tickets if inflation rises.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="20_fixed_deposits_disadvantages",
        title="Negatives and Inflation Risk of Fixed Deposits",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Disadvantages include: total lack of liquidity during the deposit term, with penalties for early cancellation; "
            "and if inflation rises significantly, the fixed interest rate may result in negative real returns, diminishing purchasing power."
        ),
        hints=[
            "You cannot touch your money until the term ends without penalty.",
            "If inflation rises, your fixed interest yield loses real buying power.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["fixed_deposit_disadvantages_error", "inflation_lag_risk"],
        difficulty="medium",
    )


def build_21_managed_portfolios_and_stokvels(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_investment_risk_return_pyramid_svg(seed)

    prompt = (
        f"How does a professional Managed Portfolio differ from a community-based Stokvel (mutual savings scheme) "
        f"in the South African investment landscape?"
    )
    options = [
        "A managed portfolio is handled by a licensed financial advisor who actively manages diversified market assets; a stokvel is an informal community savings club where members make pooled contributions for rotating member payouts.",
        "A managed portfolio is an illegal pyramid scheme; a stokvel is a registered JSE public company.",
        "A managed portfolio only invests in agricultural livestock; a stokvel only trades US Treasury bonds.",
        "Both schemes are legally compelled to donate 100% of member savings to municipal political campaigns.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="21_managed_portfolios_and_stokvels",
        title="Contrasting Managed Portfolios and Community Stokvels",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A managed portfolio is an individual investment arrangement where a certified wealth advisor has discretionary mandate "
            "to invest capital across financial markets. A stokvel is a traditional South African community mutual savings group "
            "where members pool monthly funds for rotational payouts or collective holiday purchasing."
        ),
        hints=[
            "Managed portfolio = professional wealth manager handling diverse market securities.",
            "Stokvel = community-based pooled savings group with rotating member withdrawals.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["stokvel_concept_confusion", "managed_portfolio_distinction"],
        difficulty="medium",
    )


def build_22_venture_capital_and_business_ventures(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="high")

    prompt = (
        f"An angel investor provides R2,000,000 in Venture Capital to an unlisted start-up technology business. "
        f"What is the risk-return profile of this form of investment?"
    )
    options = [
        "High risk of total capital loss if the start-up fails, paired with the potential for substantial exponential returns and equity ownership if the business succeeds.",
        "Zero capital risk because the state guarantees all unlisted private start-ups against bankruptcy.",
        "A guaranteed fixed interest yield of 8% per year without any equity shares.",
        "The investor is prohibited from ever receiving any financial dividends or capital gains.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="22_venture_capital_and_business_ventures",
        title="Venture Capital: High-Risk High-Reward Equity Financing",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Venture capital involves investing in early-stage, high-potential start-up businesses in exchange for equity. "
            "It sits at the apex of the risk pyramid: the failure rate of start-ups is high (risk of total loss), but successful "
            "ventures can generate enormous exponential returns on capital."
        ),
        hints=[
            "Venture capital funds unproven start-ups.",
            "High risk of failure, but huge upside potential if the company grows.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["venture_capital_risk_profile", "start_up_equity_tradeoff"],
        difficulty="medium",
    )


def build_23_call_deposits_and_notice_accounts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="low")

    prompt = (
        f"Why would a corporate financial manager at {sc['company_name']} place surplus cash reserves into a 32-Day Notice "
        f"Account rather than an ordinary business cheque account?"
    )
    options = [
        "It earns a higher interest rate than an ordinary cheque/savings account while maintaining reasonable liquidity by requiring only 32 days' written notice to withdraw funds.",
        "It permanently shields the business from having to pay value-added tax (VAT) on sales.",
        "It allows the company to borrow unlimited funds without paying interest to the bank.",
        "It guarantees that the bank will double the deposit every 32 days.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="23_call_deposits_and_notice_accounts",
        title="32-Day Notice Accounts: Balancing Yield and Short-Term Liquidity",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A 32-day notice account is a flexible short-term investment. It offers higher interest yields than daily transactional "
            "accounts, while preserving liquidity because the business can access its full capital simply by providing 32 days' notice, "
            "without fixed multi-year lock-in."
        ),
        hints=[
            "Notice accounts pay better interest than cheque accounts.",
            "Requires 32 days' notice before withdrawing money.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["notice_accounts_function", "short_term_liquidity_balance"],
        difficulty="easy",
    )


def build_24_debentures_debt_financing_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="moderate")

    prompt = (
        f"To finance new industrial equipment, {sc['company_name']} issues 10-year debentures to institutional investors. "
        f"What is the legal relationship between a debenture holder and the company?"
    )
    options = [
        "The debenture holder is a creditor who has lent money to the company and is entitled to receive fixed annual interest and full principal repayment at maturity.",
        "The debenture holder is a co-owner with voting rights who receives variable dividends only when profits are made.",
        "The debenture holder is an employee entitled to monthly UIF unemployment benefits.",
        "The debenture holder owns all company trademarks and patents until the CEO resigns.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="24_debentures_debt_financing_mechanics",
        title="Debentures: Corporate Debt Instrument and Creditor Relationship",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Debentures are long-term debt securities issued by companies to raise borrowed loan capital. "
            "Debenture holders are corporate creditors (not owners). They receive fixed annual interest regardless of profit, "
            "and the company is legally obligated to repay the principal amount upon maturity."
        ),
        hints=[
            "Shares = ownership; Debentures = debt/loan.",
            "Debenture holders are creditors entitled to fixed interest.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["debenture_definition_confusion", "debt_vs_equity_status"],
        difficulty="medium",
    )


def build_25_debentures_advantages_and_risks(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="moderate")

    prompt = (
        f"In assessing debentures, which statement correctly pairs a key advantage for the investor with a key limitation?"
    )
    options = [
        "Advantage: Lower risk as debentures must be repaid and holders rank ahead of shareholders in liquidation; Limitation: Fixed interest rate means investors do not share in surplus profits if the company booms.",
        "Advantage: Full voting power to appoint the company CEO; Limitation: Debentures are cancelled if the company makes a profit.",
        "Advantage: Exempt from South African company tax; Limitation: Interest can only be paid in gold coins.",
        "Advantage: Guaranteed 100% equity ownership of the factory; Limitation: Debenture holders must personally clean the factory floor.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="25_debentures_advantages_and_risks",
        title="Advantages and Limitations of Corporate Debentures",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Advantages: debentures offer steady, predictable fixed income; capital is preserved; and in bankruptcy, debenture holders "
            "are creditors who get paid before shareholders. Limitation: returns are strictly capped at the fixed interest rate, "
            "meaning investors miss out on dividend windfalls when the business achieves record profits."
        ),
        hints=[
            "Creditors get paid first in bankruptcy (safety advantage).",
            "Fixed interest means no upside participation in record profits (limitation).",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["debenture_tradeoffs_error", "creditor_priority_vs_fixed_ceiling"],
        difficulty="hard",
    )


# ---------------------------------------------------------------------------
# Registry Map for Subskills 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_of_investment_and_securities": build_01_meaning_of_investment_and_securities,
    "02_jse_functions_capital_raising": build_02_jse_functions_capital_raising,
    "03_jse_functions_liquidity_and_trading": build_03_jse_functions_liquidity_and_trading,
    "04_jse_functions_economic_barometer": build_04_jse_functions_economic_barometer,
    "05_jse_functions_investor_protection": build_05_jse_functions_investor_protection,
    "06_investment_factor_return_on_investment": build_06_investment_factor_return_on_investment,
    "07_investment_factor_risk": build_07_investment_factor_risk,
    "08_investment_factor_investment_period": build_08_investment_factor_investment_period,
    "09_investment_factor_inflation_rate": build_09_investment_factor_inflation_rate,
    "10_investment_factor_taxation": build_10_investment_factor_taxation,
    "11_investment_factor_liquidity": build_11_investment_factor_liquidity,
    "12_rsa_retail_savings_bonds_mechanics": build_12_rsa_retail_savings_bonds_mechanics,
    "13_rsa_retail_savings_bonds_advantages": build_13_rsa_retail_savings_bonds_advantages,
    "14_rsa_retail_savings_bonds_disadvantages": build_14_rsa_retail_savings_bonds_disadvantages,
    "15_unit_trusts_pooled_funds_mechanics": build_15_unit_trusts_pooled_funds_mechanics,
    "16_unit_trusts_advantages": build_16_unit_trusts_advantages,
    "17_unit_trusts_disadvantages": build_17_unit_trusts_disadvantages,
    "18_fixed_deposits_mechanics": build_18_fixed_deposits_mechanics,
    "19_fixed_deposits_advantages": build_19_fixed_deposits_advantages,
    "20_fixed_deposits_disadvantages": build_20_fixed_deposits_disadvantages,
    "21_managed_portfolios_and_stokvels": build_21_managed_portfolios_and_stokvels,
    "22_venture_capital_and_business_ventures": build_22_venture_capital_and_business_ventures,
    "23_call_deposits_and_notice_accounts": build_23_call_deposits_and_notice_accounts,
    "24_debentures_debt_financing_mechanics": build_24_debentures_debt_financing_mechanics,
    "25_debentures_advantages_and_risks": build_25_debentures_advantages_and_risks,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

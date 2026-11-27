"""Grade 12 Business Studies - Term 2 - Topic 12: Investement Securities.
Archetype Builders 26 to 50.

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
# Archetypes 26 to 50 Builders
# ---------------------------------------------------------------------------

def build_26_ordinary_shares_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_types_of_shares_matrix_svg(seed, active_share="ordinary")

    prompt = (
        f"{sc['investor_name']} is considering purchasing ordinary shares in {sc['company_name']} "
        f"listed on the JSE. Which statement accurately describes the core legal and financial "
        f"characteristics of ordinary shares?"
    )
    options = [
        "Ordinary shares represent equity ownership carrying voting rights at annual general meetings (AGMs), variable dividends determined by the board of directors based on profits, and residual claim on assets during liquidation.",
        "Ordinary shares guarantee a fixed monthly coupon payment backed by sovereign national treasury reserves regardless of business revenue.",
        "Ordinary shareholders have no voting rights under any circumstances and are legally classified as external trade creditors.",
        "Ordinary shares require the company to refund the full purchase price to the investor every six months upon written request.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="26_ordinary_shares_characteristics",
        title="Ordinary Shares: Core Legal and Financial Characteristics",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Ordinary shares represent part ownership (equity) in a public company. Ordinary shareholders enjoy voting rights "
            "at the AGM (typically one vote per share), receive variable dividends dependent on profit declaration by directors, "
            "and bear the highest risk, having the last residual claim on assets if the company is liquidated."
        ),
        hints=[
            "Ordinary shares represent equity ownership in a company.",
            "Dividends vary with profit and are declared at the discretion of the board.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["ordinary_shares_characteristics_confusion", "fixed_dividend_misconception"],
        difficulty="medium",
    )


def build_27_preference_shares_characteristics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    rate = rng.choice([7.5, 8.0, 8.5, 9.0, 9.5])
    svg = build_types_of_shares_matrix_svg(seed, active_share="preference")

    prompt = (
        f"{sc['company_name']} issues {rate:.1f}% preference shares to raise long-term expansion funds. "
        f"Which characteristic distinguishes preference shares from ordinary shares on the South African securities market?"
    )
    options = [
        f"Preference shareholders receive a fixed dividend rate ({rate:.1f}% on nominal par value) paid before ordinary shareholders, have priority claim on capital in liquidation, but generally possess no voting rights at AGMs.",
        "Preference shareholders hold multiple votes per share and can veto all executive board appointments unconditionally.",
        "Preference shares never pay any financial return and are held purely as philanthropic non-profit donations.",
        "Preference shareholders are personally liable for all civil claims and commercial debts of the corporation.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="27_preference_shares_characteristics",
        title="Preference Shares: Preferential Rights and Fixed Dividends",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"Preference shares offer preferential treatment: shareholders receive a predetermined fixed dividend ({rate:.1f}%) "
            "before any ordinary dividends are paid, and have priority of repayment if the company liquidates. In return for this "
            "reduced risk, preference shareholders generally surrender voting rights at general meetings."
        ),
        hints=[
            "Preference shares give prior claim to dividends over ordinary shares.",
            "The dividend rate is fixed, but holders normally do not vote at the AGM.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["preference_shares_rights_error", "preference_voting_rights_misunderstanding"],
        difficulty="medium",
    )


def build_28_cumulative_vs_non_cumulative_preference(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_types_of_shares_matrix_svg(seed, active_share="preference")

    prompt = (
        f"In 2024, {sc['company_name']} experienced a cyclical downturn and suspended dividend distributions. "
        f"In 2025, profits rebounded substantially. How does the position of cumulative preference shareholders "
        f"differ from non-cumulative preference shareholders?"
    )
    options = [
        "Cumulative preference shareholders accumulate unpaid dividends from lean years, which must be settled in full before any ordinary dividend is declared; non-cumulative preference shareholders forfeit unpaid dividends permanently.",
        "Non-cumulative shareholders automatically receive double dividends whenever annual profits drop below zero.",
        "Cumulative preference shareholders must repay all past dividends back to the company treasury during a recession.",
        "Both classes of preference shares are converted into unsecured bank overdrafts whenever trading profits decline.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="28_cumulative_vs_non_cumulative_preference",
        title="Preference Shares: Cumulative vs Non-Cumulative Dividends",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Cumulative preference shares carry the right that if the company cannot declare dividends in a given year due to low profits, "
            "the dividend arrears accumulate and must be paid in full in subsequent profitable years before ordinary shareholders receive anything. "
            "Non-cumulative preference shareholders lose any dividend not declared in that specific financial period."
        ),
        hints=[
            "Cumulative means unpaid amounts build up over time.",
            "Non-cumulative means if no dividend is declared in a year, that year's dividend is lost forever.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["cumulative_dividend_accumulation_error", "arrears_settlement_confusion"],
        difficulty="medium",
    )


def build_29_participating_vs_non_participating_preference(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    fixed_rate = rng.choice([8, 9, 10])
    svg = build_types_of_shares_matrix_svg(seed, active_share="preference")

    prompt = (
        f"{sc['company_name']} achieved record-breaking surplus profits exceeding all annual forecasts. "
        f"How do participating preference shares provide an advantage over non-participating preference shares in this scenario?"
    )
    options = [
        f"Participating preference shares receive their fixed dividend ({fixed_rate}%) plus an additional bonus dividend from surplus profits after ordinary shareholders have received a benchmark return; non-participating receive only the fixed rate.",
        "Participating preference shares allow the investor to take physical ownership of 50% of factory equipment.",
        "Non-participating shares force the investor to work as an unpaid operational manager during peak trading hours.",
        "Participating preference shares are exempt from paying any brokerage commissions or securities transfer taxes forever.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="29_participating_vs_non_participating_preference",
        title="Preference Shares: Participating vs Non-Participating Rights",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"Participating preference shares entitle the holder to a fixed dividend ({fixed_rate}%) and, in highly profitable years, "
            "a share in surplus remaining profits alongside ordinary shareholders. Non-participating preference shares receive strictly "
            "their stated fixed percentage, regardless of how exceptionally well the company performs."
        ),
        hints=[
            "Participating shares participate in extra surplus profits beyond the fixed rate.",
            "Non-participating shares receive only their agreed fixed dividend rate.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["participating_surplus_rights_error", "non_participating_ceiling_confusion"],
        difficulty="medium",
    )


def build_30_convertible_vs_non_convertible_preference(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_types_of_shares_matrix_svg(seed, active_share="preference")

    prompt = (
        f"An investor holding preference shares in {sc['company_name']} notices that the company's ordinary share "
        f"price on the JSE has tripled over five years. Which type of preference shares allows the investor to "
        f"capitalize on this equity boom by converting their holding into ordinary shares?"
    )
    options = [
        "Convertible preference shares, which grant the holder the legal option to convert their preference shares into ordinary equity shares at a predetermined ratio on a specified future date.",
        "Non-convertible preference shares, which legally forbid any transition into equity and must always remain fixed-income securities.",
        "Redeemable preference shares, which require immediate cash liquidation by the South African Reserve Bank.",
        "Founder shares, which can only be bought and sold by municipal ward councillors.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="30_convertible_vs_non_convertible_preference",
        title="Preference Shares: Convertible vs Non-Convertible Flexibility",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Convertible preference shares give investors the flexibility to switch their preference shares into ordinary shares at a set date "
            "and ratio. This allows the investor to enjoy steady fixed dividends initially and later participate in high capital growth as an ordinary "
            "shareholder if the enterprise prospers. Non-convertible shares cannot be converted."
        ),
        hints=[
            "Convertible means changeable into ordinary shares.",
            "Non-convertible shares remain preference shares permanently.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["convertible_option_misunderstanding", "conversion_ratio_confusion"],
        difficulty="medium",
    )


def build_31_redeemable_vs_non_redeemable_preference(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_types_of_shares_matrix_svg(seed, active_share="preference")

    prompt = (
        f"{sc['company_name']} structured its capital funding so that certain preference share capital can be "
        f"repaid and retired after a 7-year growth cycle. What differentiates redeemable from non-redeemable preference shares?"
    )
    options = [
        "Redeemable preference shares are bought back and repaid by the issuing company at a predetermined date or under agreed terms; non-redeemable preference shares are never repaid during the normal life of the company.",
        "Redeemable shares can only be redeemed for foreign agricultural commodities such as wheat or crude oil.",
        "Non-redeemable preference shares expire automatically after 30 days of trading on the JSE.",
        "Redeemable preference shares turn into personal debts owed by the retail investor to SARS.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="31_redeemable_vs_non_redeemable_preference",
        title="Preference Shares: Redeemable vs Non-Redeemable Tenor",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Redeemable preference shares stipulate that the company will buy back (redeem) the shares and return the capital to the investor "
            "at a specified future date or under agreed terms. Non-redeemable (irredeemable) preference shares remain invested in the business "
            "indefinitely and are only settled if the company liquidates."
        ),
        hints=[
            "Redeemable means the company can buy back and return the capital at a future date.",
            "Non-redeemable means the capital is permanent until liquidation.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["redeemable_repayment_error", "perpetual_capital_confusion"],
        difficulty="medium",
    )


def build_32_ordinary_vs_preference_comparative_matrix(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_types_of_shares_matrix_svg(seed)

    prompt = (
        f"When comparing ordinary shares and preference shares for a corporate finance presentation at {sc['company_name']}, "
        f"which summary accurately distinguishes their fundamental rights and returns?"
    )
    options = [
        "Ordinary shares have voting rights and variable dividends with lowest liquidation priority; preference shares have no voting rights, fixed dividends with prior claim, and higher liquidation priority.",
        "Ordinary shares offer guaranteed fixed monthly returns with no market risk; preference shares carry unlimited personal debt liability.",
        "Preference shares give holders 10 votes per share at the AGM; ordinary shares allow no participation in annual meetings.",
        "Ordinary shares are redeemable within 12 months; preference shares are backed by South African municipal land grants.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="32_ordinary_vs_preference_comparative_matrix",
        title="Comparative Matrix: Ordinary Shares vs Preference Shares",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The key distinctions are: (1) Voting Rights: Ordinary have voting rights at AGMs; Preference generally have no voting rights. "
            "(2) Dividends: Ordinary receive variable dividends dependent on profit; Preference receive a fixed percentage. "
            "(3) Priority: Preference have prior claim to dividends and liquidation capital over Ordinary shareholders."
        ),
        hints=[
            "Consider voting rights, dividend certainty, and liquidation priority.",
            "Ordinary = voting + variable dividends; Preference = non-voting + fixed priority dividends.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["ordinary_vs_preference_comparison_error", "shareholder_rights_confusion"],
        difficulty="medium",
    )


def build_33_rights_of_ordinary_shareholders(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_types_of_shares_matrix_svg(seed, active_share="ordinary")

    prompt = (
        f"As an ordinary shareholder of {sc['company_name']} listed on the JSE, which statutory right is protected "
        f"under the South African Companies Act No. 71 of 2008?"
    )
    options = [
        "The right to attend and vote at the Annual General Meeting (AGM) to elect directors, approve external auditors, and inspect audited annual financial statements.",
        "The right to seize company delivery vehicles if the quarterly share price drops below inflation.",
        "The right to demand an immediate cash refund of their invested capital from the executive board at any time.",
        "The right to overrule the South African Revenue Service regarding corporate tax rates.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="33_rights_of_ordinary_shareholders",
        title="Statutory Rights of Ordinary Shareholders",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Under the Companies Act, ordinary shareholders have statutory ownership rights: the right to receive notice of, attend, and vote "
            "at general meetings (AGMs), the right to vote on the election and removal of directors, the right to inspect audited financial "
            "statements, the right to receive declared dividends, and pre-emptive rights to new share issues."
        ),
        hints=[
            "Ordinary shareholders own equity and vote at general meetings.",
            "Key rights include voting on directors, approving auditors, and reviewing financials.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["ordinary_shareholder_rights_error", "statutory_governance_rights"],
        difficulty="medium",
    )


def build_34_rights_of_preference_shareholders(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_types_of_shares_matrix_svg(seed, active_share="preference")

    prompt = (
        f"Under what specific circumstance may preference shareholders in {sc['company_name']} exercise voting "
        f"rights at an extraordinary general meeting?"
    )
    options = [
        "When their agreed preference dividends have remained unpaid for a specified statutory period, or when a proposed resolution directly impacts their class rights or winding up of the company.",
        "Whenever the company's chief executive officer travels overseas on business.",
        "During every routine weekly staff departmental meeting regarding office stationery.",
        "Only if they hold a valid trade union shop steward accreditation certificate.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="34_rights_of_preference_shareholders",
        title="Conditional Rights and Protection of Preference Shareholders",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Preference shareholders generally surrender routine AGM voting rights in exchange for fixed preferential returns. However, "
            "statutory protections grant them voting power if their dividends are in arrears for an extended period, or if a proposed "
            "resolution directly compromises preference share class rights, liquidation, or capital restructuring."
        ),
        hints=[
            "Preference holders normally do not vote, but have protective exceptions.",
            "They can vote if their fixed dividends are withheld or their specific class rights are modified.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["preference_voting_exceptions_error", "class_rights_protection_confusion"],
        difficulty="hard",
    )


def build_35_bonus_shares_and_founders_shares(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_types_of_shares_matrix_svg(seed)

    prompt = (
        f"During corporate restructuring, {sc['company_name']} decides to issue bonus shares to existing shareholders "
        f"and discusses historical founders' shares. Which statement accurately explains bonus shares and founders' shares?"
    )
    options = [
        "Bonus shares are additional free shares issued to existing shareholders in proportion to their current holdings funded from retained earnings; founders' shares were historically issued to original incorporators often carrying special voting privileges.",
        "Bonus shares are gift shopping vouchers handed out to consumers at retail mall entrances during Christmas.",
        "Founders' shares exempt company executives from complying with South African labor and environmental legislation.",
        "Bonus shares can only be awarded to employees who have worked for more than 50 years without taking sick leave.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="35_bonus_shares_and_founders_shares",
        title="Share Classes: Bonus Shares vs Founders' Shares",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Bonus shares (capitalisation shares) are free shares issued to existing shareholders proportional to their holdings, converting "
            "retained reserves into permanent share capital without any cash outlay by the investor. Founders' shares (deferred shares) were "
            "shares granted to the original founders/promoters, typically receiving dividends only after all other classes had been satisfied "
            "or carrying disproportionate voting power."
        ),
        hints=[
            "Bonus shares are free shares issued out of accumulated company reserves.",
            "Founders' shares were issued to original company pioneers/promoters.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["bonus_shares_definition_error", "founders_shares_meaning_confusion"],
        difficulty="medium",
    )


def build_36_dividends_declaration_and_distribution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    div_tax_rate = 20
    svg = build_types_of_shares_matrix_svg(seed, active_share="ordinary")

    prompt = (
        f"Before the board of directors of {sc['company_name']} can declare and pay cash dividends to shareholders, "
        f"what legal test must be satisfied under Section 46 of the South African Companies Act, and what withholding tax applies?"
    )
    options = [
        f"The Solvency and Liquidity Test (assets exceed liabilities and the company can pay debts as they become due for 12 months), and a flat {div_tax_rate}% Dividends Withholding Tax is deducted at source.",
        "The National Treasury Budget Deficit Test, and a 45% municipal entertainment tax is charged to individual bank accounts.",
        "A mandatory 100% donation of gross corporate turnover to the Industrial Development Corporation.",
        "The board must obtain unanimous approval from all trade union federations before paying any dividend.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="36_dividends_declaration_and_distribution",
        title="Dividends Declaration: Solvency & Liquidity Test and Tax",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"Under Section 46 of the Companies Act 71 of 2008, a company cannot distribute dividends unless the board reasonably concludes "
            "that the company will satisfy the solvency and liquidity test immediately after the distribution. In South Africa, a 20% Dividends "
            "Withholding Tax (DWT) is deducted by the company and remitted directly to SARS on behalf of individual shareholders."
        ),
        hints=[
            "Directors must ensure the company remains solvent and able to pay its debts.",
            "The standard South African Dividends Withholding Tax rate is 20%.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["solvency_liquidity_test_error", "dividends_withholding_tax_misunderstanding"],
        difficulty="hard",
    )


def build_37_capital_gains_realization(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    buy_price = rng.choice([50, 75, 100, 120])
    sell_price = buy_price + rng.choice([30, 40, 50, 80])
    shares_count = rng.choice([1_000, 2_000, 5_000])
    profit = (sell_price - buy_price) * shares_count
    svg = build_investment_risk_return_pyramid_svg(seed, active_tier="high")

    prompt = (
        f"{sc['investor_name']} purchased {shares_count:,} ordinary shares in {sc['company_name']} at R{buy_price} "
        f"per share and sold them four years later at R{sell_price} per share, realising a profit of R{profit:,}. "
        f"In South African Business Studies, how is this financial return classified and treated for tax purposes?"
    )
    options = [
        "As a Capital Gain (selling an asset above its base cost), where a portion of the net capital gain above the annual statutory exclusion is included in taxable income under Capital Gains Tax (CGT).",
        "As a standard employee salary bonus subject to Unemployment Insurance Fund (UIF) deductions.",
        "As an exempt foreign remittance that carries zero tax liability and guarantees a state pension subsidy.",
        "As a commercial loan that must be repaid with compound interest to the Johannesburg Securities Exchange.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="37_capital_gains_realization",
        title="Capital Gains: Realisation and Capital Gains Tax (CGT)",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "A capital gain arises when an investor sells a capital asset (like shares) for more than its original purchase price (base cost). "
            "In South Africa, net capital gains (after subtracting the annual individual exclusion, currently R40,000) are subject to Capital Gains "
            "Tax (CGT), with an inclusion rate (40% for individuals) added to taxable income and taxed at marginal income tax rates."
        ),
        hints=[
            "Profit made from selling an asset above its purchase cost is a capital gain.",
            "Capital gains are subject to Capital Gains Tax (CGT) with an annual exclusion.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["capital_gain_vs_dividend_confusion", "cgt_taxation_rules_error"],
        difficulty="medium",
    )


def build_38_simple_interest_formula_principles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_simple_vs_compound_interest_curves_svg(seed)

    prompt = (
        f"A financial advisor explains the mechanics of simple interest to {sc['investor_name']}. "
        f"Which formula and operational principle govern simple interest in South African commercial practice?"
    )
    options = [
        "Formula: I = P × r × t (where P is principal, r is annual interest rate as a decimal, and t is time in years); interest is calculated strictly on the original principal and never compounded.",
        "Formula: A = P × (1 + r)^t; interest earned each month is converted into preference shares.",
        "Formula: I = P / (r × t); interest is deducted from the principal every quarter as a state penalty.",
        "Formula: I = (P + t) × r; interest doubles each year irrespective of the interest percentage rate.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="38_simple_interest_formula_principles",
        title="Simple Interest: Mathematical Formula and Core Principles",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Simple interest is calculated solely on the original principal sum deposited (I = P × r × t). The interest earned "
            "remains constant for each identical time period because accumulated interest is not added to the principal to generate "
            "further interest."
        ),
        hints=[
            "Simple interest is calculated on the original principal only.",
            "The formula is I = P × r × t.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["simple_interest_formula_error", "compounding_confusion_in_simple_interest"],
        difficulty="easy",
    )


def build_39_simple_interest_calculation_basic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    principal = rng.choice([10_000, 20_000, 30_000, 40_000, 50_000])
    rate_pct = rng.choice([8, 10, 12, 15])
    years = rng.choice([2, 3, 4, 5])
    
    interest_earned = int(principal * (rate_pct / 100.0) * years)
    total_accumulated = principal + interest_earned
    
    wrong_interest_1 = int(principal * ((1.0 + rate_pct / 100.0) ** years - 1))
    wrong_interest_2 = int(principal * (rate_pct / 100.0) * 1)
    wrong_interest_3 = int(interest_earned * 1.5)

    svg = build_simple_vs_compound_interest_curves_svg(seed, principal=float(principal), rate_pct=float(rate_pct))

    prompt = (
        f"{sc['investor_name']} deposits R{principal:,} into a fixed deposit account earning {rate_pct}% simple "
        f"interest per annum for {years} years. What is the total interest earned and the final maturity amount?"
    )
    options = [
        f"Interest earned: R{interest_earned:,}; Final maturity amount: R{total_accumulated:,}.",
        f"Interest earned: R{wrong_interest_1:,}; Final maturity amount: R{principal + wrong_interest_1:,}.",
        f"Interest earned: R{wrong_interest_2:,}; Final maturity amount: R{principal + wrong_interest_2:,}.",
        f"Interest earned: R{wrong_interest_3:,}; Final maturity amount: R{principal + wrong_interest_3:,}.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="39_simple_interest_calculation_basic",
        title="Simple Interest: Step-by-Step Practical Calculation",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"Step 1: Calculate annual interest: R{principal:,} × {rate_pct}% = R{int(principal * rate_pct / 100):,}.\n"
            f"Step 2: Multiply by {years} years: R{int(principal * rate_pct / 100):,} × {years} = R{interest_earned:,}.\n"
            f"Step 3: Total maturity amount = Principal + Interest = R{principal:,} + R{interest_earned:,} = R{total_accumulated:,}."
        ),
        hints=[
            "Use the formula I = P × r × t.",
            f"Multiply {principal} by {rate_pct}% then by {years} years.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["simple_interest_calculation_arithmetic_error", "principal_addition_omission"],
        difficulty="medium",
    )


def build_40_compound_interest_formula_principles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_simple_vs_compound_interest_curves_svg(seed)

    prompt = (
        f"How does compound interest fundamentally differ from simple interest over a multi-year investment horizon?"
    )
    options = [
        "In compound interest, interest earned each period is reinvested and added to the principal (A = P(1 + r)^t), causing the investment to grow exponentially because interest earns interest.",
        "In compound interest, interest is deducted from the principal annually and remitted as a fine to the commercial bank.",
        "Compound interest only applies to municipal water debts and cannot be used in private banking accounts.",
        "Simple interest yields higher returns than compound interest over any period longer than two years.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="40_compound_interest_formula_principles",
        title="Compound Interest: Exponential Growth and Formula Principles",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Compound interest calculates interest on both the initial principal and the accumulated interest from prior periods. "
            "Using the formula A = P(1 + r)^t, the capital base expands continually, yielding an exponential growth curve that "
            "consistently outpaces linear simple interest over medium to long investment horizons."
        ),
        hints=[
            "Compound interest means interest on interest.",
            "The capital base increases every year as interest is added.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["compound_interest_exponential_concept", "interest_on_interest_understanding"],
        difficulty="easy",
    )


def build_41_compound_interest_calculation_two_years(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    principal = rng.choice([20_000, 40_000, 50_000, 60_000, 80_000])
    rate_pct = rng.choice([10, 12, 15])
    
    # Year 1
    int_year_1 = int(principal * (rate_pct / 100.0))
    bal_year_1 = principal + int_year_1
    # Year 2
    int_year_2 = int(bal_year_1 * (rate_pct / 100.0))
    total_accumulated = bal_year_1 + int_year_2
    total_compound_interest = total_accumulated - principal
    
    # Distractors
    simple_int = int(principal * (rate_pct / 100.0) * 2)
    wrong_1 = total_compound_interest + int(principal * 0.05)
    wrong_2 = int_year_1

    svg = build_simple_vs_compound_interest_curves_svg(seed, principal=float(principal), rate_pct=float(rate_pct))

    prompt = (
        f"{sc['investor_name']} invests R{principal:,} at {rate_pct}% compound interest per annum for 2 years. "
        f"Using step-by-step annual calculation, what is the total compound interest earned after 2 years?"
    )
    options = [
        f"Total compound interest: R{total_compound_interest:,} (Year 1: R{int_year_1:,}; Year 2: R{int_year_2:,}; Final Total: R{total_accumulated:,}).",
        f"Total compound interest: R{simple_int:,} (Year 1: R{int_year_1:,}; Year 2: R{int_year_1:,}; Final Total: R{principal + simple_int:,}).",
        f"Total compound interest: R{wrong_1:,} (Year 1: R{int_year_1:,}; Year 2: R{wrong_1 - int_year_1:,}; Final Total: R{principal + wrong_1:,}).",
        f"Total compound interest: R{wrong_2:,} (only Year 1 interest is credited; Year 2 is forfeited to banking fees).",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="41_compound_interest_calculation_two_years",
        title="Compound Interest: Step-by-Step 2-Year Calculation",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"Step-by-step 2-year compounding calculation:\n"
            f"• Year 1 Interest: R{principal:,} × {rate_pct}% = R{int_year_1:,}.\n"
            f"• Year 1 Balance: R{principal:,} + R{int_year_1:,} = R{bal_year_1:,}.\n"
            f"• Year 2 Interest: R{bal_year_1:,} × {rate_pct}% = R{int_year_2:,}.\n"
            f"• Final Balance: R{bal_year_1:,} + R{int_year_2:,} = R{total_accumulated:,}.\n"
            f"• Total Compound Interest: R{int_year_1:,} + R{int_year_2:,} = R{total_compound_interest:,}."
        ),
        hints=[
            "Year 1 interest is added to the principal to form the new starting balance for Year 2.",
            f"Year 2 interest is calculated on R{bal_year_1:,}, not just R{principal:,}.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["two_year_compounding_error", "simple_vs_compound_confusion"],
        difficulty="medium",
    )


def build_42_compound_interest_calculation_multi_year(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    principal = rng.choice([10_000, 20_000, 25_000, 50_000])
    rate_pct = rng.choice([10, 12])
    years = 3
    
    # A = P * (1 + r)^3
    r = rate_pct / 100.0
    accumulated = int(round(principal * ((1.0 + r) ** years)))
    compound_interest = accumulated - principal
    simple_interest = int(principal * r * years)

    svg = build_simple_vs_compound_interest_curves_svg(seed, principal=float(principal), rate_pct=float(rate_pct))

    prompt = (
        f"{sc['investor_name']} invests R{principal:,} at {rate_pct}% per annum compound interest for {years} years. "
        f"What is the total value of the investment at the end of Year {years}?"
    )
    options = [
        f"Final value: R{accumulated:,} (total compound interest: R{compound_interest:,}).",
        f"Final value: R{principal + simple_interest:,} (total simple interest: R{simple_interest:,}).",
        f"Final value: R{accumulated + 3_500:,} (including an unverified sovereign state stipend).",
        f"Final value: R{principal:,} (principal is frozen without interest during three-year lock-in periods).",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="42_compound_interest_calculation_multi_year",
        title="Compound Interest: Multi-Year Maturity Calculation",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"Using the compound interest formula A = P(1 + r)^t:\n"
            f"A = R{principal:,} × (1 + {r:.2f})^{years} = R{principal:,} × {(1 + r)**years:.4f} = R{accumulated:,}.\n"
            f"The total compound interest earned over {years} years is R{accumulated:,} - R{principal:,} = R{compound_interest:,}."
        ),
        hints=[
            "Use the formula A = P(1 + r)^t.",
            f"Calculate (1 + {r:.2f})^{years} and multiply by R{principal:,}.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["multi_year_compounding_error", "exponential_formula_application"],
        difficulty="hard",
    )


def build_43_comparative_interest_yield_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    principal = rng.choice([50_000, 100_000, 120_000])
    rate_pct = 10
    years = 3
    r = rate_pct / 100.0

    simple_int = int(principal * r * years)
    compound_acc = int(round(principal * ((1.0 + r) ** years)))
    compound_int = compound_acc - principal
    difference = compound_int - simple_int

    svg = build_simple_vs_compound_interest_curves_svg(seed, principal=float(principal), rate_pct=float(rate_pct))

    prompt = (
        f"{sc['investor_name']} compares two 3-year investment options for R{principal:,} at a bank offering {rate_pct}% p.a.:\n"
        f"• Option A: 10% Simple interest for 3 years.\n"
        f"• Option B: 10% Compound interest for 3 years.\n"
        f"How much more interest does Option B yield compared to Option A over the 3-year duration?"
    )
    options = [
        f"Option B yields R{difference:,} more interest (Option B earns R{compound_int:,} vs Option A's R{simple_int:,}).",
        f"Option A yields R{difference:,} more interest because simple interest avoids tax surcharges.",
        f"Both options yield exactly the same return because the interest rate is 10% in both accounts.",
        f"Option B yields R{simple_int:,} more interest because interest is tripled by the commercial bank.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="43_comparative_interest_yield_calculation",
        title="Comparative Yield: Simple vs Compound Interest Gains",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"1. Option A (Simple Interest): I = R{principal:,} × 10% × 3 = R{simple_int:,}.\n"
            f"2. Option B (Compound Interest): A = R{principal:,} × (1.10)³ = R{compound_acc:,}.\n"
            f"   Compound Interest = R{compound_acc:,} - R{principal:,} = R{compound_int:,}.\n"
            f"3. Difference: R{compound_int:,} - R{simple_int:,} = R{difference:,} extra yield in favor of Option B."
        ),
        hints=[
            "Calculate simple interest and compound interest separately on the same principal.",
            "Subtract simple interest from compound interest.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["yield_differential_calculation_error", "interest_comparison_confusion"],
        difficulty="hard",
    )


def build_44_investment_recommendation_interest_evaluation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_simple_vs_compound_interest_curves_svg(seed)

    prompt = (
        f"{sc['investor_name']} wants to save money for an overseas study program taking place in 5 years. "
        f"They do not require access to the funds during the 5 years and want to maximize the final cash payout. "
        f"Which recommendation and justification is most appropriate from a Business Studies perspective?"
    )
    options = [
        "Recommend compound interest, because interest is reinvested annually and earns interest on interest, producing a significantly higher terminal payout over a 5-year investment horizon.",
        "Recommend simple interest, because simple interest prevents the bank from earning profits on the account.",
        "Recommend keeping physical paper banknotes in an office drawer to protect against bank server malfunctions.",
        "Recommend spending 50% of the capital immediately on short-term lotteries to double the funds in 24 hours.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="44_investment_recommendation_interest_evaluation",
        title="Investment Recommendation: Simple vs Compound Suitability",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "When an investor has a medium to long investment horizon (5 years) and does not require periodic liquidity, compound interest "
            "is the optimal choice. Reinvesting annual interest causes the capital balance to compound exponentially, resulting in a substantially "
            "larger terminal return than linear simple interest."
        ),
        hints=[
            "Consider the time horizon (5 years) and the goal of maximizing final payout.",
            "Compound interest accelerates capital growth through reinvested interest.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["investment_suitability_recommendation_error", "liquidity_vs_growth_tradeoff"],
        difficulty="medium",
    )


def build_45_scenario_diagnosis_share_types(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_types_of_shares_matrix_svg(seed)

    prompt = (
        f"Mpho, a conservative pensioner, wants regular, guaranteed dividend income and safety of capital, "
        f"whereas Kagiso, an ambitious young entrepreneur, wants maximum potential profit, capital growth, and "
        f"active voting power at the company's AGM. Which share types should be recommended to Mpho and Kagiso?"
    )
    options = [
        "Mpho: Cumulative preference shares (fixed guaranteed dividend priority and lower risk); Kagiso: Ordinary shares (voting rights, unlimited dividend upside, and capital appreciation).",
        "Mpho: Ordinary shares with high volatility; Kagiso: Non-redeemable debentures with zero voting rights.",
        "Mpho: Unsecured venture capital loans; Kagiso: State Treasury savings stamps with no voting rights.",
        "Both investors should buy exactly the same share class because the Companies Act prohibits different share categories.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="45_scenario_diagnosis_share_types",
        title="Scenario Diagnosis: Matching Investor Profiles to Share Classes",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Mpho needs capital security and steady income, making cumulative preference shares ideal (fixed preferential dividends and prior claim). "
            "Kagiso has high risk tolerance, seeks active governance participation, and desires high capital growth, making ordinary shares the "
            "perfect match (voting rights at AGM and uncapped profit potential)."
        ),
        hints=[
            "Match pensioner (steady income, safety) to preference shares.",
            "Match young ambitious investor (voting rights, growth) to ordinary shares.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["share_class_profile_matching_error", "risk_appetite_alignment_confusion"],
        difficulty="medium",
    )


def build_46_scenario_diagnosis_investment_instruments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed)

    prompt = (
        f"Evaluate the following South African investment scenarios and identify the most suitable instrument for each:\n"
        f"1. A retail investor wanting state-guaranteed capital with inflation-linked biannual interest.\n"
        f"2. A working professional wanting exposure to diverse shares managed by full-time fund managers without buying single stocks.\n"
        f"Which pair correctly matches these needs?"
    )
    options = [
        "1: RSA Retail Savings Bonds; 2: Unit Trusts (Collective Investment Schemes).",
        "1: JSE Penny Stock Equities; 2: Informal Cash Stokvel with unwritten rules.",
        "1: Unsecured 10-year Corporate Debentures; 2: Fixed term offshore commodity futures.",
        "1: Bank Overdraft Facility; 2: RSA Government Treasury Bills.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="46_scenario_diagnosis_investment_instruments",
        title="Scenario Diagnosis: Matching Needs to Investment Instruments",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Scenario 1 represents RSA Retail Savings Bonds (sovereign guarantee, fixed or inflation-linked coupons, zero fees). "
            "Scenario 2 represents Unit Trusts (pooled investor funds managed by professional portfolio managers, offering diversification "
            "across equities, bonds, and cash)."
        ),
        hints=[
            "State-guaranteed inflation-linked investment = RSA Retail Savings Bonds.",
            "Professionally managed diversified portfolio = Unit Trusts.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["instrument_matching_error", "unit_trust_vs_retail_bond_confusion"],
        difficulty="medium",
    )


def build_47_risk_return_pyramid_allocation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed)

    prompt = (
        f"According to the Investment Risk-Return Pyramid, how should a prudent South African investor "
        f"structure their asset allocation across Low, Medium, and High-risk tiers?"
    )
    options = [
        "Build a broad, solid foundation in Low-risk assets (Fixed Deposits, RSA Retail Bonds), a balanced mid-tier in Medium-risk instruments (Unit Trusts, Preference Shares), and a smaller apex in High-risk growth assets (Ordinary Shares, Venture Capital).",
        "Place 95% of total capital into speculative penny stocks and borrow bank loans to fund daily cryptocurrency trades.",
        "Invest 100% of wealth in high-risk offshore derivatives without holding any cash or liquid reserves.",
        "Avoid all financial instruments and keep 100% of wealth in physical paper rand notes buried under domestic gardens.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="47_risk_return_pyramid_allocation",
        title="Asset Allocation: The Investment Risk-Return Pyramid",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The Risk-Return Pyramid illustrates that the largest portion of wealth should reside in low-risk, capital-preserving assets "
            "(fixed deposits, government bonds) at the base. The mid-tier holds moderate-risk balanced assets (unit trusts, property, preference shares). "
            "Only a smaller discretionary portion is allocated to high-risk, high-return growth equities at the apex."
        ),
        hints=[
            "The pyramid base is wide and represents safety and low risk.",
            "The apex is small and represents higher risk with growth potential.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["risk_pyramid_structure_error", "portfolio_diversification_misunderstanding"],
        difficulty="medium",
    )


def build_48_inflation_hedging_investment_strategy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    inf_rate = rng.choice([5.5, 6.0, 6.5])
    svg = build_investment_risk_return_pyramid_svg(seed)

    prompt = (
        f"With South Africa's Consumer Price Index (CPI) inflation averaging {inf_rate}%, an investor deposits R100,000 "
        f"into a commercial bank account earning a fixed {inf_rate - 1.5:.1f}% nominal interest per annum. "
        f"What is the economic impact on the investor's purchasing power, and which instrument offers effective inflation hedging?"
    )
    options = [
        f"Purchasing power decreases because the real return is negative ({inf_rate - 1.5:.1f}% - {inf_rate}% = -1.5%); ordinary shares or inflation-linked RSA Retail Savings Bonds offer effective inflation protection.",
        "Purchasing power doubles every year because commercial banks are legally mandated to subsidize all inflation losses.",
        "Negative real returns increase an investor's physical wealth because consumer goods become free of charge.",
        "Fixed deposits automatically eliminate inflation by freezing all retail food and transport prices nationally.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="48_inflation_hedging_investment_strategy",
        title="Inflation Hedging: Real vs Nominal Returns Strategy",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"If nominal interest ({inf_rate - 1.5:.1f}%) is less than inflation ({inf_rate}%), the real rate of return is negative (-1.5%), "
            "meaning the money buys fewer goods over time. To combat inflation, investors must allocate funds into real growth assets "
            "(ordinary shares, property) or inflation-linked RSA Retail Savings Bonds, whose returns adjust with the CPI."
        ),
        hints=[
            "Real return = Nominal interest rate minus Inflation rate.",
            "If interest is below inflation, purchasing power declines.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["real_vs_nominal_return_error", "inflation_purchasing_power_erosion"],
        difficulty="hard",
    )


def build_49_tax_efficient_investment_portfolio(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed)

    prompt = (
        f"When structuring a portfolio for {sc['investor_name']}, how does understanding the tax treatment of "
        f"interest income, local dividends, and capital gains enable tax efficiency under South African law?"
    )
    options = [
        "Interest is taxed at marginal income tax rates (after the Section 10(1)(i) annual exemption), local dividends are subject to a flat 20% withholding tax, and capital gains enjoy an annual individual exclusion before a 40% inclusion rate.",
        "All investment returns in South Africa are 100% tax-free regardless of instrument type or annual profit level.",
        "Dividends are taxed at 90% while capital gains are taxed at 0% for all listed public companies.",
        "Commercial banks pay all individual income taxes directly from automated teller machines.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="49_tax_efficient_investment_portfolio",
        title="Tax Efficiency: Interest, Dividends, and Capital Gains",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "South African tax law treats investment returns differently:\n"
            "• Interest income: Taxed at marginal income rates, with an annual exemption (Section 10(1)(i): R23,800 under 65, R34,500 for 65+).\n"
            "• Dividends: Subject to a 20% Dividends Withholding Tax (DWT) deducted at source, exempt from normal income tax for individuals.\n"
            "• Capital Gains: Enjoys an annual exclusion (R40,000 for individuals), with 40% of the net gain included in taxable income."
        ),
        hints=[
            "Interest has an annual exemption and is taxed at income rates.",
            "Dividends have a flat 20% withholding tax.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["tax_efficiency_principles_error", "interest_dividend_cgt_taxation_rules"],
        difficulty="hard",
    )


def build_50_master_investments_securities_capstone(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SECURITIES_SCENARIOS)
    svg = build_investment_risk_return_pyramid_svg(seed)

    prompt = (
        f"In a comprehensive wealth advisory presentation, {sc['investor_name']} is evaluated across risk profile, "
        f"investment horizon, taxation, and returns. Which strategic synthesis represents the optimal investment plan?"
    )
    options = [
        "A diversified portfolio combining RSA Retail Savings Bonds and fixed deposits for capital preservation, balanced unit trusts for mid-term inflation defense, and blue-chip JSE ordinary shares for long-term compound capital growth, structured to maximize tax exemptions.",
        "Investing 100% of wealth into an unregistered offshore pyramid scheme promising 50% guaranteed return per week.",
        "Purchasing only non-cumulative preference shares while refusing to open a commercial bank account.",
        "Borrowing money at 25% personal loan interest to buy speculative unlisted venture capital shares.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="50_master_investments_securities_capstone",
        title="Capstone Synthesis: Comprehensive Investment Planning and Securities Strategy",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The Grade 12 Business Studies capstone standard demands holistic investment synthesis: balancing the 6 key investment factors "
            "(ROI, risk, period, inflation, taxation, and liquidity) using a diversified pyramid. Low-risk bonds/deposits provide stability, "
            "unit trusts deliver professional diversification, and equities drive long-term compound wealth creation."
        ),
        hints=[
            "A master plan balances risk, return, period, inflation, taxation, and liquidity.",
            "Diversification across low, medium, and high-risk tiers creates resilient wealth.",
            "Compare JSE shares, unit trusts, RSA retail bonds, and fixed deposits on risk, liquidity, and return to rule out distractors.",
        ],
        diagram_svg=svg,
        misconception_tags=["master_investment_synthesis_error", "holistic_portfolio_strategy_confusion"],
        difficulty="hard",
    )


# ---------------------------------------------------------------------------
# Registry Map 26 to 50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_ordinary_shares_characteristics": build_26_ordinary_shares_characteristics,
    "27_preference_shares_characteristics": build_27_preference_shares_characteristics,
    "28_cumulative_vs_non_cumulative_preference": build_28_cumulative_vs_non_cumulative_preference,
    "29_participating_vs_non_participating_preference": build_29_participating_vs_non_participating_preference,
    "30_convertible_vs_non_convertible_preference": build_30_convertible_vs_non_convertible_preference,
    "31_redeemable_vs_non_redeemable_preference": build_31_redeemable_vs_non_redeemable_preference,
    "32_ordinary_vs_preference_comparative_matrix": build_32_ordinary_vs_preference_comparative_matrix,
    "33_rights_of_ordinary_shareholders": build_33_rights_of_ordinary_shareholders,
    "34_rights_of_preference_shareholders": build_34_rights_of_preference_shareholders,
    "35_bonus_shares_and_founders_shares": build_35_bonus_shares_and_founders_shares,
    "36_dividends_declaration_and_distribution": build_36_dividends_declaration_and_distribution,
    "37_capital_gains_realization": build_37_capital_gains_realization,
    "38_simple_interest_formula_principles": build_38_simple_interest_formula_principles,
    "39_simple_interest_calculation_basic": build_39_simple_interest_calculation_basic,
    "40_compound_interest_formula_principles": build_40_compound_interest_formula_principles,
    "41_compound_interest_calculation_two_years": build_41_compound_interest_calculation_two_years,
    "42_compound_interest_calculation_multi_year": build_42_compound_interest_calculation_multi_year,
    "43_comparative_interest_yield_calculation": build_43_comparative_interest_yield_calculation,
    "44_investment_recommendation_interest_evaluation": build_44_investment_recommendation_interest_evaluation,
    "45_scenario_diagnosis_share_types": build_45_scenario_diagnosis_share_types,
    "46_scenario_diagnosis_investment_instruments": build_46_scenario_diagnosis_investment_instruments,
    "47_risk_return_pyramid_allocation": build_47_risk_return_pyramid_allocation,
    "48_inflation_hedging_investment_strategy": build_48_inflation_hedging_investment_strategy,
    "49_tax_efficient_investment_portfolio": build_49_tax_efficient_investment_portfolio,
    "50_master_investments_securities_capstone": build_50_master_investments_securities_capstone,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())


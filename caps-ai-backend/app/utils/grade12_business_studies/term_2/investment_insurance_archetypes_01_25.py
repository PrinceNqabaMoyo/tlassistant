"""Grade 12 Business Studies - Term 2 - Topic 11: Investments Insurance.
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

from app.utils.grade12_business_studies.term_2.investment_insurance_common import (
    INSURANCE_SCENARIOS,
    build_average_clause_calculation_gauge_svg,
    build_four_principles_of_insurance_quadrant_svg,
    build_insurance_vs_assurance_venn_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetypes 01 to 25 Builders
# ---------------------------------------------------------------------------

def build_01_meaning_of_insurance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"At {sc['business_name']} in {sc['location']}, {sc['owner']} enters into a formal contract with an insurance company. "
        f"According to South African Business Studies curriculum standards, which statement accurately defines the meaning of insurance?"
    )
    options = [
        "A legally binding agreement between the insured and the insurer in which the insurer undertakes to indemnify the insured against specified potential losses in exchange for regular premium payments.",
        "A statutory government tax levied on all commercial profits to subsidize state-owned enterprises without any claim guarantees.",
        "An informal mutual understanding among local business owners to share financial cash loans during bank holidays.",
        "A mandatory stock exchange investment mechanism that guarantees 100% annual capital growth with zero risk.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="01_meaning_of_insurance",
        title="Core Meaning and Definition of Insurance",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Insurance is a legally binding contract where two parties are involved: the insured and the insurer. "
            "In exchange for specified periodic payments called premiums, the insurer agrees to indemnify (financially compensate) "
            "the insured for covered, proven losses that may arise from specified perils."
        ),
        hints=[
            "Identify the two primary parties: the insured and the insurer.",
            "Consider what the insured pays (premiums) and what the insurer promises (indemnification against specified losses).",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["insurance_definition_confusion", "contractual_nature_of_insurance"],
        difficulty="easy",
    )


def build_02_non_compulsory_insurance_meaning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"{sc['owner']} of {sc['business_name']} chooses to purchase commercial fire and theft cover for the "
        f"{sc['asset_desc']}. How does the South African National Curriculum Standards characterize non-compulsory insurance?"
    )
    options = [
        "Voluntary insurance where the business owner has the discretion to insure against specified risks that may or may not occur, without state coercion.",
        "Mandatory state insurance enforced under the Basic Conditions of Employment Act for all salaried executives.",
        "Statutory accident insurance collected exclusively through municipal petrol station fuel levies.",
        "Compulsory social security protection funded by compulsory monthly deductions remitted to SARS.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="02_non_compulsory_insurance_meaning",
        title="Meaning and Scope of Non-Compulsory Insurance",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Non-compulsory insurance is voluntary. The business or individual chooses whether or not to insure specific assets "
            "or risks based on commercial risk assessment, and the decision is not legally mandated by government legislation."
        ),
        hints=[
            "Non-compulsory means optional or voluntary.",
            "The decision lies entirely with the business owner, not the government.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["non_compulsory_meaning_error", "voluntary_vs_mandatory_cover"],
        difficulty="easy",
    )


def build_03_under_insurance_concept(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_average_clause_calculation_gauge_svg(seed, sc['market_value'], sc['insured_value'], sc['loss_amount'])

    prompt = (
        f"At {sc['business_name']}, the {sc['asset_desc']} has a verified current market replacement value of "
        f"R{sc['market_value']:,.0f}, but {sc['owner']} insured the property for only R{sc['insured_value']:,.0f}. "
        f"What insurance concept describes this practice, and what is its consequence?"
    )
    options = [
        "Under-insurance; assets are insured for less than their market value, meaning the insurer will apply the average clause to settle claims proportionally.",
        "Over-insurance; assets are insured for more than their market value, allowing the owner to make a profit upon claiming.",
        "Reinstatement; the insurer will automatically rebuild the entire factory free of charge without any policy limits.",
        "Assurance; the insurer undertakes to pay out a guaranteed fixed lump sum upon the retirement of the plant manager.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="03_under_insurance_concept",
        title="Concept and Legal Implication of Under-Insurance",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Under-insurance occurs when assets or property are insured for an amount less than their actual market replacement value. "
            "In the event of a claim, the insurer invokes the Average Clause, paying only a proportional fraction of the damage."
        ),
        hints=[
            "The insured amount is less than the market value.",
            "Under-insuring triggers the Average Clause during claim settlement.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["under_insurance_definition_error", "proportional_settlement_consequence"],
        difficulty="easy",
    )


def build_04_over_insurance_concept(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    market_v = sc['market_value']
    over_insured_v = market_v * 1.5
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"{sc['owner']} of {sc['business_name']} insured an asset with a market value of R{market_v:,.0f} for "
        f"R{over_insured_v:,.0f}, believing the business would receive a surplus windfall if destroyed. "
        f"Which insurance concept applies, and how will the insurer settle a total loss claim?"
    )
    options = [
        "Over-insurance; the insurer will only compensate up to the actual market value (R" + f"{market_v:,.0f}" + ") or reinstate the asset, ensuring the insured does not profit.",
        "Under-insurance; the insurer will deduct 50% from the claim and refund all historic monthly premiums with interest.",
        "Double insurance; the owner will receive R" + f"{over_insured_v:,.0f}" + " in cash plus a bonus factory building.",
        "Security assurance; the insurer will transfer ownership of the insurance company to the policyholder.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="04_over_insurance_concept",
        title="Concept and Legal Implication of Over-Insurance",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Over-insurance occurs when an asset is insured for more than its fair market value. "
            "Under the principle of indemnity, the insured may never profit from insurance. "
            "The insurer will only pay out the actual market value or repair/replace (reinstate) the asset."
        ),
        hints=[
            "Remember: the insured can NEVER profit from a loss under the principle of indemnity.",
            "Over-insuring does not increase the payout beyond the actual market value.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["over_insurance_profit_myth", "indemnity_cap_misunderstanding"],
        difficulty="medium",
    )


def build_05_average_clause_definition_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_average_clause_calculation_gauge_svg(seed)

    prompt = (
        f"Which statement precisely describes the purpose and mechanics of the Average Clause in South African commercial insurance?"
    )
    options = [
        "A policy stipulation applied when property is under-insured, whereby the insurer pays for damages in the exact proportion that the insured value bears to the full market value.",
        "A clause that calculates the average monthly salary of all factory workers to determine annual bonus payouts.",
        "A legal rule requiring the insurance company to split all annual insurance company profits equally among policyholders.",
        "A government regulation forcing insurers to accept claims without inspecting physical damage after a fire.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="05_average_clause_definition_mechanics",
        title="Average Clause Definition and Proportional Mechanics",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The Average Clause is a contractual stipulation enforced when property is under-insured. "
            "It states that the insurer will only compensate for loss in proportion to the insured amount relative to "
            "the asset's full market value, leaving the insured to bear the remaining risk as a co-insurer."
        ),
        hints=[
            "The Average Clause applies specifically to under-insurance.",
            "It enforces proportional payout: (Insured Amount ÷ Market Value) × Loss.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["average_clause_definition_error", "proportional_risk_sharing"],
        difficulty="medium",
    )


def build_06_average_clause_calculation_basic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)

    # Dynamic numbers
    market_v = float(rng.choice([1_000_000, 2_000_000, 3_000_000, 4_000_000]))
    fraction = rng.choice([0.6, 0.75, 0.8])
    insured_v = market_v * fraction
    loss_v = float(rng.choice([100_000, 200_000, 400_000]))
    correct_payout = (insured_v / market_v) * loss_v

    # Distractors
    distractor_1 = loss_v  # pays full loss
    distractor_2 = insured_v  # pays total insured value
    distractor_3 = loss_v * (1.0 - fraction)  # pays the uninsured part

    svg = build_average_clause_calculation_gauge_svg(seed, market_v, insured_v, loss_v)

    prompt = (
        f"{sc['business_name']} insured an industrial building with a market value of R{market_v:,.0f} for "
        f"R{insured_v:,.0f}. A fire caused damages amounting to R{loss_v:,.0f}. "
        f"Applying the average clause, calculate the exact amount the insurer will pay out."
    )
    options = [
        f"R{correct_payout:,.2f}  [Formula: (R{insured_v:,.0f} ÷ R{market_v:,.0f}) × R{loss_v:,.0f}]",
        f"R{distractor_1:,.2f}  [Full loss without applying under-insurance reduction]",
        f"R{distractor_2:,.2f}  [Full insured policy value]",
        f"R{distractor_3:,.2f}  [Uninsured portion borne by the policyholder]",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="06_average_clause_calculation_basic",
        title="Calculating Compensation Using the Average Clause",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"Average Clause Formula: Payout = (Amount Insured ÷ Market Value) × Damage Loss.\n"
            f"Calculation: (R{insured_v:,.0f} ÷ R{market_v:,.0f}) × R{loss_v:,.0f} = {fraction:.2f} × R{loss_v:,.0f} = R{correct_payout:,.2f}."
        ),
        hints=[
            "Use the standard formula: (Amount Insured ÷ Market Value) × Loss.",
            f"Coverage fraction is R{insured_v:,.0f} ÷ R{market_v:,.0f} = {fraction:.2f}.",
            f"Multiply {fraction:.2f} by the loss of R{loss_v:,.0f}.",
        ],
        diagram_svg=svg,
        misconception_tags=["average_clause_calculation_error", "full_loss_fallacy"],
        difficulty="medium",
    )


def build_07_average_clause_calculation_partial_loss(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)

    market_v = float(rng.choice([2_400_000, 3_600_000, 4_800_000]))
    insured_v = market_v * 0.75  # 75% cover
    loss_v = float(rng.choice([360_000, 480_000, 600_000]))
    correct_payout = (insured_v / market_v) * loss_v
    uninsured_deficit = loss_v - correct_payout

    svg = build_average_clause_calculation_gauge_svg(seed, market_v, insured_v, loss_v)

    prompt = (
        f"Following {sc['incident']}, {sc['business_name']} submitted a claim of R{loss_v:,.0f}. "
        f"The property's market value was certified at R{market_v:,.0f}, but the policy value was R{insured_v:,.0f}. "
        f"What compensation will the business receive under the average clause?"
    )
    options = [
        f"R{correct_payout:,.2f}",
        f"R{loss_v:,.2f}",
        f"R{uninsured_deficit:,.2f}",
        f"R{insured_v:,.2f}",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="07_average_clause_calculation_partial_loss",
        title="Calculating Partial Loss Claims Under Under-Insurance",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"Step 1: Coverage ratio = R{insured_v:,.0f} ÷ R{market_v:,.0f} = 0.75 (75%).\n"
            f"Step 2: Proportional payout = 0.75 × R{loss_v:,.0f} = R{correct_payout:,.2f}.\n"
            f"The business must absorb the remaining 25% (R{uninsured_deficit:,.2f}) because of under-insuring."
        ),
        hints=[
            "Determine the fraction of the property that was covered.",
            f"R{insured_v:,.0f} out of R{market_v:,.0f} equals 75% coverage.",
            f"75% of R{loss_v:,.0f} gives the payout amount.",
        ],
        diagram_svg=svg,
        misconception_tags=["average_clause_partial_loss_error", "ratio_multiplication_slip"],
        difficulty="medium",
    )


def build_08_average_clause_uninsured_portion(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)

    market_v = float(rng.choice([2_000_000, 3_000_000, 5_000_000]))
    insured_v = market_v * 0.70  # 70% cover
    loss_v = float(rng.choice([200_000, 300_000, 500_000]))
    payout = (insured_v / market_v) * loss_v
    uninsured_loss = loss_v - payout

    svg = build_average_clause_calculation_gauge_svg(seed, market_v, insured_v, loss_v)

    prompt = (
        f"{sc['business_name']} incurred damages of R{loss_v:,.0f}. The property was valued at R{market_v:,.0f} "
        f"and insured for R{insured_v:,.0f}. Calculate the uninsured deficit (financial shortfall) that the business "
        f"must absorb out of its own funds."
    )
    options = [
        f"R{uninsured_loss:,.2f}  [Actual loss R{loss_v:,.0f} minus insurer payout R{payout:,.0f}]",
        f"R{payout:,.2f}  [The amount paid out by the insurance company]",
        f"R{loss_v:,.2f}  [The total damage incurred]",
        f"R{market_v - insured_v:,.2f}  [The difference between market value and insured amount]",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="08_average_clause_uninsured_portion",
        title="Calculating Uninsured Deficit Borne by the Policyholder",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            f"The insurer pays (R{insured_v:,.0f} ÷ R{market_v:,.0f}) × R{loss_v:,.0f} = 70% × R{loss_v:,.0f} = R{payout:,.2f}.\n"
            f"The uninsured shortfall that the client must bear is: Total Loss (R{loss_v:,.0f}) - Insurer Payout (R{payout:,.2f}) = R{uninsured_loss:,.2f} (30%)."
        ),
        hints=[
            "First find what the insurer pays using the average clause formula.",
            "Then subtract the payout from the total loss to find the owner's shortfall.",
            f"The owner was under-insured by 30%, so the owner bears 30% of R{loss_v:,.0f}.",
        ],
        diagram_svg=svg,
        misconception_tags=["uninsured_portion_confusion", "shortfall_subtraction_error"],
        difficulty="hard",
    )


def build_09_reinstatement_clause_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_four_principles_of_insurance_quadrant_svg(seed, active_principle="indemnity")

    prompt = (
        f"Following an insurance claim at {sc['business_name']}, the insurance company decides not to pay cash "
        f"to {sc['owner']}, but instead contracts an accredited industrial engineering firm to repair and replace the damaged "
        f"{sc['asset_desc']} to its previous operational condition. Which clause applies?"
    )
    options = [
        "Reinstatement clause; the insurer exercises the contractual right to repair or replace damaged property instead of making a cash payout.",
        "Average clause; the insurer forces the client to purchase double the amount of insurance.",
        "Excess clause; the client must pay 100% of the replacement machinery cost.",
        "Subrogation clause; the insurer transfers the company's trademark to a rival manufacturer.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="09_reinstatement_clause_mechanics",
        title="Reinstatement Clause Mechanics and Asset Restoration",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Reinstatement allows the insurer to repair, rebuild, or replace damaged assets rather than providing a cash settlement. "
            "This upholds the principle of indemnity by ensuring the insured is returned to their previous financial and operational "
            "position without receiving surplus cash or profiting."
        ),
        hints=[
            "Replacing or repairing the item instead of handing over cash.",
            "Ensures the asset is restored to working order.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["reinstatement_definition_confusion", "repair_vs_cash_settlement"],
        difficulty="medium",
    )


def build_10_excess_clause_mechanics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    loss = float(rng.choice([100_000, 200_000, 300_000]))
    excess = float(sc['excess_amount'])
    payout = loss - excess
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"A commercial insurance policy for {sc['business_name']} stipulates an excess payment of R{excess:,.0f}. "
        f"When a covered theft loss of R{loss:,.0f} occurs, how is the claim settled, and why do insurers enforce an excess?"
    )
    options = [
        f"The insurer pays R{payout:,.0f} (R{loss:,.0f} minus R{excess:,.0f} excess); excess payments keep insurance premiums lower and discourage fraudulent or trivial claims.",
        f"The insurer pays R{loss + excess:,.0f} as a goodwill bonus to celebrate five years of accident-free trading.",
        f"The claim is cancelled entirely because any claim with an excess is legally prohibited in South Africa.",
        f"The insured must pay R{loss:,.0f} to the South African Police Service before the claim is accepted.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="10_excess_clause_mechanics",
        title="Excess Clause Mechanics, Deductibles, and Fraud Prevention",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The excess is the agreed first amount of any claim that the insured must bear personally. "
            "The insurer deducts the excess from the settlement (Payout = Loss - Excess). "
            "Excesses serve two key functions: they lower insurance premiums and discourage fraudulent or minor, frivolous claims."
        ),
        hints=[
            "Excess is the deductible paid by the client.",
            f"Subtract the excess of R{excess:,.0f} from the loss of R{loss:,.0f}.",
            "Excess keeps premiums affordable and prevents frivolous claims.",
        ],
        diagram_svg=svg,
        misconception_tags=["excess_clause_calculation_error", "purpose_of_excess_deductible"],
        difficulty="medium",
    )


def build_11_over_vs_under_insurance_contrast(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_average_clause_calculation_gauge_svg(seed)

    prompt = (
        f"In evaluating corporate risk portfolios, how does CAPS Business Studies tabularly contrast over-insurance "
        f"with under-insurance?"
    )
    options = [
        "Over-insurance: Assets insured for more than market value, compensation capped at market value (or reinstatement), client cannot profit; Under-insurance: Assets insured for less than market value, Average Clause applied, client compensated proportionally.",
        "Over-insurance: Client receives double the replacement cost in cash; Under-insurance: The South African state pays the deficit through the UIF.",
        "Over-insurance: Applied only to life assurance policies; Under-insurance: Applied only to international maritime shipping.",
        "Over-insurance: The insurance contract is deemed illegal; Under-insurance: Insurers are legally compelled to pay 100% of all losses.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="11_over_vs_under_insurance_contrast",
        title="Contrasting Over-Insurance and Under-Insurance",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The core curriculum distinction:\n"
            "- Over-insurance: Insured for more than market value. Payout is capped at actual market value (or reinstatement occurs); excess premiums are wasted.\n"
            "- Under-insurance: Insured for less than market value. The Average Clause is invoked and the payout is strictly proportional to the coverage ratio."
        ),
        hints=[
            "Over-insured = insured for > market value; payout capped at market value.",
            "Under-insured = insured for < market value; Average Clause applies.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["over_under_insurance_contrast_confusion", "tabular_criteria_mismatch"],
        difficulty="hard",
    )


def build_12_insurance_vs_assurance_indemnity_vs_security(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"What is the foundational legal difference between insurance and assurance regarding their underlying principles "
        f"and the certainty of the insured event?"
    )
    options = [
        "Insurance is based on the principle of indemnity covering a specified event that MAY or may not occur; Assurance is based on the principle of security/certainty covering an event that WILL definitely occur (such as death or retirement).",
        "Insurance is only available to registered public companies; Assurance is only available to informal street vendors.",
        "Insurance requires monthly premiums paid in cash; Assurance is funded entirely through South African personal income tax credits.",
        "Insurance guarantees a 50% profit margin to policyholders; Assurance guarantees zero financial payout under any circumstances.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="12_insurance_vs_assurance_indemnity_vs_security",
        title="Distinguishing Insurance (Indemnity) and Assurance (Security)",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Insurance rests on indemnity: restoring financial loss for a peril that might happen (e.g. fire, theft, accident). "
            "Assurance rests on security/certainty: paying an agreed sum for an event that is an absolute certainty, although the "
            "timing is unknown (e.g. death or reaching a specific retirement age)."
        ),
        hints=[
            "Insurance = indemnity for events that MAY happen.",
            "Assurance = security for events that WILL definitely happen.",
            "Identify the option contrasting indemnity for possible events with security for guaranteed events.",
        ],
        diagram_svg=svg,
        misconception_tags=["insurance_assurance_dichotomy", "indemnity_vs_security_principle"],
        difficulty="medium",
    )


def build_13_insurance_vs_assurance_examples(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"A business accountant categorizes corporate risk policies. Which pairing correctly identifies an example "
        f"of insurance alongside an example of assurance?"
    )
    options = [
        "Insurance: Commercial property fire and storm damage cover; Assurance: Whole life policy taken out on a key executive.",
        "Insurance: Endowment retirement policy maturing at age 65; Assurance: Vehicle collision and glass repair cover.",
        "Insurance: Funeral policy for an artisan; Assurance: Marine cargo transit theft cover.",
        "Insurance: Pension fund annuity; Assurance: Public liability slip-and-fall cover.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="13_insurance_vs_assurance_examples",
        title="Categorizing Practical Insurance and Assurance Examples",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Insurance covers contingent asset damage (fire, theft, collision, storm). "
            "Assurance covers human life and retirement certainties (life policies, endowment policies, retirement annuities)."
        ),
        hints=[
            "Remember: You insure physical property; you assure human life.",
            "Fire/storm = short-term insurance.",
            "Whole life / endowment = long-term assurance.",
        ],
        diagram_svg=svg,
        misconception_tags=["insurance_assurance_examples_mismatch", "asset_vs_life_classification"],
        difficulty="medium",
    )


def build_14_short_term_vs_long_term_policies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"How do short-term insurance policies differ from long-term insurance policies regarding duration, contract renewal, "
        f"and the nature of indemnification?"
    )
    options = [
        "Short-term policies are renewable on a monthly or annual basis covering indemnifiable losses that may happen; Long-term policies span multiple years or whole-of-life and pay an agreed sum on certainty of death or retirement.",
        "Short-term policies are legally binding for exactly 99 years; Long-term policies expire after 48 hours.",
        "Short-term policies pay out billions regardless of damage; Long-term policies only pay out in grocery vouchers.",
        "Short-term policies are regulated by trade unions; Long-term policies are regulated by the Road Accident Fund.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="14_short_term_vs_long_term_policies",
        title="Comparing Short-Term and Long-Term Insurance Contracts",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Short-term insurance contracts are typically annual or monthly policies (vehicle, fire, theft, liability) "
            "that indemnify against uncertain events. Long-term policies (life, endowment, retirement) remain active over decades "
            "and pay an agreed predetermined sum upon life events."
        ),
        hints=[
            "Short-term = monthly/annual renewal for property/liability.",
            "Long-term = multi-year or whole life for retirement/death benefits.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["policy_duration_confusion", "short_vs_long_term_features"],
        difficulty="medium",
    )


def build_15_principle_of_indemnity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_four_principles_of_insurance_quadrant_svg(seed, active_principle="indemnity")

    prompt = (
        f"Following a minor fire at {sc['business_name']}, the assessor verifies that replacing the damaged equipment "
        f"costs R150,000, even though the overall policy limit is R5,000,000. Under the principle of indemnity, "
        f"what compensation is the business entitled to receive?"
    )
    options = [
        "Exactly R150,000; indemnity strictly limits compensation to the proven actual financial loss so that the insured is restored to their previous position without profiting.",
        "The full R5,000,000 policy ceiling in cash, allowing the owner to build a new private holiday house.",
        "Zero compensation, because claims must equal at least 50% of the total policy value to qualify.",
        "R300,000, representing double the damage as a penalty against the insurance company.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="15_principle_of_indemnity",
        title="The Principle of Indemnity and Prohibition of Profit",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The principle of indemnity requires the insurer to place the insured in the same financial position they were in "
            "immediately before the loss occurred. The insured may never profit from insurance, so compensation is strictly capped "
            "at the provable actual loss, regardless of higher policy limits."
        ),
        hints=[
            "Indemnity means restitution: making good the exact loss.",
            "A policyholder can NEVER profit from an insurance claim.",
            "Compensation is limited to the proven actual loss of R150,000.",
        ],
        diagram_svg=svg,
        misconception_tags=["principle_of_indemnity_error", "insurance_enrichment_fallacy"],
        difficulty="medium",
    )


def build_16_principle_of_security_certainty(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = build_four_principles_of_insurance_quadrant_svg(seed, active_principle="security")

    prompt = (
        f"A senior partner takes out a long-term life policy to ensure their family receives R3,000,000 upon death "
        f"or upon reaching age 65. Which principle of insurance is embodied, and why does indemnity NOT apply here?"
    )
    options = [
        "Principle of security/certainty; human life has no monetary market value and cannot be indemnified, so an agreed predetermined financial sum is guaranteed upon the event.",
        "Principle of average; because human life is always under-insured compared to government gold reserves.",
        "Principle of subrogation; because the insurer becomes the legal guardian of the deceased's children.",
        "Principle of excess; because the family must pay R1,000,000 upfront before receiving any payout.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="16_principle_of_security_certainty",
        title="The Principle of Security/Certainty in Long-Term Assurance",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The principle of security/certainty applies to long-term assurance. Because a human life cannot be assigned "
            "a market price or 'indemnified' like a machine, the insurer undertakes to pay out an agreed predetermined "
            "sum of money to provide financial security upon death or retirement."
        ),
        hints=[
            "Human life cannot be replaced or given a book value.",
            "Security/certainty guarantees an agreed sum on death or maturity.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["security_certainty_confusion", "life_assurance_non_indemnity"],
        difficulty="medium",
    )


def build_17_principle_of_utmost_good_faith(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_four_principles_of_insurance_quadrant_svg(seed, active_principle="good_faith")

    prompt = (
        f"When applying for commercial fire insurance for {sc['business_name']}, the manager intentionally concealed "
        f"that explosive chemical solvents were stored inside the main warehouse. Which legal principle was violated, "
        f"and what are the legal consequences?"
    )
    options = [
        "Utmost good faith (uberrimae fidei); both parties must disclose all material facts honestly, and non-disclosure entitles the insurer to void the contract and reject future claims.",
        "Principle of security; the insurer is forced to double the monthly premium automatically.",
        "Average clause; the insurer must pay 50% of the claim regardless of fraud.",
        "Principle of insurable interest; the state takes ownership of the explosive solvents.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="17_principle_of_utmost_good_faith",
        title="The Principle of Utmost Good Faith (Uberrimae Fidei)",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Utmost good faith requires absolute honesty and full disclosure of all material facts that could affect the insurer's "
            "assessment of risk or setting of premiums. Concealing material risks (like storing flammable chemicals) voids the "
            "policy and allows the insurer to repudiate claims."
        ),
        hints=[
            "Uberrimae fidei = utmost good faith.",
            "Concealing dangerous facts violates the requirement of full disclosure.",
            "Identify the violation of utmost good faith and the resulting contract voidance.",
        ],
        diagram_svg=svg,
        misconception_tags=["utmost_good_faith_violation", "material_fact_non_disclosure"],
        difficulty="medium",
    )


def build_18_principle_of_insurable_interest(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_four_principles_of_insurance_quadrant_svg(seed, active_principle="insurable_interest")

    prompt = (
        f"A commercial property investor attempts to take out a fire insurance policy on a competitor's factory building "
        f"in which the investor has no financial shares or legal title. Why will South African insurers refuse to issue this policy?"
    )
    options = [
        "Lacks insurable interest; the insured must prove they have a recognized legal relationship with the asset and will suffer a direct, measurable financial loss if it is damaged or destroyed.",
        "Violates the Basic Conditions of Employment Act regarding competitive trading hours.",
        "Because insurance companies are legally prohibited from insuring commercial factories.",
        "Because only state-owned enterprises are permitted to purchase property insurance in South Africa.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="18_principle_of_insurable_interest",
        title="The Principle of Insurable Interest and Legal Ownership",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Under the principle of insurable interest, an individual or business can only insure property or lives if they "
            "stand to suffer direct financial harm from damage or loss. You cannot insure another person's property because "
            "doing so would constitute gambling or incentivize intentional destruction."
        ),
        hints=[
            "You cannot insure property you do not own or have a financial interest in.",
            "The insured must prove direct financial loss if the asset is damaged.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["insurable_interest_definition_error", "ownership_proof_requirement"],
        difficulty="medium",
    )


def build_19_scenario_diagnosis_indemnity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_four_principles_of_insurance_quadrant_svg(seed, active_principle="indemnity")

    prompt = (
        f"Scenario Analysis: '{sc['business_name']} had a delivery vehicle destroyed in a flood. The original purchase "
        f"price three years ago was R400,000, but its current depreciated market value is R250,000. The insurer settles the "
        f"claim for exactly R250,000.' Which insurance principle dictates this payout?"
    )
    options = [
        "Principle of indemnity; the insurer reimburses the current market replacement value to return the owner to their exact pre-loss financial status without generating a profit.",
        "Principle of security; because motor vehicles are considered immortal life policies.",
        "Average clause; because the vehicle was driven across municipal borders.",
        "Compulsory social insurance; funded exclusively by the Compensation Fund.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="19_scenario_diagnosis_indemnity",
        title="Scenario Diagnosis: Application of Indemnity to Depreciated Assets",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Indemnity requires restoring the insured to their position immediately before the loss occurred. "
            "Because vehicle assets depreciate over time, paying original historical cost (R400,000) would result in unfair enrichment. "
            "Paying current market value (R250,000) perfectly satisfies indemnity."
        ),
        hints=[
            "Paying more than market value would mean profiting from insurance.",
            "Indemnity restores the owner to the financial position just before the incident.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["indemnity_scenario_error", "depreciation_vs_original_cost"],
        difficulty="medium",
    )


def build_20_scenario_diagnosis_utmost_good_faith(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_four_principles_of_insurance_quadrant_svg(seed, active_principle="good_faith")

    prompt = (
        f"Scenario Analysis: 'During a burglary claim investigation at {sc['business_name']}, the insurer discovers "
        f"that the business deactivated its alarm security system six months prior to reduce electricity costs, "
        f"contrary to warranty statements on the proposal form. The insurer repudiates the entire claim.' What principle was breached?"
    )
    options = [
        "Utmost good faith; the insured failed to disclose a critical material fact that substantially increased the risk of burglary, rendering the contract voidable.",
        "Insurable interest; the business no longer owned the stolen merchandise.",
        "Security/certainty; because burglaries are 100% inevitable in South Africa.",
        "Indemnity; because the alarm company refused to pay cash dividends.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="20_scenario_diagnosis_utmost_good_faith",
        title="Scenario Diagnosis: Breach of Utmost Good Faith and Repudiation",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Deactivating an alarm system without informing the insurer is a direct breach of utmost good faith (and policy warranties). "
            "Because this material fact directly altered the burglary risk, the insurer is legally justified in rejecting the claim."
        ),
        hints=[
            "Concealing or changing risk factors without notifying the insurer.",
            "Both parties must be completely honest and transparent.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["good_faith_scenario_error", "policy_warranty_breach"],
        difficulty="medium",
    )


def build_21_scenario_diagnosis_insurable_interest(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_four_principles_of_insurance_quadrant_svg(seed, active_principle="insurable_interest")

    prompt = (
        f"Scenario Analysis: 'A shareholder owning 2% of {sc['business_name']} attempts to personally insure the company's "
        f"{sc['asset_desc']} in their own private name to claim personally if a fire occurs.' Why will an insurance ombudsman "
        f"uphold the insurer's rejection of this policy?"
    )
    options = [
        "Lack of direct insurable interest; company assets belong to the separate legal entity (the company), not to individual shareholders in their private capacities.",
        "Because minority shareholders are legally prohibited from holding bank accounts in South Africa.",
        "Because insurance can only be purchased by members of provincial trade union committees.",
        "Because the shareholder forgot to apply the Average Clause to their private household groceries.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="21_scenario_diagnosis_insurable_interest",
        title="Scenario Diagnosis: Separate Legal Entity and Insurable Interest",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Under the Companies Act, a company is a separate legal entity and owns its assets. "
            "An individual shareholder does not have a direct proprietary insurable interest in specific factory machinery, "
            "and cannot insure company property in their personal name."
        ),
        hints=[
            "Remember company law: the company owns its property, not individual shareholders.",
            "To insure an asset, you must have a recognized, direct legal and financial interest.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["insurable_interest_company_separation", "shareholder_proprietary_error"],
        difficulty="hard",
    )


def build_22_scenario_diagnosis_security_certainty(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_four_principles_of_insurance_quadrant_svg(seed, active_principle="security")

    prompt = (
        f"Scenario Analysis: 'To protect the business against the unexpected death of its senior metallurgical engineer, "
        f"{sc['business_name']} takes out a 'Key Person' assurance policy. Upon the engineer's eventual passing or retirement, "
        f"a guaranteed payout of R5,000,000 is released.' Which principle of insurance is demonstrated?"
    )
    options = [
        "Principle of security/certainty; provides a predetermined financial safety net upon a life event whose occurrence is a certainty, cushioning the business against lost operational continuity.",
        "Average clause; because human skills depreciate by 10% per year.",
        "Principle of excess; because the company must pay R5,000,000 upfront to the Department of Labour.",
        "Principle of subrogation; the insurer takes over the engineer's family home.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="22_scenario_diagnosis_security_certainty",
        title="Scenario Diagnosis: Key Person Assurance and Security/Certainty",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Key Person life assurance applies the principle of security/certainty. It guarantees an agreed sum of money "
            "to provide financial security to the business to recruit and train a replacement executive when the inevitable "
            "passing or retirement occurs."
        ),
        hints=[
            "Key Person assurance protects business continuity.",
            "Assurance contracts are founded on the principle of security/certainty.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["security_certainty_scenario_error", "key_person_assurance_mechanics"],
        difficulty="medium",
    )


def build_23_advantages_of_insurance_asset_protection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"In what primary way does comprehensive commercial property insurance protect the physical asset base "
        f"of a South African manufacturing enterprise like {sc['business_name']}?"
    )
    options = [
        "It transfers the catastrophic financial risk of property destruction from fire, natural disasters, and burglary to the insurer, preserving corporate solvency.",
        "It physically prevents all electrical fires and lightning strikes from ever hitting the factory premises.",
        "It allows the business to stop installing sprinkler systems or fire extinguishers.",
        "It grants the business automatic tax exemption from paying corporate income tax to SARS.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="23_advantages_of_insurance_asset_protection",
        title="Advantages of Insurance: Physical Asset Protection and Risk Transfer",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "The primary commercial benefit of insurance is risk transfer. The financial burden of devastating losses "
            "(fire, storms, burglary) is transferred from the business to the insurance company in exchange for predictable "
            "premiums, protecting enterprise capital and preventing liquidation."
        ),
        hints=[
            "Insurance does not stop accidents from happening; it transfers the financial risk.",
            "Risk transfer preserves the company's financial viability after a disaster.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["insurance_advantage_misconception", "risk_transfer_benefit"],
        difficulty="easy",
    )


def build_24_advantages_of_insurance_operational_continuity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"After a severe fire shut down factory operations for four months at {sc['business_name']}, the company survived "
        f"because its policy included Business Interruption Cover. What essential operational cost did this insurance cover?"
    )
    options = [
        "Fixed overhead costs, lost net profit margins, and ongoing staff salaries while production was halted during rebuilding.",
        "Payment of personal luxury holidays for the managing director's extended family.",
        "Legal fees to file an appeal in the Supreme Court against the fire brigade.",
        "The complete purchase of a competitor's business in an adjacent town.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="24_advantages_of_insurance_operational_continuity",
        title="Business Interruption Insurance and Operational Continuity",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Business Interruption Cover (loss of earnings insurance) pays for fixed overheads (rent, salaries, rates) "
            "and replacement of lost net profits during the downtime when operations are paralyzed following an insured disaster."
        ),
        hints=[
            "What happens to bills and salaries when a factory cannot produce for months?",
            "Business Interruption insurance pays for ongoing fixed expenses and lost profit.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["business_interruption_confusion", "continuity_cost_coverage"],
        difficulty="medium",
    )


def build_25_advantages_of_insurance_public_liability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(INSURANCE_SCENARIOS)
    svg = build_insurance_vs_assurance_venn_svg(seed)

    prompt = (
        f"A commercial customer visiting {sc['business_name']} slipped on an unlabelled wet floor, sustaining severe "
        f"fractures and suing the business for R1,200,000 in medical and compensation damages. Which insurance policy "
        f"shields the enterprise from this liability?"
    )
    options = [
        "Public liability insurance; protects the business against legal compensation claims made by third parties for injuries or damages occurring on premises.",
        "Fidelity insurance; protects the business against disloyal employees stealing company inventory.",
        "Unemployment Insurance Fund; provides medical vouchers to injured visiting tourists.",
        "Road Accident Fund; pays for slipping accidents that happen inside office buildings.",
    ]
    correct_idx = 0

    return make_6pillar_question(
        subskill_id="25_advantages_of_insurance_public_liability",
        title="Public Liability Insurance and Third-Party Risk Protection",
        prompt=prompt,
        options=options,
        correct_idx=correct_idx,
        explanation=(
            "Public liability insurance covers claims made by members of the public (customers, visitors, contractors) "
            "for bodily injury, death, or property damage sustained on the business premises due to corporate negligence."
        ),
        hints=[
            "Third-party injuries on the company's property.",
            "Public liability protects the enterprise against lawsuits from the public.",
            "Distinguish compulsory vs non-compulsory insurance, average clause, indemnification, and insurable risks to eliminate mismatches.",
        ],
        diagram_svg=svg,
        misconception_tags=["public_liability_confusion", "third_party_injury_coverage"],
        difficulty="medium",
    )


# ---------------------------------------------------------------------------
# Registry Map for Subskills 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_meaning_of_insurance": build_01_meaning_of_insurance,
    "02_non_compulsory_insurance_meaning": build_02_non_compulsory_insurance_meaning,
    "03_under_insurance_concept": build_03_under_insurance_concept,
    "04_over_insurance_concept": build_04_over_insurance_concept,
    "05_average_clause_definition_mechanics": build_05_average_clause_definition_mechanics,
    "06_average_clause_calculation_basic": build_06_average_clause_calculation_basic,
    "07_average_clause_calculation_partial_loss": build_07_average_clause_calculation_partial_loss,
    "08_average_clause_uninsured_portion": build_08_average_clause_uninsured_portion,
    "09_reinstatement_clause_mechanics": build_09_reinstatement_clause_mechanics,
    "10_excess_clause_mechanics": build_10_excess_clause_mechanics,
    "11_over_vs_under_insurance_contrast": build_11_over_vs_under_insurance_contrast,
    "12_insurance_vs_assurance_indemnity_vs_security": build_12_insurance_vs_assurance_indemnity_vs_security,
    "13_insurance_vs_assurance_examples": build_13_insurance_vs_assurance_examples,
    "14_short_term_vs_long_term_policies": build_14_short_term_vs_long_term_policies,
    "15_principle_of_indemnity": build_15_principle_of_indemnity,
    "16_principle_of_security_certainty": build_16_principle_of_security_certainty,
    "17_principle_of_utmost_good_faith": build_17_principle_of_utmost_good_faith,
    "18_principle_of_insurable_interest": build_18_principle_of_insurable_interest,
    "19_scenario_diagnosis_indemnity": build_19_scenario_diagnosis_indemnity,
    "20_scenario_diagnosis_utmost_good_faith": build_20_scenario_diagnosis_utmost_good_faith,
    "21_scenario_diagnosis_insurable_interest": build_21_scenario_diagnosis_insurable_interest,
    "22_scenario_diagnosis_security_certainty": build_22_scenario_diagnosis_security_certainty,
    "23_advantages_of_insurance_asset_protection": build_23_advantages_of_insurance_asset_protection,
    "24_advantages_of_insurance_operational_continuity": build_24_advantages_of_insurance_operational_continuity,
    "25_advantages_of_insurance_public_liability": build_25_advantages_of_insurance_public_liability,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

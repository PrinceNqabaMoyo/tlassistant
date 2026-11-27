"""Grade 12 Accounting Term 4 Topic 15: Value Added Tax (VAT).
Archetypes 01 through 25 (Pillars 1 & 2: Fundamentals, Rates, Categories, and Output/Input Transaction Mechanics).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.vat_common import (
    make_vat_question,
    num_fmt,
    pct_fmt,
    rand_fmt,
)


def _b01_vat_definition_and_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In South African fiscal and accounting law, what is the fundamental nature of Value Added Tax (VAT) "
        "and what is the statutory role of a registered commercial vendor regarding the tax collected?"
    )
    correct = (
        "VAT is an indirect consumption tax levied at a standard rate of 15% on the supply of goods and services; "
        "registered businesses act as collecting agents for SARS, collecting Output VAT from customers and paying over "
        "the net difference after deducting allowable Input VAT paid to suppliers"
    )
    distractors = [
        "VAT is a direct income tax paid exclusively by business owners from their personal drawings, and vendors keep 50% of collections",
        "VAT is an optional donation that registered businesses may choose to contribute towards municipal infrastructure",
        "VAT is a capital gains tax applied only when selling immovable factory land and buildings to international buyers",
    ]
    sol = [
        "1. VAT is an indirect tax levied under the Value-Added Tax Act No. 89 of 1991 on consumption.",
        "2. The standard statutory rate in South Africa is 15%.",
        "3. Businesses do not bear the cost of VAT on trading stock; they act as agents collecting Output VAT on sales and claiming Input VAT on purchases.",
        "4. Net VAT (Output VAT minus Input VAT) is remitted to or refunded by the South African Revenue Service (SARS).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "VAT is an indirect tax on consumption, not income.",
        "The vendor collects tax on behalf of SARS as an agent.",
        "The vendor only remits the net difference between Output and Input tax.",
    ]
    return make_vat_question(
        "01_vat_definition_and_business_role_as_sars_agent",
        "VAT Definition & Business Role as SARS Agent",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 15_000, 115_000, "Statutory VAT Agent Role"),
    )


def _b02_vat_registration_thresholds(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    turnovers = [
        (35_000, "below both thresholds and cannot register"),
        (450_000, "eligible for voluntary registration (exceeds R50 000)"),
        (850_000, "eligible for voluntary registration (exceeds R50 000)"),
        (1_400_000, "legally obligated to register under compulsory registration (exceeds R1 000 000)"),
        (2_200_000, "legally obligated to register under compulsory registration (exceeds R1 000 000)"),
    ]
    val, desc = rng.choice(turnovers)

    prompt = (
        f"An enterprise achieves a total taxable turnover of {rand_fmt(val)} over a consecutive 12-month period. "
        f"According to South African tax legislation, what are the statutory thresholds for compulsory and voluntary VAT registration, "
        f"and what is this enterprise's legal status?"
    )
    correct = (
        f"Compulsory threshold is R1 000 000; Voluntary threshold is R50 000. This enterprise is {desc}"
    )
    distractors = [
        f"Compulsory threshold is R500 000; Voluntary threshold is R20 000. This enterprise must register immediately regardless of turnover",
        f"Compulsory threshold is R5 000 000; Voluntary threshold is R500 000. This enterprise cannot register under any circumstances",
        f"Registration is purely optional regardless of turnover, provided the business pays municipal rates and taxes",
    ]
    sol = [
        "1. Voluntary Registration: A business may apply to register if taxable turnover exceeded R50 000 in the past 12 months.",
        "2. Compulsory Registration: A business MUST register if taxable turnover exceeds R1 000 000 in any consecutive 12-month period.",
        f"3. Turnover of {rand_fmt(val)}: {desc}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Voluntary registration requires a minimum of R50 000 turnover.",
        "Compulsory registration is mandatory once turnover reaches R1 000 000.",
        "Check where the specified turnover sits relative to both thresholds.",
    ]
    return make_vat_question(
        "02_vat_registration_thresholds_compulsory_and_voluntary",
        "VAT Registration Thresholds: Compulsory & Voluntary",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(1_000_000, 150_000, 1_150_000, "Registration Thresholds"),
    )


def _b03_vat_exclusive_to_vat_amount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Commercial Office Furniture", "Server Equipment", "Industrial Power Generators", "Showroom Display Racks"]
    item = rng.choice(items)
    excl = rng.choice([20_000, 40_000, 60_000, 80_000, 120_000, 150_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"A registered VAT vendor supplies {item} for {rand_fmt(excl)}, excluding VAT. "
        f"Applying the statutory South African rate of 15%, calculate the VAT amount that must be charged to the customer."
    )
    correct = rand_fmt(vat)
    distractors = [
        rand_fmt(int(round(excl * (15 / 115)))),
        rand_fmt(int(round(excl * 0.14))),
        rand_fmt(int(round(excl * 0.20))),
    ]
    sol = [
        f"1. Given Amount: VAT Exclusive = {rand_fmt(excl)} (represents 100%).",
        f"2. VAT Rate = 15%.",
        f"3. Calculation: VAT = Exclusive Amount × 15 ÷ 100 = {rand_fmt(excl)} × 0,15 = {rand_fmt(vat)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The given amount is exclusive of VAT (100%).",
        "To find 15% VAT: multiply the exclusive amount by 15/100 (or 0.15).",
        "Do not use 15/115 because the amount does not yet include VAT.",
    ]
    return make_vat_question(
        "03_vat_exclusive_to_vat_amount_calculation_15_percent",
        "VAT Exclusive to VAT Amount Calculation (15%)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(excl, vat, incl, item),
    )


def _b04_vat_inclusive_to_vat_amount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Office Stationery", "Computer Printers", "Motor Vehicle Spares", "Air Conditioning Units"]
    item = rng.choice(items)
    # Pick inclusive that divides cleanly by 115 or round
    excl = rng.choice([20_000, 40_000, 60_000, 80_000, 100_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"A vendor purchased {item} for a total price of {rand_fmt(incl)}, including VAT at 15%. "
        f"Calculate the VAT amount embedded in this inclusive purchase price."
    )
    correct = rand_fmt(vat)
    distractors = [
        rand_fmt(int(round(incl * 0.15))),
        rand_fmt(int(round(incl * (14 / 114)))),
        rand_fmt(int(round(incl * 0.10))),
    ]
    sol = [
        f"1. Given Amount: VAT Inclusive = {rand_fmt(incl)} (represents 115%).",
        f"2. Formula to extract VAT from an inclusive amount: Amount × 15 ÷ 115.",
        f"3. Calculation: {rand_fmt(incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The purchase price includes VAT (115%).",
        "Multiply by 15 and divide by 115 to extract the tax portion.",
        "Multiplying by 15/100 would incorrectly calculate tax on top of tax.",
    ]
    return make_vat_question(
        "04_vat_inclusive_to_vat_amount_calculation_15_over_115",
        "VAT Inclusive to VAT Amount Calculation (15/115)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(excl, vat, incl, item),
    )


def _b05_vat_inclusive_to_exclusive(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Commercial Dishwashers", "Laser Cutters", "Diagnostic Scanners", "Point-of-Sale Terminals"]
    item = rng.choice(items)
    excl = rng.choice([30_000, 50_000, 70_000, 90_000, 110_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"The cash slip for {item} reflects a total price of {rand_fmt(incl)} including VAT. "
        f"Calculate the exclusive base price (excluding VAT) that must be debited to the Trading Stock or Equipment asset account."
    )
    correct = rand_fmt(excl)
    distractors = [
        rand_fmt(int(round(incl * 0.85))),
        rand_fmt(int(round(incl * (100 / 114)))),
        rand_fmt(incl - int(round(incl * 0.15))),
    ]
    sol = [
        f"1. Inclusive Amount = {rand_fmt(incl)} (represents 115%).",
        f"2. Exclusive Base Formula: Inclusive Amount × 100 ÷ 115.",
        f"3. Calculation: {rand_fmt(incl)} × 100 ÷ 115 = {rand_fmt(excl)}.",
        f"4. Alternatively: Inclusive ({rand_fmt(incl)}) - VAT ({rand_fmt(vat)}) = {rand_fmt(excl)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The inclusive amount represents 115%.",
        "The exclusive base price represents 100%.",
        "Multiply by 100 and divide by 115 (or subtract the 15/115 VAT amount).",
    ]
    return make_vat_question(
        "05_vat_inclusive_to_exclusive_amount_calculation_100_over_115",
        "VAT Inclusive to Exclusive Amount Calculation (100/115)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(excl, vat, incl, item),
    )


def _b06_vat_exclusive_to_inclusive(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Industrial Compressors", "Hydraulic Lifts", "Commercial Ovens", "Solar Panels"]
    item = rng.choice(items)
    excl = rng.choice([25_000, 35_000, 45_000, 65_000, 85_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"A wholesaler quotes an exclusive price of {rand_fmt(excl)} for {item}. "
        f"Calculate the total invoice amount payable by the customer, including VAT at 15%."
    )
    correct = rand_fmt(incl)
    distractors = [
        rand_fmt(int(round(excl * 1.14))),
        rand_fmt(int(round(excl * 1.20))),
        rand_fmt(excl + int(round(excl * (15 / 115)))),
    ]
    sol = [
        f"1. Exclusive Price = {rand_fmt(excl)} (represents 100%).",
        f"2. VAT Amount = {rand_fmt(excl)} × 0,15 = {rand_fmt(vat)}.",
        f"3. Inclusive Invoice Amount = {rand_fmt(excl)} + {rand_fmt(vat)} = {rand_fmt(incl)}.",
        f"4. Alternatively: {rand_fmt(excl)} × 1,15 = {rand_fmt(incl)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The quoted price is exclusive (100%).",
        "Add 15% VAT to the exclusive price.",
        "Multiply directly by 1.15 to find the total inclusive invoice price.",
    ]
    return make_vat_question(
        "06_vat_exclusive_to_inclusive_amount_calculation_115_percent",
        "VAT Exclusive to Inclusive Amount Calculation (115%)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(excl, vat, incl, item),
    )


def _b07_standard_rated_supplies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Under the South African Value-Added Tax Act, which of the following groups of supplies is subject to "
        "VAT at the standard rate of 15%?"
    )
    correct = (
        "Commercial office rent, legal and accounting fees, consumer electronics, and new motor vehicles"
    )
    distractors = [
        "Brown bread, maize meal, fresh unprocessed milk, and illuminating paraffin",
        "Residential flat rentals, commuter minibus taxi fares, and municipal passenger bus services",
        "Life insurance premiums, bank loan interest, and medical scheme contributions",
    ]
    sol = [
        "1. Standard-rated supplies (15%) include most commercial goods, professional services, furniture, electronics, and commercial rent.",
        "2. Brown bread, maize meal, and milk are zero-rated (0%).",
        "3. Residential rent, passenger transport, and financial interest are exempt supplies.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Commercial rent and professional services are taxable at 15%.",
        "Basic staple foods are zero-rated, not standard-rated.",
        "Residential rent and passenger transport are exempt.",
    ]
    return make_vat_question(
        "07_standard_rated_supplies_classification",
        "Standard-Rated Supplies Classification (15%)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 15_000, 115_000, "Standard-Rated Supplies"),
    )


def _b08_zero_rated_basic_foodstuffs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "To alleviate poverty and the cost of living for lower-income households, the South African government zero-rates "
        "certain basic foodstuffs. Which of the following lists consists ENTIRELY of zero-rated food items?"
    )
    correct = (
        "Brown bread, maize meal, dried beans, fresh milk, rice, and eggs"
    )
    distractors = [
        "White bread, chocolate biscuits, carbonated soft drinks, and canned tuna in oil",
        "Fresh mutton chops, processed luncheon meat, brown bread, and imported cheese",
        "Restaurant meals, take-away fried chicken, maize meal, and fresh fruit juice",
    ]
    sol = [
        "1. The VAT Act zero-rates specifically designated basic staple foodstuffs (19 specific items).",
        "2. These include: brown bread (white bread is 15%), maize meal, samp, dried beans, lentils, tinned pilchards/sardines, fresh milk, rice, fresh vegetables/fruit, vegetable oil, and eggs.",
        "3. Luxury foods, restaurant meals, white bread, and processed meats are subject to the standard 15% rate.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Brown bread is zero-rated, but white bread is taxed at 15%.",
        "Only unprocessed basic staples qualify for 0% VAT.",
        "Prepared meals and snacks always carry 15% VAT.",
    ]
    return make_vat_question(
        "08_zero_rated_basic_foodstuffs_classification",
        "Zero-Rated Basic Foodstuffs Classification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 0, 100_000, "Zero-Rated Foodstuffs"),
    )


def _b09_zero_rated_fuel_and_exports(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Apart from basic foodstuffs, which other significant commercial supplies are zero-rated (0% VAT) under South African tax law?"
    )
    correct = (
        "Petrol and diesel (subject to fuel levy), illuminating paraffin, and goods directly exported to customers in foreign countries"
    )
    distractors = [
        "Imported luxury motor cars, airplane tickets for domestic flights, and hotel accommodation",
        "Wine, beer, spirits, and tobacco products sold for domestic consumption",
        "Commercial warehouse rentals and long-distance road freight transport within South Africa",
    ]
    sol = [
        "1. Fuel: Petrol and diesel are zero-rated because they are already subject to the statutory Fuel Levy.",
        "2. Paraffin: Illuminating paraffin is zero-rated as a primary energy source for low-income households.",
        "3. Exports: Direct exports of goods to foreign destinations are zero-rated to ensure South African goods remain price-competitive internationally.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Fuel already carries a dedicated fuel levy and is zero-rated for VAT.",
        "Illuminating paraffin is zero-rated for household heating/cooking.",
        "Exports are taxed at 0% to encourage international trade.",
    ]
    return make_vat_question(
        "09_zero_rated_fuel_and_exports_classification",
        "Zero-Rated Fuel and Exports Classification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 0, 100_000, "Zero-Rated Fuel & Exports"),
    )


def _b10_exempt_financial_services(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which of the following business activities constitutes an EXEMPT supply under South African VAT legislation?"
    )
    correct = (
        "The provision of credit and interest earned on loans or bank balances, and life insurance policies"
    )
    distractors = [
        "Auditing and accounting fees charged by a chartered accountant",
        "Short-term commercial vehicle insurance premiums",
        "Bank charges for transactional cash withdrawals and debit order handling fees",
    ]
    sol = [
        "1. Financial services such as the provision of credit, interest earned or paid, and life insurance are exempt supplies.",
        "2. Note the distinction: Short-term insurance (fire, theft, motor) is standard-rated (15%), whereas life insurance is exempt.",
        "3. Bank transaction fees carry 15% VAT, but interest is exempt.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Interest and credit provision are exempt from VAT.",
        "Life insurance is exempt, but short-term insurance carries 15% VAT.",
        "Bank transaction fees are standard-rated, not exempt.",
    ]
    return make_vat_question(
        "10_exempt_financial_services_and_interest_classification",
        "Exempt Financial Services and Interest Classification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 0, 100_000, "Exempt Financial Services"),
    )


def _b11_exempt_residential_rental(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which of the following services is classified as an EXEMPT supply under Section 12 of the VAT Act?"
    )
    correct = (
        "The letting of residential accommodation to long-term tenants, and passenger rail or commuter road transport (buses and minibus taxis)"
    )
    distractors = [
        "The letting of commercial factory space to an engineering firm",
        "Courier and freight delivery services for parcels and retail merchandise",
        "Holiday resort chalets rented out on a daily basis to tourists",
    ]
    sol = [
        "1. Residential accommodation rented out for dwelling purposes is an exempt supply.",
        "2. Commercial leasing (offices, factories, shops) is standard-rated (15%).",
        "3. Passenger road transport (minibus taxis, commuter buses, trains) is exempt; freight/courier transport is standard-rated.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Renting a home to live in is exempt from VAT.",
        "Renting commercial shops or offices carries 15% VAT.",
        "Commuter passenger transport (taxis/buses) is exempt.",
    ]
    return make_vat_question(
        "11_exempt_residential_rental_and_passenger_transport",
        "Exempt Residential Rental & Passenger Transport",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 0, 100_000, "Exempt Residential Rental"),
    )


def _b12_zero_rated_vs_exempt_difference(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "What is the crucial accounting and tax distinction between a ZERO-RATED supply and an EXEMPT supply "
        "regarding the vendor's right to claim Input VAT on business expenses?"
    )
    correct = (
        "On zero-rated supplies, VAT is charged at 0% and the vendor CAN claim Input VAT on related business expenses; "
        "on exempt supplies, no VAT is charged and the vendor CANNOT claim any Input VAT on related expenses"
    )
    distractors = [
        "On zero-rated supplies, the vendor cannot claim Input VAT; on exempt supplies, the vendor can claim double Input VAT",
        "Both zero-rated and exempt supplies allow full Input VAT claims, but exempt supplies require a SARS permit",
        "There is no practical difference; zero-rated and exempt are interchangeable terms under South African tax law",
    ]
    sol = [
        "1. Zero-Rated Supplies: Taxable at 0%. Because they are taxable supplies, the vendor is legally entitled to claim Input VAT on all associated purchases and operating expenses.",
        "2. Exempt Supplies: Not taxable supplies. The vendor cannot charge VAT and is strictly prohibited from claiming any Input VAT on goods or services acquired to make exempt supplies.",
        "3. This difference has major cash flow implications for businesses.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Zero-rated is still a taxable supply (taxed at 0%).",
        "Exempt supplies are outside the VAT net entirely.",
        "Vendors claiming Input VAT must be making taxable supplies.",
    ]
    return make_vat_question(
        "12_difference_between_zero_rated_and_exempt_supplies",
        "Difference Between Zero-Rated and Exempt Supplies",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(100_000, 0, 100_000, "Zero-Rated vs Exempt"),
    )


def _b13_non_allowable_passenger_vehicles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A registered VAT vendor purchases a luxury sedan motor car for R460 000 (including VAT) to be used by the managing director "
        "for business travel to clients. Under Section 17(2) of the VAT Act, how should the VAT on this purchase be treated?"
    )
    correct = (
        "Non-allowable: Input VAT cannot be claimed on passenger motor vehicles (motor cars), and the full inclusive cost of R460 000 must be capitalized as the vehicle asset value"
    )
    distractors = [
        "Fully claimable: The vendor may claim R60 000 Input VAT because the car is used for business travel",
        "Partially claimable: The vendor may claim 50% of the Input VAT (R30 000) and capitalize the remainder",
        "Zero-rated: The vehicle is exempt from tax and the supplier must refund the VAT directly to the director",
    ]
    sol = [
        "1. Section 17(2)(a) of the VAT Act explicitly denies Input VAT deductions on the acquisition, rental, or maintenance of motor cars.",
        "2. A 'motor car' includes sedans, station wagons, SUVs, and double-cab bakkies designed primarily for carrying passengers.",
        "3. Only commercial delivery vehicles (e.g. delivery vans, trucks, single-cab bakkies) qualify for Input VAT claims.",
        "4. The non-claimable VAT becomes part of the capitalized historical cost of the asset.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Section 17(2) prohibits claiming input VAT on passenger motor cars.",
        "Even if used 100% for business, passenger cars do not qualify.",
        "Commercial delivery vehicles (single cabs/vans) qualify, but sedans/SUVs do not.",
    ]
    return make_vat_question(
        "13_non_allowable_input_vat_passenger_vehicles",
        "Non-Allowable Input VAT: Passenger Vehicles",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(400_000, 60_000, 460_000, "Passenger Vehicle (Disallowed)"),
    )


def _b14_non_allowable_entertainment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    costs = [11_500, 17_250, 23_000, 28_750]
    cost = rng.choice(costs)
    vat = int(round(cost * (15 / 115)))

    prompt = (
        f"A corporate vendor incurs entertainment expenses of {rand_fmt(cost)} (including VAT) hosting a year-end dinner "
        f"and drinks party for its sales team and major corporate clients at a restaurant. "
        f"What is the permissible VAT treatment of this expenditure under South African tax law?"
    )
    correct = (
        f"No Input VAT may be claimed ({rand_fmt(vat)} disallowed); Section 17(2) prohibits Input VAT deductions on entertainment, "
        f"food, and beverages, so the full {rand_fmt(cost)} is expensed in the Income Statement"
    )
    distractors = [
        f"The full {rand_fmt(vat)} Input VAT may be claimed because entertaining clients directly generates business sales",
        f"The vendor may claim 50% of the VAT ({rand_fmt(vat // 2)}) as a tax deduction against Output VAT",
        f"The restaurant must be reported to SARS for charging VAT on hot food and beverages",
    ]
    sol = [
        "1. Under Section 17(2)(b) of the VAT Act, Input VAT deductions are strictly denied on entertainment expenses.",
        "2. Entertainment includes the provision of food, beverages, hospitality, and accommodation to staff, directors, or clients.",
        f"3. The {rand_fmt(vat)} VAT paid cannot be claimed from SARS and is expensed as part of total entertainment costs.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Entertainment expenses are strictly non-allowable for Input VAT.",
        "Food, drinks, and parties cannot be claimed against Output VAT.",
        "The full inclusive amount is recorded as an operating expense.",
    ]
    return make_vat_question(
        "14_non_allowable_input_vat_entertainment_and_refreshments",
        "Non-Allowable Input VAT: Entertainment & Refreshments",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(cost - vat, vat, cost, "Staff & Client Entertainment"),
    )


def _b15_non_allowable_club_fees(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    costs = [13_800, 18_400, 23_000]
    cost = rng.choice(costs)
    vat = int(round(cost * (15 / 115)))

    prompt = (
        f"A company pays {rand_fmt(cost)} (including VAT) for annual golf club and gym memberships for its executive directors "
        f"to facilitate networking with potential investors. How must this transaction be treated for VAT purposes?"
    )
    correct = (
        f"Non-allowable: Section 17(2) specifically denies Input VAT claims on membership fees for sporting, social, or recreational clubs; "
        f"the full {rand_fmt(cost)} is recorded as an expense without any VAT deduction"
    )
    distractors = [
        f"Fully claimable: The company may claim {rand_fmt(vat)} Input VAT because executive networking is an ordinary business activity",
        f"The club fees are zero-rated, and the company should demand a tax refund directly from the golf club",
        f"The company must pay Output VAT of {rand_fmt(vat)} on the value of the membership to SARS",
    ]
    sol = [
        "1. Section 17(2)(d) prohibits Input VAT deductions on club fees or subscriptions of a sporting, social, or recreational nature.",
        "2. Even if directors use the club exclusively to meet clients or investors, no Input VAT can be claimed.",
        f"3. The full inclusive amount ({rand_fmt(cost)}) is recognized as an operating expense.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Membership fees for sports, social, or recreational clubs are non-deductible.",
        "No Input VAT can be claimed on golf clubs, gyms, or social clubs.",
        "The full invoice amount is recorded in the General Ledger as an expense.",
    ]
    return make_vat_question(
        "15_non_allowable_input_vat_club_and_association_fees",
        "Non-Allowable Input VAT: Club & Association Subscriptions",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="rate",
        rate_vals=(cost - vat, vat, cost, "Club Subscriptions (Disallowed)"),
    )


def _b16_vat_output_cash_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    excl = rng.choice([60_000, 80_000, 100_000, 120_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"The Cash Receipts Journal (CRJ) of a registered vendor reflects total cash sales of merchandise for the month of "
        f"{rand_fmt(incl)} (inclusive of 15% VAT). Calculate the Output VAT amount and formulate the correct General Ledger posting."
    )
    correct = (
        f"Output VAT is {rand_fmt(vat)}; Debit Bank {rand_fmt(incl)}, Credit Sales {rand_fmt(excl)}, Credit VAT Output {rand_fmt(vat)}"
    )
    distractors = [
        f"Output VAT is {rand_fmt(int(round(incl * 0.15)))}; Debit Bank {rand_fmt(incl)}, Credit Sales {rand_fmt(incl - int(round(incl * 0.15)))}, Credit VAT Output {rand_fmt(int(round(incl * 0.15)))}",
        f"Input VAT is {rand_fmt(vat)}; Debit Bank {rand_fmt(incl)}, Debit VAT Input {rand_fmt(vat)}, Credit Sales {rand_fmt(incl + vat)}",
        f"Output VAT is {rand_fmt(vat)}; Debit Sales {rand_fmt(excl)}, Debit VAT Output {rand_fmt(vat)}, Credit Bank {rand_fmt(incl)}",
    ]
    sol = [
        f"1. Total cash received = {rand_fmt(incl)} (represents 115%).",
        f"2. Output VAT = {rand_fmt(incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"3. Sales Revenue (exclusive) = {rand_fmt(incl)} - {rand_fmt(vat)} = {rand_fmt(excl)}.",
        f"4. Ledger Posting: Debit Bank (asset increase) {rand_fmt(incl)}; Credit Sales (income increase) {rand_fmt(excl)}; Credit VAT Output (liability increase) {rand_fmt(vat)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cash sales include 15% VAT.",
        "Extract VAT Output using the 15/115 fraction.",
        "Output VAT is a credit entry (liability to SARS).",
    ]
    return make_vat_question(
        "16_vat_output_on_cash_sales_crj",
        "VAT Output on Cash Sales (CRJ)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(vat, 0, vat),
    )


def _b17_vat_output_credit_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    excl = rng.choice([50_000, 70_000, 90_000, 110_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"The Debtors Journal (DJ) shows credit sales of trading stock invoiced at an exclusive price of {rand_fmt(excl)}. "
        f"Calculate the VAT Output and total Debtors Control debit, and formulate the journal entry."
    )
    correct = (
        f"VAT Output: {rand_fmt(vat)}; Debit Debtors Control {rand_fmt(incl)}, Credit Sales {rand_fmt(excl)}, Credit VAT Output {rand_fmt(vat)}"
    )
    distractors = [
        f"VAT Output: {rand_fmt(vat)}; Debit Sales {rand_fmt(excl)}, Debit VAT Output {rand_fmt(vat)}, Credit Debtors Control {rand_fmt(incl)}",
        f"VAT Input: {rand_fmt(vat)}; Debit Debtors Control {rand_fmt(excl)}, Debit VAT Input {rand_fmt(vat)}, Credit Sales {rand_fmt(incl)}",
        f"VAT Output: {rand_fmt(int(round(excl * (15 / 115))))}; Debit Debtors Control {rand_fmt(excl)}, Credit Sales {rand_fmt(excl)}, Credit VAT Output R0",
    ]
    sol = [
        f"1. Invoiced Exclusive Price = {rand_fmt(excl)}.",
        f"2. VAT Output = {rand_fmt(excl)} × 0,15 = {rand_fmt(vat)}.",
        f"3. Total Debtor Debt (inclusive) = {rand_fmt(excl)} + {rand_fmt(vat)} = {rand_fmt(incl)}.",
        f"4. Journal Entry: Debit Debtors Control {rand_fmt(incl)}; Credit Sales {rand_fmt(excl)}; Credit VAT Output {rand_fmt(vat)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The price is quoted exclusive of VAT (100%).",
        "Add 15% VAT to find the total invoice charged to the debtor.",
        "Output VAT is credited to the VAT Control Account.",
    ]
    return make_vat_question(
        "17_vat_output_on_credit_sales_dj",
        "VAT Output on Credit Sales (DJ)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(vat, 0, vat),
    )


def _b18_vat_output_services_rendered(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    fees_excl = rng.choice([30_000, 45_000, 60_000, 75_000])
    vat = int(round(fees_excl * 0.15))
    fees_incl = fees_excl + vat

    prompt = (
        f"An auto repair workshop registered for VAT charges a fleet client {rand_fmt(fees_excl)} (excluding VAT) "
        f"for mechanical overhaul and servicing. What is the total invoice amount charged and the VAT Output liability created?"
    )
    correct = (
        f"Total Invoice: {rand_fmt(fees_incl)}; Output VAT liability to SARS is {rand_fmt(vat)}"
    )
    distractors = [
        f"Total Invoice: {rand_fmt(fees_excl)}; Output VAT liability to SARS is R0 because services are exempt",
        f"Total Invoice: {rand_fmt(fees_incl)}; Input VAT claim from SARS is {rand_fmt(vat)}",
        f"Total Invoice: {rand_fmt(fees_excl + int(round(fees_excl * 0.14)))}; Output VAT is {rand_fmt(int(round(fees_excl * 0.14)))}",
    ]
    sol = [
        f"1. Services rendered are standard-rated supplies subject to 15% VAT.",
        f"2. VAT Output = {rand_fmt(fees_excl)} × 15% = {rand_fmt(vat)}.",
        f"3. Total Invoice to client = {rand_fmt(fees_excl)} + {rand_fmt(vat)} = {rand_fmt(fees_incl)}.",
        f"4. The vendor must pay {rand_fmt(vat)} over to SARS as Output VAT.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Professional and mechanical services are taxable at 15%.",
        "Calculate 15% on the exclusive service fee.",
        "VAT charged on services rendered increases Output VAT owed to SARS.",
    ]
    return make_vat_question(
        "18_vat_output_on_services_rendered",
        "VAT Output on Services Rendered",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(vat, 0, vat),
    )


def _b19_vat_drawings_stock_by_owner(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.choice([8_000, 12_000, 16_000, 20_000])
    vat = int(round(cost * 0.15))
    total_drawings = cost + vat

    prompt = (
        f"The owner of a retail business withdrew trading stock with a cost price of {rand_fmt(cost)} for personal use. "
        f"Under South African VAT law, how must this transaction be accounted for in the General Journal?"
    )
    correct = (
        f"Debit Drawings {rand_fmt(total_drawings)}, Credit Trading Stock {rand_fmt(cost)}, Credit VAT Output {rand_fmt(vat)} "
        "(drawings of stock is a deemed supply at cost price requiring Output VAT to be accounted for)"
    )
    distractors = [
        f"Debit Drawings {rand_fmt(cost)}, Credit Trading Stock {rand_fmt(cost)} (no VAT adjustment is required on drawings)",
        f"Debit Drawings {rand_fmt(cost - vat)}, Debit VAT Input {rand_fmt(vat)}, Credit Trading Stock {rand_fmt(cost)}",
        f"Debit Trading Stock {rand_fmt(cost)}, Credit Drawings {rand_fmt(cost)}, Credit VAT Output {rand_fmt(vat)}",
    ]
    sol = [
        "1. Under Section 8(1) of the VAT Act, the withdrawal of trading stock by the owner for private use is a 'deemed supply'.",
        f"2. Because the business claimed Input VAT when buying the goods, it must account for Output VAT on withdrawal: {rand_fmt(cost)} × 15% = {rand_fmt(vat)}.",
        f"3. General Journal Entry: Debit Drawings {rand_fmt(total_drawings)}; Credit Trading Stock {rand_fmt(cost)}; Credit VAT Output {rand_fmt(vat)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "When an owner takes stock for private use, VAT was already claimed on purchase.",
        "The owner must account for Output VAT at 15% of the cost price.",
        "Total Drawings includes both the cost of the stock and the Output VAT.",
    ]
    return make_vat_question(
        "19_vat_output_on_drawings_of_trading_stock_by_owner",
        "VAT Output on Drawings of Trading Stock by Owner",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(vat, 0, vat),
    )


def _b20_vat_output_bad_debts_recovered(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    recovered_incl = rng.choice([2_300, 4_600, 6_900, 9_200, 11_500])
    vat = int(round(recovered_incl * (15 / 115)))
    income = recovered_incl - vat

    prompt = (
        f"A former debtor whose account had been written off as irrecoverable in the previous financial year pays {rand_fmt(recovered_incl)} "
        f"in full settlement. How does this bad debt recovery affect the business's VAT liability to SARS?"
    )
    correct = (
        f"Increases VAT Output liability by {rand_fmt(vat)} ({rand_fmt(recovered_incl)} × 15 ÷ 115); "
        f"Credit Bad Debts Recovered {rand_fmt(income)} and Credit VAT Output {rand_fmt(vat)}"
    )
    distractors = [
        f"Decreases VAT Output by {rand_fmt(vat)} because bad debts recoveries are exempt from tax",
        f"Increases VAT Input claim by {rand_fmt(vat)} to reward the business for collecting old debts",
        f"Increases VAT Output by {rand_fmt(int(round(recovered_incl * 0.15)))} calculated without dividing by 115",
    ]
    sol = [
        "1. When a bad debt is written off, the vendor claims back the VAT as Input VAT.",
        "2. Therefore, when the debt is subsequently recovered, the vendor must reverse the tax relief by accounting for Output VAT.",
        f"3. Calculation: {rand_fmt(recovered_incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"4. VAT Output increases by {rand_fmt(vat)} (crediting the VAT Control Account).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Bad debts written off previously reduced VAT owed to SARS.",
        "When the debt is recovered, Output VAT must be paid back to SARS.",
        "Use the 15/115 fraction on the recovered amount.",
    ]
    return make_vat_question(
        "20_vat_output_on_bad_debts_recovered",
        "VAT Output on Bad Debts Recovered",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(vat, 0, vat),
    )


def _b21_vat_input_cash_purchases(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    excl = rng.choice([40_000, 60_000, 80_000, 100_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"A vendor pays {rand_fmt(incl)} (including 15% VAT) by electronic funds transfer (EFT) to purchase trading stock "
        f"from a registered supplier holding a valid tax invoice. Formulate the correct General Ledger posting."
    )
    correct = (
        f"Debit Trading Stock {rand_fmt(excl)}, Debit VAT Input {rand_fmt(vat)}, Credit Bank {rand_fmt(incl)}"
    )
    distractors = [
        f"Debit Trading Stock {rand_fmt(incl)}, Credit Bank {rand_fmt(incl)} (ignoring VAT Input separation)",
        f"Debit Trading Stock {rand_fmt(excl)}, Debit VAT Output {rand_fmt(vat)}, Credit Bank {rand_fmt(incl)}",
        f"Debit Bank {rand_fmt(incl)}, Credit Trading Stock {rand_fmt(excl)}, Credit VAT Input {rand_fmt(vat)}",
    ]
    sol = [
        f"1. Total paid from Bank = {rand_fmt(incl)}.",
        f"2. Input VAT claimable = {rand_fmt(incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"3. Trading Stock cost (exclusive) = {rand_fmt(incl)} - {rand_fmt(vat)} = {rand_fmt(excl)}.",
        f"4. Ledger Entry: Debit Trading Stock {rand_fmt(excl)}; Debit VAT Input {rand_fmt(vat)}; Credit Bank {rand_fmt(incl)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Purchases from registered suppliers include claimable Input VAT.",
        "Extract VAT Input using the 15/115 fraction.",
        "Input VAT is debited to the VAT Control Account (asset/deduction).",
    ]
    return make_vat_question(
        "21_vat_input_on_cash_purchases_of_trading_stock_cpj",
        "VAT Input on Cash Purchases of Trading Stock (CPJ)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(0, vat, -vat),
    )


def _b22_vat_input_credit_purchases(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    excl = rng.choice([50_000, 75_000, 100_000, 125_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"The Creditors Journal (CJ) reflects credit purchases of merchandise invoiced at an exclusive price of {rand_fmt(excl)} "
        f"from registered suppliers. Calculate the Input VAT and Creditors Control credit, and formulate the journal entry."
    )
    correct = (
        f"Input VAT: {rand_fmt(vat)}; Debit Trading Stock {rand_fmt(excl)}, Debit VAT Input {rand_fmt(vat)}, Credit Creditors Control {rand_fmt(incl)}"
    )
    distractors = [
        f"Input VAT: {rand_fmt(vat)}; Debit Creditors Control {rand_fmt(incl)}, Credit Trading Stock {rand_fmt(excl)}, Credit VAT Input {rand_fmt(vat)}",
        f"Output VAT: {rand_fmt(vat)}; Debit Trading Stock {rand_fmt(excl)}, Credit VAT Output {rand_fmt(vat)}, Credit Creditors Control {rand_fmt(incl)}",
        f"Input VAT: {rand_fmt(int(round(excl * (15 / 115))))}; Debit Trading Stock {rand_fmt(excl)}, Credit Creditors Control {rand_fmt(excl)}",
    ]
    sol = [
        f"1. Invoiced Exclusive Price = {rand_fmt(excl)}.",
        f"2. Input VAT = {rand_fmt(excl)} × 0,15 = {rand_fmt(vat)}.",
        f"3. Total Payable to Creditor = {rand_fmt(excl)} + {rand_fmt(vat)} = {rand_fmt(incl)}.",
        f"4. Journal Entry: Debit Trading Stock {rand_fmt(excl)}; Debit VAT Input {rand_fmt(vat)}; Credit Creditors Control {rand_fmt(incl)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Exclusive purchases are taxed at 15%.",
        "Input VAT is claimable on credit purchases supported by tax invoices.",
        "Total debt owed to creditors includes the VAT amount.",
    ]
    return make_vat_question(
        "22_vat_input_on_credit_purchases_of_stock_caj",
        "VAT Input on Credit Purchases of Trading Stock (CJ)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(0, vat, -vat),
    )


def _b23_vat_input_operational_expenses(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    stationery_incl = rng.choice([4_600, 6_900, 9_200])
    telephone_incl = rng.choice([5_750, 8_050, 10_350])
    tot_incl = stationery_incl + telephone_incl
    tot_vat = int(round(tot_incl * (15 / 115)))
    tot_excl = tot_incl - tot_vat

    prompt = (
        f"During the month, a vendor paid {rand_fmt(stationery_incl)} for stationery and {rand_fmt(telephone_incl)} for telephone services "
        f"(both amounts inclusive of 15% VAT). Calculate the total Input VAT claimable from SARS on these operating expenses."
    )
    correct = rand_fmt(tot_vat)
    distractors = [
        rand_fmt(int(round(tot_incl * 0.15))),
        rand_fmt(tot_excl),
        rand_fmt(tot_vat // 2),
    ]
    sol = [
        f"1. Total Operating Expenses (incl. VAT) = {rand_fmt(stationery_incl)} + {rand_fmt(telephone_incl)} = {rand_fmt(tot_incl)}.",
        f"2. Input VAT Formula: Total Inclusive × 15 ÷ 115.",
        f"3. Calculation: {rand_fmt(tot_incl)} × 15 ÷ 115 = {rand_fmt(tot_vat)}.",
        f"4. The vendor can claim {rand_fmt(tot_vat)} as Input VAT against its Output VAT liability.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Stationery and telephone expenses from registered vendors carry claimable VAT.",
        "Sum the inclusive payments first.",
        "Multiply by 15 and divide by 115 to find total Input VAT.",
    ]
    return make_vat_question(
        "23_vat_input_on_operational_expenses_stationery_telephone",
        "VAT Input on Operational Expenses: Stationery & Telephone",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(0, tot_vat, -tot_vat),
    )


def _b24_vat_input_capital_assets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Delivery Truck (Commercial)", "Factory Machinery", "Forklift Loader", "Industrial Packaging Machine"]
    item = rng.choice(items)
    excl = rng.choice([200_000, 300_000, 400_000, 500_000])
    vat = int(round(excl * 0.15))
    incl = excl + vat

    prompt = (
        f"A manufacturing enterprise purchased a {item} for an exclusive cost of {rand_fmt(excl)}. "
        f"Under South African VAT regulations, how is the VAT on this capital equipment treated?"
    )
    correct = (
        f"Full Input VAT of {rand_fmt(vat)} can be claimed immediately in the tax period of acquisition; "
        f"Debit Vehicles/Equipment {rand_fmt(excl)}, Debit VAT Input {rand_fmt(vat)}, Credit Bank/Creditor {rand_fmt(incl)}"
    )
    distractors = [
        f"No Input VAT can be claimed because capital assets are written off over time through depreciation",
        f"The Input VAT of {rand_fmt(vat)} must be claimed in equal instalments over five years",
        f"The full inclusive amount of {rand_fmt(incl)} must be capitalized and zero VAT is recorded",
    ]
    sol = [
        f"1. Commercial equipment and commercial delivery vehicles are capital goods eligible for full Input VAT deduction.",
        f"2. Input VAT = {rand_fmt(excl)} × 15% = {rand_fmt(vat)}.",
        f"3. Unlike income tax wear-and-tear allowances, Input VAT is claimed 100% upfront in the tax period the invoice is received.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Commercial capital equipment qualifies for full upfront Input VAT deduction.",
        "Only passenger cars are denied; commercial trucks and machines qualify.",
        "The asset is recorded at exclusive cost, and the 15% VAT is debited to VAT Input.",
    ]
    return make_vat_question(
        "24_vat_input_on_capital_asset_purchases_equipment_machinery",
        "VAT Input on Capital Asset Purchases: Equipment & Machinery",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(0, vat, -vat),
    )


def _b25_vat_debtors_allowances(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    allowance_incl = rng.choice([3_450, 5_750, 8_050, 10_350, 13_800])
    vat = int(round(allowance_incl * (15 / 115)))
    allowance_excl = allowance_incl - vat

    prompt = (
        f"A credit customer was issued a credit note of {rand_fmt(allowance_incl)} (including VAT) in the Debtors Allowances Journal (DAJ) "
        f"for damaged goods returned. How does this adjustment affect the vendor's VAT liability to SARS?"
    )
    correct = (
        f"Decreases VAT liability to SARS by {rand_fmt(vat)} (Debit Debtors Allowances {rand_fmt(allowance_excl)}, "
        f"Debit VAT Input / Output adjustment {rand_fmt(vat)}, Credit Debtors Control {rand_fmt(allowance_incl)})"
    )
    distractors = [
        f"Increases VAT liability to SARS by {rand_fmt(vat)} because goods returns are considered new taxable sales",
        f"Has no effect on VAT because credit notes do not alter cash payments",
        f"Decreases VAT liability by {rand_fmt(int(round(allowance_incl * 0.15)))} calculated without the 15/115 fraction",
    ]
    sol = [
        "1. When goods were originally sold, Output VAT was credited (increasing liability to SARS).",
        "2. When goods are returned by a customer, the sale is partially reversed via a credit note.",
        f"3. Reversal VAT = {rand_fmt(allowance_incl)} × 15 ÷ 115 = {rand_fmt(vat)}.",
        f"4. This decreases the net amount owed to SARS (either debited to Output VAT or credited to the debtor's account).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A credit note issued to a debtor reverses part of a previous sale.",
        "Reversing a sale reduces the Output VAT previously owed to SARS.",
        "Calculate the VAT component using 15/115 on the credit note amount.",
    ]
    return make_vat_question(
        "25_vat_input_adjustment_debtors_allowances_and_returns",
        "VAT Adjustment: Debtors Allowances & Returns (DAJ)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="control",
        control_vals=(0, vat, -vat),
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_vat_definition_and_business_role_as_sars_agent": _b01_vat_definition_and_role,
    "02_vat_registration_thresholds_compulsory_and_voluntary": _b02_vat_registration_thresholds,
    "03_vat_exclusive_to_vat_amount_calculation_15_percent": _b03_vat_exclusive_to_vat_amount,
    "04_vat_inclusive_to_vat_amount_calculation_15_over_115": _b04_vat_inclusive_to_vat_amount,
    "05_vat_inclusive_to_exclusive_amount_calculation_100_over_115": _b05_vat_inclusive_to_exclusive,
    "06_vat_exclusive_to_inclusive_amount_calculation_115_percent": _b06_vat_exclusive_to_inclusive,
    "07_standard_rated_supplies_classification": _b07_standard_rated_supplies,
    "08_zero_rated_basic_foodstuffs_classification": _b08_zero_rated_basic_foodstuffs,
    "09_zero_rated_fuel_and_exports_classification": _b09_zero_rated_fuel_and_exports,
    "10_exempt_financial_services_and_interest_classification": _b10_exempt_financial_services,
    "11_exempt_residential_rental_and_passenger_transport": _b11_exempt_residential_rental,
    "12_difference_between_zero_rated_and_exempt_supplies": _b12_zero_rated_vs_exempt_difference,
    "13_non_allowable_input_vat_passenger_vehicles": _b13_non_allowable_passenger_vehicles,
    "14_non_allowable_input_vat_entertainment_and_refreshments": _b14_non_allowable_entertainment,
    "15_non_allowable_input_vat_club_and_association_fees": _b15_non_allowable_club_fees,
    "16_vat_output_on_cash_sales_crj": _b16_vat_output_cash_sales,
    "17_vat_output_on_credit_sales_dj": _b17_vat_output_credit_sales,
    "18_vat_output_on_services_rendered": _b18_vat_output_services_rendered,
    "19_vat_output_on_drawings_of_trading_stock_by_owner": _b19_vat_drawings_stock_by_owner,
    "20_vat_output_on_bad_debts_recovered": _b20_vat_output_bad_debts_recovered,
    "21_vat_input_on_cash_purchases_of_trading_stock_cpj": _b21_vat_input_cash_purchases,
    "22_vat_input_on_credit_purchases_of_stock_caj": _b22_vat_input_credit_purchases,
    "23_vat_input_on_operational_expenses_stationery_telephone": _b23_vat_input_operational_expenses,
    "24_vat_input_on_capital_asset_purchases_equipment_machinery": _b24_vat_input_capital_assets,
    "25_vat_input_adjustment_debtors_allowances_and_returns": _b25_vat_debtors_allowances,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

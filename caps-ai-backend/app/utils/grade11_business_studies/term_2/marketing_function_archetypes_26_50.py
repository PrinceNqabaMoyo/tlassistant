"""Grade 11 Business Studies - Term 2 - Topic 15: The marketing function.
Archetypes 26–50: Packaging kinds, trademarks, pricing policies & techniques, distribution channels,
communication policy (sales promotion, advertising, publicity, personal selling), and master 4Ps synthesis.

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

from app.utils.grade11_business_studies.term_2.marketing_function_common import (
    SA_MARKETING_SCENARIOS,
    build_distribution_channels_flow_svg,
    build_marketing_mix_4ps_wheel_svg,
    build_product_lifecycle_bell_curve_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 26–50
# ---------------------------------------------------------------------------

def build_26_packaging_types_unit_and_double_use(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In designing product packaging for {brand}, management considers 'unit packaging' versus 'packaging for double use'. "
        "Which example accurately demonstrates 'packaging for double use'?"
    )
    correct = "Packaging ice-cream or laundry powder in a durable plastic tub that consumers can wash and reuse for food storage at home."
    distractors = [
        "A thin, single-use chocolate bar foil wrapper that is immediately torn and discarded upon consumption.",
        "A large corrugated shipping carton containing 50 individual boxes of soap designed only for warehouse freight.",
        "A printed glossy brochure describing the company's annual financial results to shareholders.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Packaging Types: Unit Packaging vs Double Use",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Unit packaging (single-use) is cheap and discarded immediately after consumption (e.g. crisp packets). "
            "Packaging for double use has secondary utility (e.g. ice-cream tubs, glass cookie jars) that consumers keep, "
            "providing lingering brand exposure and consumer value."
        ),
        subskill_id="26_packaging_types_unit_and_double_use",
        hints=[
            "What does 'double use' mean? The container has a second life after the product is finished.",
            "Examples include durable ice-cream tubs, glass honey jars, or bucket containers.",
            "Unit packaging is single-use and thrown away immediately.",
        ],
        misconception_tags=["confuses_unit_packaging_with_double_use", "confuses_packaging_with_promotional_brochures"],
        svg_diagram=svg,
    )


def build_27_packaging_types_resale_and_kaleidoscopic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"{brand} produces a special edition product container featuring imagery of the Rugby World Cup tournament. "
        "Which classification of packaging does this event-driven, frequently changing container represent?"
    )
    correct = "Kaleidoscopic packaging (frequently changing details to celebrate sporting tournaments, seasons, or competitions)."
    distractors = [
        "Packaging for resale (bulk cartons unpacked by retailers into individual shelf units).",
        "Industrial raw material transport crates used exclusively in underground copper mines.",
        "Mandatory court legal summons documents issued to contractual debtors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Packaging Types: Kaleidoscopic vs Resale Packaging",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Kaleidoscopic packaging continuously updates themes or graphical details to promote special events, holidays, "
            "or major sporting competitions, keeping the product novel and stimulating repeat collector purchases."
        ),
        subskill_id="27_packaging_types_resale_and_kaleidoscopic",
        hints=[
            "What do you call packaging whose design changes frequently for events or competitions?",
            "Kaleidoscopic packaging changes wrappers to advertise sporting events or seasons.",
            "Packaging for resale is bulk cartons unpacked for separate retail sale.",
        ],
        misconception_tags=["confuses_kaleidoscopic_packaging_with_resale_packaging", "confuses_packaging_with_legal_documents"],
        svg_diagram=svg,
    )


def build_28_packaging_types_speciality_and_combination(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"During festive holidays, {brand} packages luxury body wash and an organic exfoliating sponge together in an elegant gift box. "
        "Which type of packaging does bundling related complementary goods together represent?"
    )
    correct = "Combination packaging (bundling complementary products together that are typically purchased or used together)."
    distractors = [
        "Speciality packaging (luxurious packaging designed exclusively for a single high-value item like an expensive diamond ring).",
        "Unit packaging for instant disposal in public municipal street bins.",
        "Unlabeled industrial bulk drums containing 10,000 litres of raw crude petroleum.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Packaging Types: Combination vs Speciality Packaging",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Combination packaging unites complementary items into a single purchase unit (e.g. body wash and sponge, soap and face cloth). "
            "Speciality packaging is designed to reflect the high prestige and exclusivity of a single luxury product (e.g. velvet ring boxes, premium perfume bottles)."
        ),
        subskill_id="28_packaging_types_speciality_and_combination",
        hints=[
            "When two or more complementary products are packaged together, what is it called?",
            "Combination packaging bundles items that go together.",
            "Speciality packaging is for single luxury items like expensive watches or perfume.",
        ],
        misconception_tags=["confuses_combination_packaging_with_speciality_packaging", "overlooks_complementary_product_bundling"],
        svg_diagram=svg,
    )


def build_29_trademarks_definition_and_protection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"{brand} registers its brand name, logo symbol, and slogan with CIPC. "
        "What is a 'trademark', and what legal rights does statutory trademark registration confer?"
    )
    correct = "A registered name, logo, or symbol that legally distinguishes a company's goods from competitors, granting exclusive protected rights of commercial use."
    distractors = [
        "A private secret code shared among factory machine operators to discuss trade union matters.",
        "An informal nickname given to a product by retail customers with zero legal validity.",
        "A statutory tax exemption document issued by SARS to eliminate corporate income tax liabilities.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Trademarks: Definition & Intellectual Property Protection",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "A trademark is an officially registered brand name, logo, or emblem. Once registered with the Companies and Intellectual Property Commission (CIPC), "
            "it is legally protected from unauthorized imitation or counterfeiting by rivals, giving the owner sole commercial exploitation rights."
        ),
        subskill_id="29_trademarks_definition_and_protection",
        hints=[
            "What is a trademark? A legally registered name, logo, or symbol.",
            "It distinguishes your goods from competitors and protects against counterfeiters.",
            "Registration grants exclusive legal commercial rights.",
        ],
        misconception_tags=["confuses_trademark_with_secret_codes", "confuses_trademark_with_tax_exemptions"],
        svg_diagram=svg,
    )


def build_30_trademarks_importance_to_business(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"Why is developing a well-known registered trademark indispensable for the commercial growth of {brand}?"
    )
    correct = "It establishes instant brand recognition, builds enterprise reputation, and legally shields the business from copycat competitors."
    distractors = [
        "It eliminates the need for the enterprise to adhere to the Occupational Health and Safety Act.",
        "It allows the business to legally charge infinite prices for basic staple groceries without market competition.",
        "It ensures that raw material suppliers must deliver inventory at zero monetary cost.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Trademarks: Commercial Importance to Businesses",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "For businesses, a strong trademark is a high-value intangible asset. It builds equity and goodwill, makes new product line extensions easier "
            "for markets to adopt, and provides the legal basis to sue counterfeiters who attempt to profit off the enterprise's reputation."
        ),
        subskill_id="30_trademarks_importance_to_business",
        hints=[
            "Why do businesses protect their logo and brand name fiercely?",
            "It builds reputation, makes the brand recognizable, and stops copycats.",
            "It is a key commercial asset that protects marketing investments.",
        ],
        misconception_tags=["assumes_trademarks_grant_monopoly_exemptions_from_law", "underestimates_trademark_value_in_brand_equity"],
        svg_diagram=svg,
    )


def build_31_trademarks_importance_to_consumers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"From the perspective of South African shoppers, why are recognized trademarks and brand names valuable when buying products from {brand}?"
    )
    correct = "They provide assurance of consistent quality and safety standards, simplifying purchasing decisions and reducing perceived buying risk."
    distractors = [
        "They guarantee that the consumer will win a new luxury motor car in a national radio competition.",
        "They legally exempt consumers from paying Value Added Tax at supermarket checkouts.",
        "They force the retail store to refund the purchase price even if the consumer used the product completely.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Trademarks: Value & Trust for Consumers",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Trademarks act as a promise of quality and consistency for consumers. When shopping in crowded supermarket aisles, "
            "a trusted trademark reassures buyers of product reliability, ingredients, and performance, reducing the cognitive effort and risk of purchase."
        ),
        subskill_id="31_trademarks_importance_to_consumers",
        hints=[
            "Why do you buy a brand you recognize instead of an unknown generic product?",
            "You trust the consistent quality, taste, and safety of the recognized brand.",
            "Trademarks create trust, consistency, and peace of mind for shoppers.",
        ],
        misconception_tags=["assumes_trademarks_guarantee_competition_prizes", "confuses_brand_trust_with_tax_exemptions"],
        svg_diagram=svg,
    )


def build_32_trademarks_requirements_of_good_trademark(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"When designing a new trademark for {brand}, which criteria satisfy the curriculum requirements of an effective, legally sound trademark?"
    )
    correct = "Attractive and distinctive, suited to the product, easily identifiable on display, and clearly displaying manufacturer contact details."
    distractors = [
        "Identical to an existing famous global brand to trick consumers into purchasing it by mistake.",
        "Containing 500 lines of micro-printed legal text that cannot be read without a microscope.",
        "Using profane or offensive language that violates public broadcasting standards in South Africa.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Trademarks: Requirements of a Good Trademark",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "An effective trademark must be visually memorable, distinctive from competitors, appropriate for the target market and product type, "
            "suitable for packaging and advertising display, and capable of linking the product to the enterprise."
        ),
        subskill_id="32_trademarks_requirements_of_good_trademark",
        hints=[
            "What makes a logo or brand mark effective?",
            "It must be attractive, distinctive, suited to the product, and great on display.",
            "Avoid infringing on existing marks or using unreadable or offensive designs.",
        ],
        misconception_tags=["advocates_deceptive_trademark_infringement", "overlooks_display_and_readability_standards"],
        svg_diagram=svg,
    )


def build_33_pricing_policy_meaning_and_imperfect_market(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"The commercial director of {brand} establishes the 'Pricing Policy'. "
        "Why does pricing policy hold significance primarily under imperfect competition rather than perfect competition?"
    )
    correct = "Because in imperfect competition (monopolistic competition, oligopoly) firms have product differentiation and power to set prices; in perfect competition, producers are price takers."
    distractors = [
        "Because under perfect competition, companies are legally required to give away all products at zero price.",
        "Because South African antitrust laws only apply to small sole traders and never to large corporations.",
        "Because pricing policy has zero impact on company sales revenue or profit margins.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="price")
    return make_6pillar_question(
        title="Pricing Policy: Meaning & Market Structure Significance",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "In perfect competition, identical commodities (e.g. raw wheat) mean producers must accept market prices (price takers). "
            "In imperfect competition (branded consumer goods), enterprises differentiate their products and exercise discretion in setting prices to capture profit."
        ),
        subskill_id="33_pricing_policy_meaning_and_imperfect_market",
        hints=[
            "Recall market structures from economics: perfect competition vs imperfect competition.",
            "In perfect competition, sellers have no control over price (price takers).",
            "In imperfect competition, branding and differentiation give firms pricing power.",
        ],
        misconception_tags=["assumes_firms_in_perfect_competition_set_prices_freely", "ignores_market_structure_dynamics"],
        svg_diagram=svg,
    )


def build_34_pricing_techniques_cost_based_markup(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"{brand} calculates that the total unit manufacturing and packaging cost of an item is R40.00. "
        "The firm applies a 25% cost-based mark-up. What is the selling price, and how does cost-based pricing operate?"
    )
    correct = "Selling Price: R50.00; Cost-based pricing calculates total unit cost and adds a predetermined percentage mark-up to cover overheads and profit."
    distractors = [
        "Selling Price: R40.00; Cost-based pricing sells goods strictly at cost price with zero profit.",
        "Selling Price: R125.00; Cost-based pricing multiplies the cost by the national repo interest rate.",
        "Selling Price: R10.00; Cost-based pricing subtracts the mark-up from the unit cost price.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="price")
    return make_6pillar_question(
        title="Pricing Techniques: Cost-Based / Mark-Up Pricing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Cost-based (mark-up) pricing determines the total cost per unit (materials + labour + allocated overheads) "
            "and adds a percentage mark-up. Here: R40.00 + (25% of R40.00 = R10.00) = R50.00 selling price."
        ),
        subskill_id="34_pricing_techniques_cost_based_markup",
        hints=[
            "Calculate 25% of R40: 0.25 * 40 = R10.",
            "Add the mark-up to the cost: R40 + R10 = R50.",
            "Cost-based pricing adds a profit percentage to the unit cost.",
        ],
        misconception_tags=["subtracts_mark_up_from_cost", "confuses_cost_plus_with_zero_margin"],
        svg_diagram=svg,
    )


def build_35_pricing_techniques_customer_target_based(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In marketing premium artisanal products, {brand} applies 'Customer/Target-Based Pricing'. "
        "What is the governing principle of customer-based pricing?"
    )
    correct = "Setting prices based on the perceived value of the product to the consumer and their willingness to pay, rather than historical manufacturing costs alone."
    distractors = [
        "Forcing consumers to submit audited salary slips before allowing them to purchase goods.",
        "Setting prices equal to whatever cash the consumer happens to have in their physical wallet at that moment.",
        "Allowing customers to legally take products from retail shelves without making any payment.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="price")
    return make_6pillar_question(
        title="Pricing Techniques: Customer/Target-Based Value Pricing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Customer-based (value-based) pricing starts with consumer perception. If customers perceive high craftsmanship, prestige, "
            "or unique health benefits, they will pay a premium price far above basic production costs, allowing high gross profit margins."
        ),
        subskill_id="35_pricing_techniques_customer_target_based",
        hints=[
            "Does value pricing look at what the customer perceives the product to be worth, or just factory cost?",
            "It sets price according to consumer perceived value and willingness to pay.",
            "Luxury or artisanal goods often use customer-based pricing.",
        ],
        misconception_tags=["confuses_value_pricing_with_cost_plus", "believes_customer_pricing_means_paying_nothing"],
        svg_diagram=svg,
    )


def build_36_pricing_techniques_competition_based(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"{brand} launches a canned beverage into a market dominated by three national beverage giants. "
        "How does the firm apply 'Competition-Based Pricing' to establish its retail price?"
    )
    correct = "Benchmarking price directly against rival products in the market, pricing at, slightly below, or slightly above competitors depending on brand positioning."
    distractors = [
        "Ignoring all competitor prices and setting prices 10 times higher than identical substitute brands.",
        "Agreeing secretly with rival CEOs to fix national prices in violation of the Competition Act.",
        "Allowing competitors to inspect the company's internal bank accounts every morning.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="price")
    return make_6pillar_question(
        title="Pricing Techniques: Competition-Based Pricing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Competition-based pricing uses prevailing market rates as the reference point. In highly competitive consumer markets with close substitutes, "
            "pricing too high without clear differentiation drives consumers to rivals, while pricing too low could trigger a price war."
        ),
        subskill_id="36_pricing_techniques_competition_based",
        hints=[
            "How do you price when competing against strong existing brands?",
            "Look at what rivals charge and set your price in relation to theirs.",
            "Beware that unlawful price-fixing cartels are illegal under the Competition Act.",
        ],
        misconception_tags=["confuses_competitive_pricing_with_illegal_cartel_price_fixing", "ignores_competitor_price_benchmarks"],
        svg_diagram=svg,
    )


def build_37_pricing_techniques_promotional_pricing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"To celebrate a new retail outlet opening, {brand} offers 'Buy Two, Get One Free' and temporary 20% discounts for two weeks. "
        "Which pricing technique is being utilized, and what is its strategic objective?"
    )
    correct = "Promotional pricing; aimed at stimulating short-term consumer demand, attracting store traffic, and encouraging trial purchases."
    distractors = [
        "Predatory pricing; aimed at permanently bankrupting all local competitors and establishing an unlawful monopoly.",
        "Cost-plus pricing; aimed at calculating annual corporate tax deductions for SARS.",
        "Price skimming; aimed at extracting the maximum possible price from ultra-wealthy early adopters.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="price")
    return make_6pillar_question(
        title="Pricing Techniques: Promotional Pricing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Promotional pricing temporarily lowers prices through sales discounts, bundles, or multi-buy specials. "
            "It creates urgency, draws foot traffic into stores, and induces first-time consumers to try the product."
        ),
        subskill_id="37_pricing_techniques_promotional_pricing",
        hints=[
            "What do temporary 20% discounts or 'buy one get one free' deals represent?",
            "They are promotional prices designed for short-term sales boosts.",
            "They encourage trial and drive traffic into retail stores.",
        ],
        misconception_tags=["confuses_promotional_pricing_with_illegal_predatory_pricing", "confuses_promotional_pricing_with_skimming"],
        svg_diagram=svg,
    )


def build_38_pricing_techniques_penetration_pricing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"When introducing a new consumer snack brand into crowded township retail markets, {brand} uses 'Penetration Pricing'. "
        "How does penetration pricing operate during the product launch phase?"
    )
    correct = "Setting an introductory price substantially lower than competitors to attract rapid customer adoption and capture market share quickly."
    distractors = [
        "Setting the highest price in the country and gradually increasing it every week.",
        "Charging zero price and demanding that the state subsidize all manufacturing losses.",
        "Refusing to disclose the price until the customer has completely consumed the product.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_product_lifecycle_bell_curve_svg(seed=seed, active_stage="Intro")
    return make_6pillar_question(
        title="Pricing Techniques: Penetration Pricing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Penetration pricing sets an artificially low initial price to entice price-sensitive customers away from entrenched competitors. "
            "Once a substantial loyal customer base and market share are secured, prices are gradually increased to normal profitable levels."
        ),
        subskill_id="38_pricing_techniques_penetration_pricing",
        hints=[
            "Why launch with a low price in a competitive market?",
            "To break into the market, get consumers to switch, and capture market share rapidly.",
            "Prices are later normalized once market position is established.",
        ],
        misconception_tags=["confuses_penetration_pricing_with_price_skimming", "assumes_penetration_prices_remain_low_forever"],
        svg_diagram=svg,
    )


def build_39_pricing_techniques_skimming_pricing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"{brand} launches a breakthrough, technologically advanced electronics device and implements 'Price Skimming'. "
        "Which sequence accurately describes the price skimming strategy?"
    )
    correct = "Charging a high initial price to capture premium margins from early-adopter consumers, then systematically lowering prices as competitors enter."
    distractors = [
        "Setting a permanently low price that never covers the cost of raw materials or factory electricity.",
        "Charging different prices to customers based on the colour of their clothing on entry.",
        "Selling the product for free and charging customers for walking on the shop carpet.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_product_lifecycle_bell_curve_svg(seed=seed, active_stage="Intro")
    return make_6pillar_question(
        title="Pricing Techniques: Price Skimming Strategy",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Price skimming 'skims the cream' off the market. For innovative products with few initial rivals, "
            "firms charge high prices to early adopters who value novelty, recovering heavy R&D costs. Later, prices are lowered to reach mass-market tiers."
        ),
        subskill_id="39_pricing_techniques_skimming_pricing",
        hints=[
            "Think of how new smartphones launch at R25,000 and drop in price after 18 months.",
            "Start high to extract maximum margin from early adopters, then lower over time.",
            "It is the opposite of penetration pricing.",
        ],
        misconception_tags=["confuses_skimming_with_penetration_pricing", "assumes_skimming_prices_increase_over_time"],
        svg_diagram=svg,
    )


def build_40_pricing_techniques_psychological_and_bait(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In retail pricing, {brand} prices an item at R199.99 instead of R200.00. "
        "Which pricing technique is demonstrated, and what consumer perception does it exploit?"
    )
    correct = "Psychological pricing; it creates the consumer illusion that the product is significantly cheaper and falls within the 'R100 range' rather than R200."
    distractors = [
        "Bait pricing; aimed at advertising an out-of-stock product to sell an expensive substitute.",
        "Cost-based mark-up pricing; calculated strictly on machine oil lubrication expenses.",
        "Statutory price fixing; mandated by the National Consumer Commission.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="price")
    return make_6pillar_question(
        title="Pricing Techniques: Psychological vs Bait Pricing",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Psychological pricing prices goods just below whole round numbers (e.g. R99.99 or R199.95). "
            "Consumers process the leftmost digit first, perceiving the price as markedly lower, which stimulates impulse buying."
        ),
        subskill_id="40_pricing_techniques_psychological_and_bait",
        hints=[
            "Why do retailers price items at R19.99 instead of R20.00?",
            "Psychological pricing exploits perception: buyers feel it is cheaper than R20.",
            "Bait pricing lures customers in with cheap items to upsell more expensive goods.",
        ],
        misconception_tags=["confuses_psychological_pricing_with_bait_pricing", "ignores_consumer_left_digit_bias"],
        svg_diagram=svg,
    )


def build_41_factors_influencing_pricing_decisions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"When determining the final selling price of goods at {brand}, which group of internal and external factors must management evaluate?"
    )
    correct = "Total production costs, consumer price elasticity of demand, competitor pricing and substitutes, and economic inflation conditions."
    distractors = [
        "The personal astrological horoscope of the company's chief financial officer.",
        "The colour of the wallpaper in the municipal traffic department licensing office.",
        "The number of pigeons nesting on the factory warehouse corrugated metal roof.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="price")
    return make_6pillar_question(
        title="Pricing Factors: Comprehensive Decision Drivers",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Pricing decisions require a multi-variable analysis: internal cost structures (fixed and variable costs) set the price floor, "
            "while consumer demand elasticity, availability of close substitutes, competitor reactions, and macroeconomic inflation establish the price ceiling."
        ),
        subskill_id="41_factors_influencing_pricing_decisions",
        hints=[
            "What factors dictate whether you can charge R50 or R100 for a product?",
            "Consider costs (floor), consumer demand (ceiling), competitors, and economic conditions.",
            "Ignore superstitious, personal, or irrelevant distractions.",
        ],
        misconception_tags=["believes_prices_are_set_only_by_cost_without_considering_demand", "ignores_competitor_substitute_impact"],
        svg_diagram=svg,
    )


def build_42_distribution_policy_direct_vs_indirect(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"The distribution manager at {brand} compares a 'Direct Channel' versus an 'Indirect Channel'. "
        "Which statement accurately distinguishes direct distribution from indirect distribution?"
    )
    correct = "Direct distribution sells straight from producer to consumer with zero intermediaries; indirect distribution utilizes wholesalers, retailers, or agents."
    distractors = [
        "Direct distribution uses 10 different retail supermarket chains; indirect distribution sells only at the factory door.",
        "Direct distribution is illegal under South African commercial law; indirect distribution is compulsory for all goods.",
        "Direct distribution applies only to international ocean freight; indirect distribution applies only to air cargo.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_distribution_channels_flow_svg(seed=seed, highlight="direct")
    return make_6pillar_question(
        title="Distribution Policy: Direct vs Indirect Channels",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "In direct distribution (Channel 1: Producer → Consumer), the manufacturer handles sales directly via farmgate shops, factory outlets, or e-commerce. "
            "In indirect distribution (Channels 2 & 3), independent intermediaries (wholesalers, retailers, agents) distribute goods to reach widespread markets."
        ),
        subskill_id="42_distribution_policy_direct_vs_indirect",
        hints=[
            "Remember: Direct = Producer straight to Consumer (no middlemen).",
            "Indirect = Uses middlemen (wholesalers, retailers, brokers).",
            "Direct provides full control; indirect achieves broad market reach.",
        ],
        misconception_tags=["inverts_direct_and_indirect_distribution_definitions", "assumes_direct_distribution_is_unlawful"],
        svg_diagram=svg,
    )


def build_43_distribution_intermediaries_roles_and_types(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"Why do manufacturers like {brand} utilize intermediaries (such as wholesalers like Makro and retailers like Shoprite) in their distribution channels?"
    )
    correct = "Intermediaries break bulk, store inventory, provide broad geographic retail reach, and handle customer sales transactions efficiently."
    distractors = [
        "Intermediaries are legally required to manufacture all raw materials on behalf of the factory.",
        "Intermediaries eliminate the need for the product to have an expiration date or SABS safety label.",
        "Intermediaries guarantee that the manufacturer will never have to pay transport freight costs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_distribution_channels_flow_svg(seed=seed, highlight="two_tier")
    return make_6pillar_question(
        title="Distribution Policy: Intermediary Roles & Value Addition",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Intermediaries add value through specialization. Wholesalers buy in massive pallet quantities and break bulk for small retailers. "
            "Retailers provide convenient neighborhood locations, merchandising displays, and point-of-sale customer service that individual factories cannot replicate."
        ),
        subskill_id="43_distribution_intermediaries_roles_and_types",
        hints=[
            "What benefits do wholesalers and retailers provide to a manufacturer?",
            "They break bulk, store stock, reach millions of consumers, and handle transactions.",
            "They make products available when and where consumers want them.",
        ],
        misconception_tags=["views_intermediaries_only_as_unnecessary_parasites", "assumes_intermediaries_manufacture_products"],
        svg_diagram=svg,
    )


def build_44_distribution_channel_selection_factors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In deciding between a direct channel and a multi-tier indirect channel, which product characteristic dictates that {brand} use direct distribution?"
    )
    correct = "Highly perishable fresh produce or custom bespoke machinery requiring immediate delivery, temperature control, or specialized installation."
    distractors = [
        "Standardized non-perishable canned food with a five-year shelf life sold to millions of consumers.",
        "Inexpensive plastic ballpoint pens distributed to thousands of retail stationery shops nationwide.",
        "Bulk washing powder tubs distributed across rural South African cash-and-carry wholesalers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_distribution_channels_flow_svg(seed=seed, highlight="direct")
    return make_6pillar_question(
        title="Distribution Policy: Channel Selection Drivers",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Product characteristics heavily influence channel choice. Perishable goods (fresh milk, bread, flowers) and complex high-value custom equipment "
            "require direct distribution to minimize transit spoilage and ensure expert installation. Mass-market durable goods favor indirect wholesalers."
        ),
        subskill_id="44_distribution_channel_selection_factors",
        hints=[
            "What kind of products cannot sit in multi-tier wholesale warehouses for months?",
            "Perishable goods (fresh bakery, dairy) spoil quickly and need short direct channels.",
            "Durable mass goods with long shelf lives can travel through longer indirect channels.",
        ],
        misconception_tags=["assumes_perishable_goods_should_use_long_multi_tier_channels", "ignores_product_characteristics_in_logistics"],
        svg_diagram=svg,
    )


def build_45_marketing_communication_policy_overview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"The communication director of {brand} designs the 'Marketing Communication Policy'. "
        "Which four promotional components comprise the marketing communication mix under South African National Curriculum Standards standards?"
    )
    correct = "Advertising, Sales Promotion, Publicity (Public Relations), and Personal Selling."
    distractors = [
        "Income Tax Auditing, Municipal Building Zoning, Vehicle Licensing, and Labour Arbitration.",
        "Manufacturing Routing, Loading, Scheduling, and Factory Dispatching.",
        "Equity Financing, Bank Overdrafts, Mortgage Bonds, and Trade Debtors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="promotion")
    return make_6pillar_question(
        title="Communication Policy: Promotional Mix Components",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The marketing communication mix consists of four synergistic promotional tools: "
            "(1) Advertising (paid non-personal messaging), (2) Sales Promotion (short-term incentives), "
            "(3) Publicity/PR (unpaid media exposure and reputation), and (4) Personal Selling (direct personal interaction)."
        ),
        subskill_id="45_marketing_communication_policy_overview",
        hints=[
            "Recall the 4 components of marketing communication policy.",
            "They are Advertising, Sales Promotion, Publicity, and Personal Selling.",
            "They inform, persuade, and remind customers about business products.",
        ],
        misconception_tags=["confuses_communication_mix_with_production_control", "confuses_communication_mix_with_financing_sources"],
        svg_diagram=svg,
    )


def build_46_communication_sales_promotion_methods(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"To boost retail turnover during month-end shopping at {brand}, the brand manager implements sales promotions. "
        "Which activities represent practical examples of 'Sales Promotion' in retail marketing?"
    )
    correct = "Distributing free product samples, organizing prize competitions, offering discount coupons, and multi-buy bundle deals."
    distractors = [
        "Publishing an audited 100-page statutory financial balance sheet in the government gazette.",
        "Refusing to allow consumers to inspect products before paying full non-refundable cash prices.",
        "Filing civil court summons against commercial competitors for lawful business competition.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="promotion")
    return make_6pillar_question(
        title="Communication Policy: Sales Promotion Techniques",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Sales promotion provides short-term incentives to accelerate purchases. Practical examples include in-store taste testing/samples, "
            "coupons, scratch-and-win competitions, loyalty points, and two-for-one volume specials."
        ),
        subskill_id="46_communication_sales_promotion_methods",
        hints=[
            "What incentives encourage shoppers to buy today rather than wait?",
            "Free samples, prize competitions, coupons, and discount specials.",
            "Sales promotions stimulate short-term consumer demand.",
        ],
        misconception_tags=["confuses_sales_promotions_with_statutory_audits", "confuses_sales_promotions_with_litigation"],
        svg_diagram=svg,
    )


def build_47_communication_advertising_principles_media(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"In crafting print, radio, and social media advertisements for {brand}, the creative team applies the AIDA model. "
        "What does the AIDA model require an effective advertisement to achieve sequentially?"
    )
    correct = "Attract Attention → Gain Interest → Create Desire → Prompt Action (purchasing the product)."
    distractors = [
        "Avoid Accounting → Increase Debt → Dismiss Agents → Abandon Factory.",
        "Attack Competitors → Ignore Customers → Double Overdrafts → Advertise Bankruptcy.",
        "Appoint Directors → Increase Taxes → Demand Subsidies → Alter Trademarks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="promotion")
    return make_6pillar_question(
        title="Communication Policy: Advertising Principles & AIDA Model",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The AIDA framework guides persuasive advertising: (A)ttract the consumer's visual or auditory attention, "
            "(I)nterest them with relevant product features and benefits, create (D)esire by linking benefits to emotional or practical needs, "
            "and prompt (A)ction through a clear call-to-purchase."
        ),
        subskill_id="47_communication_advertising_principles_media",
        hints=[
            "What do the letters A-I-D-A stand for in marketing?",
            "Attention, Interest, Desire, Action.",
            "An ad must catch your eye, keep your interest, make you want it, and get you to buy.",
        ],
        misconception_tags=["misinterprets_the_aida_acronym", "ignores_the_call_to_action_step"],
        svg_diagram=svg,
    )


def build_48_communication_publicity_and_pr_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"A national news publication publishes an investigative feature praising {brand}'s sustainable farming initiatives. "
        "How does 'Publicity' differ from paid advertising, and why is it highly valued by businesses?"
    )
    correct = "Publicity is non-paid media coverage generated through public relations; it carries higher consumer credibility than paid commercials."
    distractors = [
        "Publicity is a legally binding contract where newspapers must print positive stories in exchange for municipal cash grants.",
        "Publicity is identical to paid print advertising in every legal, operational, and financial respect.",
        "Publicity is strictly prohibited under the South African Consumer Protection Act.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="promotion")
    return make_6pillar_question(
        title="Communication Policy: Publicity & Public Relations Role",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Publicity is unpaid, third-party media coverage (news articles, TV interviews, press releases). "
            "Because it is reported independently by journalists rather than purchased by the firm, consumers perceive it as objective, giving it immense credibility."
        ),
        subskill_id="48_communication_publicity_and_pr_role",
        hints=[
            "Do you pay the newspaper to write an editorial news story about your green project?",
            "No, publicity is unpaid media coverage generated by public relations.",
            "Consumers trust third-party news reports more than self-funded paid ads.",
        ],
        misconception_tags=["confuses_unpaid_publicity_with_paid_advertising", "assumes_publicity_is_unlawful"],
        svg_diagram=svg,
    )


def build_49_communication_personal_selling_effectiveness(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]

    prompt = (
        f"When marketing complex, high-value commercial solutions to corporate buyers, {brand} utilizes 'Personal Selling'. "
        "Why is personal selling uniquely effective in high-value B2B commercial transactions?"
    )
    correct = "It enables two-way interactive communication, custom demonstration of complex features, immediate handling of objections, and tailored deal structuring."
    distractors = [
        "It eliminates the requirement for sales representatives to tell the truth about product specifications.",
        "It permits sales agents to force corporate clients to sign contracts under physical duress.",
        "It ensures that products never break down or require maintenance after purchase.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="promotion")
    return make_6pillar_question(
        title="Communication Policy: Personal Selling Effectiveness",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "Personal selling involves direct, person-to-person engagement between sales specialists and buyers. "
            "In high-value B2B markets, it allows sales professionals to understand specific customer requirements, demonstrate machinery live, "
            "answer technical queries, and negotiate custom terms."
        ),
        subskill_id="49_communication_personal_selling_effectiveness",
        hints=[
            "Why do companies send skilled sales representatives to meet corporate clients in person?",
            "Personal selling allows two-way conversation, live demonstrations, and immediate answering of objections.",
            "It builds personal trust and tailored solutions for high-value purchases.",
        ],
        misconception_tags=["assumes_personal_selling_involves_unlawful_duress", "believes_personal_selling_is_obsolete"],
        svg_diagram=svg,
    )


def build_50_master_marketing_mix_4ps_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_MARKETING_SCENARIOS)
    brand = sc["brand"]
    founder = sc["founder"]

    prompt = (
        f"In a master strategic marketing review for {brand}, {founder} synthesizes the 4Ps of the marketing mix. "
        "Which overarching principle ensures that product, price, place, and promotion achieve maximum market success and profitability?"
    )
    correct = "Synergistic integration: ensuring all four elements are harmonized to target the same defined customer segment and reinforce brand positioning."
    distractors = [
        "Executing each P in complete isolation without allowing marketing managers to communicate with logistics or finance.",
        "Setting product quality to the lowest possible level while charging the highest luxury skimming price in the market.",
        "Promoting heavy industrial mining equipment exclusively to primary school children on Saturday morning cartoons.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)
    correct_idx = options.index(correct)

    svg = build_marketing_mix_4ps_wheel_svg(seed=seed, highlight="product")
    return make_6pillar_question(
        title="Master Marketing Mix (4Ps) Synthesis & Integration",
        prompt=prompt,
        options=options,
        correct_index=correct_idx,
        explanation=(
            "The 4Ps are not independent silos; they form an integrated system. A high-quality product must be matched with prestige pricing, "
            "selective distribution through premium outlets, and professional promotion that communicates luxury. Harmony across all 4Ps drives sustainable commercial success."
        ),
        subskill_id="50_master_marketing_mix_4ps_synthesis",
        hints=[
            "Consider how all 4Ps work together as a coherent unit.",
            "If you sell a luxury product, your price, packaging, distribution, and advertising must all reflect luxury.",
            "Synergistic alignment around target customer needs drives market success.",
        ],
        misconception_tags=["treats_the_4ps_as_independent_conflicting_silos", "mismatches_marketing_mix_elements"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Registry Mapping 26–50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_packaging_types_unit_and_double_use": build_26_packaging_types_unit_and_double_use,
    "27_packaging_types_resale_and_kaleidoscopic": build_27_packaging_types_resale_and_kaleidoscopic,
    "28_packaging_types_speciality_and_combination": build_28_packaging_types_speciality_and_combination,
    "29_trademarks_definition_and_protection": build_29_trademarks_definition_and_protection,
    "30_trademarks_importance_to_business": build_30_trademarks_importance_to_business,
    "31_trademarks_importance_to_consumers": build_31_trademarks_importance_to_consumers,
    "32_trademarks_requirements_of_good_trademark": build_32_trademarks_requirements_of_good_trademark,
    "33_pricing_policy_meaning_and_imperfect_market": build_33_pricing_policy_meaning_and_imperfect_market,
    "34_pricing_techniques_cost_based_markup": build_34_pricing_techniques_cost_based_markup,
    "35_pricing_techniques_customer_target_based": build_35_pricing_techniques_customer_target_based,
    "36_pricing_techniques_competition_based": build_36_pricing_techniques_competition_based,
    "37_pricing_techniques_promotional_pricing": build_37_pricing_techniques_promotional_pricing,
    "38_pricing_techniques_penetration_pricing": build_38_pricing_techniques_penetration_pricing,
    "39_pricing_techniques_skimming_pricing": build_39_pricing_techniques_skimming_pricing,
    "40_pricing_techniques_psychological_and_bait": build_40_pricing_techniques_psychological_and_bait,
    "41_factors_influencing_pricing_decisions": build_41_factors_influencing_pricing_decisions,
    "42_distribution_policy_direct_vs_indirect": build_42_distribution_policy_direct_vs_indirect,
    "43_distribution_intermediaries_roles_and_types": build_43_distribution_intermediaries_roles_and_types,
    "44_distribution_channel_selection_factors": build_44_distribution_channel_selection_factors,
    "45_marketing_communication_policy_overview": build_45_marketing_communication_policy_overview,
    "46_communication_sales_promotion_methods": build_46_communication_sales_promotion_methods,
    "47_communication_advertising_principles_media": build_47_communication_advertising_principles_media,
    "48_communication_publicity_and_pr_role": build_48_communication_publicity_and_pr_role,
    "49_communication_personal_selling_effectiveness": build_49_communication_personal_selling_effectiveness,
    "50_master_marketing_mix_4ps_synthesis": build_50_master_marketing_mix_4ps_synthesis,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

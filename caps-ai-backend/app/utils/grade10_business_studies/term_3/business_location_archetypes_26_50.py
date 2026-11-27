"""Grade 10 Business Studies Term 2/3 Topic 10: Business Location Decisions.
Archetype Builders 26 to 50.

Focus areas:
- Municipal Property Rates, Utility Tariffs, and Local Taxes
- Crime Risk Assessment, Security Infrastructure, and Insurance Overhead
- Economic Factors (CBD Rents vs Industrial Parks, Catchment Purchasing Power)
- Geographical & Geological Factors (Topography, Gradient, Soil Stability, Flood Line Drainage)
- Environmental Controls, Industrial Pollution Buffers, and King IV Sustainability
- Location Profiles by Sector (Heavy Manufacturing, Retail Store, Professional Service, Warehousing Hub)
- Home-Based Businesses & Municipal Regulations
- Informal Sector & Spaza Siting Dynamics
- Physical vs E-Commerce Storefronts, Dark Kitchens, and Omni-Channel Collection Hubs
- Quantitative Multi-Criteria Weighted Scoring Matrices
- Commercial Lease Terms, Expansion Potential, and Community Social License to Operate
- Business Relocation Triggers, Moving Costs, and Master Location Selection Decision

Compliant with:
- 6-pillar contract
- Zero diagram leaks
- Dynamic seed entropy
- File size < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_business_studies.term_3.business_location_common import (
    LOCATION_VENTURES,
    build_location_weighting_matrix_svg,
    build_retail_vs_manufacturing_tree_svg,
    build_spatial_location_catchment_svg,
    make_6pillar_question,
)


def _b26_local_property_rates_taxes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    effects = [
        ("Commercial property rates, refuse collection levies, and water/electricity tariffs vary significantly between different local municipalities", True),
        ("Municipal rates are identical down to the cent across every town and city in South Africa", False),
        ("Commercial businesses are completely exempt from paying any local municipal rates or utility charges", False),
        ("Municipal rates must be paid using foreign currency notes deposited at international airports", False),
    ]
    correct = [e[0] for e in effects if e[1]][0]
    opts = rng.sample([e[0] for e in effects], 4)

    prompt = (
        f"In comparing potential operating sites for {v['name']}, financial officers inspect municipal valuation rolls. "
        "How do local government property rates and municipal utility tariffs impact long-term business location selection?"
    )
    explanation = (
        "Municipalities set their own property rates, refuse collection levies, and commercial electricity/water tariffs; "
        "locating in a municipality with exorbitant rates or inefficient service delivery substantially inflates recurring fixed overheads."
    )
    svg = build_location_weighting_matrix_svg(82, 70, "Municipal Rates & Taxes", seed=seed)
    hints = [
        "Notice that different municipalities charge different property rates and electricity tariffs.",
        "Consider recurring fixed costs paid to the local council every month.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="26_local_property_rates_taxes",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["municipal_property_rates", "local_tax_variance"],
    )


def _b27_crime_risk_assessment_location(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    risks = [
        ("High crime zones endanger employee physical safety, deter evening walk-in customers, and risk armed delivery hijackings", True),
        ("Operating in high-crime nodes causes customer sales revenue to double automatically", False),
        ("Criminal syndicates provide free security patrols and alarm installations to all newly opened retail stores", False),
        ("Crime has zero impact on employee attendance, late shifts, or commercial delivery trucks", False),
    ]
    correct = [r[0] for r in risks if r[1]][0]
    opts = rng.sample([r[0] for r in risks], 4)

    prompt = (
        f"The risk management team for {v['name']} conducts a security audit across candidate sites in {v['location']}. "
        "How does a high local crime rate directly degrade the commercial viability of a prospective business location?"
    )
    explanation = (
        "High crime creates dangerous conditions for staff commuting on early or late shifts, frightens away retail shoppers, "
        "increases inventory shrinkage from burglaries, and threatens logistics fleets with armed hijackings."
    )
    svg = build_location_weighting_matrix_svg(65, 84, "Crime Risk Assessment", seed=seed)
    hints = [
        "Think of safety risks to employees, customers, and delivery vans.",
        "Consider how crime frightens customers from visiting stores in the evening.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="27_crime_risk_assessment_location",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["crime_risk_assessment", "security_deterrent_footfall"],
    )


def _b28_crime_overhead_security_insurance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    consequences = [
        ("Substantial capital diverted into armed response guards, electric fencing, CCTV networks, and escalating commercial insurance premiums", True),
        ("An outright refund of all past company operational expenses paid by private security firms", False),
        ("A complete reduction of all insurance risk premiums to zero Rands per year", False),
        ("The elimination of all physical property maintenance costs across the factory premises", False),
    ]
    correct = [c[0] for c in consequences if c[1]][0]
    opts = rng.sample([c[0] for c in consequences], 4)

    prompt = (
        f"Financial controllers at {v['name']} calculate the cost of operating in a high-crime precinct. "
        "What ongoing overhead expenditure does establishing a business in a crime-vulnerable area impose on the firm's cost structure?"
    )
    explanation = (
        "Operating in crime-vulnerable locations forces enterprises to spend heavily on perimeter security, rapid armed response, "
        "CCTV systems, access control, and exorbitant insurance premiums, eroding net profit margins."
    )
    svg = build_location_weighting_matrix_svg(60, 85, "Security & Insurance Overhead", seed=seed)
    hints = [
        "Think of guards, razor wire, CCTV, alarm response, and high insurance premiums.",
        "These security costs directly reduce net profits.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="28_crime_overhead_security_insurance",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["security_overhead_inflation", "insurance_risk_premiums"],
    )


def _b29_economic_factors_rental_property_prices(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    tradeoffs = [
        ("Prime central business districts (CBDs) offer massive footfall but charge exorbitant rents, while outer industrial parks provide cheap space with lower walk-in footfall", True),
        ("Rental prices per square metre are legally capped at R5 per month everywhere in South Africa", False),
        ("Heavy manufacturing steel mills must always lease the most expensive luxury penthouse suites in the city center", False),
        ("Outer suburban industrial parks are strictly forbidden from having any road or electricity connections", False),
    ]
    correct = [t[0] for t in tradeoffs if t[1]][0]
    opts = rng.sample([t[0] for t in tradeoffs], 4)

    prompt = (
        f"{v['owner']} evaluates property lease rates across {v['location']}. "
        "What is the commercial trade-off between leasing prime central city real estate versus establishing in outer industrial parks?"
    )
    explanation = (
        "Prime CBD and mall locations command high rental rates per square metre, justified only if high retail sales volume covers the rent; "
        "manufacturing and logistics operations require large floor areas and locate in outer industrial parks where land and rent are vastly cheaper."
    )
    svg = build_retail_vs_manufacturing_tree_svg(v['sector'], "Rental Economics", seed=seed)
    hints = [
        "CBD retail = high footfall, high rent.",
        "Outer industrial park = low rent, large floor space, lower footfall.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="29_economic_factors_rental_property_prices",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["rental_cost_tradeoffs", "cbd_vs_industrial_rent"],
    )


def _b30_economic_factors_local_purchasing_power(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    rules = [
        ("Siting luxury or high-end specialty stores in affluent catchment areas with high disposable income, while discount bulk retail suits mass-market nodes", True),
        ("Siting ultra-luxury yacht showrooms exclusively in impoverished drought-stricken rural villages", False),
        ("Assuming that every household across all South African neighbourhoods possesses identical disposable spending power", False),
        ("Forcing all local citizens to spend 100% of their monthly income in the nearest retail clothing store", False),
    ]
    correct = [r[0] for r in rules if r[1]][0]
    opts = rng.sample([r[0] for r in rules], 4)

    prompt = (
        f"In matching product price points to catchment demographics for {v['name']}, marketers analyze local wealth levels. "
        "How must an entrepreneur align a business's product price positioning with the purchasing power of the surrounding location?"
    )
    explanation = (
        "A business must align its target market: premium luxury items require high-income residential catchments with discretionary spending power, "
        "whereas mass-market or budget discounters thrive in densely populated, price-sensitive working-class communities."
    )
    svg = build_spatial_location_catchment_svg("Retail Demographic", "Purchasing Power Fit", seed=seed)
    hints = [
        "Match the price of your product to the income of the local residents.",
        "Luxury products need wealthy catchments; budget goods need high volume in working-class areas.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="30_economic_factors_local_purchasing_power",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["purchasing_power_alignment", "catchment_affluence_matching"],
    )


def _b31_geographical_topography_gradient(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    advantages = [
        ("Level, flat ground drastically lowers earthmoving and foundation engineering costs, providing safe yard maneuvering for articulated freight trucks", True),
        ("Steep 60-degree rocky mountain cliffs provide the ideal natural foundation for heavy vibrating steel forging mills", False),
        ("Building a factory on shifting, muddy sand dunes prevents machinery from wearing out", False),
        ("Topographical slopes have zero impact on building excavation, drainage, or structural construction costs", False),
    ]
    correct = [a[0] for a in advantages if a[1]][0]
    opts = rng.sample([a[0] for a in advantages], 4)

    prompt = (
        f"Structural engineers inspecting building plots for {v['name']} analyze topographic survey contours. "
        "What geographical advantage does level, flat terrain offer for industrial manufacturing and warehousing facilities?"
    )
    explanation = (
        "Flat terrain eliminates costly cut-and-fill earthmoving, provides stable foundations for heavy vibrating machinery, "
        "and ensures safe turning radii and level loading docks for 30-ton interlink logistics trucks."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Manufacturing", "Topography & Gradient", seed=seed)
    hints = [
        "Think of moving earth on a steep hillside versus building on flat ground.",
        "Articulated freight trucks need flat yards to maneuver and dock safely.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="31_geographical_topography_gradient",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["topography_gradient_engineering", "flat_terrain_logistics"],
    )


def _b32_geographical_drainage_flood_risk(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    necessities = [
        ("Checking historical 50-year and 100-year flood lines to ensure warehouses and electrical substations will not be submerged during seasonal deluges", True),
        ("Building valuable finished-goods warehouses directly in dried-up riverbeds during flash flood seasons", False),
        ("Assuming that commercial flood insurance covers 100% of drowned inventory without any deductibles or proof of loss", False),
        ("Locating electronic servers inside natural swamp depressions to keep server circuits moist", False),
    ]
    correct = [n[0] for n in necessities if n[1]][0]
    opts = rng.sample([n[0] for n in necessities], 4)

    prompt = (
        f"Following severe seasonal storm damage in KwaZulu-Natal and the Eastern Cape, {v['owner']} evaluates hydrology data. "
        "Why must an enterprise verify soil drainage and flood-line demarcation before purchasing or leasing low-lying commercial property?"
    )
    explanation = (
        "Locating within historical flood lines risks catastrophic stock destruction, submerged electrical equipment, structural wall collapse, "
        "and sky-high insurance excesses or outright refusal of commercial flood insurance coverage."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Warehousing", "Flood Line Hydrology", seed=seed)
    hints = [
        "Consider flash floods in low-lying river areas.",
        "Think of destroyed inventory, drowned machinery, and uninsurable flood zones.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="32_geographical_drainage_flood_risk",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["flood_line_risk_assessment", "hydrology_drainage_siting"],
    )


def _b33_environmental_factors_pollution_controls(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    mandates = [
        ("Adhering to municipal air emissions standards, noise thresholds, and mandatory buffer distances from residential suburbs and schools", True),
        ("Discharging noxious sulfur gas directly into hospital ventilation air conditioning intakes", False),
        ("Operating high-decibel industrial metal shredders next to a maternity ward at 02:00 AM", False),
        ("Claiming that environmental pollution laws only apply to foreign multinational shipping tankers", False),
    ]
    correct = [m[0] for m in mandates if m[1]][0]
    opts = rng.sample([m[0] for m in mandates], 4)

    prompt = (
        f"In applying for environmental authorization for {v['name']}, compliance officers review atmospheric standards. "
        "What environmental pollution controls govern the location of chemical and heavy industrial factories?"
    )
    explanation = (
        "Environmental legislation (Air Quality Act, NEMA) mandates that polluting, dusty, or noisy manufacturing enterprises "
        "locate in designated heavy industrial zones downwind from residential settlements, maintaining strict emission filtration and noise buffers."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Heavy Industrial", "Pollution Controls", seed=seed)
    hints = [
        "Air and noise pollution laws prevent polluting factories from operating near homes.",
        "Industrial zoning requires smoke stacks and noisy machinery to be isolated in heavy industrial areas.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="33_environmental_factors_pollution_controls",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["environmental_pollution_controls", "air_quality_buffer_zones"],
    )


def _b34_environmental_stewardship_king_iv(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    principles = [
        ("Acting as a responsible corporate citizen by preserving surrounding natural wetlands, conserving groundwater, and minimising carbon emissions", True),
        ("Dumping toxic battery acid into public community boreholes to reduce hazardous waste disposal invoices", False),
        ("Clearing protected indigenous forest reserves without environmental permits to build private executive helipads", False),
        ("Ignoring all community complaints regarding chemical groundwater contamination", False),
    ]
    correct = [p[0] for p in principles if p[1]][0]
    opts = rng.sample([p[0] for p in principles], 4)

    prompt = (
        f"The board of directors at {v['name']} adheres to King IV governance guidelines during site development. "
        "How does King IV environmental stewardship guide an ethical business when developing commercial premises?"
    )
    explanation = (
        "King IV governance requires enterprises to operate as ethical corporate citizens, conducting thorough environmental impact assessments (EIAs), "
        "preserving local biodiversity, protecting groundwater resources, and incorporating sustainable green building principles."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Corporate Governance", "King IV Stewardship", seed=seed)
    hints = [
        "King IV stresses triple bottom line: People, Planet, Profit.",
        "Responsible citizenship means protecting wetlands, conserving water, and reducing emissions.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="34_environmental_stewardship_king_iv",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["king_iv_environmental_stewardship", "sustainable_site_governance"],
    )


def _b35_location_manufacturing_plant_requirements(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    profiles = [
        ("Zoned industrial land, heavy three-phase power, rail/highway freight access, large floor area, and municipal effluent drainage", True),
        ("A tiny display booth in a boutique shopping mall corridor with zero delivery loading docks", False),
        ("A residential high-rise penthouse apartment overlooking a scenic public beach", False),
        ("An unpaved mountain footpath inaccessible to vehicles or trucks", False),
    ]
    correct = [p[0] for p in profiles if p[1]][0]
    opts = rng.sample([p[0] for p in profiles], 4)

    prompt = (
        f"Industrial engineers drafting specifications for {v['name']} compile site requirements for heavy manufacturing. "
        "Which composite profile identifies the essential location criteria for a heavy manufacturing plant?"
    )
    explanation = (
        "Heavy manufacturing demands industrial zoning, robust multi-megawatt three-phase electricity, arterial road and rail links, "
        "expansive horizontal floor space for assembly machinery, and licensed industrial effluent and waste treatment capacity."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Manufacturing", "Heavy Plant Profile", seed=seed)
    hints = [
        "Consider power, road/rail, floor space, waste drainage, and industrial zoning.",
        "Heavy machinery cannot run on household single-phase power in a shopping mall.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="35_location_manufacturing_plant_requirements",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["manufacturing_location_profile", "heavy_industrial_prerequisites"],
    )


def _b36_location_retail_store_requirements(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    profiles = [
        ("Dense pedestrian footfall, prime street-level display windows, customer parking, safe surroundings, and proximity to complementary retail", True),
        ("A remote desert warehouse located 500 kilometres away from all public roads and towns", False),
        ("An underground sewage pump chamber inaccessible to the public", False),
        ("A restricted military airfield runway prohibited to civilian shoppers", False),
    ]
    correct = [p[0] for p in profiles if p[1]][0]
    opts = rng.sample([p[0] for p in profiles], 4)

    prompt = (
        f"Retail strategists at {v['name']} evaluate candidate shopfronts across shopping centers in {v['location']}. "
        "Which location criteria are essential for the commercial success of a consumer retail clothing or grocery store?"
    )
    explanation = (
        "Consumer retail stores depend entirely on customer foot traffic, high-visibility display frontage, secure customer parking, "
        "safe brightly-lit pedestrian access, and clustering with complementary retail merchants."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Retail Store", "Retail Store Profile", seed=seed)
    hints = [
        "Retail stores need walk-in customers.",
        "Think of display windows, foot traffic, parking, safety, and shopping centers.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="36_location_retail_store_requirements",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["retail_location_profile", "pedestrian_footfall_prerequisites"],
    )


def _b37_location_service_consulting_office(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    profiles = [
        ("Prestige commercial business address, dedicated client parking, high-speed fibre internet, professional meeting rooms, and quiet ambiance", True),
        ("A noisy scrap metal crushing junkyard with no internet connection or meeting rooms", False),
        ("A fishing boat cabin permanently anchored 20 nautical miles out at sea", False),
        ("A busy meat abattoir slaughterhouse with high levels of industrial odor and noise", False),
    ]
    correct = [p[0] for p in profiles if p[1]][0]
    opts = rng.sample([p[0] for p in profiles], 4)

    prompt = (
        f"Partners at {v['name']} select a location for professional legal and financial advisory services. "
        "Which location profile is most appropriate for a prestigious professional consulting firm?"
    )
    explanation = (
        "Professional service firms (lawyers, auditors, architects) require prestigious, tranquil commercial office parks with easy client access, "
        "dedicated visitor parking, state-of-the-art telecommunications fibre, and sophisticated conference facilities."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Service Office", "Consulting Office Profile", seed=seed)
    hints = [
        "Professional consulting needs an impressive, quiet, professional space to host clients.",
        "Think of Sandton, Century City, or Umhlanga office parks with fibre and visitor parking.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="37_location_service_consulting_office",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["service_firm_location_profile", "prestige_office_criteria"],
    )


def _b38_location_warehousing_logistics_hub(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    profiles = [
        ("Direct access to national highway interchanges, expansive turning yards for interlink trucks, high vertical roof clearance, and 24/7 security", True),
        ("A narrow pedestrian alleyway in a historic village where trucks are legally prohibited", False),
        ("A multi-story building with 1.8-metre ceilings and zero loading bays or freight elevators", False),
        ("A rocky island accessible only by rowboat during low tide", False),
    ]
    correct = [p[0] for p in profiles if p[1]][0]
    opts = rng.sample([p[0] for p in profiles], 4)

    prompt = (
        f"Freight planners for {v['name']} evaluate regional distribution center properties. "
        "Which features are paramount when selecting a location for a regional freight warehousing and logistics hub?"
    )
    explanation = (
        "Logistics hubs require immediate proximity to national highway interchanges, wide turning radii for 22-metre interlink trucks, "
        "dock levellers, high vertical eaves clearance for pallet racking, and round-the-clock gated security."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Warehousing", "Logistics Hub Profile", seed=seed)
    hints = [
        "Think of large distribution warehouses near highway interchanges.",
        "Interlink trucks need wide turning circles, loading docks, and 24/7 security.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="38_location_warehousing_logistics_hub",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["logistics_hub_profile", "freight_warehousing_criteria"],
    )


def _b39_location_home_based_business_regulations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    rules = [
        ("Complying with municipal home occupation bylaws: obtaining consent-use permits, avoiding neighbour disturbance, and limiting on-street parking", True),
        ("Operating an uninspected commercial chemical incinerator in a residential suburban back garden", False),
        ("Holding noisy midnight rock concerts seven nights a week in a residential townhouse complex", False),
        ("Assuming that operating from home gives an entrepreneur complete immunity from all national tax laws", False),
    ]
    correct = [r[0] for r in rules if r[1]][0]
    opts = rng.sample([r[0] for r in rules], 4)

    prompt = (
        f"An aspiring entrepreneur launching an artisanal micro-venture considers starting from home in {v['location']}. "
        "What legal and municipal regulations govern establishing a home-based business in a residential area?"
    )
    explanation = (
        "Operating from home requires compliance with municipal 'home occupation' bylaws, which typically mandate town planning consent-use, "
        "restrictions on signage, limits on employee numbers on-site, and rules against noise, fumes, or parking congestion that disturb neighbours."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Micro Enterprise", "Home-Based Regulations", seed=seed)
    hints = [
        "Home businesses must not disturb the residential peace of neighbors.",
        "Look for municipal consent-use permits, noise controls, and parking bylaws.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="39_location_home_based_business_regulations",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["home_based_business_bylaws", "consent_use_regulations"],
    )


def _b40_location_spaza_informal_trading_sites(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    factors = [
        ("High local foot traffic along residential walking routes to taxi ranks, embedded community trust, and security against nocturnal burglary", True),
        ("Locating 30 kilometres away from all human settlements on an unpaved mountain peak", False),
        ("Selling exclusively to foreign international airline pilots flying overhead", False),
        ("Operating only during dense nocturnal darkness with no exterior lighting or signage", False),
    ]
    correct = [f[0] for f in factors if f[1]][0]
    opts = rng.sample([f[0] for f in factors], 4)

    prompt = (
        f"In South African township economies, spaza shops and informal food stalls serve vital community needs. "
        "What location factors are most critical for the commercial success and security of an informal township spaza shop?"
    )
    explanation = (
        "Spaza shops succeed by locating along active commuter walking paths leading to taxi ranks and schools, offering daily convenience, "
        "maintaining strong community relationships for social protection, and installing robust physical security against theft."
    )
    svg = build_spatial_location_catchment_svg("Informal Retail", "Township Commuter Route", seed=seed)
    hints = [
        "Think of township spaza shops: daily bread, milk, and airtime.",
        "Commuter walking routes to taxi ranks and community trust are vital.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="40_location_spaza_informal_trading_sites",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["spaza_shop_location_factors", "informal_township_commerce"],
    )


def _b41_physical_vs_online_presence_comparison(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    comparisons = [
        ("Physical storefronts offer tactile product inspection and instant gratification at high fixed rental cost, while online stores operate with low overhead but require delivery logistics", True),
        ("Physical storefronts never pay any rent or utilities, whereas online stores pay R1 million per day to municipal councils", False),
        ("Online shopping is strictly illegal under South African commercial retail law", False),
        ("Physical storefronts can instantly serve 500 million international shoppers simultaneously with zero staff", False),
    ]
    correct = [c[0] for c in comparisons if c[1]][0]
    opts = rng.sample([c[0] for c in comparisons], 4)

    prompt = (
        f"In deciding between a brick-and-mortar storefront and an e-commerce platform for {v['name']}, {v['owner']} evaluates trade-offs. "
        "Which statement accurately compares physical retail locations with online e-commerce operations?"
    )
    explanation = (
        "Physical retail provides face-to-face service, immediate product touch, and instant possession but incurs heavy rent, fitment, and staffing costs; "
        "online retail drastically lowers rental overhead and broadens geographic reach but depends on reliable courier delivery and digital marketing."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Omni-Channel", "Physical vs E-Commerce", seed=seed)
    hints = [
        "Physical = customer can touch and take home immediately, but high rent.",
        "Online = low rent and nationwide reach, but requires courier delivery and digital marketing.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="41_physical_vs_online_presence_comparison",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["physical_vs_online_retail", "brick_and_mortar_vs_ecommerce"],
    )


def _b42_e_commerce_dark_kitchen_warehousing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    features = [
        ("Locating delivery-only food preparation facilities in cheap light-industrial parks with easy arterial road access for scooter couriers, saving on prime retail rent", True),
        ("Building a luxury restaurant dining room with crystal chandeliers on an offshore oil drilling rig", False),
        ("Cooking food in abandoned underground mine shafts without clean water or electricity", False),
        ("Forbidding all courier drivers from delivering meals to residential customers", False),
    ]
    correct = [f[0] for f in features if f[1]][0]
    opts = rng.sample([f[0] for f in features], 4)

    prompt = (
        f"A modern food delivery business near {v['location']} adopts a 'dark kitchen' (cloud kitchen) model. "
        "What defines the location strategy of a dark kitchen or delivery-only fulfillment hub?"
    )
    explanation = (
        "Dark kitchens eliminate customer dining areas, locating in low-rent light-industrial or suburban zones with excellent road access; "
        "this drastically cuts rental overhead while positioning food preparation close to dense residential delivery radiuses for motorcycle couriers."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Food Delivery", "Dark Kitchen Location", seed=seed)
    hints = [
        "Dark kitchen = delivery-only restaurant with no dine-in seating.",
        "Can locate in low-rent industrial areas while delivery bikes reach customers quickly.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="42_e_commerce_dark_kitchen_warehousing",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["dark_kitchen_strategy", "delivery_only_siting"],
    )


def _b43_omni_channel_click_and_collect_hubs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    benefits = [
        ("Placing automated pickup lockers at accessible transit nodes (petrol stations, shopping malls, train stations) where consumers naturally commute", True),
        ("Placing pickup lockers at the bottom of deep ocean trenches accessible only by submarines", False),
        ("Charging customers a R10,000 penalty fee every time they collect an online parcel", False),
        ("Locking parcels inside private bank safes that can only be opened once every leap year", False),
    ]
    correct = [b[0] for b in benefits if b[1]][0]
    opts = rng.sample([b[0] for b in benefits], 4)

    prompt = (
        f"Retailers expanding omni-channel services in {v['location']} deploy smart pickup lockers. "
        "What location strategy ensures that 'click-and-collect' parcel lockers deliver maximum convenience to online shoppers?"
    )
    explanation = (
        "Click-and-collect lockers succeed by locating at high-frequency, safe commuter transit points (24/7 service stations, "
        "neighbourhood convenience centers, commuter train stations), allowing shoppers to retrieve parcels effortlessly during daily routines."
    )
    svg = build_spatial_location_catchment_svg("Omni-Channel", "Click & Collect Locker Hub", seed=seed)
    hints = [
        "Think of smart parcel lockers at petrol stations or supermarket entrances.",
        "Commuters pick up packages on their way home from work.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="43_omni_channel_click_and_collect_hubs",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["click_and_collect_siting", "omni_channel_transit_convenience"],
    )


def _b44_location_multi_criteria_matrix_scoring(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    processes = [
        ("Assigning percentage weights to key location factors, rating each candidate site from 1 to 5, and calculating total weighted scores to choose the best site", True),
        ("Choosing a factory site based solely on which landlord offers the best free box of chocolates", False),
        ("Closing eyes and pointing a finger randomly at a wall map of South Africa", False),
        ("Selecting the candidate site that received the lowest rating across every operational category", False),
    ]
    correct = [p[0] for p in processes if p[1]][0]
    opts = rng.sample([p[0] for p in processes], 4)

    prompt = (
        f"Management at {v['name']} must choose between three competing commercial sites. "
        "How is a quantitative multi-criteria weighted location scoring matrix used to make an objective location decision?"
    )
    explanation = (
        "A weighted factor matrix assigns percentage weights to critical determinants (e.g., transport 25%, labour 20%, utilities 20%, rent 20%, market 15%), "
        "scores each candidate site, and computes a total weighted score, removing emotional bias from the decision."
    )
    svg = build_location_weighting_matrix_svg(88, 74, "Weighted Decision Matrix", seed=seed)
    hints = [
        "A weighted scoring matrix assigns percentage importance to factors, rates candidate sites, and calculates total scores.",
        "This ensures an objective, evidence-based site decision.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="44_location_multi_criteria_matrix_scoring",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["weighted_scoring_matrix", "multi_criteria_location_decision"],
    )


def _b45_location_lease_negotiation_terms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    terms = [
        ("Negotiating annual rental escalation percentages (e.g., 6% vs 10%), tenant installation allowances, renewal options, and clear maintenance obligations", True),
        ("Agreeing to pay a 100% rental increase every month without written objection", False),
        ("Signing a contract that allows the landlord to confiscate all factory machinery at will without notice", False),
        ("Refusing to read the lease contract before handing over R5 million in unrecorded cash", False),
    ]
    correct = [t[0] for t in terms if t[1]][0]
    opts = rng.sample([t[0] for t in terms], 4)

    prompt = (
        f"Attorneys representing {v['name']} finalize a commercial lease agreement for operating premises in {v['location']}. "
        "Which critical contractual terms must an entrepreneur negotiate carefully before signing a commercial property lease?"
    )
    explanation = (
        "Prudent entrepreneurs negotiate the lease duration, annual rental escalation rates (capping increases near inflation), "
        "tenant installation (TI) fitment allowances, maintenance obligations, subletting rights, and guaranteed renewal options."
    )
    svg = build_location_weighting_matrix_svg(80, 72, "Commercial Lease Terms", seed=seed)
    hints = [
        "Look at annual rental escalation rates, tenant fitment allowances, and lease renewal options.",
        "Unfavorable escalation clauses (e.g. 10% compounding) can make rent unaffordable over 5 years.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="45_location_lease_negotiation_terms",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["commercial_lease_negotiation", "rental_escalation_clauses"],
    )


def _b46_location_future_expansion_potential(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    reasons = [
        ("Ensures the site has adjacent vacant land or modular building layout to accommodate sales growth without requiring disruptive, expensive factory relocation", True),
        ("Guarantees that the business will be forced to shut down immediately whenever sales volume increases", False),
        ("Prevents the enterprise from ever hiring additional staff members", False),
        ("Requires the company to purchase adjacent land solely to build private swimming pools for customers", False),
    ]
    correct = [r[0] for r in reasons if r[1]][0]
    opts = rng.sample([r[0] for r in reasons], 4)

    prompt = (
        f"Managing director {v['owner']} at {v['name']} insists on selecting a site with spare adjoining land. "
        "Why is future expansion potential a critical consideration when evaluating long-term business location?"
    )
    explanation = (
        "Successful businesses outgrow initial floor capacity; choosing a site with adjoining land or expansion options allows "
        "adding warehouse bays or production lines on-site, avoiding the massive cost, downtime, and customer disruption of relocation."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Manufacturing", "Future Expansion Space", seed=seed)
    hints = [
        "What happens when sales double and the factory runs out of space?",
        "Having adjoining land allows expanding without moving the entire factory.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="46_location_future_expansion_potential",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["future_expansion_capacity", "site_scalability_planning"],
    )


def _b47_community_relations_social_license(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    actions = [
        ("Consulting local community forums, pledging local job hiring, supporting community projects, and maintaining transparent communications", True),
        ("Ignoring local community leadership and hiring 100% of workers exclusively from distant foreign countries", False),
        ("Erecting electrified perimeter razor wire and forbidding local residents from walking on municipal public pavements", False),
        ("Dumping toxic industrial wastewater directly onto communal vegetable gardens", False),
    ]
    correct = [a[0] for a in actions if a[1]][0]
    opts = rng.sample([a[0] for a in actions], 4)

    prompt = (
        f"To operate peacefully in {v['location']}, leadership at {v['name']} seeks to earn a 'social license to operate'. "
        "How does a newly established business build constructive community relations and secure community acceptance in its location?"
    )
    explanation = (
        "Earning a social license to operate requires engaging community stakeholders, prioritizing local employment and skills development, "
        "sourcing from local suppliers, and practicing transparent corporate social responsibility to avoid hostility or protest blockades."
    )
    svg = build_spatial_location_catchment_svg("Community Relations", "Social License Hub", seed=seed)
    hints = [
        "Social license to operate = community acceptance and trust.",
        "Think of hiring local workers, engaging community forums, and supporting local schools.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="47_community_relations_social_license",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["social_license_to_operate", "community_stakeholder_engagement"],
    )


def _b48_relocation_decision_triggers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    triggers = [
        ("Exorbitant rent hikes, rising regional crime rates, outgrowing physical warehouse capacity, or shifting customer demographics", True),
        ("The factory receptionist deciding to change the color of their office notebook", False),
        ("A single day of mild cloudy weather during the winter season", False),
        ("The company purchasing a brand new box of paper coffee cups for the staff kitchen", False),
    ]
    correct = [t[0] for t in triggers if t[1]][0]
    opts = rng.sample([t[0] for t in triggers], 4)

    prompt = (
        f"Executives at {v['name']} review whether their current facility in {v['location']} remains commercially sustainable. "
        "Which factors represent authentic strategic triggers that force a business to relocate to a new operating location?"
    )
    explanation = (
        "Businesses relocate when push factors make current sites unviable: excessive rental increases, severe crime, infrastructural decay "
        "(persistent water/power cuts), traffic congestion, outgrowing floor capacity, or customers moving to other commercial hubs."
    )
    svg = build_location_weighting_matrix_svg(58, 88, "Relocation Triggers", seed=seed)
    hints = [
        "Relocation triggers are major push factors making the current site unviable.",
        "Think of high rents, crime, outgrowing space, or customers moving away.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="48_relocation_decision_triggers",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["relocation_push_factors", "site_obsolescence_triggers"],
    )


def _b49_relocation_costs_and_disruptions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    disruptions = [
        ("Dismantling/reinstalling heavy machinery, weeks of lost production revenue, lease termination penalties, and customer attrition during transit", True),
        ("An automatic cash grant from national commercial banks paying 100% of all moving expenses", False),
        ("A sudden doubling of factory production output while machinery is being transported on the highway", False),
        ("The elimination of all company administrative duties during the moving period", False),
    ]
    correct = [d[0] for d in disruptions if d[1]][0]
    opts = rng.sample([d[0] for d in disruptions], 4)

    prompt = (
        f"Before finalizing a move for {v['name']}, financial directors calculate relocation expenses. "
        "What major costs and operational disruptions must an enterprise anticipate when executing a commercial relocation?"
    )
    explanation = (
        "Relocation involves substantial costs: physical moving of equipment, machine calibration, lease break penalties, new fitment expenses, "
        "production downtime, employee resignations due to longer commutes, and potential loss of loyal walk-in customers."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Logistics", "Relocation Costs & Downtime", seed=seed)
    hints = [
        "Relocation is expensive and disruptive: production halts, machines must be moved and recalibrated.",
        "Staff may quit if the commute is too long, and customers may go elsewhere.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="49_relocation_costs_and_disruptions",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["relocation_downtime_costs", "operational_disruption_moving"],
    )


def _b50_master_location_selection_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    decisions = [
        ("Select the Industrial Park site: highest weighted score, zoned for manufacturing, stable 3-phase power, highway transit, and affordable rent", True),
        ("Select the prime luxury shopping mall boutique space for the heavy steel fabrication mill", False),
        ("Select an unzoned residential suburban garden plot without consulting neighbours or the municipality", False),
        ("Abandon the enterprise entirely because finding a business location is mathematically impossible", False),
    ]
    correct = [d[0] for d in decisions if d[1]][0]
    opts = rng.sample([d[0] for d in decisions], 4)

    prompt = (
        f"Master Location Case for {v['name']}: {v['activity']}. Candidate Site A (Industrial Park) scores 88% on weighted criteria with 3-phase power, "
        "freeway access, and industrial zoning. Candidate Site B (CBD Mall) scores 54% due to exorbitant rent and restrictive noise bans. "
        "Which evidence-based location decision should management finalize?"
    )
    explanation = (
        "Based on objective multi-criteria evaluation, the Industrial Park site is the optimal location: it fulfills all technical requirements "
        "(three-phase electricity, zoning, freight access) while keeping rental costs commercially sustainable for manufacturing operations."
    )
    svg = build_location_weighting_matrix_svg(88, 54, "Master Location Selection", seed=seed)
    hints = [
        "Review the evidence: Site A scores 88% with three-phase power, freeway access, and zoning.",
        "Site B is a shopping mall with noise bans and high rent, completely inappropriate for manufacturing.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="50_master_location_selection_case",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["master_location_selection", "evidence_based_site_decision"],
    )


# ---------------------------------------------------------------------------
# Registry of Builders 26 to 50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_local_property_rates_taxes": _b26_local_property_rates_taxes,
    "27_crime_risk_assessment_location": _b27_crime_risk_assessment_location,
    "28_crime_overhead_security_insurance": _b28_crime_overhead_security_insurance,
    "29_economic_factors_rental_property_prices": _b29_economic_factors_rental_property_prices,
    "30_economic_factors_local_purchasing_power": _b30_economic_factors_local_purchasing_power,
    "31_geographical_topography_gradient": _b31_geographical_topography_gradient,
    "32_geographical_drainage_flood_risk": _b32_geographical_drainage_flood_risk,
    "33_environmental_factors_pollution_controls": _b33_environmental_factors_pollution_controls,
    "34_environmental_stewardship_king_iv": _b34_environmental_stewardship_king_iv,
    "35_location_manufacturing_plant_requirements": _b35_location_manufacturing_plant_requirements,
    "36_location_retail_store_requirements": _b36_location_retail_store_requirements,
    "37_location_service_consulting_office": _b37_location_service_consulting_office,
    "38_location_warehousing_logistics_hub": _b38_location_warehousing_logistics_hub,
    "39_location_home_based_business_regulations": _b39_location_home_based_business_regulations,
    "40_location_spaza_informal_trading_sites": _b40_location_spaza_informal_trading_sites,
    "41_physical_vs_online_presence_comparison": _b41_physical_vs_online_presence_comparison,
    "42_e_commerce_dark_kitchen_warehousing": _b42_e_commerce_dark_kitchen_warehousing,
    "43_omni_channel_click_and_collect_hubs": _b43_omni_channel_click_and_collect_hubs,
    "44_location_multi_criteria_matrix_scoring": _b44_location_multi_criteria_matrix_scoring,
    "45_location_lease_negotiation_terms": _b45_location_lease_negotiation_terms,
    "46_location_future_expansion_potential": _b46_location_future_expansion_potential,
    "47_community_relations_social_license": _b47_community_relations_social_license,
    "48_relocation_decision_triggers": _b48_relocation_decision_triggers,
    "49_relocation_costs_and_disruptions": _b49_relocation_costs_and_disruptions,
    "50_master_location_selection_case": _b50_master_location_selection_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

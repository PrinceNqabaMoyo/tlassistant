"""Grade 10 Business Studies Term 2/3 Topic 10: Business Location Decisions.
Archetype Builders 01 to 25.

Focus areas:
- Strategic Importance of Business Location & Fixed Cost Commitments
- Proximity to Raw Materials (Heavy, Bulky, Weight-Losing, and Perishable Inputs)
- Transport Infrastructure (National Roads, Freight Rail, Deepwater Harbours, Worker Transit)
- Municipal Infrastructure (Reliable 3-Phase Power, Water, Telecommunications Fibre, Waste Treatment)
- Labour Market Dynamics (Skilled Artisans vs General Labour, Regional Wage Differentials)
- Zoning Bylaws, Industrial Demarcation, and OHSA Safety Buffers
- Customer Market Proximity, Catchment Density, and Footfall Visibility
- Anchor Tenant Clustering and Agglomeration vs Market Saturation
- Climatic Suitability and Cold-Storage Costs
- Government Incentives, Special Economic Zones (SEZs), and Tax Allowances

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


def _b01_importance_strategic_location(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    reasons = [
        ("Location directly determines customer footfall, operational transport expenses, access to skilled labour, and long-term commercial survival", True),
        ("Location has zero influence on customer sales or operating expenditure because all businesses are identical", False),
        ("A poor physical location can be completely fixed overnight without spending any money", False),
        ("Location only matters to international embassies and has zero relevance for private commercial firms", False),
    ]
    correct = [r[0] for r in reasons if r[1]][0]
    opts = rng.sample([r[0] for r in reasons], 4)

    prompt = (
        f"Entrepreneur {v['owner']} at {v['name']} in {v['location']} evaluates prospective operating premises. "
        "Why is selecting an appropriate business location considered one of the most critical strategic decisions an entrepreneur must make?"
    )
    explanation = (
        "Location fundamentally dictates accessibility to target consumers, convenience, distribution costs, raw material delivery times, "
        "talent availability, and overall overhead costs, directly impacting business viability and survival."
    )
    svg = build_location_weighting_matrix_svg(85, 68, "Strategic Location Importance", seed=seed)
    hints = [
        "Consider what happens to customer visits and transport bills if a business chooses a poor site.",
        "Reflect on long-term operational survival and accessibility.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="01_importance_strategic_location",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["location_strategic_importance", "viability_determinant_location"],
    )


def _b02_location_fixed_cost_implications(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    implications = [
        ("Long-term commercial lease agreements and specialized building installations lock in massive fixed costs that are difficult and expensive to reverse", True),
        ("Commercial leases can be cancelled at any second without paying any contractual penalties or rent", False),
        ("Moving heavy manufacturing machinery between provinces costs zero Rands and takes two minutes", False),
        ("Rental rates are legally identical across all commercial shopping malls and rural farming villages", False),
    ]
    correct = [i[0] for i in implications if i[1]][0]
    opts = rng.sample([i[0] for i in implications], 4)

    prompt = (
        f"In reviewing lease commitments for {v['name']}, the financial director analyzes financial risk. "
        "What major fixed-cost financial implication makes an incorrect location decision catastrophic for a business?"
    )
    explanation = (
        "Location choices involve heavy capital expenditure on property, machinery fitment, and multi-year lease agreements; "
        "if sales underperform, breaking leases or relocating machinery entails immense financial penalties and relocation costs."
    )
    svg = build_location_weighting_matrix_svg(80, 65, "Fixed Cost Implications", seed=seed)
    hints = [
        "Think of binding commercial lease contracts (often 3 to 5 years).",
        "Consider the high cost and downtime of moving specialized machinery.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="02_location_fixed_cost_implications",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["fixed_cost_lock_in", "lease_commitment_risk"],
    )


def _b03_proximity_raw_materials_heavy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    principles = [
        ("Heavy, bulky, or weight-losing raw materials lose mass during processing, so factories locate close to the extraction source to cut haulage costs", True),
        ("Heavy raw materials should always be transported 1,000 kilometres by air courier before processing", False),
        ("Weight-losing manufacturing plants must always locate on high-street retail pedestrian shopping malls", False),
        ("Transporting raw iron ore or heavy timber logs is completely free of charge on South African national roads", False),
    ]
    correct = [p[0] for p in principles if p[1]][0]
    opts = rng.sample([p[0] for p in principles], 4)

    prompt = (
        f"For industrial processing operations like {v['name']}, management debates site proximity. "
        "Why must enterprises handling heavy, bulky, or weight-losing raw materials (e.g., timber, iron ore, sugar cane) locate close to raw material sources?"
    )
    explanation = (
        "In weight-losing industries, raw inputs are substantially heavier and bulkier than the refined final output; "
        "locating near the raw material source minimizes massive bulk freight haulage expenses and prevents transport bottlenecks."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Manufacturing", "Raw Materials", seed=seed)
    hints = [
        "Think of the cost of transporting heavy raw rock, timber, or sugar cane over long distances.",
        "Weight-losing processing means the finished product is lighter than the raw materials.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="03_proximity_raw_materials_heavy",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["weight_losing_industry_location", "raw_material_proximity_heavy"],
    )


def _b04_perishable_raw_materials_processing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    reasons = [
        ("To process fresh produce, milk, or freshly caught seafood immediately before spoilage degrades product quality and value", True),
        ("Because perishable fresh produce improves in nutritional quality when left in hot transit trucks for two weeks", False),
        ("To avoid paying any statutory corporate tax on processed food items", False),
        ("Because municipal health inspectors prohibit processing food within 50 kilometres of farming regions", False),
    ]
    correct = [r[0] for r in reasons if r[1]][0]
    opts = rng.sample([r[0] for r in reasons], 4)

    prompt = (
        f"Agricultural processors near {v['location']} choose sites adjacent to farming orchards. "
        "Why do enterprises handling perishable agricultural inputs (e.g., milk dairies, fruit canning, fish processing) locate directly adjacent to harvest sources?"
    )
    explanation = (
        "Perishable inputs spoil rapidly after harvesting or catching; siting processing plants adjacent to source fields or harbour docks "
        "ensures rapid processing, preserves peak freshness and taste, and avoids costly cold-chain transit breakdowns."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Agro-Processing", "Perishable Inputs", seed=seed)
    hints = [
        "Think of milk, fresh fruit, or fish that rot quickly without immediate cooling/canning.",
        "Proximity prevents spoilage and preserves freshness.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="04_perishable_raw_materials_processing",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["perishable_input_location", "spoilage_prevention_agro"],
    )


def _b05_raw_material_transport_cost_minimization(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    strategies = [
        ("Calculating the total transport cost per ton of raw inputs versus finished goods, siting the factory at the lowest aggregate freight cost node", True),
        ("Choosing whichever factory site is farthest away from all roads, railways, and suppliers", False),
        ("Siting the factory based solely on the personal hobby preferences of the factory receptionist", False),
        ("Assuming that fuel and diesel transport expenses will remain zero Rands indefinitely", False),
    ]
    correct = [s[0] for s in strategies if s[1]][0]
    opts = rng.sample([s[0] for s in strategies], 4)

    prompt = (
        f"Supply chain managers at {v['name']} optimize logistics costs between supply quarries and customer depots. "
        "How does an entrepreneur scientifically determine the optimal plant location to minimize total transport expenditure?"
    )
    explanation = (
        "Entrepreneurs use transportation cost models to calculate total freight costs (input haulage + finished goods delivery), "
        "siting the facility at the geographic node where total aggregate transport costs are minimized."
    )
    svg = build_spatial_location_catchment_svg("Logistics", "Freight Node", seed=seed)
    hints = [
        "Weigh the cost of moving raw inputs against the cost of delivering finished products.",
        "Find the point that minimizes combined transport costs.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="05_raw_material_transport_cost_minimization",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["transport_cost_minimization", "freight_equilibrium_point"],
    )


def _b06_transport_network_road_infrastructure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    benefits = [
        ("Immediate access to multi-lane national freeways (e.g., N1, N3) allows heavy delivery trucks to maintain rapid, reliable delivery schedules", True),
        ("Unpaved, rutted dirt roads that wash away during every rainstorm protect trucks from excessive wear", False),
        ("Narrow single-lane alleyways with low overhead bridges prevent competitor trucks from parking", False),
        ("Locating far from all public road networks guarantees zero vehicle insurance costs", False),
    ]
    correct = [b[0] for b in benefits if b[1]][0]
    opts = rng.sample([b[0] for b in benefits], 4)

    prompt = (
        f"In assessing warehousing sites for {v['name']} in {v['location']}, logistics planners examine road corridors. "
        "What critical advantage does proximity to major national road arterial networks (e.g., N1, N2, N3) provide commercial businesses?"
    )
    explanation = (
        "Modern arterial highways enable high-speed, cost-effective freight transport, accommodate heavy articulated trucks, "
        "reduce vehicle maintenance from potholes, and ensure timely dispatch and delivery across regional markets."
    )
    svg = build_spatial_location_catchment_svg("Freight", "Highway Node", seed=seed)
    hints = [
        "Think of truck fleet efficiency on national freeways compared to congested suburban roads.",
        "Consider delivery speeds, reliability, and reduced maintenance.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="06_transport_network_road_infrastructure",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["road_infrastructure_access", "highway_logistics_efficiency"],
    )


def _b07_transport_network_rail_harbour_links(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    advantages = [
        ("Rail sidings and deepwater harbour access provide the most cost-effective bulk transport for heavy mineral ores, agricultural grain, and export containers", True),
        ("Deepwater maritime harbours are strictly reserved for recreational yacht racing and cannot handle commercial cargo", False),
        ("Freight rail transport costs ten times more per ton than individual private passenger courier cars", False),
        ("Exporting goods through sea ports requires zero documentation and pays zero customs tariffs", False),
    ]
    correct = [a[0] for a in advantages if a[1]][0]
    opts = rng.sample([a[0] for a in advantages], 4)

    prompt = (
        f"Exporters collaborating with {v['name']} require bulk freight logistics across South Africa. "
        "What specific commercial advantage do dedicated freight rail sidings and proximity to sea ports (e.g., Durban, Saldanha) offer heavy industrial producers?"
    )
    explanation = (
        "For bulk commodities (coal, manganese, grain, steel) and export shipping containers, rail freight and maritime ports "
        "provide vastly lower per-ton shipping costs compared to long-distance road trucking, keeping export pricing globally competitive."
    )
    svg = build_spatial_location_catchment_svg("Bulk Export", "Harbour Link", seed=seed)
    hints = [
        "Consider bulk commodities: coal, grain, iron ore, and shipping containers.",
        "Recall why rail and sea freight are vastly cheaper per ton than road transport for bulk goods.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="07_transport_network_rail_harbour_links",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["rail_harbour_logistics", "bulk_freight_cost_efficiency"],
    )


def _b08_transport_availability_worker_transit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    reasons = [
        ("Ensures operational staff can commute affordably via commuter trains, minibus taxis, and buses, reducing chronic late arrivals and absenteeism", True),
        ("Guarantees that all factory workers will purchase luxury private executive helicopters within three months", False),
        ("Eliminates the company's legal obligation to follow statutory workplace health and safety bylaws", False),
        ("Permits the business to operate without maintaining any customer parking bays or loading zones", False),
    ]
    correct = [r[0] for r in reasons if r[1]][0]
    opts = rng.sample([r[0] for r in reasons], 4)

    prompt = (
        f"In selecting an industrial plant location for {v['name']}, human resources leadership inspects transit routes. "
        "Why must manufacturing and retail enterprises ensure their location is accessible to public transport nodes (taxi ranks, train stations, bus stops)?"
    )
    explanation = (
        "In South Africa, the majority of industrial workers rely on public transport (minibus taxis, commuter rail, municipal buses); "
        "locating near transit hubs ensures reliable staff punctuality, lowers commuting stress, and prevents high absenteeism."
    )
    svg = build_spatial_location_catchment_svg("Labour", "Transit Hub", seed=seed)
    hints = [
        "Think of how factory and retail workers commute to work daily.",
        "Consider minibus taxi ranks, train stations, and bus corridors.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="08_transport_availability_worker_transit",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["worker_transit_accessibility", "commuter_punctuality_impact"],
    )


def _b09_infrastructure_reliable_power_water(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    necessities = [
        ("High-voltage three-phase electricity and uninterrupted municipal water are essential to operate industrial machinery and maintain cooling systems", True),
        ("Modern automated production factories require zero electricity and run entirely on ambient moonlight", False),
        ("Industrial enterprises can easily operate for years without any access to water or sanitation", False),
        ("Power surges and continuous blackouts improve the longevity of sensitive electronic manufacturing equipment", False),
    ]
    correct = [n[0] for n in necessities if n[1]][0]
    opts = rng.sample([n[0] for n in necessities], 4)

    prompt = (
        f"During site due diligence for {v['name']} in {v['location']}, civil engineers test municipal utility feeds. "
        "Why is verified municipal infrastructure (three-phase electrical power, clean piped water, and sewer networks) a non-negotiable location prerequisite for manufacturing?"
    )
    explanation = (
        "Industrial processing machinery requires stable three-phase power to avoid costly burnout; continuous clean water and sewage effluent "
        "disposal are mandatory for production, boilers, cooling, and statutory sanitation compliance."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Manufacturing", "Utilities Infrastructure", seed=seed)
    hints = [
        "Heavy machines need three-phase power, not standard domestic plug sockets.",
        "Boilers, washing, cooling, and sanitation require reliable piped water.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="09_infrastructure_reliable_power_water",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["infrastructure_power_water", "three_phase_utility_prerequisite"],
    )


def _b10_infrastructure_telecoms_high_speed_fibre(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    impacts = [
        ("Enables real-time enterprise resource planning (ERP), rapid cloud computing, seamless point-of-sale card transactions, and e-commerce fulfillment", True),
        ("Forces the enterprise to communicate exclusively via hand-written physical postal envelopes", False),
        ("Eliminates all needs for commercial banking accounts and payment processing systems", False),
        ("Guarantees that all customer marketing telephone calls will be answered in foreign languages", False),
    ]
    correct = [i[0] for i in impacts if i[1]][0]
    opts = rng.sample([i[0] for i in impacts], 4)

    prompt = (
        f"Information technology officers at {v['name']} examine broadband availability across candidate commercial parks. "
        "What operational advantage does a business location equipped with high-speed optical fibre telecommunications infrastructure deliver?"
    )
    explanation = (
        "Modern commerce depends on high-speed broadband fibre for real-time cloud inventory syncing, rapid e-commerce customer transactions, "
        "instant card processing, VoIP communications, and video collaboration with international clients."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Service Office", "Telecommunications Fibre", seed=seed)
    hints = [
        "Think of fast internet for credit card machines, cloud databases, and e-commerce.",
        "Consider digital speed and connection reliability.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="10_infrastructure_telecoms_high_speed_fibre",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["telecommunications_fibre_access", "digital_commerce_infrastructure"],
    )


def _b11_infrastructure_industrial_waste_management(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    compliances = [
        ("Access to licensed industrial effluent drainage, hazardous chemical disposal facilities, and solid waste recycling depots", True),
        ("Dumping toxic untreated chemical runoff into local community drinking rivers under cover of darkness", False),
        ("Burning plastic refuse in open bonfire piles outside the front entrance of the business premises", False),
        ("Burying unrecorded chemical waste drums beneath public children's playgrounds", False),
    ]
    correct = [c[0] for c in compliances if c[1]][0]
    opts = rng.sample([c[0] for c in compliances], 4)

    prompt = (
        f"Environmental safety officers at {v['name']} assess municipal waste facilities in {v['location']}. "
        "What waste infrastructure must a responsible manufacturing plant verify before choosing an operating site?"
    )
    explanation = (
        "Under the National Environmental Management Act (NEMA) and municipal bylaws, manufacturing plants must have lawful access to "
        "approved industrial waste collectors, hazardous material disposal sites, and pre-treatment effluent sewerage infrastructure."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Manufacturing", "Waste Management", seed=seed)
    hints = [
        "Think of lawful, environmentally sound handling of chemical runoff and industrial scrap.",
        "Avoid options describing illegal dumping or toxic pollution.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="11_infrastructure_industrial_waste_management",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["industrial_waste_infrastructure", "nema_effluent_compliance"],
    )


def _b12_labour_market_skilled_artisans(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    benefits = [
        ("Proximity to technical training colleges (TVETs) and industrial clusters provides ready access to certified welders, electricians, and technicians", True),
        ("Guarantees that all certified master artisans will work for free without expecting wages", False),
        ("Eliminates any requirement for conducting technical job interviews during hiring", False),
        ("Enables the company to manufacture complex high-precision parts using untrained school children", False),
    ]
    correct = [b[0] for b in benefits if b[1]][0]
    opts = rng.sample([b[0] for b in benefits], 4)

    prompt = (
        f"For specialized manufacturing at {v['name']}, finding qualified technical personnel is critical. "
        "What location advantage is gained by establishing a factory in an industrial zone adjacent to TVET engineering colleges?"
    )
    explanation = (
        "Locating in established industrial hubs near TVET colleges provides direct access to accredited artisans (fitters, turners, "
        "millwrights, electricians, welders), slashing recruitment costs and avoiding costly machinery downtime."
    )
    svg = build_spatial_location_catchment_svg("Labour", "TVET College Hub", seed=seed)
    hints = [
        "Think of technical artisans: certified electricians, welders, mechanics.",
        "TVET colleges and industrial clusters supply qualified technical talent.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="12_labour_market_skilled_artisans",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["skilled_artisan_proximity", "tvet_labour_cluster"],
    )


def _b13_labour_market_unskilled_labour(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    advantages = [
        ("Access to a large pool of general workers living in nearby communities who can be trained quickly for manual handling and packing", True),
        ("An automatic exemption from national statutory minimum wage legislation", False),
        ("Elimination of all requirements for providing worker personal protective equipment (PPE)", False),
        ("The legal right to force workers to complete 30-hour continuous work shifts without rest breaks", False),
    ]
    correct = [a[0] for a in advantages if a[1]][0]
    opts = rng.sample([a[0] for a in advantages], 4)

    prompt = (
        f"Labour-intensive operations at {v['name']} require hundreds of manual sorters and packagers. "
        "What location advantage does proximity to high-density residential communities offer labour-intensive commercial ventures?"
    )
    explanation = (
        "Labour-intensive enterprises (textile packing, fruit sorting, manual assembly) benefit from nearby residential communities "
        "that provide an abundant supply of available general workers, minimizing commuter transit challenges while stimulating local employment."
    )
    svg = build_spatial_location_catchment_svg("Labour", "Township Suburb", seed=seed)
    hints = [
        "Consider labour-intensive tasks like packing, sorting, and manual assembly.",
        "High-density communities provide an accessible general workforce.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="13_labour_market_unskilled_labour",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["general_labour_availability", "labour_intensive_siting"],
    )


def _b14_labour_costs_regional_wage_differentials(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    differentials = [
        ("Living costs, municipal housing expenses, and bargaining council wage agreements vary between major metropolitan areas and smaller rural towns", True),
        ("All South African workers across every province receive identical monthly salaries by constitutional decree", False),
        ("Rural workers are legally forbidden from receiving any form of financial remuneration", False),
        ("Metropolitan city wages are always 100% subsidised by local commercial banks", False),
    ]
    correct = [d[0] for d in differentials if d[1]][0]
    opts = rng.sample([d[0] for d in differentials], 4)

    prompt = (
        f"Financial analysts for {v['name']} compare payroll projections between Gauteng metropoles and smaller regional towns. "
        "Why do regional labour costs and wage expectations differ between geographical locations in South Africa?"
    )
    explanation = (
        "Wages differ across regions due to variations in local cost-of-living (housing, transport, food), regional bargaining council agreements, "
        "local labour scarcity or abundance, and municipal economic development levels."
    )
    svg = build_location_weighting_matrix_svg(78, 88, "Labour Cost Differentials", seed=seed)
    hints = [
        "Think of the cost of living differences between Johannesburg/Cape Town and small rural towns.",
        "Notice bargaining council agreements and local living costs.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="14_labour_costs_regional_wage_differentials",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["regional_wage_differentials", "cost_of_living_payroll"],
    )


def _b15_labour_regulations_zoning_bylaws(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    rules = [
        ("Municipal bylaws designate specific zones (residential, commercial, light industrial, heavy industrial), prohibiting heavy noisy factories in quiet residential suburbs", True),
        ("Entrepreneurs are free to erect heavy smoke-belching steel mills on any private suburban residential lawn", False),
        ("Zoning laws allow commercial chemical factories to operate inside public primary school classrooms", False),
        ("Municipal zoning regulations apply exclusively to national nature reserves and do not apply to cities", False),
    ]
    correct = [r[0] for r in rules if r[1]][0]
    opts = rng.sample([r[0] for r in rules], 4)

    prompt = (
        f"When seeking premises for {v['name']} in {v['location']}, {v['owner']} reviews municipal town planning schemes. "
        "What legal restriction do municipal land-use zoning bylaws impose on an entrepreneur's choice of business location?"
    )
    explanation = (
        "Municipal zoning schemes legally demarcate land for specific permissible uses (Residential 1, Business 4, Light Industrial, General Industrial); "
        "operating an industrial factory in a residential zone without formal town planning rezoning approval is illegal and punishable by eviction."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Manufacturing", "Zoning Bylaws", seed=seed)
    hints = [
        "Municipalities divide land into residential, commercial, and industrial zones.",
        "You cannot legally build a noisy, smelly factory in the middle of a quiet residential neighborhood.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="15_labour_regulations_zoning_bylaws",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["municipal_zoning_bylaws", "land_use_demarcation"],
    )


def _b16_labour_regulations_ohsa_safety_buffer(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    mandates = [
        ("Maintaining statutory perimeter safety buffer zones to protect adjacent communities and employees from hazardous fumes, fires, or explosions", True),
        ("Building fireworks manufacturing workshops directly inside crowded residential apartment complexes", False),
        ("Forbidding the installation of emergency fire hydrants and evacuation exits in chemical facilities", False),
        ("Allowing untrained visitors to freely roam through active high-voltage electrical transformer rooms", False),
    ]
    correct = [m[0] for m in mandates if m[1]][0]
    opts = rng.sample([m[0] for m in mandates], 4)

    prompt = (
        f"For operations involving volatile materials at {v['name']}, safety auditors inspect site perimeter boundaries. "
        "What does the Occupational Health and Safety Act (OHSA) mandate regarding location and safety buffer distances for hazardous chemical installations?"
    )
    explanation = (
        "Under the Major Hazard Installation (MHI) regulations of OHSA, facilities handling flammable, explosive, or toxic chemicals "
        "must maintain mandatory spatial buffer distances from surrounding residential developments and public roads to protect public safety."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Hazardous Processing", "OHSA Safety Buffers", seed=seed)
    hints = [
        "Think of chemical or gas plants that pose fire or explosion risks.",
        "Safety regulations require buffer distances between hazardous plants and homes.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="16_labour_regulations_ohsa_safety_buffer",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["ohsa_mhi_safety_buffers", "hazardous_installation_siting"],
    )


def _b17_potential_market_customer_proximity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    reasons = [
        ("Weight-gaining or fragile products (e.g., baked bread, bottled soft drinks) are heavier and costlier to transport once completed, requiring factory sites near customers", True),
        ("Finished soft drinks weigh 99% less than the empty plastic bottles used to hold them", False),
        ("Locating far away from all consumers guarantees that customer deliveries will arrive faster", False),
        ("Bakeries must always bake bread 1,500 kilometres away from all human settlements", False),
    ]
    correct = [r[0] for r in reasons if r[1]][0]
    opts = rng.sample([r[0] for r in reasons], 4)

    prompt = (
        f"Commercial bakeries and bottling plants near {v['location']} locate within urban residential nodes. "
        "Why do enterprises manufacturing 'weight-gaining' or fragile consumer goods locate in close proximity to their end customers?"
    )
    explanation = (
        "In weight-gaining industries (soft drinks adding water, bakeries adding liquids to flour), the finished product is heavier, bulkier, "
        "or more perishable/fragile than raw dry ingredients; siting near the market reduces expensive delivery breakage and shipping costs."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Weight-Gaining Manufacturing", "Customer Proximity", seed=seed)
    hints = [
        "Weight-gaining = product becomes heavier/bulkier after adding water or liquid (e.g. bread, bottled soda).",
        "It is much cheaper to move dry flour/syrup than heavy, fragile bottles of drink.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="17_potential_market_customer_proximity",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["weight_gaining_industry", "market_proximity_fragile"],
    )


def _b18_potential_market_catchment_density(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    analyses = [
        ("Evaluating population numbers, household disposable income, and spending patterns within a 5 to 15 kilometre shopping radius", True),
        ("Measuring the average flight speed of migratory birds passing over the shopping center", False),
        ("Counting how many stars are visible in the night sky directly above the storefront", False),
        ("Assuming that an uninhabited desert plateau will generate millions of retail footfall shoppers", False),
    ]
    correct = [a[0] for a in analyses if a[1]][0]
    opts = rng.sample([a[0] for a in analyses], 4)

    prompt = (
        f"In assessing potential retail sites for {v['name']}, {v['owner']} studies commercial catchment zones. "
        "How does a retailer evaluate market catchment density when selecting a profitable retail store location?"
    )
    explanation = (
        "Retailers analyze demographic density, median household income, vehicle traffic flows, and competitor presence within "
        "the primary catchment area (e.g., 5–15 km travel distance) to ensure sufficient aggregate purchasing power to sustain the store."
    )
    svg = build_spatial_location_catchment_svg("Retail Catchment", "Immediate Catchment Radius", seed=seed)
    hints = [
        "Catchment area = the geographical area containing people who will shop at the store.",
        "Examine population density, disposable income, and travel radius.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="18_potential_market_catchment_density",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["catchment_area_analysis", "demographic_density_retail"],
    )


def _b19_retail_location_convenience_accessibility(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    factors = [
        ("High visibility from main arterial roads, ample secure customer parking, level pedestrian access, and proximity to complementary stores", True),
        ("Hiding the shop behind an unmarked high concrete wall in an unlit dead-end alleyway", False),
        ("Charging customers a R500 entry fee to enter the store parking lot", False),
        ("Banning all pedestrian customers from walking into the commercial retail shopping center", False),
    ]
    correct = [f[0] for f in factors if f[1]][0]
    opts = rng.sample([f[0] for f in factors], 4)

    prompt = (
        f"Retailers operating in {v['location']} recognize that ease of access drives walk-in revenue. "
        "Which features are essential for ensuring superior convenience and accessibility for a high-street retail storefront?"
    )
    explanation = (
        "Retail success hinges on consumer convenience: prime street visibility, ample secure parking, barrier-free pedestrian walkways, "
        "well-lit entrances, and easy road ingress and egress directly boost walk-in footfall and sales conversions."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Retail Store", "Convenience & Accessibility", seed=seed)
    hints = [
        "Think of what makes shoppers choose one store over another: easy parking, visibility, and safe entry.",
        "Avoid options that hide the store or create friction.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="19_retail_location_convenience_accessibility",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["retail_accessibility_factors", "customer_convenience_footfall"],
    )


def _b20_retail_location_anchor_tenant_clustering(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    benefits = [
        ("Major national supermarket anchor tenants draw thousands of daily shoppers to the mall, generating high spillover footfall for smaller specialty shops", True),
        ("Anchor tenants are legally required to give 100% of their daily sales revenue to adjacent smaller boutiques", False),
        ("Locating next to a major supermarket forces smaller specialty shops to close down within three days", False),
        ("Anchor tenants prohibit shoppers from visiting any other retail storefronts inside the commercial center", False),
    ]
    correct = [b[0] for b in benefits if b[1]][0]
    opts = rng.sample([b[0] for b in benefits], 4)

    prompt = (
        f"When leasing mall space for {v['name']}, {v['owner']} secures a shop adjacent to a major supermarket. "
        "What commercial advantage does locating in close proximity to a major 'anchor tenant' deliver to smaller retail boutiques?"
    )
    explanation = (
        "Anchor tenants (large national supermarket or department chains) act as massive footfall magnets, drawing thousands of daily shoppers; "
        "smaller adjacent specialty stores capture this high pedestrian spillover traffic without paying heavy standalone marketing costs."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Retail Mall", "Anchor Tenant Spillover", seed=seed)
    hints = [
        "Anchor tenant = major supermarket chain (e.g., Shoprite, Pick n Pay, Checkers).",
        "Smaller shops benefit from the huge stream of shoppers walking past their doors.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="20_retail_location_anchor_tenant_clustering",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["anchor_tenant_synergy", "spillover_footfall_effect"],
    )


def _b21_competition_clustering_vs_isolation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    tradeoffs = [
        ("Clustering in specialized nodes (e.g., motor rows, furniture strips) turns the area into a one-stop destination for buyers, whereas isolation offers a localized monopoly", True),
        ("Clustering always guarantees that every business in the street goes bankrupt within 24 hours", False),
        ("Isolation allows a retail enterprise to force local consumers to pay double the normal price by law", False),
        ("Clustering is strictly forbidden under South African commercial zoning regulations", False),
    ]
    correct = [t[0] for t in tradeoffs if t[1]][0]
    opts = rng.sample([t[0] for t in tradeoffs], 4)

    prompt = (
        f"Automotive and furniture businesses in {v['location']} frequently group together along specific streets. "
        "What is the strategic trade-off between clustering near direct competitors versus establishing an isolated standalone location?"
    )
    explanation = (
        "Clustering (agglomeration) creates a recognized destination hub where consumers travel specifically to compare options and make purchases; "
        "an isolated location eliminates direct local competition but requires significant standalone advertising to draw customers."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Commercial Strip", "Clustering vs Isolation", seed=seed)
    hints = [
        "Think of motor dealership strips or restaurant streets.",
        "Customers visit because they can compare multiple options in one trip.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="21_competition_clustering_vs_isolation",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["agglomeration_clustering", "competitive_node_dynamics"],
    )


def _b22_competition_market_saturation_risk(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    risks = [
        ("When too many identical businesses compete for the same limited customer pool, profit margins collapse in destructive price wars", True),
        ("Market saturation guarantees that every competing store will experience record-breaking annual profit margins", False),
        ("Over-saturation leads the national government to purchase all surplus inventory at double retail prices", False),
        ("Having 50 identical bakeries on one street guarantees that all 50 will become multinational corporations", False),
    ]
    correct = [r[0] for r in risks if r[1]][0]
    opts = rng.sample([r[0] for r in risks], 4)

    prompt = (
        f"A market survey in {v['location']} reveals twelve nearly identical stores already operating within a 200-metre radius. "
        "What commercial hazard does an entrepreneur face when locating in an already over-saturated competitive node?"
    )
    explanation = (
        "Market saturation occurs when supply exceeds demand in a localized trading area, forcing rivals into aggressive price-slashing, "
        "eroding profit margins, and driving high failure rates among undercapitalized competitors."
    )
    svg = build_location_weighting_matrix_svg(60, 82, "Market Saturation Risk", seed=seed)
    hints = [
        "Saturation = too many shops chasing too few customers.",
        "Consider price-slashing and shrinking profit margins.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="22_competition_market_saturation_risk",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["market_saturation_risk", "destructive_price_wars"],
    )


def _b23_climate_agricultural_processing_fit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    factors = [
        ("Specific crops (e.g., wine grapes, subtropical fruit, rooibos tea) require precise regional soil, temperature, and rainfall microclimates to thrive", True),
        ("Bananas and tropical pineapples grow naturally in sub-zero snow blizzards without any artificial heating", False),
        ("Agricultural vineyards can be planted on concrete city shopping center rooftops with zero water", False),
        ("Climate conditions have zero impact on agricultural yield or crop processing quality", False),
    ]
    correct = [f[0] for f in factors if f[1]][0]
    opts = rng.sample([f[0] for f in factors], 4)

    prompt = (
        f"Agro-processing ventures like {v['name']} evaluate regional geography across South African provinces. "
        "Why is regional climate (rainfall, sunshine hours, temperature range, humidity) the primary determinant of location for agricultural enterprises?"
    )
    explanation = (
        "Agricultural crops are biologically bound to specific climatic conditions (e.g., Mediterranean winters for Western Cape grapes, "
        "subtropical warmth for Mpumalanga macadamias, arid sunshine for rooibos), dictating where processing facilities must locate."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Agro-Processing", "Climatic Suitability", seed=seed)
    hints = [
        "Think of regional agricultural specialization: wine in Western Cape, tropical fruit in Mpumalanga/Limpopo.",
        "Plants require specific temperatures, rainfall, and sunshine to yield quality crops.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="23_climate_agricultural_processing_fit",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["climatic_suitability_agro", "microclimate_location_fit"],
    )


def _b24_climate_storage_refrigeration_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    impacts = [
        ("Operating cold-storage facilities in hot, arid regions dramatically increases electrical refrigeration expenses and thermal insulation costs", True),
        ("Extreme desert heat cools warehouse interiors naturally without using any electricity or cooling fans", False),
        ("Cold storage equipment consumes identical electrical power in sub-zero alpine conditions and 45°C desert heat", False),
        ("Perishable food stored in hot warehouses stays frozen indefinitely without mechanical refrigeration", False),
    ]
    correct = [i[0] for i in impacts if i[1]][0]
    opts = rng.sample([i[0] for i in impacts], 4)

    prompt = (
        f"Cold-chain logistics managers for {v['name']} calculate energy consumption across candidate depot locations. "
        "How does extreme ambient climate impact the operational cost structure of refrigerated warehousing and cold-chain depots?"
    )
    explanation = (
        "Operating cold-storage warehouses in extremely hot climates forces commercial chillers to work harder to maintain statutory cold-chain temperatures, "
        "inflating electrical utility bills and requiring expensive specialized thermal wall insulation."
    )
    svg = build_retail_vs_manufacturing_tree_svg("Warehousing", "Refrigeration Climate Impact", seed=seed)
    hints = [
        "Consider cooling food in 40°C heat versus cooler climates.",
        "Refrigeration equipment works harder and draws far more electricity.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="24_climate_storage_refrigeration_costs",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["climate_refrigeration_costs", "cold_chain_energy_overhead"],
    )


def _b25_government_incentives_sez_benefits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(LOCATION_VENTURES)
    incentives = [
        ("Reduced corporate tax rates (e.g., 15%), duty-free port importation, accelerated building tax allowances, and subsidized bulk infrastructure", True),
        ("Free lifetime luxury hotel accommodation for all executive company directors", False),
        ("An exemption permitting the company to ignore all environmental safety and anti-pollution laws", False),
        ("Guaranteed cash grants paying 100% of all employee household grocery bills indefinitely", False),
    ]
    correct = [i[0] for i in incentives if i[1]][0]
    opts = rng.sample([i[0] for i in incentives], 4)

    prompt = (
        f"Industrial developers for {v['name']} consider locating inside a government-designated Special Economic Zone (SEZ) like Coega or Dube TradePort. "
        "Which package of statutory incentives does the South African government offer enterprises establishing plants inside designated SEZs?"
    )
    explanation = (
        "South African Special Economic Zones (SEZs) offer compelling state incentives to attract industrial investment: "
        "a reduced 15% corporate tax rate, customs-controlled duty-free production zones, accelerated capital building depreciation allowances, and world-class infrastructure."
    )
    svg = build_spatial_location_catchment_svg("Industrial SEZ", "Tax Incentive Hub", seed=seed)
    hints = [
        "Think of Coega, Dube TradePort, or Saldanha Bay SEZs.",
        "Special Economic Zones provide tax breaks (15% corporate tax), duty-free zones, and infrastructure subsidies.",
        "Compare labour access, transport links, raw material proximity, and municipal zoning to rule out unsuitable location factors.",
    ]
    return make_6pillar_question(
        subskill_id="25_government_incentives_sez_benefits",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["sez_government_incentives", "special_economic_zone_benefits"],
    )


# ---------------------------------------------------------------------------
# Registry of Builders 01 to 25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_importance_strategic_location": _b01_importance_strategic_location,
    "02_location_fixed_cost_implications": _b02_location_fixed_cost_implications,
    "03_proximity_raw_materials_heavy": _b03_proximity_raw_materials_heavy,
    "04_perishable_raw_materials_processing": _b04_perishable_raw_materials_processing,
    "05_raw_material_transport_cost_minimization": _b05_raw_material_transport_cost_minimization,
    "06_transport_network_road_infrastructure": _b06_transport_network_road_infrastructure,
    "07_transport_network_rail_harbour_links": _b07_transport_network_rail_harbour_links,
    "08_transport_availability_worker_transit": _b08_transport_availability_worker_transit,
    "09_infrastructure_reliable_power_water": _b09_infrastructure_reliable_power_water,
    "10_infrastructure_telecoms_high_speed_fibre": _b10_infrastructure_telecoms_high_speed_fibre,
    "11_infrastructure_industrial_waste_management": _b11_infrastructure_industrial_waste_management,
    "12_labour_market_skilled_artisans": _b12_labour_market_skilled_artisans,
    "13_labour_market_unskilled_labour": _b13_labour_market_unskilled_labour,
    "14_labour_costs_regional_wage_differentials": _b14_labour_costs_regional_wage_differentials,
    "15_labour_regulations_zoning_bylaws": _b15_labour_regulations_zoning_bylaws,
    "16_labour_regulations_ohsa_safety_buffer": _b16_labour_regulations_ohsa_safety_buffer,
    "17_potential_market_customer_proximity": _b17_potential_market_customer_proximity,
    "18_potential_market_catchment_density": _b18_potential_market_catchment_density,
    "19_retail_location_convenience_accessibility": _b19_retail_location_convenience_accessibility,
    "20_retail_location_anchor_tenant_clustering": _b20_retail_location_anchor_tenant_clustering,
    "21_competition_clustering_vs_isolation": _b21_competition_clustering_vs_isolation,
    "22_competition_market_saturation_risk": _b22_competition_market_saturation_risk,
    "23_climate_agricultural_processing_fit": _b23_climate_agricultural_processing_fit,
    "24_climate_storage_refrigeration_costs": _b24_climate_storage_refrigeration_costs,
    "25_government_incentives_sez_benefits": _b25_government_incentives_sez_benefits,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

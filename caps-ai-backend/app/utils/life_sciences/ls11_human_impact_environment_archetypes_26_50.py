"""Grade 11 Life Sciences: Human Impact on the Environment - Subskills 26 to 50.

Grounding:
- Food security (pillars, threats, erosion, biomagnification, sustainable agriculture, GM crops, food waste)
- Loss of biodiversity (ecosystem services, habitat fragmentation, poaching, alien invasives, biocontrol, muthi trade, in situ/ex situ conservation, CITES)
- Solid waste disposal (sanitary landfills, leachate, methane harvesting, 5 Rs waste hierarchy, recycling reclaimers, nuclear waste at Vaalputs, EIA)
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls11_human_impact_environment_common import (
    build_biomagnification_pyramid_svg,
    build_eutrophication_cascade_svg,
    build_sanitary_landfill_cross_section_svg,
    build_waste_hierarchy_pyramid_svg,
)


def build_subskill_26(seed: int) -> Dict[str, Any]:
    """26_food_security_definition_pillars: Food security definition and the four core pillars."""
    rng = random.Random(seed)
    malnourished_pct = 20 + (seed % 6)

    return {
        "subskill_id": "26_food_security_definition_pillars",
        "title": "Definition and the Four Pillars of Food Security",
        "question_text": (
            f"Surveys indicate that approximately {malnourished_pct}% of vulnerable households in Southern Africa face chronic food insecurity. "
            "Define the term 'food security' according to international standards, and explain the four essential pillars required "
            "to guarantee household food security (availability, access, utilisation, and stability)."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "malnourished_pct": malnourished_pct,
            "labels": ["Food Security", "Availability", "Access", "Utilisation", "Stability"]
        },
        "marking_schema": [
            {"points": 1, "description": "Definition: When all people at all times have physical, social, and economic access to sufficient, safe, and nutritious food meeting dietary needs."},
            {"points": 1, "description": "Availability & Access: Availability (adequate agricultural supply through production or imports) and Access (adequate purchasing power, income, and transport to acquire food)."},
            {"points": 1, "description": "Utilisation & Stability: Utilisation (proper nutritional intake, safe water, sanitation, and food prep) and Stability (resilience to seasonal shocks, economic crises, or droughts)."}
        ],
        "hints": [
            {"tier": 1, "text": "It is not just about having food in the country; people must also afford it, prepare it safely, and have it year-round."},
            {"tier": 2, "text": "The four pillars are Availability (food exists), Access (people can afford/reach it), Utilisation (healthy nutrition), and Stability (uninterrupted supply)."},
            {"tier": 3, "text": "Provide the formal definition and describe the four pillars: Availability, Access, Utilisation, and Stability."}
        ],
        "correct_answer": (
            "Food security exists when all people, at all times, have physical, social, and economic access to sufficient, safe, and nutritious food that meets their dietary needs for an active and healthy life. "
            "The four core pillars are: "
            "1. Availability: Reliable physical supply of food through domestic agricultural harvest, storage, and commercial imports. "
            "2. Access: Economic and physical ability of households to purchase or obtain food (income, food pricing, infrastructure). "
            "3. Utilisation: Nutritional value, dietary diversity, clean drinking water, and hygienic food preparation to ensure bodily absorption of nutrients. "
            "4. Stability: Consistent food availability and access across all seasons without disruptions caused by droughts, economic crises, or conflicts."
        )
    }


def build_subskill_27(seed: int) -> Dict[str, Any]:
    """27_threats_population_growth_and_drought: Human population growth vs arable land, climate change droughts."""
    rng = random.Random(seed)
    pop_million = 62 + (seed % 6)
    arable_pct = 12 + (seed % 3)

    return {
        "subskill_id": "27_threats_population_growth_and_drought",
        "title": "Threats to Food Security: Demographic Growth and Climatic Droughts",
        "question_text": (
            f"South Africa's population has expanded to over {pop_million} million citizens, yet only ~{arable_pct}% of the national land surface is arable for crop production. "
            "Explain how exponential human demographic growth coupled with El Niño-induced severe droughts places severe strain on national food security."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "pop_million": pop_million,
            "arable_pct": arable_pct,
            "labels": ["Demographic Demand", "Arable Land Limit", "El Niño Drought", "Crop Failure"]
        },
        "marking_schema": [
            {"points": 1, "description": "Demographic pressure: Rapid population growth increases food demand while arable land per capita declines due to urban encroachment."},
            {"points": 1, "description": "Climatic shocks (El Niño): Prolonged rainfall deficits cause staple crop failures (maize), grazing desiccation, and livestock death."},
            {"points": 1, "description": "Economic consequence: Deficits force expensive food imports, driving food price inflation that disproportionately impairs poor households."}
        ],
        "hints": [
            {"tier": 1, "text": "More mouths to feed + fixed land + severe droughts = food shortages and price hikes."},
            {"tier": 2, "text": "Arable land is limited. Population growth increases demand, and droughts ruin staple crops like maize, forcing expensive imports."},
            {"tier": 3, "text": "Explain declining arable land per capita, drought-induced staple crop failure, and food price inflation reducing household access."}
        ],
        "correct_answer": (
            "Demographic pressure: As the human population grows exponentially, demand for staple grains, meat, and dairy escalates. "
            "However, fertile arable land is fixed (<12–13% of South Africa) and is continuously lost to urban sprawl and industrial development, drastically reducing arable land per capita. "
            "Climatic shocks: Cyclic El Niño weather patterns trigger prolonged, catastrophic droughts that deplete irrigation dams and desiccate rain-fed crops (e.g. maize, wheat). "
            "This collapses domestic harvest yields, decimates livestock herds, and forces the country to import food at high international prices, sparking severe food inflation that leaves impoverished households food-insecure."
        )
    }


def build_subskill_28(seed: int) -> Dict[str, Any]:
    """28_soil_degradation_and_erosion: Overgrazing, monoculture, topsoil loss, and irrigation salinisation."""
    rng = random.Random(seed)
    erosion_rate = 12 + (seed % 6)

    return {
        "subskill_id": "28_soil_degradation_and_erosion",
        "title": "Mechanisms of Soil Degradation: Topsoil Erosion and Salinisation",
        "question_text": (
            f"Unsustainable agricultural practices lead to topsoil losses exceeding {erosion_rate} tonnes per hectare per year across commercial farmlands. "
            "Explain how overgrazing and continuous monoculture ploughing accelerate topsoil erosion, and describe the process of soil salinisation "
            "resulting from excessive irrigation in arid climatic zones."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "erosion_rate": erosion_rate,
            "labels": ["Overgrazing", "Monoculture", "Topsoil Loss", "Salinisation"]
        },
        "marking_schema": [
            {"points": 1, "description": "Overgrazing: Livestock overconsume vegetation and compact soil with hooves, stripping protective plant cover and exposing soil to wind and water runoff."},
            {"points": 1, "description": "Monoculture ploughing: Repeated tilling pulverizes soil structure and depletes specific nutrients, leaving fine particles easily washed into rivers."},
            {"points": 1, "description": "Soil salinisation: Irrigation water in hot, arid areas evaporates rapidly, leaving dissolved mineral salts on the surface layer that become toxic to crops."}
        ],
        "hints": [
            {"tier": 1, "text": "What happens when animals eat all grass down to the roots? What happens when salty irrigation water evaporates in the sun?"},
            {"tier": 2, "text": "Overgrazing strips protective ground cover. In hot areas, irrigation water evaporates, leaving behind toxic crusts of salt."},
            {"tier": 3, "text": "Explain loss of vegetative cover and soil compaction from overgrazing, and describe capillary rise and evaporation leaving salt crusts."}
        ],
        "correct_answer": (
            "Overgrazing and monoculture: Excessive stocking rates cause livestock to consume plant biomass faster than it regenerates, while hoof action compacts the soil. "
            "Stripping the vegetative canopy and root binding exposes loose topsoil to heavy rain and wind, causing severe sheet and gully erosion. "
            "Continuous monoculture and deep ploughing destroy soil crumb structure and exhaust organic humus, leaving barren, easily eroded soil. "
            "Soil salinisation: In arid regions, repeated irrigation with mineral-rich water is followed by rapid solar evaporation. Water evaporates into the dry air, drawing subterranean water upward via capillary action and depositing dissolved mineral salts (NaCl, sulfates) on the surface, creating a toxic saline crust that prevents seeds from germinating and stunts plant growth."
        )
    }


def build_subskill_29(seed: int) -> Dict[str, Any]:
    """29_pesticides_biomagnification_bioaccumulation: Bioaccumulation vs biomagnification of organochlorines (DDT) across trophic levels."""
    rng = random.Random(seed)
    svg = build_biomagnification_pyramid_svg(seed)
    ddt_top = 25.0 + ((seed % 5) * 1.5)

    return {
        "subskill_id": "29_pesticides_biomagnification_bioaccumulation",
        "title": "Bioaccumulation and Biomagnification of Organochlorine Pesticides",
        "question_text": (
            f"In an aquatic ecosystem treated with DDT, water concentrations of only 0.000003 ppm magnify to {ddt_top:.1f} ppm in apex fish-eating birds. "
            "Distinguish between 'bioaccumulation' and 'biomagnification', and explain the physiological consequence of high DDT concentrations "
            "on reproduction in raptor birds."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": svg,
            "seed": seed,
            "ddt_top": ddt_top,
            "labels": ["Bioaccumulation", "Biomagnification", "Trophic Concentration", "Eggshell Thinning"]
        },
        "marking_schema": [
            {"points": 1, "description": "Bioaccumulation: The progressive buildup of a persistent, fat-soluble toxin within the tissues of a single organism over its lifetime."},
            {"points": 1, "description": "Biomagnification: The exponential increase in toxin concentration at successively higher trophic levels along a food chain."},
            {"points": 1, "description": "Raptor reproductive failure: DDT and DDE inhibit the enzyme calcium ATPase in the oviduct, causing dangerously thin, fragile eggshells that crush during incubation."}
        ],
        "hints": [
            {"tier": 1, "text": "One happens inside a single individual organism; the other happens as you go up the steps of the food chain."},
            {"tier": 2, "text": "Bioaccumulation = accumulation in one organism over time. Biomagnification = multiplication up the trophic levels. In eagles, it thins eggshells."},
            {"tier": 3, "text": "Define bioaccumulation (within an organism) vs biomagnification (across trophic levels), and explain calcium ATPase inhibition causing eggshell breakage."}
        ],
        "correct_answer": (
            "Bioaccumulation is the gradual accumulation of a non-biodegradable, fat-soluble chemical substance (like DDT) in the adipose tissue of an individual organism because the rate of intake exceeds the rate of metabolic breakdown or excretion. "
            "Biomagnification is the cumulative increase in chemical concentration at each successive trophic level of a food chain, as predators consume large biomasses of lower-level prey that have each accumulated the toxin. "
            "Consequence in raptors: DDT and its metabolite DDE inhibit calcium-transport enzymes (calcium ATPase) in the shell gland of breeding birds (e.g. fish eagles, peregrine falcons), resulting in abnormally thin, fragile eggshells that crack and crush under the mother's weight during incubation, leading to reproductive failure."
        )
    }


def build_subskill_30(seed: int) -> Dict[str, Any]:
    """30_sustainable_agriculture_practices: Crop rotation with legumes, contour plowing, minimum tillage, and organic mulching."""
    rng = random.Random(seed)
    nitrogen_gain_kg = 75 + (seed % 10) * 5

    return {
        "subskill_id": "30_sustainable_agriculture_practices",
        "title": "Sustainable Conservation Agriculture Techniques",
        "question_text": (
            f"A conservation farm alternates commercial maize crops with legume cover crops (cowpeas), fixing {nitrogen_gain_kg} kg of atmospheric nitrogen "
            "per hectare per year without applying synthetic chemical fertilizers. "
            "Explain the biochemical benefit of rotating crops with legumes, and describe how contour ploughing and no-till farming protect agricultural soils."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "nitrogen_gain_kg": nitrogen_gain_kg,
            "labels": ["Crop Rotation", "Rhizobium Symbiosis", "Contour Ploughing", "Zero Tillage"]
        },
        "marking_schema": [
            {"points": 1, "description": "Legume rotation: Legume root nodules harbor symbiotic Rhizobium bacteria that fix gaseous N₂ into ammonium/nitrate, restoring soil fertility naturally."},
            {"points": 1, "description": "Contour ploughing: Plowing furrows horizontally across the contour of hillsides forms micro-ridges that trap surface runoff, preventing water from carving erosion gullies."},
            {"points": 1, "description": "No-till / minimum tillage: Leaves previous crop residue on the soil surface, conserving moisture, fostering earthworm burrows, and preventing soil structure disruption."}
        ],
        "hints": [
            {"tier": 1, "text": "Legumes have special root bacteria that make fertilizer out of air. Ploughing along hillside contours stops water running straight down."},
            {"tier": 2, "text": "Rhizobium in legume roots fixes nitrogen. Contour ridges slow down water runoff. No-till leaves organic mulch that holds soil moisture."},
            {"tier": 3, "text": "Explain biological nitrogen fixation by Rhizobium in legume nodules, runoff trapping by contour furrows, and soil structure preservation by no-till farming."}
        ],
        "correct_answer": (
            "Legume crop rotation: Legume crops (peas, beans, lucerne) possess root nodules containing mutualistic Rhizobium bacteria. These bacteria fix atmospheric nitrogen gas (N₂) into bioavailable nitrates and ammonium, naturally replenishing soil nitrogen reserves and eliminating the need for expensive synthetic chemical fertilizers. "
            "Contour ploughing: Plowing furrows horizontally along the contours of a slope rather than up-and-down creates natural mini-ridges that intercept downhill surface runoff, allowing water to infiltrate deeply into the soil and stopping the formation of destructive erosion gullies. "
            "No-till / conservation agriculture: Seeds are drilled directly into untilled soil under a layer of retained organic mulch, preserving delicate soil fungal networks, preventing moisture evaporation, and shielding topsoil from wind erosion."
        )
    }


def build_subskill_31(seed: int) -> Dict[str, Any]:
    """31_integrated_pest_management_ipm: Biological control, pheromone traps, cultural controls, and minimal selective chemicals."""
    rng = random.Random(seed)
    spray_reduction_pct = 70 + (seed % 10)

    return {
        "subskill_id": "31_integrated_pest_management_ipm",
        "title": "Integrated Pest Management (IPM) Ecological Framework",
        "question_text": (
            f"An integrated citrus orchard reduces synthetic broad-spectrum chemical insecticide applications by {spray_reduction_pct}% "
            "by adopting an Integrated Pest Management (IPM) program. "
            "Describe the four integrated components of IPM (biological, cultural, physical/mechanical, and chemical), "
            "and explain why relying solely on broad-spectrum synthetic pesticides triggers pest resistance and secondary pest outbreaks."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "spray_reduction_pct": spray_reduction_pct,
            "labels": ["Biological Control", "Cultural Control", "Pheromone Traps", "Pest Resistance"]
        },
        "marking_schema": [
            {"points": 1, "description": "IPM components: Combines natural predators/parasitoids (biological), crop rotation/sanitation (cultural), traps/barriers (physical), and targeted selective sprays (chemical)."},
            {"points": 1, "description": "Pesticide resistance: Repeated chemical sprays select for mutant insects with resistant genes; sensitive individuals die, while resistant individuals proliferate rapidly."},
            {"points": 1, "description": "Secondary outbreaks: Broad-spectrum chemicals kill beneficial natural predators (spiders, ladybirds), allowing minor pest species to explode without biological checks."}
        ],
        "hints": [
            {"tier": 1, "text": "IPM uses nature first (ladybirds, traps, clean farming) and sprays chemicals only as a last resort."},
            {"tier": 2, "text": "Spraying chemicals constantly creates super-resistant bugs and kills the good insects that eat the pests."},
            {"tier": 3, "text": "Outline the 4 IPM tiers, and explain natural selection for resistant insects and destruction of natural predator populations by broad-spectrum chemicals."}
        ],
        "correct_answer": (
            "Components of IPM: "
            "1. Biological control: Introducing or conserving natural predators, parasitoids, or pathogens (e.g. releasing ladybird beetles to eat aphids, or parasitic wasps). "
            "2. Cultural control: Crop rotation, adjusting planting dates, and sanitizing fields to disrupt pest life cycles. "
            "3. Physical/mechanical control: Using insect netting, sticky traps, and pheromone mating disruption lures. "
            "4. Targeted chemical control: Applying small doses of pest-specific, biodegradable chemicals only when pest densities exceed an economic threshold. "
            "Hazards of chemical-only approaches: Broad-spectrum insecticides kill non-target beneficial predators, allowing secondary pests to undergo massive population surges. Furthermore, intensive spraying exerts strong selective pressure, allowing rare resistant individuals to survive, multiply, and render pesticides ineffective."
        )
    }


def build_subskill_32(seed: int) -> Dict[str, Any]:
    """32_genetically_modified_crops: Biotechnology for food security: Bt maize, drought-tolerant varieties, and socio-ecological debates."""
    rng = random.Random(seed)
    yield_gain_pct = 22 + (seed % 8)

    return {
        "subskill_id": "32_genetically_modified_crops",
        "title": "Genetically Modified (GM) Crops: Bt Maize and Drought Tolerance",
        "question_text": (
            f"Commercial adoption of genetically modified Bt maize has increased average farm yields by {yield_gain_pct}% while reducing chemical insecticide sprays. "
            "Explain how the bacterial gene from Bacillus thuringiensis confers insect resistance in Bt maize, "
            "and debate two major ecological or socio-economic concerns associated with GM agricultural technology."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "yield_gain_pct": yield_gain_pct,
            "labels": ["Bt Maize", "Cry Endotoxin", "Stem Borer Resistance", "Gene Transfer Concern"]
        },
        "marking_schema": [
            {"points": 1, "description": "Mechanism: The gene encoding the crystalline Cry endotoxin from soil bacterium Bacillus thuringiensis is inserted into the maize genome."},
            {"points": 1, "description": "Pest action: When stalk borer caterpillars chew the maize tissue, the alkaline gut of the insect activates the endotoxin, forming pores and killing the pest."},
            {"points": 1, "description": "Ecological / socio-economic concerns: Gene flow (transgenes escaping to wild relatives / non-GM crops) and corporate monopoly (farmers dependent on patented seeds that cannot be saved)."}
        ],
        "hints": [
            {"tier": 1, "text": "A bacterial gene makes a protein that is poisonous only to caterpillars when they eat the corn."},
            {"tier": 2, "text": "Bt maize produces Cry toxin that kills stalk borers. Concerns include gene escape via pollen and farmers having to buy patented seeds every year."},
            {"tier": 3, "text": "Explain insertion of the Cry protein gene from Bacillus thuringiensis, selective toxicity in alkaline pest guts, and discuss gene flow and seed patent monopolies."}
        ],
        "correct_answer": (
            "Mechanism: Scientists insert a gene from the soil bacterium Bacillus thuringiensis into the maize nuclear genome. The transgenic maize produces crystalline Cry endotoxin proteins in its tissues. "
            "When stalk borer insect larvae ingest the plant tissue, alkaline conditions in the insect's midgut dissolve the crystal, releasing toxins that bind to receptors, punch pores in the gut membrane, and kill the pest. "
            "Concerns: "
            "(1) Ecological: Pollen from GM crops can be carried by wind, hybridizing with indigenous wild grasses or non-GM organic fields (transgene escape), and target pests may evolve resistance if refuge areas are not maintained. "
            "(2) Socio-economic: GM seed varieties are patented by multinational corporations and engineered to prevent seed-saving, forcing smallholder farmers to purchase expensive new hybrid seed and proprietary herbicides every season."
        )
    }


def build_subskill_33(seed: int) -> Dict[str, Any]:
    """33_food_loss_and_waste_supply_chain: Distinguishing pre-harvest loss, post-harvest storage loss, and consumer food waste."""
    rng = random.Random(seed)
    tonnes_wasted_m = 10 + (seed % 4)

    return {
        "subskill_id": "33_food_loss_and_waste_supply_chain",
        "title": "Food Loss and Food Waste Along the Supply Chain",
        "question_text": (
            f"Approximately {tonnes_wasted_m} million tonnes of edible food are lost or wasted in South Africa every year, "
            "representing one-third of total domestic food production. "
            "Distinguish between 'food loss' and 'food waste' along the agricultural supply chain, "
            "and explain the embedded environmental resources (water, carbon emissions) squandered when edible food is dumped into landfills."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "tonnes_wasted_m": tonnes_wasted_m,
            "labels": ["Food Loss", "Food Waste", "Embedded Water", "Landfill Methane"]
        },
        "marking_schema": [
            {"points": 1, "description": "Food loss occurs upstream: Post-harvest spoilage, spillage, and damage during harvesting, storage, and processing due to inadequate refrigeration / pest damage."},
            {"points": 1, "description": "Food waste occurs downstream: Edible food discarded at retail supermarkets, restaurants, and domestic consumer kitchens based on cosmetic standards or expiry dates."},
            {"points": 1, "description": "Embedded resource squander: All virtual water (irrigation), diesel, fertilizer, and land used to grow the discarded food are wasted, and rotting organic matter in landfills emits methane (CH₄)."}
        ],
        "hints": [
            {"tier": 1, "text": "Loss happens on the farm and in transport; waste happens in shops and at home."},
            {"tier": 2, "text": "Food loss is upstream (spoilage in silos/trucks); food waste is downstream (thrown out by stores and people). When wasted food rots in landfills, it emits methane."},
            {"tier": 3, "text": "Define upstream food loss vs downstream food waste, and explain the squandering of embedded irrigation water and landfill methane emissions."}
        ],
        "correct_answer": (
            "Food loss occurs in the early stages of the supply chain (on-farm harvesting, post-harvest transport, storage silos, and processing) due to pests, fungal rot, lack of cold-chain refrigeration, and poor infrastructure. "
            "Food waste occurs at the end of the supply chain (retail supermarkets, restaurants, and domestic households) where wholesome, edible food is discarded due to strict aesthetic cosmetic standards, over-purchasing, or confusion over expiry dates. "
            "Environmental squander: When food is discarded, all the 'virtual water' used to irrigate the crop (billions of cubic meters), tractor fuel, chemical fertilizers, and energy are wasted. "
            "Furthermore, buried organic food in municipal landfills undergoes anaerobic microbial decomposition, releasing vast quantities of methane (CH₄), an aggressive greenhouse gas."
        )
    }


def build_subskill_34(seed: int) -> Dict[str, Any]:
    """34_biodiversity_values_ecosystem_services: Intrinsic vs economic value, pollination, medicinal plants, and ecotourism."""
    rng = random.Random(seed)
    eco_billion_rand = 45 + (seed % 10) * 3

    return {
        "subskill_id": "34_biodiversity_values_ecosystem_services",
        "title": "Ecological and Economic Values of Biodiversity",
        "question_text": (
            f"South Africa's biodiversity and associated ecosystem services contribute an estimated R{eco_billion_rand} billion annually to the national economy. "
            "Contrast the 'intrinsic value' of biodiversity with its 'utilitarian / economic value', "
            "and describe two vital regulating and provisioning ecosystem services provided by indigenous flora and fauna."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "eco_billion_rand": eco_billion_rand,
            "labels": ["Intrinsic Value", "Economic Value", "Pollination Service", "Medicinal Flora"]
        },
        "marking_schema": [
            {"points": 1, "description": "Intrinsic value: Living organisms possess inherent worth in their own right, irrespective of their usefulness or profitability to humans."},
            {"points": 1, "description": "Economic/utilitarian value: Direct tangible benefits (timber, fish, medicinal bioprospecting like Aloe ferox / Hoodia) and ecotourism revenue."},
            {"points": 1, "description": "Ecosystem services: Pollination of commercial food crops by indigenous wild bees, and climate regulation/carbon storage by natural forests."}
        ],
        "hints": [
            {"tier": 1, "text": "Intrinsic value means organisms have a right to exist just because they are alive. Economic value is how they benefit human bank accounts."},
            {"tier": 2, "text": "Intrinsic = inherent right to exist; Utilitarian = human use (medicines, pollination, tourism)."},
            {"tier": 3, "text": "Contrast intrinsic worth with economic benefits, and cite wild crop pollination and medicinal harvesting as key ecosystem services."}
        ],
        "correct_answer": (
            "Intrinsic value posits that every living species possesses an inherent ethical right to exist as part of evolutionary history, regardless of whether it serves human economic interests. "
            "Economic / utilitarian value refers to the quantifiable financial and material goods provided by biodiversity, such as ecotourism revenue in game reserves, timber, and pharmaceutical discoveries from indigenous plants (e.g. Aloe ferox for skincare, Hoodia gordonii for appetite suppression). "
            "Ecosystem services: "
            "(1) Regulating: Wild indigenous insects, bats, and birds provide cross-pollination for commercial fruit and vegetable crops worth billions of rands. "
            "(2) Provisioning & Supporting: Natural grasslands and wetlands purify water, prevent flash flooding, cycle essential nitrogen and phosphorus, and sequester carbon dioxide."
        )
    }


def build_subskill_35(seed: int) -> Dict[str, Any]:
    """35_habitat_destruction_fragmentation: Habitat fragmentation, edge effects, metapopulations, and wildlife migration corridors."""
    rng = random.Random(seed)
    patch_size_ha = 50 + (seed % 10) * 5

    return {
        "subskill_id": "35_habitat_destruction_fragmentation",
        "title": "Habitat Fragmentation, Edge Effects, and Corridors",
        "question_text": (
            f"A continuous indigenous forest is bisected by a highway and pine plantations, isolating small fragments of only {patch_size_ha} hectares. "
            "Explain how habitat fragmentation increases vulnerability to extinction through 'edge effects' and genetic inbreeding, "
            "and describe how wildlife corridors mitigate these fragmentation pressures."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "patch_size_ha": patch_size_ha,
            "labels": ["Fragmentation", "Edge Effect", "Inbreeding Depression", "Wildlife Corridor"]
        },
        "marking_schema": [
            {"points": 1, "description": "Edge effects: Fragment perimeters experience altered microclimates (increased wind, heat, invasive weed penetration, predator encroachment) compared to interior core habitat."},
            {"points": 1, "description": "Genetic inbreeding: Small, isolated populations cannot interbreed with outside individuals, causing loss of genetic diversity, inbreeding depression, and vulnerability to disease."},
            {"points": 1, "description": "Wildlife corridors: Strips of continuous natural vegetation connecting isolated fragments enable animal migration, gene flow, and dispersal between subpopulations."}
        ],
        "hints": [
            {"tier": 1, "text": "Cutting a forest into tiny patches leaves lots of borders (edges) and traps animals so they can only mate with close relatives."},
            {"tier": 2, "text": "Edge effect creates hotter, windier boundaries where weeds invade. Trapped animals inbreed and lose genetic diversity. Corridors connect the patches."},
            {"tier": 3, "text": "Explain altered microclimates and predation along edges, inbreeding depression in small isolated populations, and gene flow restored by wildlife corridors."}
        ],
        "correct_answer": (
            "Edge effects: Subdividing large habitats drastically increases the ratio of perimeter edge to core interior. Edges suffer from harsher microclimates (higher temperatures, desiccation, strong winds), increased penetration by invasive weeds, and elevated predation rates, shrinking suitable interior core habitat. "
            "Genetic vulnerability: Small, physically isolated sub-populations cannot disperse to find non-related mates. Restricted gene flow leads to inbreeding depression, the accumulation of harmful recessive alleles, and reduced evolutionary adaptability to novel diseases or climate shifts. "
            "Wildlife corridors: Continuous ribbons of protected indigenous vegetation that link fragmented habitat islands allow animals to disperse, migrate seasonally, and mate across subpopulations, restoring genetic diversity and preventing local extinction."
        )
    }


def build_subskill_36(seed: int) -> Dict[str, Any]:
    """36_poaching_wildlife_trade: Commercial poaching of rhinos, abalone, cycads, and ecological food web disruption."""
    rng = random.Random(seed)
    rhinos_poached = 400 + (seed % 10) * 15

    return {
        "subskill_id": "36_poaching_wildlife_trade",
        "title": "Wildlife Poaching and Illegal Trafficking Syndicates",
        "question_text": (
            f"Over {rhinos_poached} rhinoceroses and millions of coastal abalone (Haliotis midae / perlemoen) are poached annually in South Africa "
            "by transnational criminal syndicates. "
            "Explain the biochemical truth regarding the composition of rhino horn versus the superstitious myths driving international black market demand, "
            "and describe the ecological disruption caused by the illicit over-harvesting of coastal abalone."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "rhinos_poached": rhinos_poached,
            "labels": ["Poaching", "Keratin", "Abalone Overharvest", "Ecosystem Cascade"]
        },
        "marking_schema": [
            {"points": 1, "description": "Biochemical reality: Rhino horn is composed entirely of compressed fibrous keratin, identical to human hair and fingernails, with zero medicinal or cancer-curing efficacy."},
            {"points": 1, "description": "Economic demand: Driven by unscientific traditional Asian medicinal beliefs, status symbols, and speculative black-market wealth displays."},
            {"points": 1, "description": "Abalone ecological disruption: Removing herbivorous abalone allows sea urchin populations to explode and algae to overgrow, destabilizing kelp forest benthic food webs."}
        ],
        "hints": [
            {"tier": 1, "text": "Rhino horn is made of the exact same protein as your fingernails (keratin). Abalone eat algae and control sea urchins in kelp forests."},
            {"tier": 2, "text": "Horn is pure keratin with no medicinal value. Stripping abalone out of kelp forests ruins the balance between kelp, urchins, and reef fish."},
            {"tier": 3, "text": "State that rhino horn is keratin with no pharmacological benefit, and explain how stripping abalone disrupts kelp forest benthic ecology."}
        ],
        "correct_answer": (
            "Biochemical reality vs myth: Rhino horn contains no bone; it is composed 100% of compacted fibrous keratin proteins—the identical structural protein found in human fingernails, hair, and horse hooves. "
            "Rigorous medical research proves it possesses zero pharmacological, curative, or cancer-suppressing properties. Demand is fueled entirely by fraudulent myths in traditional Asian medicine and illegal status-symbol wealth displays. "
            "Abalone ecological disruption: Abalone (perlemoen) are vital benthic herbivores that graze on kelp and microalgae while providing specialized microhabitats and nursery grounds for juvenile rock lobsters. "
            "Stripping abalone allows sea urchin populations to surge unchecked, causing overgrazing that transforms lush, highly productive kelp forests into barren reef wastelands."
        )
    }


def build_subskill_37(seed: int) -> Dict[str, Any]:
    """37_alien_invasive_species_impacts: Invasive alien plants (Water hyacinth, Lantana, Parthenium) outcompeting indigenous flora and intensifying wildfires."""
    rng = random.Random(seed)
    invasive_cover_pct = 65 + (seed % 10)

    return {
        "subskill_id": "37_alien_invasive_species_impacts",
        "title": "Ecological Impacts of Invasive Alien Weeds and Wildfires",
        "question_text": (
            f"An invasive infestation of water hyacinth (Eichhornia crassipes) covers {invasive_cover_pct}% of a major dam surface, "
            "while Australian Acacia (black wattle and rooikrans) invade surrounding terrestrial fynbos catchments. "
            "Explain how water hyacinth transforms aquatic habitats, and describe how dense woody alien infestations alter natural wildfire regimes in the Fynbos biome."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "invasive_cover_pct": invasive_cover_pct,
            "labels": ["Water Hyacinth", "Eichhornia", "Light Extinction", "Intense Wildfires"]
        },
        "marking_schema": [
            {"points": 1, "description": "Water hyacinth aquatic impact: Forms impenetrable surface floating mats that block sunlight, extinguish underwater photosynthesis, and cause profound deoxygenation."},
            {"points": 1, "description": "Fynbos fire regime alteration: Invasive Australian woody trees generate 3–5× greater combustible biomass and fuel loads than indigenous fynbos shrubs."},
            {"points": 1, "description": "Soil fire damage: Burning at unnaturally extreme temperatures bakes the soil, incinerates dormant indigenous seed banks, and creates water-repellent hydrophobic soil layers."}
        ],
        "hints": [
            {"tier": 1, "text": "Water hyacinth chokes dams by blocking light. Pine and wattle trees add massive amounts of wood to fynbos, making fires burning-hot."},
            {"tier": 2, "text": "Hyacinth blocks sunlight and deoxygenates water. Woody aliens create super-hot fires that destroy indigenous fynbos seed banks in the soil."},
            {"tier": 3, "text": "Explain light blockage and oxygen depletion under floating hyacinth mats, and excessive fuel load causing soil-sterilizing fires in fynbos."}
        ],
        "correct_answer": (
            "Water hyacinth impacts: Eichhornia crassipes reproduces rapidly by vegetative stolons and seeds, forming thick, interlocking floating carpets across the water surface. "
            "These dense mats completely block solar radiation from penetrating the water, killing submerged photosynthetic plants. When the hyacinth decays, aerobic bacterial decomposition depletes dissolved oxygen, leading to massive fish kills and stagnant, foul water. "
            "Fire regime alteration: Indigenous Fynbos is fire-adapted to low-to-moderate intensity fires every 10–20 years. Dense woody alien trees (Acacia, Pine, Eucalyptus) add immense biomass fuel loads. "
            "When ignited, these infestations burn with catastrophic heat intensity that bakes the ground, destroys heat-sensitive indigenous seed banks buried in the soil, and renders the topsoil hydrophobic, leading to catastrophic post-fire erosion."
        )
    }


def build_subskill_38(seed: int) -> Dict[str, Any]:
    """38_biological_control_alien_weeds: Biological control using host-specific insects and quarantine specificity testing."""
    rng = random.Random(seed)
    weevil_count = 25000 + (seed % 10) * 1000

    return {
        "subskill_id": "38_biological_control_alien_weeds",
        "title": "Biological Control of Invasive Alien Plants",
        "question_text": (
            f"Researchers release {weevil_count} host-specific Neochetina weevils to biologically suppress water hyacinth infestations in an irrigation dam. "
            "Explain the biological principle of 'host-specificity' in biocontrol, and outline the rigorous quarantine testing protocol required "
            "to ensure the introduced insect does not switch to attacking indigenous plants or commercial crops."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_eutrophication_cascade_svg(seed),
            "seed": seed,
            "weevil_count": weevil_count,
            "labels": ["Biocontrol", "Neochetina Weevil", "Host Specificity", "Starvation Trials"]
        },
        "marking_schema": [
            {"points": 1, "description": "Host-specificity: The biological control agent is evolutionarily adapted to feed, lay eggs, and complete its development exclusively on the target invasive species."},
            {"points": 1, "description": "Quarantine testing: In sealed quarantine facilities, the insect undergoes rigorous starvation trials against indigenous plant species and economically vital crops."},
            {"points": 1, "description": "Safety release criterion: If the insect cannot survive or reproduce on any non-target indigenous or agricultural plant, it is certified safe for environmental release."}
        ],
        "hints": [
            {"tier": 1, "text": "How do scientists make sure the bug only eats the pest weed and will starve to death rather than eat a mealie or indigenous plant?"},
            {"tier": 2, "text": "Host-specific means it can only eat that one weed. In quarantine, scientists do starvation tests with indigenous and crop plants."},
            {"tier": 3, "text": "Define host specificity and describe quarantine starvation and oviposition trials testing non-target indigenous flora and commercial crops."}
        ],
        "correct_answer": (
            "Host-specificity: Over evolutionary time, the biological control agent (e.g. Neochetina weevil) has co-evolved specialized biochemical receptors that allow it to recognize and feed exclusively on the target weed (water hyacinth). It cannot complete its life cycle or oviposit eggs on any other plant species. "
            "Quarantine protocol: Candidate biocontrol agents are housed in high-security, sealed quarantine laboratories. Entomologists conduct exhaustive 'starvation trials' and 'choice feeding tests' presenting the insect with closely related indigenous species and agricultural crops. "
            "If the insect starves to death rather than feeding on non-target species, it is proven host-specific and licensed for environmental release, ensuring zero ecological disruption."
        )
    }


def build_subskill_39(seed: int) -> Dict[str, Any]:
    """39_traditional_medicine_muthi_trade: Unsustainable harvesting of indigenous medicinal plants and cultivation solutions."""
    rng = random.Random(seed)
    bark_stripped_pct = 80 + (seed % 6)

    return {
        "subskill_id": "39_traditional_medicine_muthi_trade",
        "title": "Traditional Medicinal Muthi Trade and Sustainable Propagation",
        "question_text": (
            f"Over {bark_stripped_pct}% of mature pepper-bark trees (Warburgia salutaris) and wild ginger (Siphonochilus aethiopicus) populations "
            "have been extirpated from wild habitats due to commercial debarking and tuber uprooting for the muthi trade. "
            "Explain why ring-barking causes tree mortality, and propose two sustainable cultivation strategies to meet medicinal demand while safeguarding wild populations."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "bark_stripped_pct": bark_stripped_pct,
            "labels": ["Ring-barking", "Phloem Severance", "Warburgia", "Community Nurseries"]
        },
        "marking_schema": [
            {"points": 1, "description": "Ring-barking mortality: Stripping a continuous band of bark severs the underlying phloem tissue, halting translocation of photosynthetic sugars from leaves to roots, starving the root system."},
            {"points": 1, "description": "Secondary infection: Exposes inner vascular xylem to fungal decay, insect attack, and severe moisture desiccation."},
            {"points": 1, "description": "Sustainable solutions: Establishing community-run medicinal plant nurseries to propagate clones from cuttings/tissue culture, and harvesting renewable leaves instead of destructive root/bark."}
        ],
        "hints": [
            {"tier": 1, "text": "What tissue right under the tree bark carries food down to the roots? What happens if you remove that complete ring of tissue?"},
            {"tier": 2, "text": "Ring-barking cuts the phloem, so sugars cannot reach the roots and the roots starve. Nurseries can grow these plants from cuttings."},
            {"tier": 3, "text": "Explain phloem severance starving roots, and propose community botanical nurseries and leaf-harvesting alternatives."}
        ],
        "correct_answer": (
            "Ring-barking mortality: The inner bark contains the vascular phloem tissue responsible for translocating sucrose and organic nutrients from the photosynthetic canopy down to the roots. "
            "Removing a complete 360-degree ring of bark severs the phloem stream. While water continues ascending via the deeper xylem, the root system is starved of carbohydrates, ceases active nutrient uptake, and dies, killing the entire tree. The exposed xylem is also quickly colonized by rot fungi and wood-boring insects. "
            "Sustainable solutions: (1) Establish community-managed medicinal nurseries and botanical tissue-culture facilities to mass-propagate affordable seedlings for traditional healers. "
            "(2) Promote sustainable harvesting protocols, such as pruning renewable leaves (which contain the same medicinal active compounds) rather than destroying bark and roots."
        )
    }


def build_subskill_40(seed: int) -> Dict[str, Any]:
    """40_conservation_in_situ_vs_ex_situ: In situ (parks, MPAs) vs ex situ (seed banks, botanical gardens, captive breeding)."""
    rng = random.Random(seed)
    species_count = 150 + (seed % 10) * 10

    return {
        "subskill_id": "40_conservation_in_situ_vs_ex_situ",
        "title": "In Situ vs Ex Situ Biodiversity Conservation Strategies",
        "question_text": (
            f"A conservation masterplan protects {species_count} threatened endemic species across national parks and botanical seed vaults. "
            "Distinguish between 'in situ' and 'ex situ' conservation with specific South African examples, "
            "and evaluate the primary advantages and limitations of each approach."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "species_count": species_count,
            "labels": ["In Situ Conservation", "Ex Situ Vault", "SANParks", "Seed Bank"]
        },
        "marking_schema": [
            {"points": 1, "description": "In situ: Conservation of ecosystems and natural populations in their original wild habitats (e.g. Kruger National Park, Marine Protected Areas / MPAs)."},
            {"points": 1, "description": "Ex situ: Conservation of genetic components outside their natural habitats in controlled environments (e.g. Millennium Seed Bank, Kirstenbosch Botanical Garden, captive breeding)."},
            {"points": 1, "description": "Evaluation: In situ preserves natural evolutionary dynamics and whole communities, but is vulnerable to poaching/climate shifts; ex situ provides insurance against extinction, but lacks wild ecological interactions and cannot accommodate large fauna easily."}
        ],
        "hints": [
            {"tier": 1, "text": "In situ = on site in the wild; Ex situ = off site in a zoo, garden, or freezer vault."},
            {"tier": 2, "text": "In situ preserves wild natural behavior and whole ecosystems (e.g. Kruger). Ex situ saves species from total extinction in safe vaults (e.g. seed banks, Kirstenbosch)."},
            {"tier": 3, "text": "Define in situ (natural habitats) and ex situ (artificial facilities) with examples, and contrast evolutionary ecosystem preservation with extinction insurance."}
        ],
        "correct_answer": (
            "In situ conservation involves protecting endangered species within their natural wild ecosystems (e.g., SANParks such as Kruger National Park, Kgalagadi Transfrontier Park, and Marine Protected Areas). "
            "Advantages: Maintains intact ecosystem processes, multi-species interactions, and ongoing natural evolutionary adaptations to changing conditions. "
            "Limitations: Subject to external poaching syndicates, invasive species incursions, and regional climatic shocks. "
            "Ex situ conservation involves conserving threatened genetic material outside natural habitats in artificial, controlled settings (e.g., Kirstenbosch National Botanical Garden, Millennium Seed Bank cryogenic vaults, and captive breeding centers). "
            "Advantages: Serves as an infallible insurance policy against total extinction in the wild, and permits controlled reproduction and genetic profiling. "
            "Limitations: Expensive to maintain, cannot simulate complex natural ecological interactions, carries risks of loss of genetic diversity, and captive animals may lose wild survival instincts."
        )
    }


def build_subskill_41(seed: int) -> Dict[str, Any]:
    """41_cites_and_anti_poaching_legislation: CITES Appendix I vs Appendix II and national biodiversity laws (NEMBA)."""
    rng = random.Random(seed)
    app1_species = "Black Rhinoceros"
    app2_species = "Cape Mountain Zebra"

    return {
        "subskill_id": "41_cites_and_anti_poaching_legislation",
        "title": "CITES Trade Appendices and South African Environmental Legislation",
        "question_text": (
            f"Under the Convention on International Trade in Endangered Species of Wild Fauna and Flora (CITES), "
            f"the {app1_species} is listed on Appendix I, whereas the {app2_species} is regulated on Appendix II. "
            "Distinguish between CITES Appendix I and Appendix II regarding commercial trade restrictions, "
            "and describe the role of South Africa's National Environmental Management: Biodiversity Act (NEMBA) in domestic enforcement."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "labels": ["CITES Appendix I", "CITES Appendix II", "NEMBA", "Commercial Trade Ban"]
        },
        "marking_schema": [
            {"points": 1, "description": "Appendix I: Species threatened with extinction; international commercial trade in wild specimens or body parts is completely banned."},
            {"points": 1, "description": "Appendix II: Species not currently threatened with imminent extinction, but where international trade is strictly regulated via authorized export permits to prevent over-exploitation."},
            {"points": 1, "description": "NEMBA role: South African national statute enforcing permit systems, prosecuting illegal poaching/trafficking, and regulating invasive alien species lists."}
        ],
        "hints": [
            {"tier": 1, "text": "Appendix I is a total ban on trade; Appendix II allows trade only with special government permits."},
            {"tier": 2, "text": "Appendix I = near extinction, total commercial ban (rhino horn, ivory). Appendix II = regulated with export permits. NEMBA enforces this in SA law."},
            {"tier": 3, "text": "Explain the total commercial ban of Appendix I, permit-controlled trade of Appendix II, and domestic statutory enforcement under NEMBA."}
        ],
        "correct_answer": (
            "CITES Appendix I: Includes species facing imminent extinction (e.g. Black Rhino, Pangolin). International commercial trade in wild-caught specimens, skins, horns, or parts is totally prohibited worldwide, with exceptions granted only under extraordinary non-commercial conditions (e.g. scientific research). "
            "CITES Appendix II: Includes species that are not currently endangered but could become so unless international trade is strictly controlled. Commercial trade is legal only when accompanied by certified government export permits certifying that harvesting is sustainable and non-detrimental to wild populations. "
            "NEMBA enforcement: South Africa's National Environmental Management: Biodiversity Act (NEMBA) translates international CITES commitments into domestic law, criminalizing the possession, transport, and sale of protected species without permits, establishing anti-poaching wildlife crime units, and prescribing severe prison sentences and fines for illicit wildlife trade."
        )
    }


def build_subskill_42(seed: int) -> Dict[str, Any]:
    """42_ecotourism_community_conservation: Community-Based Natural Resource Management (CBNRM) and benefit sharing."""
    rng = random.Random(seed)
    community_revenue_pct = 15 + (seed % 6)

    return {
        "subskill_id": "42_ecotourism_community_conservation",
        "title": "Ecotourism and Community-Based Conservation (CBNRM)",
        "question_text": (
            f"A Community-Based Natural Resource Management (CBNRM) project bordering a game reserve channels {community_revenue_pct}% "
            "of ecotourism gate revenues into local rural schools, clinics, and clean water infrastructure. "
            "Explain how ecotourism and revenue-sharing mechanisms align rural economic livelihoods with wildlife conservation, "
            "and explain why excluding surrounding local communities from protected areas promotes poaching."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "community_revenue_pct": community_revenue_pct,
            "labels": ["Ecotourism", "CBNRM", "Revenue Sharing", "Anti-Poaching Compliance"]
        },
        "marking_schema": [
            {"points": 1, "description": "Economic alignment: When rural communities derive tangible revenue, jobs, and infrastructure from ecotourism, wildlife becomes an economic asset worth defending."},
            {"points": 1, "description": "Anti-poaching incentive: Living animals provide long-term income, motivating communities to assist rangers and report poachers rather than collaborating with syndicates."},
            {"points": 1, "description": "Consequences of exclusion: 'Fortress conservation' that evicts local residents without compensation fosters poverty, hostility, and reliance on bushmeat poaching or syndicate bribery for survival."}
        ],
        "hints": [
            {"tier": 1, "text": "If local people benefit financially when rhinos are alive, they will protect them from poachers."},
            {"tier": 2, "text": "Revenue-sharing gives communities jobs, clinics, and schools. Fencing people out and ignoring their poverty drives them to help poachers."},
            {"tier": 3, "text": "Explain economic incentives through job creation and revenue sharing, and contrast this with the resentment and desperation caused by fortress conservation."}
        ],
        "correct_answer": (
            "Economic alignment: When local rural communities receive dividends from ecotourism (employment as rangers, guides, hospitality staff, and funding for clinics, schools, and bursaries), wildlife is recognized as a valuable living economic asset. "
            "Community members become active custodians of biodiversity because a healthy wildlife population sustains their long-term livelihoods, incentivizing them to gather intelligence and report poachers. "
            "Dangers of exclusion: Historical 'fortress conservation' that fences off ancestral land and criminalizes traditional resource use creates deep socioeconomic resentment. "
            "Impoverished neighbours on the reserve perimeter, seeing zero benefits from wealthy foreign tourism while suffering human-wildlife conflict (elephants eating crops, lions killing cattle), are vulnerable to financial exploitation by criminal poaching syndicates."
        )
    }


def build_subskill_43(seed: int) -> Dict[str, Any]:
    """43_waste_generation_and_types: Municipal solid waste fractions: organic, plastics, paper, metals, and toxic e-waste."""
    rng = random.Random(seed)
    organic_pct = 40 + (seed % 8)
    plastic_pct = 15 + (seed % 5)

    return {
        "subskill_id": "43_waste_generation_and_types",
        "title": "Municipal Solid Waste Composition and E-Waste Toxicity",
        "question_text": (
            f"Municipal audits reveal that domestic refuse consists of {organic_pct}% organic waste, {plastic_pct}% single-use plastics, "
            "and an exponentially increasing fraction of electronic waste (e-waste). "
            "Classify municipal solid waste into biodegradable and non-biodegradable categories, "
            "and explain the hazardous environmental risks associated with disposing of discarded computers and smartphones in unlined dumps."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_sanitary_landfill_cross_section_svg(seed),
            "seed": seed,
            "organic_pct": organic_pct,
            "plastic_pct": plastic_pct,
            "labels": ["Organic Waste", "Plastics", "E-Waste", "Heavy Metal Leaching"]
        },
        "marking_schema": [
            {"points": 1, "description": "Biodegradable vs Non-biodegradable: Organic waste (food, garden refuse) can be decomposed naturally by microbes, whereas plastics, glass, and metals persist for centuries."},
            {"points": 1, "description": "E-waste toxic components: Circuit boards and batteries contain heavy metals (lead, cadmium, mercury, chromium) and brominated flame retardants."},
            {"points": 1, "description": "Leaching hazard: In unlined dumps, acidic rainwater leaches these neurotoxins into groundwater aquifers and rivers, bioaccumulating in human drinking water."}
        ],
        "hints": [
            {"tier": 1, "text": "Biodegradable rots away naturally; non-biodegradable stays forever. E-waste contains lead, mercury, and toxic battery chemicals."},
            {"tier": 2, "text": "Organic waste rots; plastics persist. E-waste leaks heavy metals like lead and cadmium into groundwater if not disposed of safely."},
            {"tier": 3, "text": "Define biodegradable vs non-biodegradable waste, and detail the heavy metals in e-waste (lead, mercury, cadmium) leaching into groundwater."}
        ],
        "correct_answer": (
            "Classification: "
            "- Biodegradable waste: Organic matter (food scraps, vegetable peelings, garden foliage, paper) that can be biochemically decomposed by saprotrophic bacteria and fungi into natural humus. "
            "- Non-biodegradable waste: Synthetic polymers (plastics like PET, PVC, polystyrene), glass, and metals that resist enzymatic microbial digestion and persist in the environment for centuries. "
            "E-waste hazards: Discarded electronics (laptops, phones, monitors) contain concentrated hazardous heavy metals and toxic chemicals (lead in solder, cadmium in rechargeable batteries, mercury in backlights, and brominated flame retardants). "
            "When dumped in unlined dumps, acidic leachate dissolves these neurotoxins, allowing them to percolate into underlying groundwater aquifers and drinking boreholes, causing kidney damage and neurological disorders in humans."
        )
    }


def build_subskill_44(seed: int) -> Dict[str, Any]:
    """44_landfill_anatomy_and_leachate: Engineered sanitary landfill design: clay liner, HDPE geomembrane, leachate drainage, and monitoring wells."""
    rng = random.Random(seed)
    svg = build_sanitary_landfill_cross_section_svg(seed)
    well_depth = 12 + (seed % 4)

    return {
        "subskill_id": "44_landfill_anatomy_and_leachate",
        "title": "Engineering Design of Sanitary Landfills and Leachate Management",
        "question_text": (
            f"An engineered sanitary landfill site utilizes a composite liner system and monitoring boreholes drilled {well_depth} meters deep into the water table. "
            "Define 'leachate' and explain how it forms inside waste cells, and describe how the combination of compacted clay and an HDPE geomembrane "
            "prevents groundwater contamination."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": svg,
            "seed": seed,
            "well_depth": well_depth,
            "labels": ["Clay Liner", "HDPE Geomembrane", "Leachate Drainage Pipe", "Monitoring Borehole"]
        },
        "marking_schema": [
            {"points": 1, "description": "Leachate formation: Rainwater percolates through compacted solid waste, dissolving soluble organic and inorganic toxins, forming a contaminated, toxic liquid."},
            {"points": 1, "description": "Composite liner: An impermeable high-density polyethylene (HDPE) plastic sheet backed by compacted bentonite clay forms a physical barrier that prevents fluid migration."},
            {"points": 1, "description": "Leachate collection & monitoring: Perforated pipes collect leachate for treatment ponds, while monitoring boreholes test groundwater for chemical contamination."}
        ],
        "hints": [
            {"tier": 1, "text": "Leachate is the toxic 'garbage tea' that forms when rain drips through a pile of trash."},
            {"tier": 2, "text": "The clay and plastic liner at the bottom stop the toxic liquid from soaking into groundwater aquifers. Perforated pipes carry it away to be treated."},
            {"tier": 3, "text": "Define leachate as contaminated percolating liquid, explain the impermeable HDPE and clay barrier, and describe drainage and test boreholes."}
        ],
        "correct_answer": (
            "Leachate definition: A highly toxic, noxious liquid formed when rainwater percolates through decomposing solid waste, dissolving and extracting soluble organic compounds, heavy metals, ammonia, and industrial chemicals. "
            "Engineered liner barrier: To protect subterranean groundwater, a modern sanitary landfill is built inside an excavated basin lined with a composite barrier consisting of: "
            "(1) A 1-meter thick layer of densely compacted, impermeable bentonite clay, overlain by "
            "(2) A thick, heavy-duty High-Density Polyethylene (HDPE) geomembrane liner. "
            "This impermeable combination prevents leachate from seeping into underlying aquifers. A network of perforated collection pipes above the liner collects the leachate and pumps it to treatment lagoons, while perimeter monitoring boreholes regularly test groundwater quality."
        )
    }


def build_subskill_45(seed: int) -> Dict[str, Any]:
    """45_landfill_methane_harvesting: Anaerobic microbial digestion generating landfill gas (CH4) and electricity cogeneration."""
    rng = random.Random(seed)
    ch4_pct = 50 + (seed % 6)
    mw_power = 6.5 + ((seed % 5) * 0.5)

    return {
        "subskill_id": "45_landfill_methane_harvesting",
        "title": "Anaerobic Landfill Gas Generation and Renewable Cogeneration",
        "question_text": (
            f"At the Bisasar Road landfill site in Durban, anaerobic digestion produces landfill gas containing {ch4_pct}% methane (CH₄), "
            f"which is harvested through perforated wells to generate {mw_power:.1f} MW of electricity. "
            "Explain the biological process by which methane is generated within deep landfill cells, and evaluate the environmental benefits "
            "of harvesting and burning methane rather than allowing it to vent passively into the atmosphere."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_sanitary_landfill_cross_section_svg(seed),
            "seed": seed,
            "ch4_pct": ch4_pct,
            "mw_power": mw_power,
            "labels": ["Anaerobic Digestion", "Methanogens", "CH₄ Extraction Well", "Electricity Cogeneration"]
        },
        "marking_schema": [
            {"points": 1, "description": "Anaerobic methanogenesis: Obligate anaerobic bacteria (methanogens) decompose buried organic waste in the absence of oxygen, producing methane (CH₄) and CO₂."},
            {"points": 1, "description": "Global warming mitigation: Methane has a global warming potential 28–36× greater than CO₂; combusting CH₄ to CO₂ drastically reduces overall warming potential."},
            {"points": 1, "description": "Renewable energy benefit: Displaces coal-generated electricity on the national grid and eliminates underground explosive gas accumulation hazards."}
        ],
        "hints": [
            {"tier": 1, "text": "Deep inside a packed dump there is no air (oxygen), so anaerobic bacteria make methane gas."},
            {"tier": 2, "text": "Burning methane for electricity produces CO₂, which is ~30 times less harmful as a greenhouse gas than raw methane escaping into the air."},
            {"tier": 3, "text": "Explain anaerobic methanogenesis, describe the 28–36× lower warming potential of converting CH₄ to CO₂ via combustion, and cite renewable power generation."}
        ],
        "correct_answer": (
            "Biological generation: Compacted waste is covered daily with soil, sealing off atmospheric oxygen. In these deep anoxic conditions, anaerobic methanogenic archaebacteria break down organic matter (food waste, paper) via anaerobic fermentation, generating landfill gas comprised of ~50% methane (CH₄) and ~50% carbon dioxide (CO₂). "
            "Environmental benefits: "
            "(1) Climate mitigation: Methane is a potent greenhouse gas with a Global Warming Potential ~28 to 36 times higher than carbon dioxide over a 100-year scale. Capturing and flaring/combusting methane converts it into CO₂ (CH₄ + 2O₂ → CO₂ + 2H₂O), reducing its radiative climate-forcing impact by ~96%. "
            "(2) Renewable energy: Feeding captured methane into gas turbines generates clean baseload electricity, displacing coal burning on the national Eskom grid and preventing subsurface gas migration that could cause lethal explosions."
        )
    }


def build_subskill_46(seed: int) -> Dict[str, Any]:
    """46_waste_management_hierarchy_5rs: The 5 Rs in descending order of environmental preference."""
    rng = random.Random(seed)
    svg = build_waste_hierarchy_pyramid_svg(seed)

    return {
        "subskill_id": "46_waste_management_hierarchy_5rs",
        "title": "The 5 Rs Waste Management Hierarchy",
        "question_text": (
            "The national waste management strategy enforces the 5 Rs waste hierarchy (Refuse, Reduce, Reuse, Recycle, Recover) "
            "in descending order of ecological preference before considering landfill disposal. "
            "Explain why 'Refusing' and 'Reducing' are placed at the apex of the hierarchy compared to 'Recycling', "
            "and provide a practical domestic example for each of the 5 Rs."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": svg,
            "seed": seed,
            "labels": ["Refuse", "Reduce", "Reuse", "Recycle", "Recover", "Landfill"]
        },
        "marking_schema": [
            {"points": 1, "description": "Hierarchy principle: Refusing and reducing prevent waste at source, consuming zero raw resources or energy, whereas recycling requires transport and industrial reprocessing energy."},
            {"points": 1, "description": "Refuse & Reduce examples: Refuse single-use plastic straws/bags; Reduce by purchasing bulk unpackaged goods and buying durable items."},
            {"points": 1, "description": "Reuse, Recycle & Recover examples: Reuse glass jars/shopping bags; Recycle sorted paper/cans/PET; Recover energy via landfill methane harvesting."}
        ],
        "hints": [
            {"tier": 1, "text": "Preventing garbage from being made in the first place is always better than trying to recycle it afterwards."},
            {"tier": 2, "text": "Recycling still uses electricity and water to melt down glass/plastic. Refusing single-use plastic uses zero resources."},
            {"tier": 3, "text": "Explain upstream prevention vs downstream recycling reprocessing energy, and provide a clear example for Refuse, Reduce, Reuse, Recycle, and Recover."}
        ],
        "correct_answer": (
            "Rationale: 'Refusing' and 'Reducing' occupy the top tier because they prevent waste generation at the source. They eliminate the extraction of virgin raw materials, industrial manufacturing pollution, and transportation energy. "
            "In contrast, 'Recycling' is a downstream remediation process that still consumes significant electrical energy, water, and fuel to collect, sort, melt, and re-manufacture materials. "
            "Practical domestic examples: "
            "1. Refuse: Declining single-use plastic carrier bags and polystyrene take-away containers at shops. "
            "2. Reduce: Buying food items in bulk to eliminate individual packaging and printing double-sided. "
            "3. Reuse: Washing and refilling glass mayonnaise jars to store pantry spices and using durable tote bags. "
            "4. Recycle: Separating clean aluminium soda cans, paper cardboard, and plastic PET bottles for collection. "
            "5. Recover: Capturing methane gas from municipal landfills to generate electricity, or incinerating non-recyclables in waste-to-energy plants."
        )
    }


def build_subskill_47(seed: int) -> Dict[str, Any]:
    """47_recycling_economics_and_informal_waste_pickers: Material recycling cycles and the socio-economic contribution of informal waste reclaimers in SA."""
    rng = random.Random(seed)
    reclaimer_count = 60000 + (seed % 10) * 3000
    diverted_pct = 80 + (seed % 8)

    return {
        "subskill_id": "47_recycling_economics_and_informal_waste_pickers",
        "title": "Recycling Economics and the Role of Informal Waste Reclaimers",
        "question_text": (
            f"Over {reclaimer_count} informal waste reclaimers ('waste pickers') operate in South African municipalities, "
            f"diverting an estimated {diverted_pct}% of all post-consumer paper and packaging from reaching municipal landfills. "
            "Explain the environmental and economic value of informal waste reclaimers to municipalities, "
            "and describe how recycling aluminium cans saves over 95% of the energy needed to produce virgin metal from bauxite ore."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "reclaimer_count": reclaimer_count,
            "diverted_pct": diverted_pct,
            "labels": ["Waste Reclaimers", "Landfill Airspace", "Aluminium Recycling", "Bauxite Energy Savings"]
        },
        "marking_schema": [
            {"points": 1, "description": "Municipal and environmental value: Reclaimers divert millions of tonnes of recyclables, extending landfill operational lifespans and saving municipalities billions in waste transport and tipping costs."},
            {"points": 1, "description": "Livelihood creation: Provides crucial green informal income and subsistence livelihoods for unemployed urban residents through the sale of sorted materials to buy-back centres."},
            {"points": 1, "description": "Aluminium energy savings: Smelting bauxite ore into virgin aluminium requires intense electrolysis at high temperatures; remelting scrap cans requires only 5% of that electrical energy, slashing CO₂ emissions."}
        ],
        "hints": [
            {"tier": 1, "text": "Think of the people pushing large carts of cardboard and plastic. How do they save the city money and space?"},
            {"tier": 2, "text": "They save landfill space and provide their own livelihood. Melting old aluminium cans takes 95% less electricity than mining bauxite rock."},
            {"tier": 3, "text": "State the conservation of municipal landfill airspace, informal economic livelihoods, and the 95% energy reduction of remelting aluminium vs virgin bauxite smelting."}
        ],
        "correct_answer": (
            "Value of waste reclaimers: Informal waste reclaimers collect, sort, and transport high volumes of recyclable paper, cardboard, PET plastic, and metals directly to commercial buy-back centers. "
            "They divert millions of tonnes of solid waste, saving municipalities hundreds of millions of rands in waste management and transport costs while dramatically extending the operational lifespan ('airspace') of municipal landfills. "
            "It also provides an honest, vital subsistence livelihood and economic safety net for tens of thousands of marginalized, unemployed workers. "
            "Aluminium energy savings: Extracting virgin aluminium metal from raw bauxite ore requires intensive strip mining and extreme electrical energy for high-temperature Hall-Héroult electrolysis. "
            "In contrast, remelting used aluminium beverage cans simply melts existing metal, using only 5% of the energy required for virgin smelting, cutting greenhouse gas emissions by 95%."
        )
    }


def build_subskill_48(seed: int) -> Dict[str, Any]:
    """48_nuclear_waste_disposal_koeberg_vaalputs: High-level spent fuel pools at Koeberg vs low/intermediate radioactive waste burial at Vaalputs."""
    rng = random.Random(seed)
    halflife_yrs = 24000
    vaalputs_depth_m = 8 + (seed % 4)

    return {
        "subskill_id": "48_nuclear_waste_disposal_koeberg_vaalputs",
        "title": "Nuclear Waste Disposal: Koeberg Nuclear Plant and Vaalputs Repository",
        "question_text": (
            f"Koeberg Nuclear Power Station stores high-level radioactive spent fuel containing isotopes with half-lives exceeding {halflife_yrs} years, "
            f"while low- and intermediate-level radioactive waste is entombed at the Vaalputs National Radioactive Waste Disposal Facility {vaalputs_depth_m} meters deep. "
            "Distinguish between high-level and low/intermediate-level nuclear waste, describe the temporary storage of spent fuel rods at Koeberg, "
            "and explain why the geological conditions at Vaalputs in the Northern Cape were selected for long-term radioactive burial."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_sanitary_landfill_cross_section_svg(seed),
            "seed": seed,
            "halflife_yrs": halflife_yrs,
            "vaalputs_depth_m": vaalputs_depth_m,
            "labels": ["High-Level Spent Fuel", "Low-Level Waste", "Koeberg Fuel Pool", "Vaalputs Geology"]
        },
        "marking_schema": [
            {"points": 1, "description": "Waste classification: High-level waste (irradiated uranium spent fuel rods) is intensely radioactive and thermally hot; low/intermediate waste comprises contaminated protective clothing, filters, and tools."},
            {"points": 1, "description": "Koeberg storage: Spent fuel rods are submerged in deep, circulating borated water pools to absorb heat and radiation, followed by transfer to dry reinforced concrete storage casks."},
            {"points": 1, "description": "Vaalputs geology: Hyper-arid desert with minimal rainfall (<100 mm/yr), very deep groundwater table, geologically stable bedrock with zero seismic fault activity, and impermeable clay preventing radionuclide leaching."}
        ],
        "hints": [
            {"tier": 1, "text": "High-level waste is the radioactive fuel itself; low-level waste is the gloves and tools. Vaalputs is in a bone-dry desert with no earthquakes."},
            {"tier": 2, "text": "Fuel rods are cooled in water pools at Koeberg. Vaalputs is chosen because it is dry, has no earthquakes, and deep groundwater."},
            {"tier": 3, "text": "Contrast high-level spent fuel with low-level contaminated gear, describe borated pool cooling, and explain the arid, seismically stable geology of Vaalputs."}
        ],
        "correct_answer": (
            "Classification: "
            "- High-level waste: Irradiated spent nuclear fuel rods containing fission products (e.g. Plutonium-239, Caesium-137) that are intensely radioactive, thermally hot, and remain hazardous for tens of thousands of years. "
            "- Low- and intermediate-level waste: Lightly contaminated operational equipment (filters, protective gloves, lab coats, piping) with lower radioactivity and shorter half-lives. "
            "Storage at Koeberg: Spent fuel assemblies removed from the reactor core are submerged inside deep on-site pools filled with borated water, which provides continuous cooling for thermal decay heat and shields against gamma radiation. After several years of cooling, they are moved to dry, shielded reinforced concrete casks. "
            "Geological suitability of Vaalputs: Located in the Namaqualand desert of the Northern Cape, Vaalputs offers: "
            "(1) An extremely arid climate with minimal rainfall (<100 mm/year) and high evaporation, ensuring no water percolates downward. "
            "(2) A deep groundwater table (>50 m deep) separated by thick, impermeable clay layers that bind any accidental radioactive leaks. "
            "(3) Stable ancient continental crust with zero active seismic fault lines, eliminating earthquake risks."
        )
    }


def build_subskill_49(seed: int) -> Dict[str, Any]:
    """49_carbon_tax_polluter_pays_principle: Extended Producer Responsibility (EPR), landfill tipping fees, and economic deterrence."""
    rng = random.Random(seed)
    tipping_fee = 350 + (seed % 10) * 20

    return {
        "subskill_id": "49_carbon_tax_polluter_pays_principle",
        "title": "Polluter Pays Principle and Extended Producer Responsibility (EPR)",
        "question_text": (
            f"Municipalities charge landfill tipping fees of R{tipping_fee} per tonne of commercial refuse, "
            "while national regulations enforce Extended Producer Responsibility (EPR) on plastic packaging and electronic manufacturers. "
            "Explain how the 'Polluter Pays' principle and EPR schemes create economic incentives for manufacturers to adopt eco-design and circular packaging."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "tipping_fee": tipping_fee,
            "labels": ["Polluter Pays", "EPR", "Tipping Fees", "Circular Economy"]
        },
        "marking_schema": [
            {"points": 1, "description": "Polluter Pays principle: Requires those who generate pollution or environmental degradation to bear the financial costs of containment, cleanup, and disposal."},
            {"points": 1, "description": "Extended Producer Responsibility (EPR): Mandates that manufacturers remain legally and financially responsible for the post-consumer collection, recycling, and disposal of products they place on the market."},
            {"points": 1, "description": "Eco-design incentive: Producers redesign packaging to be lightweight, biodegradable, and easily recyclable to minimize their EPR levies and municipal disposal fees."}
        ],
        "hints": [
            {"tier": 1, "text": "If a factory has to pay for the plastic bottles it sells after customers throw them away, what will the factory do?"},
            {"tier": 2, "text": "They will redesign their bottles to use less plastic and be 100% recyclable so they pay less fees."},
            {"tier": 3, "text": "Explain internalizing environmental costs under Polluter Pays, producer lifecycle accountability under EPR, and the incentive for circular eco-design."}
        ],
        "correct_answer": (
            "The 'Polluter Pays' principle dictates that the party responsible for creating environmental pollution and waste must cover the full economic costs of its management, treatment, and ecological remediation, preventing these costs from being shifted onto the public. "
            "Extended Producer Responsibility (EPR) extends a producer's legal and financial liability for a product to the post-consumer stage of its life cycle. "
            "Under EPR regulations, manufacturers and brand owners must pay financial levies based on the volume of packaging or electronics they sell, which funds national collection and recycling networks. "
            "Eco-design incentive: Because EPR fees are scaled by the environmental burden of the material, companies are strongly motivated to adopt circular eco-design: reducing packaging volume, eliminating toxic dyes, and switching to 100% recyclable or compostable materials to minimize fees."
        )
    }


def build_subskill_50(seed: int) -> Dict[str, Any]:
    """50_environmental_impact_assessment_eia: The EIA process: screening, scoping, specialist studies, public participation, and EMP."""
    rng = random.Random(seed)
    buffer_zone_m = 100 + (seed % 10) * 10

    return {
        "subskill_id": "50_environmental_impact_assessment_eia",
        "title": "The Environmental Impact Assessment (EIA) Process",
        "question_text": (
            f"A proposed industrial development near an estuary requires a full Environmental Impact Assessment (EIA) including a {buffer_zone_m} m ecological buffer zone. "
            "Outline the sequential stages of the EIA process (Screening, Scoping, Specialist Studies, Public Participation, Environmental Management Plan), "
            "and explain why the inclusion of 'Interested and Affected Parties (I&APs)' is legally mandatory under South African environmental law."
        ),
        "diagram_spec": {
            "kind": "inline_svg", "diagram_role": "context", "type": "vector_2d_or_graph",
            "svg": build_waste_hierarchy_pyramid_svg(seed),
            "seed": seed,
            "buffer_zone_m": buffer_zone_m,
            "labels": ["EIA Process", "Scoping Phase", "Specialist Studies", "Public Participation", "EMP"]
        },
        "marking_schema": [
            {"points": 1, "description": "Sequential EIA stages: Screening (determining necessity) → Scoping (identifying key environmental issues) → Specialist Impact Assessment (hydrology, ecology, social)."},
            {"points": 1, "description": "Mitigation & EMP: Authoring an Environmental Management Plan (EMP) establishing binding measures to avoid, minimize, or rehabilitate environmental damage."},
            {"points": 1, "description": "Public Participation (I&APs): Mandatory democratic consultation ensuring local communities, indigenous landowners, and civil society can voice objections and protect their constitutional right to a healthy environment."}
        ],
        "hints": [
            {"tier": 1, "text": "Trace the steps from deciding if an EIA is needed to studying the birds and water, talking to the public, and writing the environmental rules."},
            {"tier": 2, "text": "Stages: Screening, Scoping, Specialist studies, Public participation, EMP. The public has a constitutional right to be consulted."},
            {"tier": 3, "text": "List the sequential EIA phases, explain the Environmental Management Plan (EMP), and cite Section 24 constitutional rights requiring public participation."}
        ],
        "correct_answer": (
            "Sequential stages of an EIA: "
            "1. Screening: Determining whether the proposed development is a listed activity requiring a Basic Assessment or a Full Scoping and Environmental Impact Report (S&EIR). "
            "2. Scoping: Identifying the critical environmental, social, and economic issues, identifying alternatives, and setting the terms of reference for specialists. "
            "3. Specialist Studies: Independent experts (botanists, hydrologists, heritage specialists) conduct scientific fieldwork to measure baseline conditions and predict positive and negative impacts. "
            "4. Environmental Management Plan (EMP): Compiling a legally binding set of conditions, monitoring schedules, and mitigation hierarchies (avoid, minimize, remediate, offset) for the construction and operational phases. "
            "Why Public Participation is mandatory: Section 24 of the South African Constitution guarantees everyone the right to an environment that is not harmful to health or well-being. "
            "Consulting Interested and Affected Parties (I&APs) ensures transparent governance, allows adjacent communities to highlight local indigenous knowledge and livelihood risks, and guarantees that developers cannot secretly degrade shared communal ecosystems."
        )
    }

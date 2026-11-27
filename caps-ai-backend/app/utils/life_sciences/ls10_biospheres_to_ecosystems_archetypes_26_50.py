"""Grade 10 Life Sciences: Biospheres to ecosystems (Subskills 26-50)

Grounding: curriculum_docs_auto/LifeSciences_Gr10/Term 3/01. Biospheres to ecosystems.md
Diagram policy: VECTOR_2D_OR_GRAPH (seed-varied inline vector SVGs).

Covers:
26_energy_flow_solar_capture_unidirectional
27_food_chain_linear_trophic_transfer
28_food_web_complexity_and_connectivity
29_trophic_levels_t1_to_t4_roles
30_ecological_pyramid_of_numbers_upright_inverted
31_ecological_pyramid_of_biomass_dry_mass
32_ecological_pyramid_of_energy_invariable_upright
33_lindeman_ten_percent_energy_rule_math
34_trophic_efficiency_metabolic_heat_dissipation
35_hydrological_water_cycle_pathways
36_carbon_cycle_fixation_and_respiration
37_carbon_cycle_fossil_fuel_combustion_ocean_sink
38_enhanced_greenhouse_effect_climate_forcing
39_nitrogen_cycle_atmospheric_fixation_rhizobium
40_nitrogen_cycle_nitrification_nitrosomonas_nitrobacter
41_nitrogen_cycle_assimilation_and_denitrification
42_oxygen_cycle_photosynthesis_vs_respiration
43_decomposers_and_saprophytes_nutrient_recycling
44_ecotourism_opportunities_in_south_africa
45_ecotourism_environmental_impacts_mitigation
46_alien_invasive_species_impact_on_biomes
47_fire_as_an_ecological_driver_in_fynbos_grassland
48_indigenous_knowledge_veldfire_management
49_capstone_ecosystem_energy_and_nutrient_synthesis
50_diagnostic_misconception_trophic_and_nutrient_misconceptions
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls10_biospheres_common import (
    from_variants,
    make_q,
    svg_graph,
    svg_pyramid,
)


def _b26(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "How does energy move through an ecosystem compared with chemical nutrients?",
         "a": "Energy flows in one direction and is eventually dissipated as metabolic heat, whereas chemical nutrients cycle repeatedly between biotic and abiotic pools.",
         "d": ["Energy cycles indefinitely while chemical nutrients are destroyed.",
               "Both energy and nutrients cycle infinitely without loss.",
               "Neither energy nor nutrients can move between organisms."]},
        {"q": "What is the primary original source of almost all energy flowing through Earth's biospheres?",
         "a": "Solar radiant energy captured by chlorophyll during photosynthesis.",
         "d": ["Geothermal volcanic heat only.", "Chemical energy stored in fossil fuels.", "Tidal gravity from the moon."]},
        {"q": "Why can energy not be recycled in an ecosystem?",
         "a": "Thermodynamics dictates that energy transformations are not 100% efficient, and dissipated heat cannot be recaptured by producers.",
         "d": ["Because producers destroy energy.", "Because decomposers turn energy into soil.", "Because herbivores absorb all solar rays and convert them into mineral soil."]},
    ]
    return from_variants(seed, "26", "26_energy_flow_solar_capture_unidirectional", V,
                         ["energy_cycles_misconception"],
                         ["Energy flows unidirectionally.", "Nutrients cycle.", "Heat cannot be reused by plants."])


def _b27(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "In a savanna food chain: Acacia leaves -> Impala -> Cheetah -> Lion, what is the specific role of the impala?",
         "a": "Primary consumer (herbivore) transferring chemical energy from the producer to the secondary consumer.",
         "d": ["Primary producer converting light to glucose.", "Tertiary top carnivore.", "Saprophyte recycling leaf litter."]},
        {"q": "What do the arrows in a food chain diagram indicate?",
         "a": "The direction of energy and matter transfer from the organism eaten to the organism that eats it.",
         "d": ["Which organism chases which.", "The evolutionary age of the species.", "The direction of water flow."]},
        {"q": "Which of the following represents a valid linear marine food chain?",
         "a": "Phytoplankton -> Zooplankton -> Sardine -> Cape Fur Seal -> Great White Shark.",
         "d": ["Great White Shark -> Cape Fur Seal -> Sardine -> Phytoplankton.",
               "Zooplankton -> Phytoplankton -> Great White Shark -> Sardine.",
               "Sardine -> Zooplankton -> Phytoplankton -> Sunlight."]},
    ]
    return from_variants(seed, "27", "27_food_chain_linear_trophic_transfer", V,
                         ["food_chain_arrow_direction_confusion"],
                         ["Arrows point to the consumer.", "Producers start the chain.", "Primary consumers eat producers."])


def _b28(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    top_pred = rng.choice(["Leopard", "Cheetah", "Caracal"])
    herb = rng.choice(["Impala", "Springbok", "Steenbok"])
    nodes = {
        "Grass": (150, 290), "Acacia": (350, 290), "Shrub": (550, 290),
        "Grasshopper": (150, 200), herb: (350, 200), "Baboon": (550, 200),
        "Guinea Fowl": (250, 110), top_pred: (450, 110)
    }
    edges = [
        ("Grass", "Grasshopper"), ("Grass", herb), ("Acacia", herb), ("Shrub", "Baboon"),
        ("Grasshopper", "Guinea Fowl"), ("Guinea Fowl", top_pred), (herb, top_pred), ("Baboon", top_pred)
    ]
    spec_ = svg_graph(seed, f"Savanna Food Web Model ({top_pred} apex)", nodes, edges, h=330)

    prompt = (
        f"Refer to the food web schematic below.\n\n"
        f"If a prolonged drought severely reduces the **Grass** and **Acacia** populations, which immediate effect is predicted for the **{top_pred}** and **{herb}** populations?"
    )
    correct = (
        f"The {herb} population declines rapidly due to starvation, which subsequently reduces prey availability and causes a delayed decline in the {top_pred} population."
    )
    options = [
        correct,
        f"The {top_pred} population immediately increases because it switches entirely to photosynthesis.",
        f"The {herb} population flourishes because grass competition is eliminated.",
        f"Neither population is affected because food webs operate with zero dependency on autotrophs."
    ]
    rng.shuffle(options)
    return make_q(
        seed=seed, num="28", archetype="28_food_web_complexity_and_connectivity",
        prompt=prompt, correct=correct, options=options, diagram_spec=spec_,
        tags=["food_web_perturbation_misconception"],
        hints=["Producers support the herbivores directly.", "Top predators rely on prey numbers.", "Trace the arrows from grass and acacia."],
        marks=3,
        worked_solution=(
            f"1. Grass and Acacia are primary producers.\n"
            f"2. Reduction in producers directly starves primary consumers ({herb}).\n"
            f"3. Apex predators ({top_pred}) subsequently face prey depletion."
        ),
        steps=["Trace producer loss to primary consumers", "Trace primary consumer decline to predators", "Deduce trophic cascading effect"]
    )


def _b29(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Trophic levels categorize organisms according to their feeding position. Which pairing correctly maps trophic level (T) to ecological designation?",
         "a": "T1 = Autotrophic Producers; T2 = Herbivorous Primary Consumers; T3 = Secondary Consumers; T4 = Tertiary Consumers.",
         "d": ["T1 = Apex Predators; T2 = Carnivores; T3 = Herbivores; T4 = Plants.",
               "T1 = Decomposers; T2 = Plants; T3 = Herbivores; T4 = Carnivores.",
               "T1 = Herbivores; T2 = Producers; T3 = Top Carnivores; T4 = Decomposers."]},
        {"q": "Can an organism occupy more than one trophic level in the same ecosystem?",
         "a": "Yes; omnivores consume both plant tissues (acting as T2) and animal tissues (acting as T3 or T4).",
         "d": ["No; genetic restrictions fix every species into exactly one invariant level.",
               "Yes; but only if the organism is an obligate producer that also eats rocks.",
               "No; only decomposers can switch trophic positions."]},
        {"q": "Why are food chains in terrestrial ecosystems rarely longer than four or five trophic levels?",
         "a": "Massive metabolic energy dissipation at each step leaves insufficient energy at the summit to sustain a viable higher population.",
         "d": ["Because animals run out of physical space to stand.",
               "Because top carnivores produce toxins that poison higher animals.",
               "Because sunlight stops working after five organisms."]},
    ]
    return from_variants(seed, "29", "29_trophic_levels_t1_to_t4_roles", V,
                         ["trophic_level_fixed_slot_misconception"],
                         ["T1 is always the producer.", "T2 feeds on T1.", "Omnivores feed at multiple levels."])


def _b30(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    is_inverted = (seed % 2 == 1)
    if is_inverted:
        levels = [("T1: Single Oak/Acacia Tree", "1 individual"), ("T2: Herbivorous Aphids/Caterpillars", "10,000 individuals"), ("T3: Insectivorous Birds", "120 individuals"), ("T4: Sparrowhawks", "2 individuals")]
        title = "Inverted / Parasitic Pyramid of Numbers"
        q = "Refer to the pyramid of numbers below.\n\nExplain why the base of this pyramid of numbers is narrower than the second trophic level."
        corr = "A single massive producer (such as one mature tree) can provide sufficient biomass and energy to sustain thousands of tiny herbivorous insects."
        wrongs = [
            "Because the tree is a secondary consumer that eats birds.",
            "Because numbers pyramids are always upside down due to gravity.",
            "Because insects photosynthesise more energy than the tree."
        ]
    else:
        levels = [("T1: Grass Plants", "1,500,000 individuals"), ("T2: Grasshoppers", "200,000 individuals"), ("T3: Lizards", "90,000 individuals"), ("T4: Hawks", "5 individuals")]
        title = "Upright Pyramid of Numbers"
        q = "Refer to the pyramid of numbers below.\n\nWhat accounts for the progressive decrease in individual counts from T1 to T4?"
        corr = "Due to the 90% energy loss between successive trophic steps, far fewer large predators can be sustained by the remaining available energy."
        wrongs = [
            "Producers reproduce slower than top predators.",
            "Predators are physically smaller and require fewer calories.",
            "Decomposers eliminate 99% of top predators before maturity."
        ]

    spec_ = svg_pyramid(seed, title, levels, inverted=is_inverted, color="#2563EB")
    opts = [corr] + wrongs
    rng.shuffle(opts)
    return make_q(
        seed=seed, num="30", archetype="30_ecological_pyramid_of_numbers_upright_inverted",
        prompt=q, correct=corr, options=opts, diagram_spec=spec_,
        tags=["pyramid_of_numbers_always_upright_fallacy"],
        hints=["Numbers count individual bodies regardless of size.", "A single large tree can support thousands of small insects.", "Energy loss restricts apex abundance."],
        marks=3,
        worked_solution=f"Explanation: {corr}",
        steps=["Inspect base width and trophic labels", "Evaluate body size vs population count", "Explain structural divergence from standard pyramids"]
    )


def _b31(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    is_marine_inverted = (seed % 2 == 1)
    if is_marine_inverted:
        levels = [("T1: Marine Phytoplankton", "4 g/m² dry mass"), ("T2: Zooplankton & Small Fish", "21 g/m² dry mass")]
        title = "Inverted Marine Pyramid of Biomass"
        q = "Refer to the marine biomass pyramid below.\n\nWhy can a tiny standing crop of phytoplankton support a larger standing crop of zooplankton?"
        corr = "Phytoplankton have extraordinarily high turnover and reproductive rates, producing biomass rapidly enough to replace what is consumed despite low standing biomass."
        wrongs = [
            "Zooplankton do not eat phytoplankton and obtain calories from seawater minerals.",
            "Marine ecosystems violate the laws of thermodynamics.",
            "Phytoplankton dry mass contains pure gold that magnifies calories."
        ]
    else:
        levels = [("T1: Terrestrial Grassland Vegetation", "800 g/m² dry mass"), ("T2: Herbivores (Impala/Zebra)", "45 g/m² dry mass"), ("T3: Carnivores (Lions/Hyenas)", "2 g/m² dry mass")]
        title = "Upright Terrestrial Pyramid of Biomass"
        q = "Refer to the terrestrial biomass pyramid below.\n\nWhat does the progressive narrowing of dry biomass at higher trophic levels demonstrate?"
        corr = "Only a fraction of organic biomass is converted into consumer tissue, as most is metabolized for cellular respiration or excreted."
        wrongs = [
            "Higher trophic levels weigh less because carnivores are made of helium.",
            "Plants actively destroy consumer tissues via allelopathy.",
            "Total mass increases at the top due to bioaccumulation."
        ]

    spec_ = svg_pyramid(seed, title, levels, inverted=is_marine_inverted, color="#D97706")
    opts = [corr] + wrongs
    rng.shuffle(opts)
    return make_q(
        seed=seed, num="31", archetype="31_ecological_pyramid_of_biomass_dry_mass",
        prompt=q, correct=corr, options=opts, diagram_spec=spec_,
        tags=["standing_crop_vs_turnover_confusion"],
        hints=["Biomass is dry organic weight.", "Phytoplankton reproduce and turn over in hours.", "Terrestrial biomass pyramids are normally upright."],
        marks=3,
        worked_solution=f"Biomass dynamics: {corr}",
        steps=["Examine biomass units (g/m²)", "Contrast standing crop with reproductive turnover rate", "Deduce ecological sustainability"]
    )


def _b32(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scale = rng.choice([1000000, 500000, 2000000])
    l1 = f"{scale:,} kJ"
    l2 = f"{int(scale * 0.1):,} kJ"
    l3 = f"{int(scale * 0.01):,} kJ"
    l4 = f"{int(scale * 0.001):,} kJ"
    levels = [
        ("T1: Autotrophic Producers", l1),
        ("T2: Herbivorous Primary Consumers", l2),
        ("T3: Secondary Consumers", l3),
        ("T4: Tertiary Apex Consumers", l4)
    ]
    spec_ = svg_pyramid(seed, "Ecological Pyramid of Energy (kJ/m²/yr)", levels, inverted=False, color="#10B981")

    prompt = (
        "Refer to the ecological pyramid of energy below.\n\n"
        "Explain why a **pyramid of energy is ALWAYS upright** and can NEVER be inverted under any natural circumstances."
    )
    correct = (
        "In accordance with the Second Law of Thermodynamics, energy transformations are inefficient; energy is degraded and lost as metabolic heat at every trophic transfer, so energy content inevitably decreases up the pyramid."
    )
    options = [
        correct,
        "Because top predators deliberately fast to prevent energy overload.",
        "Because producers absorb chemical heat emitted by tertiary consumers.",
        "Because pyramids of energy measure the physical height of canopy trees rather than kilojoules."
    ]
    rng.shuffle(options)
    return make_q(
        seed=seed, num="32", archetype="32_ecological_pyramid_of_energy_invariable_upright",
        prompt=prompt, correct=correct, options=options, diagram_spec=spec_,
        tags=["pyramid_of_energy_inversion_fallacy"],
        hints=["Energy cannot be created from nothing.", "Metabolic heat is lost at every step.", "A higher level can never contain more energy than the level below it."],
        marks=3,
        worked_solution=(
            "1. Energy enters as solar radiation captured by T1.\n"
            "2. Each trophic level consumes ~90% of energy in respiration and metabolic heat.\n"
            "3. Only ~10% is stored as new biomass, making inversion thermodynamically impossible."
        ),
        steps=["Recall 2nd Law of Thermodynamics", "Account for metabolic heat loss at each tier", "Conclude why energy pyramids are strictly upright"]
    )


def _b33(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    gross_energy = rng.choice([50000, 80000, 120000, 250000])
    p_energy = gross_energy
    h_energy = int(p_energy * 0.10)
    c_energy = int(h_energy * 0.10)
    top_energy = int(c_energy * 0.10)

    prompt = (
        f"In a Highveld grassland ecosystem, autotrophic producers fix **{p_energy:,} kJ** of radiant energy into chemical tissue.\n\n"
        f"Applying Lindeman's 10% ecological efficiency rule, calculate the energy theoretically available to:\n"
        f"1. Primary consumers (herbivores)\n"
        f"2. Tertiary consumers (top predators)"
    )
    correct = f"Primary consumers: {h_energy:,} kJ; Tertiary consumers: {top_energy:,} kJ."
    options = [
        correct,
        f"Primary consumers: {int(p_energy * 0.5):,} kJ; Tertiary consumers: {int(p_energy * 0.25):,} kJ.",
        f"Primary consumers: {c_energy:,} kJ; Tertiary consumers: {h_energy:,} kJ.",
        f"Primary consumers: {p_energy:,} kJ; Tertiary consumers: {p_energy:,} kJ."
    ]
    rng.shuffle(options)
    return make_q(
        seed=seed, num="33", archetype="33_lindeman_ten_percent_energy_rule_math",
        prompt=prompt, correct=correct, options=options, diagram_spec=None,
        tags=["ten_percent_arithmetic_cascade_error"],
        hints=["Primary consumers get 10% of producer energy (multiply by 0.10).", "Secondary consumers get 10% of primary.", "Tertiary consumers get 10% of secondary (total 0.1%)."],
        marks=3,
        worked_solution=(
            f"1. Primary consumers (T2) = 10% of {p_energy:,} kJ = {h_energy:,} kJ.\n"
            f"2. Secondary consumers (T3) = 10% of {h_energy:,} kJ = {c_energy:,} kJ.\n"
            f"3. Tertiary consumers (T4) = 10% of {c_energy:,} kJ = {top_energy:,} kJ."
        ),
        steps=["Multiply producer value by 0.10 for T2", "Multiply T2 by 0.10 for T3", "Multiply T3 by 0.10 for T4"]
    )


def _b34(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "If 90% of energy is lost between trophic levels, into what main forms is this non-transferred energy dissipated?",
         "a": "Metabolic heat generated during cellular respiration, unassimilated waste materials (faeces/urine), and unconsumed tissues.",
         "d": ["Direct nuclear transmutation into new carbon atoms.",
               "Storage in permanent magnetic fields around the organism.",
               "Complete destruction of mass with zero thermal footprint."]},
        {"q": "Why does an endothermic mammal (e.g. wild dog) transfer a smaller percentage of consumed calories to new biomass than an ectothermic reptile (e.g. crocodile)?",
         "a": "Endotherms expend a massive proportion of metabolic energy generating internal heat to maintain a constant body temperature.",
         "d": ["Crocodiles lack cellular respiration entirely.",
               "Wild dogs store all energy as skeletal bones that never decay.",
               "Endotherms cannot digest organic carbohydrates."]},
        {"q": "What is the ecological consequence of the 90% metabolic energy dissipation across successive trophic tiers?",
         "a": "Ecosystems require a vast biomass base of autotrophs to support a very small population of top carnivores.",
         "d": ["Herbivores always outnumber producers by ten to one.",
               "Decomposers starve due to lack of organic substrate.",
               "Apex carnivores photosynthesise during winter months."]},
    ]
    return from_variants(seed, "34", "34_trophic_efficiency_metabolic_heat_dissipation", V,
                         ["heat_energy_recycling_fallacy"],
                         ["90% is lost to respiration, heat and waste.", "Endotherms spend high energy on thermoregulation.", "Top carnivores require vast primary production bases."])


def _b35(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    nodes = {
        "Atmosphere (Vapour)": (350, 60),
        "Clouds (Condensation)": (160, 130),
        "Precipitation": (160, 220),
        "Oceans & Dams": (160, 310),
        "Terrestrial Vegetation": (540, 240),
        "Groundwater Table": (350, 310)
    }
    edges = [
        ("Atmosphere (Vapour)", "Clouds (Condensation)"),
        ("Clouds (Condensation)", "Precipitation"),
        ("Precipitation", "Oceans & Dams"),
        ("Precipitation", "Terrestrial Vegetation"),
        ("Precipitation", "Groundwater Table"),
        ("Oceans & Dams", "Atmosphere (Vapour)"),
        ("Terrestrial Vegetation", "Atmosphere (Vapour)"),
        ("Groundwater Table", "Oceans & Dams")
    ]
    labels = {
        ("Oceans & Dams", "Atmosphere (Vapour)"): "Evaporation",
        ("Terrestrial Vegetation", "Atmosphere (Vapour)"): "Transpiration",
        ("Atmosphere (Vapour)", "Clouds (Condensation)"): "Condensation",
        ("Clouds (Condensation)", "Precipitation"): "Rain / Snow"
    }
    spec_ = svg_graph(seed, "Hydrological (Water) Cycle Model", nodes, edges, edge_labels=labels, h=360)

    prompt = (
        "Refer to the hydrological cycle diagram below.\n\n"
        "Identify the primary biological process by which land vegetation releases water vapour back into the atmospheric reservoir."
    )
    correct = "Transpiration (evaporation of water from stomata on aerial plant leaves)."
    options = [
        correct,
        "Percolation through vascular phloem tubes.",
        "Cellular glycolysis during anaerobic fermentation.",
        "Sublimation of mineral salts from root hairs."
    ]
    rng.shuffle(options)
    return make_q(
        seed=seed, num="35", archetype="35_hydrological_water_cycle_pathways",
        prompt=prompt, correct=correct, options=options, diagram_spec=spec_,
        tags=["transpiration_evaporation_conflation"],
        hints=["Plants lose water vapour through stomata.", "The process is driven by evaporation and diffusion.", "Transpiration pulls water from the roots."],
        marks=2,
        worked_solution="Biological water loss to the atmosphere from leaves is transpiration.",
        steps=["Locate Terrestrial Vegetation node", "Trace arrow to Atmosphere", "Identify process as Transpiration"]
    )


def _b36(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    nodes = {
        "Atmospheric CO2": (350, 60),
        "Autotrophs (Producers)": (160, 180),
        "Consumers (Animals)": (350, 230),
        "Decomposers (Soil)": (540, 180)
    }
    edges = [
        ("Atmospheric CO2", "Autotrophs (Producers)"),
        ("Autotrophs (Producers)", "Consumers (Animals)"),
        ("Autotrophs (Producers)", "Atmospheric CO2"),
        ("Consumers (Animals)", "Atmospheric CO2"),
        ("Autotrophs (Producers)", "Decomposers (Soil)"),
        ("Consumers (Animals)", "Decomposers (Soil)"),
        ("Decomposers (Soil)", "Atmospheric CO2")
    ]
    labels = {
        ("Atmospheric CO2", "Autotrophs (Producers)"): "Photosynthesis",
        ("Autotrophs (Producers)", "Atmospheric CO2"): "Respiration",
        ("Consumers (Animals)", "Atmospheric CO2"): "Respiration",
        ("Decomposers (Soil)", "Atmospheric CO2"): "Decomposition"
    }
    spec_ = svg_graph(seed, "Biogeochemical Carbon Cycle Fluxes", nodes, edges, edge_labels=labels, h=340)

    prompt = (
        "Refer to the carbon cycle diagram below.\n\n"
        "Which single biological pathway is responsible for removing inorganic carbon dioxide from the atmosphere and converting it into organic carbohydrates?"
    )
    correct = "Photosynthesis carried out by autotrophic producers."
    options = [
        correct,
        "Aerobic respiration in mitochondria of consumers.",
        "Methanogenesis by anaerobic archaea in wetlands.",
        "Combustion of bituminous coal in power plants."
    ]
    rng.shuffle(options)
    return make_q(
        seed=seed, num="36", archetype="36_carbon_cycle_fixation_and_respiration",
        prompt=prompt, correct=correct, options=options, diagram_spec=spec_,
        tags=["photosynthesis_carbon_sink_misconception"],
        hints=["Fixation converts gaseous CO2 into glucose.", "Only autotrophs perform this on a vast scale.", "Chlorophyll captures light energy for the process."],
        marks=2,
        worked_solution="Photosynthesis fixes CO2 into organic carbon compounds.",
        steps=["Identify input pathway from atmosphere", "Locate Autotroph node", "Confirm process as Photosynthesis"]
    )


def _b37(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Fossil fuels (coal, oil, gas) represent ancient biological carbon sinks. What occurs biochemically when humans combust these fuels?",
         "a": "Ancient sequestered carbon is rapidly oxidized, releasing vast volumes of carbon dioxide ($CO_2$) into the active atmosphere.",
         "d": ["Carbon atoms are destroyed and converted into pure ozone.",
               "Carbon dioxide is sucked out of the atmosphere and trapped underground.",
               "Combustion produces only nitrogen gas with zero carbon emissions."]},
        {"q": "How does the global ocean act as both a carbon sink and a victim of excess atmospheric $CO_2$?",
         "a": "Oceans absorb excess $CO_2$, forming carbonic acid ($H_2CO_3$), which lowers oceanic pH (ocean acidification) and dissolves calcareous coral skeletons.",
         "d": ["Oceans turn $CO_2$ into solid diamonds without any chemical changes.",
               "Oceans reject all carbon dioxide, forcing it into mountain glaciers.",
               "Oceans become highly alkaline, neutralizing all sea salts."]},
        {"q": "What is the ultimate geological source of coal mined in Mpumalanga for South African electricity generation?",
         "a": "Fossilized remnants of swamp vegetation from the Permian and Carboniferous periods compressed over millions of years under anoxic conditions.",
         "d": ["Volcanic lava cooled by sea water.", "Granite rocks melted by lightning.", "Decomposed dinosaur bones compressed beneath dry desert sand."]},
    ]
    return from_variants(seed, "37", "37_carbon_cycle_fossil_fuel_combustion_ocean_sink", V,
                         ["fossil_fuel_infinite_carbon_sink_fallacy"],
                         ["Combustion releases sequestered carbon.", "Ocean CO2 uptake causes acidification.", "Coal derives from ancient swamp forests."])


def _b38(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "What is the physical mechanism of the enhanced greenhouse effect driving global climate forcing?",
         "a": "Increased atmospheric concentrations of greenhouse gases ($CO_2, CH_4$) absorb and re-radiate outgoing thermal infrared radiation back toward Earth's surface.",
         "d": ["Greenhouse gases poke holes in the stratosphere that let hot sunlight enter without escaping.",
               "Greenhouse gases generate their own heat through nuclear fission.",
               "Greenhouse gases block all ultraviolet radiation from reaching the oceans."]},
        {"q": "Which of the following is a potent greenhouse gas produced extensively by enteric fermentation in cattle and anaerobic decomposing landfill waste?",
         "a": "Methane ($CH_4$).", "d": ["Argon ($Ar$).", "Diatomic nitrogen ($N_2$).", "Helium ($He$)."]},
        {"q": "How is the enhanced greenhouse effect predicted to alter South African biomes over the next century?",
         "a": "Shifts in temperature and rainfall envelopes may cause arid biomes (Desert, Karoo) to expand while shrinking vulnerable Fynbos and Grassland ranges.",
         "d": ["All biomes will instantly convert into tropical rainforests.",
               "South Africa will experience permanent sea-ice cover.",
               "Biomes will freeze at the equator and boil at the poles."]},
    ]
    return from_variants(seed, "38", "38_enhanced_greenhouse_effect_climate_forcing", V,
                         ["ozone_layer_greenhouse_effect_conflation"],
                         ["Greenhouse gases trap outgoing infrared heat.", "Methane has high global warming potential.", "Biome ranges shift as climate zones migrate."])


def _b39(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    nodes = {
        "Atmospheric N2 (78%)": (350, 50),
        "Rhizobium in Legume Root Nodules": (160, 160),
        "Free-living Azotobacter in Soil": (540, 160),
        "Ammonium (NH4+) in Soil": (350, 270)
    }
    edges = [
        ("Atmospheric N2 (78%)", "Rhizobium in Legume Root Nodules"),
        ("Atmospheric N2 (78%)", "Free-living Azotobacter in Soil"),
        ("Rhizobium in Legume Root Nodules", "Ammonium (NH4+) in Soil"),
        ("Free-living Azotobacter in Soil", "Ammonium (NH4+) in Soil")
    ]
    labels = {
        ("Atmospheric N2 (78%)", "Rhizobium in Legume Root Nodules"): "Symbiotic Fixation",
        ("Atmospheric N2 (78%)", "Free-living Azotobacter in Soil"): "Free-living Fixation"
    }
    spec_ = svg_graph(seed, "Nitrogen Fixation Pathway Model", nodes, edges, edge_labels=labels, h=330)

    prompt = (
        "Refer to the nitrogen cycle fixation model below.\n\n"
        "Although atmospheric air is 78% diatomic nitrogen ($N_2$), why can plants NOT absorb and assimilate this gaseous nitrogen directly?"
    )
    correct = (
        "Diatomic nitrogen contains a formidable covalent triple bond ($N\\equiv N$) that eukaryotes lack the metabolic enzymes to break; only specialized diazotrophic bacteria possess the nitrogenase enzyme complex."
    )
    options = [
        correct,
        "Because nitrogen gas molecules are physically larger than epidermal stomatal openings.",
        "Because nitrogen gas is magnetic and repelled by root hairs.",
        "Because plants only absorb nitrogen through their flower petals."
    ]
    rng.shuffle(options)
    return make_q(
        seed=seed, num="39", archetype="39_nitrogen_cycle_atmospheric_fixation_rhizobium",
        prompt=prompt, correct=correct, options=options, diagram_spec=spec_,
        tags=["plants_absorb_n2_directly_misconception"],
        hints=["N2 has a strong triple bond.", "Nitrogenase enzyme is found only in prokaryotes.", "Rhizobium lives in symbiotic root nodules of legumes."],
        marks=3,
        worked_solution=(
            "1. Diatomic nitrogen possesses a stable N#N triple bond.\n"
            "2. Eukaryotes lack nitrogenase.\n"
            "3. Mutualistic bacteria (Rhizobium) reduce N2 to bioavailable ammonium."
        ),
        steps=["Identify molecular inertia of N2 triple bond", "Highlight lack of nitrogenase in plants", "State symbiotic role of Rhizobium in legumes"]
    )


def _b40(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "In the soil nitrogen cycle, what two-step aerobic process is termed **nitrification**?",
         "a": "Nitrosomonas bacteria oxidize ammonium ($NH_4^+$) to nitrite ($NO_2^-$), then Nitrobacter bacteria oxidize nitrite to nitrate ($NO_3^-$).",
         "d": ["Denitrifying bacteria convert nitrate back to atmospheric nitrogen gas.",
               "Fungi convert carbohydrates into protein crystals.",
               "Legumes absorb nitrite and convert it directly into wood."]},
        {"q": "Which form of nitrogen in soil water is most readily taken up and assimilated by the root systems of higher plants?",
         "a": "Nitrate ions ($NO_3^-$).", "d": ["Elemental nitrogen gas ($N_2$).", "Urea crystals.", "Nitrous oxide gas ($N_2O$)."]},
        {"q": "Why do farmers aerate and plow agricultural soil to promote nitrification?",
         "a": "Nitrifying bacteria (Nitrosomonas and Nitrobacter) are obligate aerobes requiring abundant molecular oxygen ($O_2$) to oxidize ammonium to nitrate.",
         "d": ["Because nitrifying bacteria die immediately in the presence of air.",
               "Because oxygen turns soil into pure nitrogen gas.",
               "Because plowing prevents earthworms from breathing."]},
    ]
    return from_variants(seed, "40", "40_nitrogen_cycle_nitrification_nitrosomonas_nitrobacter", V,
                         ["nitrification_denitrification_swap"],
                         ["Nitrosomonas: ammonium to nitrite.", "Nitrobacter: nitrite to nitrate.", "Both steps require oxygen."])


def _b41(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Under waterlogged, anoxic (anaerobic) soil conditions, what process is carried out by bacteria such as Pseudomonas?",
         "a": "Denitrification: reducing soil nitrates ($NO_3^-$) into gaseous nitrogen ($N_2$ and $N_2O$), causing loss of soil fertility.",
         "d": ["Biological nitrogen fixation: converting air into organic protein.",
               "Photosynthesis: generating starch from waterlogged minerals.",
               "Sedimentation: turning liquid water into solid limestone."]},
        {"q": "Once plant roots absorb nitrate ions ($NO_3^-$), what vital organic macromolecules do they synthesize through nitrogen assimilation?",
         "a": "Amino acids, structural proteins, enzymes, and nucleic acids (DNA and RNA).",
         "d": ["Pure triglycerides and waxy cuticles.", "Cellulose microfibrils and starch granules only.", "Inorganic calcium phosphate stones."]},
        {"q": "How does lightning contribute abiotic input into the global nitrogen cycle?",
         "a": "High electrical energy breaks atmospheric $N_2$ triple bonds, causing nitrogen to combine with oxygen into nitrates that wash into soil with rain.",
         "d": ["Lightning vaporizes all soil nitrogen into outer space.",
               "Lightning kills all bacteria so plants cannot grow.",
               "Lightning directly converts soil water into liquid ammonia."]},
    ]
    return from_variants(seed, "41", "41_nitrogen_cycle_assimilation_and_denitrification", V,
                         ["denitrification_increases_fertility_fallacy"],
                         ["Denitrification occurs in anaerobic waterlogged soil.", "Nitrates are converted to N2 gas.", "Assimilation builds proteins and nucleic acids."])


def _b42(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    nodes = {
        "Atmospheric Oxygen (21%)": (350, 60),
        "Cellular Respiration (Organisms)": (160, 200),
        "Photosynthesis (Chlorophyll)": (540, 200),
        "Carbon Dioxide & Water": (350, 310)
    }
    edges = [
        ("Atmospheric Oxygen (21%)", "Cellular Respiration (Organisms)"),
        ("Cellular Respiration (Organisms)", "Carbon Dioxide & Water"),
        ("Carbon Dioxide & Water", "Photosynthesis (Chlorophyll)"),
        ("Photosynthesis (Chlorophyll)", "Atmospheric Oxygen (21%)")
    ]
    labels = {
        ("Atmospheric Oxygen (21%)", "Cellular Respiration (Organisms)"): "O2 consumed",
        ("Photosynthesis (Chlorophyll)", "Atmospheric Oxygen (21%)"): "O2 released"
    }
    spec_ = svg_graph(seed, "Biogeochemical Oxygen Cycle Dynamic", nodes, edges, edge_labels=labels, h=350)

    prompt = (
        "Refer to the oxygen cycle diagram below.\n\n"
        "Which foundational biochemical reaction splits water molecules ($H_2O$) via photolysis to release molecular oxygen ($O_2$) into the biosphere?"
    )
    correct = "The light-dependent phase of photosynthesis in autotrophic chloroplasts."
    options = [
        correct,
        "The Krebs cycle during mitochondrial respiration.",
        "Anaerobic alcoholic fermentation in yeast.",
        "Oxidative phosphorylation during lactic acid buildup."
    ]
    rng.shuffle(options)
    return make_q(
        seed=seed, num="42", archetype="42_oxygen_cycle_photosynthesis_vs_respiration",
        prompt=prompt, correct=correct, options=options, diagram_spec=spec_,
        tags=["photolysis_oxygen_source_misconception"],
        hints=["Photolysis splits water using light energy.", "Oxygen gas is a byproduct of light reactions.", "Respiration consumes oxygen; photosynthesis releases it."],
        marks=2,
        worked_solution="Photolysis of water during the light reactions of photosynthesis generates biospheric O2.",
        steps=["Trace pathway releasing O2 into atmosphere", "Identify originating node as Photosynthesis", "Specify photolysis of water"]
    )


def _b43(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "What distinguishes saprophytic fungi and heterotrophic bacteria from scavenger animals in nutrient cycling?",
         "a": "Saprophytes secrete extracellular hydrolytic enzymes to break down complex polymers externally and absorb simple solutes, mineralizing locked nutrients for plant re-uptake.",
         "d": ["Scavengers synthesize new elements through nuclear fusion.",
               "Saprophytes eat whole living organisms by phagocytosis.",
               "Bacteria permanently store all carbon in indestructible crystal matrices."]},
        {"q": "Why is decomposition dramatically slower in cold, dry or waterlogged environments?",
         "a": "Enzymatic reaction rates plummet in cold or dry conditions, while waterlogged soils become anoxic, stifling efficient aerobic decomposers.",
         "d": ["Because decomposers evaporate when wet.",
               "Because dead matter spontaneously catches fire when dry.",
               "Because bacteria require boiling water to survive."]},
        {"q": "What ecological term designates the return of organically bound chemical elements (N, P, K, C) into free inorganic forms in soil and water?",
         "a": "Mineralization / Nutrient recycling.", "d": ["Eutrophication.", "Speciation.", "Photosensitization."]},
    ]
    return from_variants(seed, "43", "43_decomposers_and_saprophytes_nutrient_recycling", V,
                         ["decomposers_consume_minerals_only_fallacy"],
                         ["Decomposers use extracellular digestion.", "They mineralize organic waste.", "Cold, drought and anoxia inhibit decay."])


def _b44(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "How does authentic ecotourism balance economic development with biodiversity conservation in South Africa?",
         "a": "It generates sustainable revenues and employment for local communities while funding the preservation of natural habitats and wildlife anti-poaching programs.",
         "d": ["It permits unrestricted hunting of endangered rhinos without government permits.",
               "It paves over nature reserves to build industrial shopping complexes.",
               "It forces indigenous wildlife into closed concrete cages for entertainment."]},
        {"q": "Which South African protected landscape represents an internationally acclaimed ecotourism destination renowned for both wildlife and transfrontier conservation?",
         "a": "Kruger National Park (Great Limpopo Transfrontier Park).",
         "d": ["Johannesburg CBD Financial District.", "Saldanha Bay Iron Ore Terminal.", "Secunda Coal Gasification Refinery."]},
        {"q": "What is a cornerstone ethical principle of ecotourism in sensitive biomes such as Fynbos and Succulent Karoo?",
         "a": "Low-impact visitation that respects indigenous culture, prevents habitat erosion, and leaves zero litter or environmental damage.",
         "d": ["Maximal off-road 4x4 driving through vulnerable flower fields.",
               "Collecting rare wild succulent bulbs to sell to foreign tourists.",
               "Dumping commercial lodge sewage directly into pristine mountain streams."]},
    ]
    return from_variants(seed, "44", "44_ecotourism_opportunities_in_south_africa", V,
                         ["ecotourism_equals_mass_tourism_confusion"],
                         ["Ecotourism emphasizes low impact and education.", "It funds conservation.", "It benefits local human communities."])


def _b45(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "What significant negative ecological impact can result from poorly managed tourism in national parks?",
         "a": "Soil erosion from off-road tracks, habitat fragmentation from lodge construction, disturbance of animal breeding cycles, and waste pollution.",
         "d": ["Rapid spontaneous evolution of wild lions into domestic house cats.",
               "Permanent extinction of the sun's ultraviolet rays.",
               "Excessive oxygen production that suffocates trees."]},
        {"q": "How can park managers mitigate the ecological footprint of tourist visitors in fragile wilderness areas?",
         "a": "Enforce strict visitor quotas, establish boardwalks to prevent trampling, implement zero-tolerance litter penalties, and enforce off-road driving bans.",
         "d": ["Eliminate all park rangers and remove fencing.",
               "Allow tourists to feed wild baboons processed junk food.",
               "Encourage loud open-air music concerts at night waterholes."]},
        {"q": "Why is feeding wild animals in ecotourism reserves strictly prohibited by conservation authorities?",
         "a": "It alters natural foraging behaviors, creates dangerous human-animal conflict, and introduces nutritionally inappropriate food that can sicken wildlife.",
         "d": ["Because wild animals are strictly allergic to all water.",
               "Because wild animals will immediately learn to drive vehicles.",
               "Because tourists lose body heat when handing over food."]},
    ]
    return from_variants(seed, "45", "45_ecotourism_environmental_impacts_mitigation", V,
                         ["tourism_has_zero_impact_fallacy"],
                         ["Overcrowding causes erosion and disturbance.", "Quotas and designated paths mitigate damage.", "Feeding wildlife induces dangerous habituation."])


def _b46(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Why do alien invasive plants such as *Acacia saligna* (Port Jackson willow) and *Pinus pinaster* threaten indigenous Fynbos biodiversity?",
         "a": "They outcompete native fynbos for water and sunlight, consume massive groundwater volumes, and fuel unnaturally hot wildfires that destroy native seed banks.",
         "d": ["They are autotrophs while fynbos plants are carnivores.",
               "They produce toxic radioactive isotopes that mutate local insects.",
               "They freeze the soil during midsummer heat waves."]},
        {"q": "Which South African national initiative employs thousands of citizens to clear invasive alien vegetation while restoring hydrological stream flows?",
         "a": "The Working for Water Programme.",
         "d": ["The Nuclear Energy Development Council.", "The National Road Paving Agency.", "The Offshore Trawling Consortium."]},
        {"q": "What ecological characteristic enables many invasive alien weeds to rapidly overrun native South African biomes?",
         "a": "Prolific seed production, rapid growth rates, and the complete absence of natural co-evolved herbivores or pathogen controls.",
         "d": ["Inability to photosynthesise in bright sunlight.",
               "Extreme sensitivity to mild changes in soil moisture.",
               "Obligate dependence on rare indigenous pollinators that only live one day."]},
    ]
    return from_variants(seed, "46", "46_alien_invasive_species_impact_on_biomes", V,
                         ["alien_plants_always_harmless_misconception"],
                         ["Invasives lack natural predators.", "They consume excess water.", "They fuel intense, destructive veldfires."])


def _b47(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "In the Fynbos biome, what occurs if fires are suppressed completely for more than 40 to 50 years?",
         "a": "Senescence occurs: mature shrubs die of old age, canopies become overgrown, and fire-dependent seeds stored in serotinous cones lose viability.",
         "d": ["The fynbos transforms into an evergreen tropical rainforest with orchids.",
               "All fynbos plants live forever because fire was their only threat.",
               "The soil turns into pure gold minerals."]},
        {"q": "What occurs conversely if the fire return interval is unnaturally frequent (e.g. burns every 2–3 years)?",
         "a": "Slow-maturing, non-sprouting proteas are wiped out because seedlings are incinerated before they can mature and produce seed crops.",
         "d": ["Species diversity increases by 1000%.",
               "Trees grow ten times faster to escape the flames.",
               "Soil water holding capacity multiplies immediately."]},
        {"q": "What term describes plant seeds stored safely in hard, woody cones until a fire melts the resin and triggers mass dispersal onto cool, nutrient-rich ash?",
         "a": "Serotiny.", "d": ["Phototropism.", "Geotropism.", "Guttation."]},
    ]
    return from_variants(seed, "47", "47_fire_as_an_ecological_driver_in_fynbos_grassland", V,
                         ["fire_suppression_always_conserves_nature_fallacy"],
                         ["Fynbos requires fire every 10–25 years.", "Too frequent fire kills slow-maturing re-seeders.", "Serotiny releases seeds post-fire."])


def _b48(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "How did traditional pastoralist indigenous knowledge systems (IKS) in South Africa historically manage veldfire regimens?",
         "a": "They utilized controlled, patchy mosaic burns after early spring rains to flush palatable sweet new grass for livestock while preventing colossal catastrophic wildfires.",
         "d": ["They built continuous brick walls around the entire sub-continent.",
               "They flooded whole provinces with ocean water every winter.",
               "They completely eradicated all grass to prevent fires from ever occurring."]},
        {"q": "Why is integrating indigenous ecological knowledge with modern GIS satellite tracking advantageous for South African conservation managers?",
         "a": "It combines centuries of localized longitudinal ecological observations on animal movements and plant phenology with precise real-time spatial analytics.",
         "d": ["It proves that modern science is entirely false and should be abandoned.",
               "It replaces all computer systems with wooden sticks.",
               "It eliminates the need for rainfall forecasts permanently."]},
        {"q": "In African traditional rangeland stewardship, how was rotational resting of grazing veld determined?",
         "a": "By observing indicator grass species flowering, seed maturation, and soil moisture status before introducing livestock herds.",
         "d": ["By tossing coins into dried riverbeds.",
               "By consulting astrologers regarding solar eclipse dates.",
               "By ignoring grass condition until all topsoil had blown away."]},
    ]
    return from_variants(seed, "48", "48_indigenous_knowledge_veldfire_management", V,
                         ["iks_unscientific_superstition_bias"],
                         ["IKS utilizes controlled mosaic burning.", "Patch burns create varied habitat structure.", "Traditional pastoralists timed grazing by plant indicators."])


def _b49(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    biome_ctx = rng.choice(["Kruger Savanna", "Highveld Grassland", "Cape Fynbos"])
    p_joules = rng.choice([1000000, 2000000, 5000000])
    herb_j = int(p_joules * 0.10)
    pred_j = int(herb_j * 0.10)

    prompt = (
        f"In a holistic ecosystem assessment of a {biome_ctx} reserve:\n"
        f"1. Autotrophs capture **{p_joules:,} kJ** of radiant solar energy.\n"
        f"2. Decomposers recycle mineral nitrates back into the soil solution.\n"
        f"3. Human fossil fuel emissions elevate ambient atmospheric $CO_2$.\n\n"
        f"Which statement correctly synthesizes the governing thermodynamic and biogeochemical principles operating across this ecosystem?"
    )
    correct = (
        f"Energy flows unidirectionally with only ~{pred_j:,} kJ reaching secondary carnivores due to metabolic respiration losses, "
        f"whereas carbon and nitrogen circulate continuously between organic biomass and inorganic abiotic pools."
    )
    options = [
        correct,
        f"All {p_joules:,} kJ of solar energy is permanently recycled through decomposers back into tree roots without loss.",
        "Nitrogen gas is absorbed directly by animal lungs to generate muscle protein while energy cycles infinitely.",
        "Primary producers depend entirely on top carnivores for initial glucose synthesis via anaerobic digestion."
    ]
    rng.shuffle(options)
    return make_q(
        seed=seed, num="49", archetype="49_capstone_ecosystem_energy_and_nutrient_synthesis",
        prompt=prompt, correct=correct, options=options, diagram_spec=None,
        tags=["energy_flow_vs_nutrient_cycling_synthesis_error"],
        hints=["Energy flows and is lost as heat.", "Nutrients cycle repeatedly.", "Recall Lindeman's 10% rule for energy calculations."],
        marks=3,
        worked_solution=(
            f"1. Energy flow is unidirectional: T1 ({p_joules:,} kJ) -> T2 ({herb_j:,} kJ) -> T3 ({pred_j:,} kJ).\n"
            f"2. Nutrients (C, N, H2O) are conserved and cycle biochemically.\n"
            f"3. Synthesis: Matter cycles, energy flows."
        ),
        steps=["Distinguish open energy flow from closed nutrient cycling", "Calculate secondary consumer energy yield", "Integrate biogeochemical fluxes"]
    )


def _b50(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "A learner writes: 'Energy cycles repeatedly through ecosystems just like carbon and nitrogen.' What is the critical error in this reasoning?",
         "a": "Matter (nutrients) cycles repeatedly because atoms are conserved, but energy flows unidirectionally and is dissipated as heat, requiring a constant solar input.",
         "d": ["The learner is entirely correct; energy and carbon are identical molecules.",
               "Carbon cannot cycle because it turns into gold after one year.",
               "Energy is destroyed completely without generating any heat whatsoever."]},
        {"q": "A learner claims: 'Because plants release oxygen during photosynthesis, they do not need oxygen and never undergo cellular respiration.' How should this be corrected?",
         "a": "Plant cells contain mitochondria and respire day and night using oxygen to break down glucose for cellular metabolic maintenance ($ATP$).",
         "d": ["Plants have no cells and therefore cannot respire.",
               "Plants only respire when underwater in total darkness.",
               "The learner is correct; plants produce ATP using pure gravity."]},
        {"q": "A learner asserts: 'Inverted pyramids of energy occur in oceans where whales eat tiny krill.' Why is this claim scientifically impossible?",
         "a": "Pyramids of energy can NEVER be inverted because energy is lost as heat at every step; a consumer level cannot contain more energy than the trophic base that feeds it.",
         "d": ["Because whales are producers that photosynthesise.",
               "Because energy pyramids only measure the depth of the pelagic ocean floor.",
               "Because krill have zero calories."]},
    ]
    return from_variants(seed, "50", "50_diagnostic_misconception_trophic_and_nutrient_misconceptions", V,
                         ["energy_cycling_misconception", "plants_do_not_respire_fallacy", "inverted_energy_pyramid_fallacy"],
                         ["Matter cycles; energy flows.", "Plants respire 24/7.", "Energy pyramids are thermodynamically ALWAYS upright."],
                         marks=3, difficulty="hard")


BUILDERS_26_50 = {
    "26_energy_flow_solar_capture_unidirectional": _b26,
    "27_food_chain_linear_trophic_transfer": _b27,
    "28_food_web_complexity_and_connectivity": _b28,
    "29_trophic_levels_t1_to_t4_roles": _b29,
    "30_ecological_pyramid_of_numbers_upright_inverted": _b30,
    "31_ecological_pyramid_of_biomass_dry_mass": _b31,
    "32_ecological_pyramid_of_energy_invariable_upright": _b32,
    "33_lindeman_ten_percent_energy_rule_math": _b33,
    "34_trophic_efficiency_metabolic_heat_dissipation": _b34,
    "35_hydrological_water_cycle_pathways": _b35,
    "36_carbon_cycle_fixation_and_respiration": _b36,
    "37_carbon_cycle_fossil_fuel_combustion_ocean_sink": _b37,
    "38_enhanced_greenhouse_effect_climate_forcing": _b38,
    "39_nitrogen_cycle_atmospheric_fixation_rhizobium": _b39,
    "40_nitrogen_cycle_nitrification_nitrosomonas_nitrobacter": _b40,
    "41_nitrogen_cycle_assimilation_and_denitrification": _b41,
    "42_oxygen_cycle_photosynthesis_vs_respiration": _b42,
    "43_decomposers_and_saprophytes_nutrient_recycling": _b43,
    "44_ecotourism_opportunities_in_south_africa": _b44,
    "45_ecotourism_environmental_impacts_mitigation": _b45,
    "46_alien_invasive_species_impact_on_biomes": _b46,
    "47_fire_as_an_ecological_driver_in_fynbos_grassland": _b47,
    "48_indigenous_knowledge_veldfire_management": _b48,
    "49_capstone_ecosystem_energy_and_nutrient_synthesis": _b49,
    "50_diagnostic_misconception_trophic_and_nutrient_misconceptions": _b50,
}

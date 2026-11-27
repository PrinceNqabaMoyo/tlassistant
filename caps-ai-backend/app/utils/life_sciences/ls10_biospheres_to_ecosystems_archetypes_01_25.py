"""Grade 10 Life Sciences: Biospheres to ecosystems (Subskills 01-25)

Grounding: curriculum_docs_auto/LifeSciences_Gr10/Term 3/01. Biospheres to ecosystems.md
Diagram policy: VECTOR_2D_OR_GRAPH (seed-varied inline vector SVG where a figure is required).

Covers:
01_biosphere_interconnected_spheres
02_sa_biomes_overview_climate_determinants
03_fynbos_biome_fire_ecology
04_succulent_karoo_biome_adaptations
05_nama_karoo_biome_semi_desert
06_savanna_biome_grass_tree_balance
07_grassland_biome_sweet_sour_veld
08_forest_biome_canopy_stratification
09_thicket_biome_spekboom
10_desert_biome_extremes
11_marine_aquatic_biomes
12_freshwater_lotic_vs_lentic
13_abiotic_physiographic_aspect_slope_altitude
14_abiotic_edaphic_soil_texture_ph
15_abiotic_light_photoperiod
16_abiotic_temperature_adaptations
17_abiotic_water_availability_plant_types
18_abiotic_atmospheric_gases_dissolved_oxygen
19_abiotic_wind_effects
20_biotic_producers_autotrophs
21_biotic_consumers_trophic_roles
22_biotic_decomposers_saprophytes
23_ecological_organisation_levels
24_biome_climate_chart_interpretation
25_diagnostic_misconception_biomes_abiotic
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls10_biospheres_common import from_variants, svg_climate


def _b01(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "The biosphere is described as the zone of Earth that supports life. Which statement correctly explains how the biosphere is linked to the other spheres?",
         "a": "Living organisms exchange gases with the atmosphere, obtain minerals from the lithosphere and depend on liquid water from the hydrosphere, so the spheres are interconnected.",
         "d": ["The biosphere is isolated from the atmosphere and hydrosphere and relies only on the lithosphere.",
               "The biosphere consists only of the oceans, so the lithosphere has no influence on it.",
               "The atmosphere is part of the biosphere but the hydrosphere is not, since water is non-living."]},
        {"q": "A farmer notes that rainfall (hydrosphere) fills a dam, plants take up soil minerals (lithosphere) and release oxygen (atmosphere). What does this scenario best demonstrate?",
         "a": "The biosphere interacts continuously with the hydrosphere, lithosphere and atmosphere.",
         "d": ["The lithosphere is the only sphere that contains living organisms.",
               "Spheres on Earth operate independently without exchanging matter.",
               "Only the atmosphere affects plant growth in the biosphere."]},
        {"q": "Which of the following lists the three non-living spheres with which the biosphere interacts?",
         "a": "Atmosphere, lithosphere and hydrosphere.",
         "d": ["Atmosphere, ecosphere and troposphere.", "Lithosphere, stratosphere and cryosphere only.", "Hydrosphere, biome and ecosystem."]},
    ]
    return from_variants(seed, "01", "01_biosphere_interconnected_spheres", V,
                         ["biosphere_isolation_misconception"],
                         ["The biosphere is where life exists.", "Name the three spheres it overlaps with.", "Think of gases, minerals and water."])


def _b02(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Which three factors mainly govern where the biomes of South Africa are located?",
         "a": "Climate (rainfall and temperature), soils and vegetation.",
         "d": ["Human population density, road networks and mining.", "Ocean salinity, tides and moon phase.", "Only the height of the nearest mountain."]},
        {"q": "The Western Cape coast receives most rain in winter, while the Highveld receives most rain in summer. What does this contrast illustrate about biome distribution?",
         "a": "Seasonality and amount of rainfall help determine which biome develops, giving winter-rainfall Fynbos versus summer-rainfall Grassland.",
         "d": ["Biomes are scattered at random and are not related to rainfall.", "Only temperature determines biome type; rainfall is irrelevant.", "All South African biomes receive the same rainfall pattern."]},
        {"q": "A biome is best defined as:",
         "a": "A large natural region with characteristic climate, soils, flora and fauna.",
         "d": ["A single population of one species in a small area.", "A man-made area of planted crops.", "A non-living collection of rocks and minerals."]},
        {"q": "Which statement about the position of biomes in South Africa is correct?",
         "a": "Biomes grade into each other where climate and soil change, and the transition zones are called ecotones.",
         "d": ["Biome borders are perfectly sharp lines with no overlap.", "Biomes are fixed by provincial borders.", "Each province contains exactly one biome."]},
    ]
    return from_variants(seed, "02", "02_sa_biomes_overview_climate_determinants", V,
                         ["biome_random_distribution_misconception"],
                         ["Consider rainfall, temperature and soils.", "Vegetation reflects climate.", "Biomes are large natural regions."])


def _b03(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Fynbos plants such as proteas and restios depend on periodic fires. Which statement best explains the ecological role of fire in the Fynbos biome?",
         "a": "Fire releases nutrients locked in old plant material and triggers seed release and germination, renewing the vegetation.",
         "d": ["Fire permanently destroys all seeds so new species must migrate in.", "Fire is only harmful because Fynbos plants have no adaptations to it.", "Fire lowers soil pH to 2 which is the optimum for every plant."]},
        {"q": "Which climatic feature is characteristic of the Fynbos biome?",
         "a": "Mediterranean-type climate with winter rainfall and hot, dry summers.",
         "d": ["Summer thunderstorms with freezing winters.", "Rain throughout the year exceeding 2 000 mm.", "Almost no rain at any time of year."]},
        {"q": "Fynbos soils are generally nutrient-poor and acidic. How does this relate to the vegetation?",
         "a": "Plants are mostly sclerophyllous (hard, small leaves) and many have root adaptations, which conserve scarce nutrients.",
         "d": ["Plants have huge soft leaves that lose nutrients quickly.", "Soils are rich in nutrients which supports dense forest.", "Nutrient poverty means no plants survive."]},
        {"q": "The Cape Floristic Region is a world biodiversity hotspot. Which plant groups typify the Fynbos?",
         "a": "Proteas, ericas (heaths) and restios (reed-like plants).",
         "d": ["Baobabs, mopane and acacia only.", "Tropical palms and mangroves.", "Spekboom and quiver trees only."]},
    ]
    return from_variants(seed, "03", "03_fynbos_biome_fire_ecology", V,
                         ["fire_always_destructive_misconception"],
                         ["Fynbos has winter rainfall.", "Fire recycles nutrients.", "Think proteas, ericas and restios."])


def _b04(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "The Succulent Karoo receives low winter rainfall and often fog. Which adaptation is most typical of its plants?",
         "a": "Succulent leaves or stems that store water, allowing survival through long dry periods.",
         "d": ["Very thin, large leaves that maximise water loss.", "Aerial roots that absorb water from trees.", "Dependence on permanent surface rivers."]},
        {"q": "Which statement best describes the Succulent Karoo flora?",
         "a": "It has exceptionally high species richness and endemism among dwarf succulents such as mesembs.",
         "d": ["It is dominated by tall evergreen trees.", "It has almost no endemic species.", "It is made up mainly of grasses."]},
        {"q": "A dwarf, rounded 'living stone' plant stores water in fleshy leaves and has a small surface-area-to-volume ratio. What is the advantage?",
         "a": "Reduced surface area lowers transpiration and conserves water in an arid environment.",
         "d": ["Increased evaporation so the plant stays cool.", "It increases the rate of photosynthesis in the dark.", "It helps the plant attract more rain."]},
    ]
    return from_variants(seed, "04", "04_succulent_karoo_biome_adaptations", V,
                         ["succulent_karoo_summer_rainfall_misconception"],
                         ["Succulents store water.", "Low surface area reduces water loss.", "Winter rainfall and fog."])


def _b05(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "The Nama Karoo is a semi-desert biome. Which vegetation is most typical?",
         "a": "Dwarf shrubs and grasses suited to low, erratic summer-autumn rainfall.",
         "d": ["Dense evergreen forest with tall canopy trees.", "Coral and algae communities.", "Tropical rainforest epiphytes."]},
        {"q": "Why is the Nama Karoo mainly used for extensive sheep and goat farming rather than crop growing?",
         "a": "Low and unpredictable rainfall and poor soils make crop production unreliable, whereas hardy shrubs support small stock.",
         "d": ["High rainfall makes the veld too lush for crops.", "Because there is permanent snow cover.", "Because soils are waterlogged all year."]},
        {"q": "Which climatic description best fits the Nama Karoo?",
         "a": "Low annual rainfall (roughly 100-500 mm), hot summers and cold winters with frost.",
         "d": ["Rainfall above 1 500 mm in all months.", "Constant mild temperatures with no frost.", "Rain falling only in winter along the coast."]},
    ]
    return from_variants(seed, "05", "05_nama_karoo_biome_semi_desert", V,
                         ["karoo_biomes_identical_misconception"],
                         ["Semi-desert means very low rainfall.", "Dwarf shrubs and grasses.", "Sheep and goat farming."])


def _b06(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "The Savanna biome is a grassland with scattered trees. Which statement explains why trees and grass coexist?",
         "a": "Seasonal rainfall, regular fires and grazing/browsing prevent trees from forming a closed canopy, so grass remains in the understory.",
         "d": ["Trees are prevented by permanent frost.", "Grass cannot survive in savanna soils.", "All herbivores in savanna eat only the trees."]},
        {"q": "Which of the following is typical of the Savanna biome of South Africa?",
         "a": "Summer rainfall, large herbivores such as elephant and impala, and trees like marula and acacia.",
         "d": ["Winter rainfall and fynbos proteas.", "Permanent snow and boreal pine forests.", "Succulent dwarf shrubs and coastal fog."]},
        {"q": "Savanna grasses are mostly C4 plants. What is the ecological advantage in a warm, seasonally dry savanna?",
         "a": "They photosynthesise efficiently in hot, bright conditions with little water loss.",
         "d": ["They only grow in cold, shady conditions.", "They require permanent flooding.", "They do not need sunlight."]},
        {"q": "Which factors maintain the grass layer in a savanna?",
         "a": "Fire and grazing by herbivores.", "d": ["Frequent snow and ice cover.", "Continuous deep shade from a closed canopy.", "Permanent flooding of the soil."]},
    ]
    return from_variants(seed, "06", "06_savanna_biome_grass_tree_balance", V,
                         ["savanna_is_forest_misconception"],
                         ["Savanna has scattered trees.", "Fire and grazing limit trees.", "Rain falls in summer."])


def _b07(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "The Grassland biome covers much of the Highveld. Which climatic features characterise it?",
         "a": "Summer rainfall, cold dry winters with frost, and few or no trees.",
         "d": ["Winter rainfall and mild frost-free winters.", "Tropical rainfall all year with dense canopy.", "No rainfall whatsoever."]},
        {"q": "Sweet veld and sour veld differ in grazing quality. Which description is correct?",
         "a": "Sourveld stays palatable only in the early growing season and becomes fibrous, whereas sweetveld remains nutritious year-round.",
         "d": ["Sweetveld is unpalatable in all seasons while sourveld is always nutritious.", "Both are identical in nutrient value.", "Sourveld is found only in deserts."]},
        {"q": "Why have large areas of the Grassland biome been transformed?",
         "a": "Agriculture, mining and urban expansion have replaced natural vegetation, making it one of the most threatened biomes.",
         "d": ["Because grasses are poisonous to livestock.", "Because tsunamis frequently flood the Highveld.", "Because it is protected entirely by law so nothing has changed."]},
    ]
    return from_variants(seed, "07", "07_grassland_biome_sweet_sour_veld", V,
                         ["grassland_no_threats_misconception"],
                         ["Grassland has few trees.", "Sweet vs sour refers to palatability.", "Think Highveld."])


def _b08(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Indigenous forests such as Knysna and Tsitsikamma have distinct vertical layers. Which sequence lists these layers from top to bottom?",
         "a": "Canopy, understory, shrub layer, herb layer, forest floor.",
         "d": ["Forest floor, herb layer, shrub layer, understory, canopy.", "Understory, canopy, forest floor, shrub layer, herb layer.", "Canopy, forest floor, shrub layer, understory, herb layer."]},
        {"q": "Which statement about forest biome rainfall and light is correct?",
         "a": "High rainfall supports dense growth, and the closed canopy leaves little light on the forest floor.",
         "d": ["Rainfall is below 200 mm so the trees are small.", "Light is abundant on the forest floor so grasses dominate.", "Forests occur only in desert areas."]},
        {"q": "Epiphytes such as ferns and orchids grow on tree branches in forests. What is their benefit?",
         "a": "They gain access to light high in the canopy without rooting in the dark forest floor.",
         "d": ["They absorb nutrients directly from tree xylem.", "They fix nitrogen in the soil.", "They are decomposers."]},
    ]
    return from_variants(seed, "08", "08_forest_biome_canopy_stratification", V,
                         ["forest_floor_bright_misconception"],
                         ["Canopy is the top layer.", "Closed canopy blocks light.", "Epiphytes grow on other plants."])


def _b09(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Spekboom (Portulacaria afra) dominates Thicket vegetation in the Eastern Cape. Why is it valued in restoration projects?",
         "a": "It is a succulent that sequesters large amounts of carbon and stabilises soils on degraded land.",
         "d": ["It releases large amounts of carbon dioxide at night only.", "It destroys soil structure.", "It is a decomposer that breaks down dead organisms."]},
        {"q": "Which description matches the Thicket biome?",
         "a": "Dense, spiny evergreen shrubs and small trees forming an almost impenetrable tangle in a warm, moderately dry climate.",
         "d": ["Open grassland with no woody plants.", "Barren sand dunes with no vegetation.", "Tall coniferous forests."]},
        {"q": "Thicket vegetation is often impenetrable. What is a likely adaptive benefit of its spines and dense growth?",
         "a": "Reduced browsing by herbivores and shelter from wind and heat.",
         "d": ["Easier movement for large herbivores.", "Increased evaporation from leaves.", "Faster decomposition of leaf litter."]},
    ]
    return from_variants(seed, "09", "09_thicket_biome_spekboom", V,
                         ["thicket_vs_forest_confusion"],
                         ["Spekboom is a succulent.", "Spines deter herbivores.", "Thicket is dense shrub."])


def _b10(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Desert biomes show large daily temperature fluctuations. Which explanation is correct?",
         "a": "Clear, dry air and sparse vegetation allow rapid heating by day and rapid heat loss at night.",
         "d": ["Dense cloud cover traps heat all night.", "Deserts are covered by oceans which stabilise temperature.", "Deserts always remain at exactly 30 degrees."]},
        {"q": "A desert animal is nocturnal and burrows during the day. How does this adaptation help survival?",
         "a": "It avoids high daytime temperatures and reduces water loss.",
         "d": ["It increases water loss to cool the body.", "It allows constant exposure to the sun.", "It reduces access to food and water."]},
        {"q": "Which of the following is a typical desert plant adaptation?",
         "a": "Deep or widespread roots, reduced leaves or spines, and water-storing tissues.",
         "d": ["Large thin leaves with many open stomata at midday.", "Shallow roots that only grow in permanently flooded soil.", "Dependence on shade from a forest canopy."]},
    ]
    return from_variants(seed, "10", "10_desert_biome_extremes", V,
                         ["desert_always_hot_misconception"],
                         ["Deserts have extreme temperature swings.", "Nocturnal animals avoid heat.", "Plants conserve water."])


def _b11(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Coral reefs, rocky intertidal shores and open ocean are marine biomes. Which statement correctly compares them?",
         "a": "Coral reefs occur in warm, clear shallow water and have very high biodiversity, while the intertidal zone is exposed periodically to air by tides.",
         "d": ["Open ocean always has higher biodiversity than coral reefs.", "Intertidal zones are permanently submerged and never exposed to air.", "Coral reefs occur in cold, deep, dark water."]},
        {"q": "An estuary is where a river meets the sea. Which feature distinguishes estuary water?",
         "a": "It is brackish, a mix of fresh and salt water with variable salinity.",
         "d": ["It is pure fresh water throughout.", "It has constant seawater salinity at all times.", "It contains no living organisms."]},
        {"q": "Which marine ecosystem is found along the cold west coast of South Africa influenced by the Benguela Current?",
         "a": "Nutrient-rich upwelling waters supporting kelp forests and large fish populations.",
         "d": ["Warm tropical coral reefs.", "Freshwater lakes.", "Mangrove deserts."]},
        {"q": "Why do coral reefs occur mainly in warm, clear, shallow water?",
         "a": "Symbiotic algae in the coral need sunlight for photosynthesis and reef-building corals require warm water.",
         "d": ["Coral polyps are decomposers needing darkness.", "Cold water is required for calcium carbonate formation.", "Deep water provides the most light."]},
    ]
    return from_variants(seed, "11", "11_marine_aquatic_biomes", V,
                         ["estuary_freshwater_misconception"],
                         ["Estuaries are brackish.", "Reef algae need light.", "Benguela is cold and nutrient-rich."])


def _b12(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Rivers (lotic systems) and lakes or dams (lentic systems) differ physically. Which pair of statements is correct?",
         "a": "Lotic water flows in one direction and tends to be well-oxygenated; lentic water is standing and may stratify with lower oxygen at depth.",
         "d": ["Lotic water is standing; lentic water flows rapidly.", "Both lotic and lentic water are always saline.", "Lentic water never contains plants."]},
        {"q": "Wetlands act as natural 'kidneys'. What is one ecological service they provide?",
         "a": "They filter pollutants, trap sediments and reduce flooding by storing water.",
         "d": ["They increase flooding by repelling water.", "They add toxins to rivers.", "They prevent all plant growth."]},
        {"q": "A fast-flowing mountain stream contains trout, which need high dissolved oxygen. Why is the oxygen level high?",
         "a": "Turbulent flow mixes air into the water and cold water holds more dissolved oxygen.",
         "d": ["Warm stagnant water dissolves the most oxygen.", "Flowing water contains no gases.", "Fish produce oxygen through gills."]},
    ]
    return from_variants(seed, "12", "12_freshwater_lotic_vs_lentic", V,
                         ["lotic_lentic_swap_misconception"],
                         ["Lotic means flowing.", "Lentic means standing.", "Cold turbulent water holds more oxygen."])


def _b13(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "In the Southern Hemisphere, why are north-facing slopes generally warmer and drier than south-facing slopes?",
         "a": "They receive more direct sunlight because the sun is in the northern part of the sky, increasing evaporation.",
         "d": ["They receive less sunlight so they are warmer.", "The sun is always in the southern sky.", "North-facing slopes are always higher in altitude."]},
        {"q": "As altitude increases temperature generally decreases. Which is the best explanation?",
         "a": "The air is thinner and holds less heat, so temperature drops (lapse rate) with height.",
         "d": ["Mountain tops are closer to the hot centre of Earth.", "Air at altitude is denser and traps more heat.", "Rain always warms the summit."]},
        {"q": "Aspect, slope and altitude are physiographic factors. Which effect does slope steepness have on vegetation?",
         "a": "Steep slopes cause rapid runoff and thin soils, supporting sparse vegetation compared with gentle slopes.",
         "d": ["Steep slopes retain more water than flat land.", "Steep slopes always have the deepest soils.", "Slope has no effect on runoff."]},
    ]
    return from_variants(seed, "13", "13_abiotic_physiographic_aspect_slope_altitude", V,
                         ["southern_hemisphere_aspect_reversal"],
                         ["North-facing slopes face the sun in the south.", "Temperature drops with altitude.", "Steep slopes drain quickly."])


def _b14(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ph = rng.choice([4.5, 5.0, 6.5, 8.2])
    kind = "acidic" if ph < 6 else ("near neutral" if ph < 7.5 else "alkaline")
    V = [
        {"q": f"A soil sample has a pH of {str(ph).replace('.', ',')}. How should this soil be classified?",
         "a": f"{kind.capitalize()}", "d": [x for x in ["Acidic", "Near neutral", "Alkaline", "Saline"] if x.lower() != kind][:3],
         "ws": "pH below 7 is acidic, about 7 is neutral and above 7 is alkaline."},
        {"q": "Which soil type drains fastest but holds the least water and nutrients?",
         "a": "Sandy soil with large particles and big air spaces.",
         "d": ["Clay soil with very small particles.", "Humus-rich loam.", "Waterlogged peat."]},
        {"q": "Humus (decomposed organic matter) improves soil structure. How?",
         "a": "It binds particles into crumbs, increasing water-holding capacity and nutrient supply.",
         "d": ["It makes soil harder and impermeable.", "It removes all nutrients from soil.", "It decreases water retention in all soils."]},
        {"q": "Hydrangea flower colour depends on soil pH. Which factor is acting on the plant?",
         "a": "An edaphic (soil) abiotic factor.", "d": ["A physiographic biotic factor.", "A purely climatic factor such as wind.", "A decomposer effect."]},
    ]
    return from_variants(seed, "14", "14_abiotic_edaphic_soil_texture_ph", V,
                         ["soil_ph_scale_inversion"],
                         ["pH below 7 is acidic.", "Sand drains fast.", "Edaphic means soil."])


def _b15(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Some plants flower only when day length becomes shorter in autumn. What is this response to day length called?",
         "a": "Photoperiodism, a response to the relative length of day and night.",
         "d": ["Phototropism, growth toward light.", "Geotropism, response to gravity.", "Osmosis, movement of water across a membrane."]},
        {"q": "Shade-adapted leaves are usually larger, thinner and darker green than sun leaves. What is the advantage?",
         "a": "They capture more of the limited light available in shade for photosynthesis.",
         "d": ["They reduce light capture to avoid overheating.", "They store water in their large cells.", "They eliminate the need for chlorophyll."]},
        {"q": "Which statement about light as an abiotic factor is correct?",
         "a": "Light intensity, quality and duration affect photosynthesis, growth, flowering and animal behaviour.",
         "d": ["Light affects only plants and never animals.", "Light has no effect on ecosystems.", "Only the colour red is needed by all organisms."]},
    ]
    return from_variants(seed, "15", "15_abiotic_light_photoperiod", V,
                         ["photoperiod_vs_phototropism_confusion"],
                         ["Photoperiod = day length.", "Shade leaves are larger.", "Light affects animals too."])


def _b16(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "A ground squirrel enters hibernation in winter. Which statement best explains the survival value of hibernation?",
         "a": "It lowers metabolic rate and conserves stored energy when food is scarce and temperatures are low.",
         "d": ["It increases food consumption during winter.", "It raises body temperature above normal.", "It stops all chemical reactions permanently."]},
        {"q": "Thick fur, a layer of fat and small ears are typical of cold-climate mammals. What do these features reduce?",
         "a": "Heat loss to the environment.", "d": ["Oxygen uptake.", "Photosynthesis.", "Seed dispersal."]},
        {"q": "Some bacteria live in hot springs above 80 degrees Celsius. What term describes these organisms?",
         "a": "Extremophiles (thermophiles).", "d": ["Decomposers only.", "Producers only.", "Epiphytes."]},
    ]
    return from_variants(seed, "16", "16_abiotic_temperature_adaptations", V,
                         ["hibernation_is_sleep_misconception"],
                         ["Low temperature reduces metabolism.", "Insulation reduces heat loss.", "Extremophiles thrive in extremes."])


def _b17(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Plants are grouped by water availability as hydrophytes, mesophytes or xerophytes. Which pairing is correct?",
         "a": "Water lily - hydrophyte; maize - mesophyte; aloe - xerophyte.",
         "d": ["Water lily - xerophyte; maize - hydrophyte; aloe - mesophyte.", "Water lily - mesophyte; maize - xerophyte; aloe - hydrophyte.", "All three are xerophytes."]},
        {"q": "A xerophyte has sunken stomata and a thick waxy cuticle. What is the function of these features?",
         "a": "They reduce transpiration and conserve water.", "d": ["They increase water loss.", "They absorb water from the air only.", "They remove chlorophyll."]},
        {"q": "Hydrophytes have large air spaces (aerenchyma) in stems. Why?",
         "a": "They provide buoyancy and allow oxygen to diffuse to submerged tissues.", "d": ["They store water for drought.", "They anchor plants in dry soil.", "They stop photosynthesis."]},
    ]
    return from_variants(seed, "17", "17_abiotic_water_availability_plant_types", V,
                         ["xerophyte_hydrophyte_swap"],
                         ["Consider the root 'xero-' meaning arid or dry conditions.", "Consider the root 'hydro-' meaning aquatic environments.", "Consider the root 'meso-' meaning moderate moisture habitats."])


def _b18(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Aquatic animals depend on dissolved oxygen. Which change would reduce dissolved oxygen in a dam?",
         "a": "Rising water temperature and decomposition of excess organic matter.",
         "d": ["Cooling the water.", "Increasing water turbulence.", "Adding aquatic plants in daylight."]},
        {"q": "Which gases are the most important atmospheric abiotic factors for most ecosystems?",
         "a": "Oxygen for respiration and carbon dioxide for photosynthesis.",
         "d": ["Helium and neon.", "Only argon.", "Methane and chlorine only."]},
        {"q": "Why does a fish kill often occur on hot, still days in a nutrient-rich dam?",
         "a": "Warm water holds less oxygen and bacteria use oxygen to decompose organic matter.",
         "d": ["Warm water contains more dissolved oxygen.", "Fish photosynthesise at night.", "Still water adds oxygen."]},
    ]
    return from_variants(seed, "18", "18_abiotic_atmospheric_gases_dissolved_oxygen", V,
                         ["warm_water_more_oxygen_misconception"],
                         ["Warm water holds less gas.", "Decomposers use oxygen.", "Oxygen and CO2 are key."])


def _b19(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "How does strong wind affect transpiration in plants?",
         "a": "It removes humid air near leaves, increasing the diffusion gradient and the rate of transpiration.",
         "d": ["It decreases transpiration by adding humidity.", "It has no effect on transpiration.", "It stops stomata from opening permanently."]},
        {"q": "Many seeds have wings or hairs. What role does wind play for these plants?",
         "a": "Wind disperses the seeds away from the parent plant, reducing competition.",
         "d": ["Wind pollinates animal-dispersed seeds only.", "Wind destroys all seeds.", "Wind increases soil pH."]},
        {"q": "Trees on exposed coastal cliffs are stunted and lean in one direction. Which abiotic factor is responsible?",
         "a": "Persistent strong wind.", "d": ["Decomposers.", "Photoperiod.", "Soil humus."]},
    ]
    return from_variants(seed, "19", "19_abiotic_wind_effects", V,
                         ["wind_humidity_misconception"],
                         ["Wind removes humid air.", "Winged seeds use wind.", "Wind shapes trees."])


def _b20(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Producers form the first trophic level. Which statement describes producers?",
         "a": "Autotrophs that convert light energy into chemical energy by photosynthesis.",
         "d": ["Heterotrophs that eat plants.", "Organisms that break down dead material.", "Animals that eat other animals."]},
        {"q": "Which of the following is a producer in a marine ecosystem?",
         "a": "Phytoplankton.", "d": ["Zooplankton.", "Sharks.", "Sea cucumbers."]},
        {"q": "Chemosynthetic bacteria at deep-sea vents produce food without sunlight. How should they be classified?",
         "a": "Producers (autotrophs) using chemical energy.", "d": ["Decomposers.", "Primary consumers.", "Tertiary consumers."]},
    ]
    return from_variants(seed, "20", "20_biotic_producers_autotrophs", V,
                         ["producers_need_sunlight_only_misconception"],
                         ["Producers make their own food.", "Phytoplankton photosynthesise.", "Some use chemical energy."])


def _b21(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "In the chain grass, grasshopper, frog, snake, which organism is a secondary consumer?",
         "a": "Frog.", "d": ["Grasshopper.", "Grass.", "Snake."]},
        {"q": "Which of the following is an herbivore?",
         "a": "Springbok feeding on grass.", "d": ["Lion feeding on springbok.", "Vulture feeding on carcasses.", "Fungus feeding on dead wood."]},
        {"q": "A hyena eats both plants occasionally and mostly meat. Which term best describes its feeding mode?",
         "a": "Omnivore or opportunistic carnivore.", "d": ["Strict producer.", "Decomposer.", "Autotroph."]},
        {"q": "Which statement defines a primary consumer?",
         "a": "An organism that feeds directly on producers.", "d": ["An organism that feeds on dead matter only.", "An organism that makes its own food.", "An organism that feeds on tertiary consumers."]},
    ]
    return from_variants(seed, "21", "21_biotic_consumers_trophic_roles", V,
                         ["consumer_order_miscounting"],
                         ["Primary consumers eat producers.", "Secondary consumers eat primary consumers.", "Count from the producer."])


def _b22(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Decomposers such as bacteria and fungi are essential in ecosystems. What is their main ecological role?",
         "a": "They break down dead organic matter and release mineral nutrients back into the soil for producers.",
         "d": ["They produce glucose by photosynthesis.", "They permanently remove nutrients from the ecosystem.", "They are always predators."]},
        {"q": "Saprophytes such as mushrooms feed by:",
         "a": "Secreting digestive enzymes onto dead matter and absorbing the products.", "d": ["Photosynthesising in sunlight.", "Hunting live prey.", "Filtering plankton."]},
        {"q": "What would happen to an ecosystem if all decomposers disappeared?",
         "a": "Dead matter would accumulate and nutrients would not be recycled, eventually limiting plant growth.",
         "d": ["Soil nutrients would be recycled faster.", "Nothing would change.", "Plants would grow faster."]},
    ]
    return from_variants(seed, "22", "22_biotic_decomposers_saprophytes", V,
                         ["decomposers_are_consumers_only_misconception"],
                         ["Decomposers recycle nutrients.", "Saprophytes absorb dissolved food.", "No decomposers means no recycling."])


def _b23(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "Arrange these levels of ecological organisation from smallest to largest: community, organism, ecosystem, population.",
         "a": "Organism, population, community, ecosystem.",
         "d": ["Population, organism, ecosystem, community.", "Ecosystem, community, population, organism.", "Organism, community, population, ecosystem."]},
        {"q": "All the impala in the Kruger National Park form a:",
         "a": "Population.", "d": ["Community.", "Ecosystem.", "Biome."]},
        {"q": "All the populations of different species interacting in a pond make up a:",
         "a": "Community.", "d": ["Population.", "Biosphere only.", "Organism."]},
        {"q": "An ecosystem differs from a community in that an ecosystem includes:",
         "a": "The community plus the abiotic environment with which it interacts.", "d": ["Only producers.", "Only one species.", "Only the non-living factors."]},
    ]
    return from_variants(seed, "23", "23_ecological_organisation_levels", V,
                         ["population_community_confusion"],
                         ["Smallest unit is the organism.", "A population is one species.", "Ecosystem includes abiotic factors."])


def _b24(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sets = [
        ("Winter-rainfall Mediterranean climate chart", [90, 80, 60, 50, 80, 110, 100, 90, 60, 40, 30, 40], [22, 22, 21, 18, 15, 13, 12, 13, 15, 17, 19, 21],
         "Mediterranean-type winter-rainfall climate (Fynbos)", ["Savanna summer-rainfall climate", "Desert climate with no seasonality", "Forest climate with year-round heavy rain"]),
        ("Summer-rainfall Highveld climate chart", [115, 85, 80, 55, 15, 5, 5, 8, 25, 70, 100, 110], [20, 19, 18, 14, 11, 8, 8, 11, 14, 17, 18, 19],
         "Summer-rainfall climate with dry, cold winters (Grassland)", ["Winter-rainfall Mediterranean climate (Fynbos)", "Year-round rain forest climate", "Hot desert climate"]),
        ("Arid low-rainfall climate chart", [5, 10, 15, 20, 12, 8, 5, 5, 6, 8, 6, 5], [26, 26, 24, 21, 18, 15, 14, 16, 19, 22, 24, 26],
         "Arid low-rainfall climate (Succulent Karoo / desert margin)", ["High-rainfall forest climate", "Summer-rainfall Savanna climate", "Winter-rainfall Fynbos climate"]),
    ]
    t, rain, temp, ans, wrong = sets[seed % len(sets)]
    rain = [r + rng.randint(-3, 3) if r > 10 else r for r in rain]
    spec_ = svg_climate(seed, t, rain, temp)
    q = (f"Refer to the {t.lower()} below, which shows monthly rainfall bars and a temperature line. "
         "Which climate type and biome does the pattern best represent?")
    from app.utils.life_sciences.ls10_biospheres_common import make_q
    import random as _r
    opts = [ans] + wrong
    _r.Random(seed + 24).shuffle(opts)
    return make_q(seed, "24", "24_biome_climate_chart_interpretation", q, ans, opts, diagram_spec=spec_,
                  tags=["climate_chart_misreading"],
                  hints=["Check which months have the highest bars.", "Compare winter and summer rainfall.", "Match the pattern to the biome."],
                  marks=3,
                  worked_solution=f"The rainfall and temperature pattern matches: {ans}.",
                  steps=["Read peak rainfall months", "Compare with temperature line", "Match to biome climate"])


def _b25(seed: int) -> Dict[str, Any]:
    V = [
        {"q": "A learner states: 'All of South Africa's biomes have the same rainfall, so the plants look alike.' Which correction is accurate?",
         "a": "Biomes differ in rainfall, temperature and soils, so vegetation structure and species differ between them.",
         "d": ["The learner is correct because plants adapt to nothing.", "Biomes differ only in the colour of the soil.", "Biomes differ only by province name."]},
        {"q": "A learner claims: 'Abiotic factors are the living parts of an ecosystem.' Which correction is correct?",
         "a": "Abiotic factors are non-living components such as temperature, light, water and soil; the living parts are biotic.",
         "d": ["Abiotic factors are decomposers.", "Abiotic factors include all animals.", "There is no distinction between biotic and abiotic factors."]},
        {"q": "A learner says: 'Fire is always bad for ecosystems.' Which statement best corrects this?",
         "a": "In fire-adapted biomes such as Fynbos and Savanna, fire recycles nutrients and maintains vegetation structure.",
         "d": ["Fire is never found in nature.", "Fire only occurs in forests and always helps.", "Fire has no effect on any ecosystem."]},
    ]
    return from_variants(seed, "25", "25_diagnostic_misconception_biomes_abiotic", V,
                         ["abiotic_biotic_swap", "fire_always_destructive_misconception", "biomes_identical_misconception"],
                         ["Abiotic means non-living.", "Biomes differ by climate and soil.", "Fire can be beneficial."],
                         marks=2, difficulty="hard")


BUILDERS_01_25 = {
    "01_biosphere_interconnected_spheres": _b01,
    "02_sa_biomes_overview_climate_determinants": _b02,
    "03_fynbos_biome_fire_ecology": _b03,
    "04_succulent_karoo_biome_adaptations": _b04,
    "05_nama_karoo_biome_semi_desert": _b05,
    "06_savanna_biome_grass_tree_balance": _b06,
    "07_grassland_biome_sweet_sour_veld": _b07,
    "08_forest_biome_canopy_stratification": _b08,
    "09_thicket_biome_spekboom": _b09,
    "10_desert_biome_extremes": _b10,
    "11_marine_aquatic_biomes": _b11,
    "12_freshwater_lotic_vs_lentic": _b12,
    "13_abiotic_physiographic_aspect_slope_altitude": _b13,
    "14_abiotic_edaphic_soil_texture_ph": _b14,
    "15_abiotic_light_photoperiod": _b15,
    "16_abiotic_temperature_adaptations": _b16,
    "17_abiotic_water_availability_plant_types": _b17,
    "18_abiotic_atmospheric_gases_dissolved_oxygen": _b18,
    "19_abiotic_wind_effects": _b19,
    "20_biotic_producers_autotrophs": _b20,
    "21_biotic_consumers_trophic_roles": _b21,
    "22_biotic_decomposers_saprophytes": _b22,
    "23_ecological_organisation_levels": _b23,
    "24_biome_climate_chart_interpretation": _b24,
    "25_diagnostic_misconception_biomes_abiotic": _b25,
}

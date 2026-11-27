"""Grade 11 Life Sciences: Population Ecology Subskills 26-50.

Discrete semantic subskill builders 26 to 50 covering predation and predator-prey dynamics,
prey defences (camouflage, aposematism, Batesian vs Müllerian mimicry), coevolution,
intraspecific and interspecific competition, Gause's competitive exclusion principle,
resource partitioning (spatial, temporal, trophic), symbiotic relationships (mutualism,
commensalism, parasitism), social organisation, ecological succession (primary vs secondary),
and human population ecology with age-gender structure pyramids.
Complies with diagram doctrine and CAPS 6-pillar contract.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls11_population_ecology_common import (
    T,
    finish,
    num_wrong,
    pick,
    pick_letters,
    population_pyramid_svg,
    predator_prey_graph_svg,
    resource_partitioning_svg,
)

S26 = "predator_prey_population_cycles_lagged_oscillation_dynamics"
S27 = "predator_prey_lotka_volterra_graph_peak_and_trough_interpretation"
S28 = "prey_evolutionary_adaptations_camouflage_cryptic_colouration"
S29 = "prey_aposematic_warning_colouration_and_chemical_defences"
S30 = "batesian_versus_mullerian_mimicry_in_prey_survival"
S31 = "predator_coevolutionary_adaptations_keen_senses_and_speed"
S32 = "intraspecific_competition_for_mates_territory_and_resources"
S33 = "interspecific_competition_overlapping_ecological_niches"
S34 = "gauses_competitive_exclusion_principle_paramecium_classic_study"
S35 = "resource_partitioning_spatial_stratification_forest_canopy_zones"
S36 = "resource_partitioning_temporal_divergence_diurnal_vs_nocturnal"
S37 = "resource_partitioning_trophic_and_morphological_character_displacement"
S38 = "mutualism_positive_interaction_pollinators_nitrogen_fixing_rhizobia"
S39 = "commensalism_epiphytic_orchids_and_shark_remora_relationships"
S40 = "parasitism_ectoparasites_ticks_fleas_versus_endoparasites_tapeworms"
S41 = "symbiotic_interaction_outcome_matrices_and_fitness_consequences"
S42 = "social_organisation_herding_and_flocking_dilution_and_confusion_effect"
S43 = "cooperative_pack_hunting_strategies_african_wild_dogs_and_lions"
S44 = "sentinel_behaviour_and_alarm_calling_meerkats_and_baboons"
S45 = "eusociality_and_caste_division_of_labour_termites_ants_honeybees"
S46 = "primary_succession_pioneer_lichens_mosses_bare_rock_to_climax_forest"
S47 = "secondary_succession_post_wildfire_and_abandoned_agricultural_land"
S48 = "successional_stages_soil_development_biodiversity_and_biomass_trends"
S49 = "human_exponential_growth_agricultural_and_industrial_revolutions"
S50 = "age_gender_population_pyramids_rapid_growth_stable_and_declining"


# --------------------------------------------------------------------------- Builders 26-30
def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["prey_peak", "pred_peak", "prey_crash", "pred_crash"])
    svg = predator_prey_graph_svg(letters, r)
    v = [
        T(f"In the cyclical predator-prey oscillations, why does the peak of the predator population (pointer **{letters['pred_peak']}**) always **lag behind** the peak of the prey population (pointer **{letters['prey_peak']}**)?",
          "Predators require time to consume the abundant prey, convert energy into reproductive output, and gestate/rear young",
          ["Predators are slower runners than prey", "Predators wait for winter before hunting", "Prey animals invite predators to mate"],
          "Demographic response lag: numerical increases in predator populations reflect lagged conversion of prey biomass into predator offspring.",
          "Predator numerical response lags behind prey abundance.", svg, "Predator-prey dynamic oscillations"),
        T(f"Why is the absolute population density of the prey curve almost always **higher** than the predator curve across the entire cycle?",
          "According to thermodynamic trophic efficiency, roughly 90% of energy is lost as heat between trophic levels; thus prey biomass must greatly exceed predator biomass",
          ["Predators choose to have fewer babies to be polite", "Prey animals are twice as heavy as predators", "Predators eat plants half the time"],
          "The second law of thermodynamics restricts higher trophic level carrying capacity via inefficient ecological energy transfer (~10% efficiency).",
          "Energy loss between trophic levels limits predator numbers.", svg, "Predator-prey dynamic oscillations"),
        T(f"What happens to the predator population at pointer **{letters['pred_crash']}** after the prey population crashes (pointer **{letters['prey_crash']}**)?",
          "Predator mortality increases and birth rates collapse due to widespread starvation and competition for scarce remaining prey",
          ["Predators learn to eat rocks and soil", "Predators immediately quadruple in population size", "Predators migrate to the sun"],
          "Prey collapse deprives predators of food energy, driving heightened starvation, infant mortality, and reproductive arrest.",
          "Predators crash due to starvation following prey decline.", svg, "Predator-prey dynamic oscillations"),
    ]
    it = pick(seed, v)
    return finish(seed, 26, S26, it, "graph_data_analysis", ["predator_lag_phase_reason", "trophic_biomass_prey_predator_ratio"])


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["prey_peak", "pred_peak", "prey_crash", "pred_crash"])
    svg = predator_prey_graph_svg(letters, r)
    v = [
        T(f"Based on the predator-prey dynamics shown, what primary factor triggers the initial decline in the prey population at pointer **{letters['prey_crash']}**?",
          "A combination of over-predation by the peak predator population and localized depletion of the prey's own food resources",
          ["A complete freeze of the ocean", "All prey animals converting into predators", "The prey learning to fly away"],
          "Intense predation pressure compounded by intraspecific food depletion pushes prey mortality above natality.",
          "High predation and resource exhaustion trigger prey decline.", svg, "Predator-prey dynamic oscillations"),
        T(f"When the predator population plummets to its lowest trough (near pointer **{letters['pred_crash']}**), how does the prey population respond?",
          "Relieved of intense predation pressure, surviving prey reproduce rapidly and their numbers begin to surge upward in a new cycle",
          ["Prey numbers drop to zero and become extinct", "Prey animals stop reproducing", "Prey animals start hunting predators"],
          "Relaxation of top-down predation pressure allows prey biotic potential to drive rapid population recovery.",
          "Release from predation pressure allows prey recovery.", svg, "Predator-prey dynamic oscillations"),
        T("What historical ecological example famously confirmed these coupled oscillations between the snowshoe hare and Canadian lynx?",
          "Over 100 years of pelt-trading harvest records compiled by the **Hudson's Bay Company** in North America",
          ["Commercial pelagic fishing vessel catch records in Cape Town", "Prehistoric dinosaur fossil excavation records in the Karoo", "Ancient royal honey harvesting records compiled in Egypt"],
          "The Hudson's Bay Company 9-to-11 year lynx-hare pelt time-series is the classic empirical demonstration of Lotka-Volterra dynamics.",
          "Hudson's Bay Company lynx-hare pelt records.", svg, "Predator-prey dynamic oscillations"),
    ]
    it = pick(seed, v)
    return finish(seed, 27, S27, it, "graph_data_analysis", ["prey_decline_triggers", "predation_release_recovery_cycle"])


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does **camouflage (cryptic colouration)** enhance prey survival against visually hunting predators?",
          "It matches the organism's colouration, texture, and pattern to the natural background environment, making detection by predators difficult",
          [
              "It makes the prey animal glow brightly in pitch-black darkness",
              "It produces a loud buzzing alarm noise that frightens predators",
              "It converts the prey's skin into solid diamond armor",
          ],
          "Crypsis disrupts visual outline and matches ambient spectral reflectance to minimize predatory encounter rates.",
          "Matches background to evade visual detection."),
        T("Which of the following indigenous South African animals is a celebrated master of **cryptic camouflage**?",
          "**Cape dwarf chameleons (*Bradypodion pumilum*)** and ghost mantises (*Phyllocrania paradoxa*)",
          ["African penguin (*Spheniscus demersus*)", "Spotted hyena (*Crocuta crocuta*)", "African buffalo (*Syncerus caffer*)"],
          "Dwarf chameleons dynamically tune physiological melanophores to blend into Fynbos foliage, avoiding fiscal shrikes and snakes.",
          "Chameleons and mantises utilize crypsis."),
        T("What type of evolutionary natural selection favours cryptic colouration in prey species?",
          "**Directional and stabilizing natural selection** driven by visual predatory mortality culling conspicuous individuals",
          ["Artificial selection by game reserve farmers", "Zero selection because camouflage is completely accidental", "Sexual selection for flashy dancing"],
          "Differential predatory mortality eliminates conspicuous phenotypes, refining ambient matching over evolutionary time.",
          "Predator-mediated natural selection."),
    ]
    return finish(seed, 28, S28, pick(seed, v), "concept_explanation", ["cryptic_camouflage_mechanism", "crypsis_natural_selection_basis"])


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **aposematic (warning) colouration** in prey ecology?",
          "Bright, conspicuous advertising colours (such as red, orange, yellow, and black) that signal toxicity, noxious chemicals, or dangerous stings to predators",
          [
              "Subtle green colours that hide the animal in tall grass",
              "Translucent transparent skin that lets light pass through",
              "Grey fur that blends in with granite rocks",
          ],
          "Aposematism pairs conspicuous visual signals with chemical unpalatability to facilitate predator avoidance learning.",
          "Conspicuous colours advertising toxicity."),
        T("Which South African animal exhibits classic **aposematic warning colouration** backed by noxious chemical defence?",
          "The **African monarch butterfly caterpillar (*Danaus chrysippus*)** and toxic grasshoppers (*Dictyophorus sp.*)",
          ["Aardvark (*Orycteropus afer*)", "Klipspringer (*Oreotragus oreotragus*)", "Cape fur seal (*Arctocephalus pusillus*)"],
          "African monarch larvae sequester poisonous cardenolides from milkweed plants and advertise toxicity with bold black, white, and yellow bands.",
          "Monarch caterpillars advertise toxic cardiac glycosides."),
        T("How does aposematic colouration benefit both the prey population and the predator?",
          "Predators rapidly learn to associate the bright visual pattern with nausea or venom, avoiding future attacks and sparing prey from lethal strikes",
          ["Predators are guaranteed to eat safe, nutritious prey every day", "Prey animals can easily locate hidden plant food in the dark", "Warning colours cause all vertebrate predators to turn into birds"],
          "Conditioned taste aversion prevents predator poisoning and minimizes lethal predation attempts on the prey cohort.",
          "Facilitates learned avoidance, sparing both organisms."),
    ]
    return finish(seed, 29, S29, pick(seed, v), "concept_explanation", ["aposematic_colouration_definition", "chemical_defence_association"])


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the fundamental difference between **Batesian mimicry** and **Müllerian mimicry**?",
          "In Batesian mimicry, a harmless palatable mimic copies a genuinely toxic model; in Müllerian mimicry, two or more unpalatable toxic species share similar warning patterns",
          [
              "In Batesian mimicry, both species are deadly venomous; in Müllerian mimicry, both are harmless",
              "Batesian mimicry only occurs in plants; Müllerian mimicry only occurs in fish",
              "There is no difference; both describe camouflage in snow",
          ],
          "Batesian is parasitic deception (harmless mimic exploits toxic model); Müllerian is mutual reinforcement between multiple unpalatable taxa.",
          "Harmless mimic copying toxic model vs two toxic species sharing pattern."),
        T("Which of the following is a classic example of **Batesian mimicry** found in southern Africa?",
          "The harmless **mocking swallowtail butterfly (*Papilio dardanus*)** female copying the toxic African monarch (*Danaus chrysippus*)",
          ["A lion copying the stripes of a zebra", "A crocodile pretending to be a hippopotamus", "A giraffe copying the neck of an ostrich"],
          "Palatable female *P. dardanus* morphs mimic noxious cardenolide-bearing milkweed butterflies to deter avian predators.",
          "Mocking swallowtail female mimics toxic monarch."),
        T("Why does Batesian mimicry break down and fail to protect mimics if the harmless mimic becomes **more abundant** than the toxic model?",
          "Predators encounter palatable mimics more frequently than toxic models, failing to learn taste aversion and attacking both indiscriminately",
          ["The genuinely toxic model species transform into harmless mimics", "The harmless palatable mimics evolve lethal venom overnight", "Visual predators permanently lose their colour eyesight"],
          "Frequency-dependent selection requires the toxic model to remain substantially more abundant to maintain predator avoidance conditioning.",
          "Negative frequency-dependent breakdown when mimics exceed models."),
    ]
    return finish(seed, 30, S30, pick(seed, v), "concept_explanation", ["batesian_vs_mullerian_distinction", "frequency_dependent_selection_mimicry"])


# --------------------------------------------------------------------------- Builders 31-35
def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **evolutionary coevolution** in the context of predator-prey relationships (the 'evolutionary arms race')?",
          "Reciprocal evolutionary adaptations where natural selection in the prey drives counter-adaptations in the predator, and vice versa, over geological time",
          [
              "Predators and prey agreeing to merge into a single species",
              "Animals learning human languages to communicate",
              "All animals stopping natural selection",
          ],
          "Coevolution involves reciprocal selective pressures driving complementary adaptations (e.g. cheetah acceleration vs gazelle agility).",
          "Reciprocal evolutionary adaptations in response to selective pressure."),
        T("Which sensory and physical adaptations have evolved in nocturnal predatory barn owls (*Tyto alba*) to hunt cryptic rodents?",
          "**Facial feather disc** for directional acoustic hearing, asymmetric ear canals, binocular night vision, and serrated comb-edged feathers for silent flight",
          ["Bright neon lights on wings to blind rodents", "Loud roaring calls to wake sleeping mice", "Heavy metal claws that crush rocks"],
          "Facial acoustic reflection and sound-dampening velvet pennaceous barbs enable stealthy auditory-guided localization of prey in total darkness.",
          "Facial acoustic disc and silent feathered flight."),
        T("According to the **'Life-Dinner Principle'** (Dawkins & Krebs), why is selective pressure often stronger on the prey than on the predator?",
          "The prey is running for its **life** (fatal consequence if caught), whereas the predator is only running for its **dinner** (temporary hunger if it misses)",
          ["Because herbivorous prey animals are always smarter than predators", "Because apex predators routinely live for 500 years without food", "Because catching dinner exerts stronger selection than survival"],
          "Asymmetric selective stakes impose heavier fitness penalties on prey failure (death) than predator failure (missed meal).",
          "Prey runs for its life; predator runs for its dinner."),
    ]
    return finish(seed, 31, S31, pick(seed, v), "concept_explanation", ["coevolution_arms_race_concept", "life_dinner_principle_asymmetry"])


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **intraspecific competition** in population ecology?",
          "Competition between individuals of the **same species** for identical, limited resources such as food, water, territory, and reproductive mates",
          [
              "Competition between different species for sunlight",
              "Cooperation between wolves to bring down prey",
              "Symbiosis between coral and photosynthetic algae",
          ],
          "Intra- (within) specific competition occurs between conspecifics sharing identical ecological niche requirements.",
          "Competition among individuals of the same species."),
        T("Why is intraspecific competition typically **more intense and severe** than interspecific competition?",
          "Individuals of the exact same species share identical ecological niches, identical dietary needs, identical shelter requirements, and compete for the same mates",
          ["Because animals of the same species hate each other", "Because different species never eat food", "Because animals only fight on weekends"],
          "Complete niche overlap maximizes competitive friction across all vital resource dimensions.",
          "Complete ecological niche overlap between conspecifics."),
        T("Which biological behaviour helps reduce violent lethal intraspecific competition within a bird or mammal population?",
          "**Territoriality** (establishing defended spatial territories via scent-marking, birdsong, and threat displays)",
          ["Eating all offspring immediately after birth to save food", "Migrating into volcanoes", "Sleeping for 20 years"],
          "Territorial spacing partitions local resources, substituting stereotyped display behaviors for lethal combat.",
          "Territoriality and threat displays partition space."),
    ]
    return finish(seed, 32, S32, pick(seed, v), "concept_explanation", ["intraspecific_competition_definition", "niche_overlap_intensity_reason"])


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **interspecific competition** in ecological communities?",
          "Competition occurring between individuals of **different species** when their ecological niches overlap and resources (food, space, light) are in limited supply",
          [
              "Competition between siblings inside the same nest",
              "Reproduction between two individuals of the same species",
              "A parasite killing its host",
          ],
          "Inter- (between) specific competition occurs across distinct species competing for shared limiting community resources.",
          "Competition between different species for limiting resources."),
        T("In the African savanna, what limited resources are contested in **interspecific competition** between lions (*Panthera leo*) and spotted hyenas (*Crocuta crocuta*)?",
          "Shared ungulate prey carcasses (wildebeest, zebra) and hunting territories",
          ["Tree hollow nesting holes for laying eggs", "Pollination visits by honeybees", "Direct access to oceanic sea salt"],
          "Lions and hyenas occupy overlapping apex carnivore guilds, exhibiting intense kleptoparasitic competition over ungulate kills.",
          "Prey carcasses and shared hunting territories."),
        T("What is an **ecological niche**, and how does it differ from a simple **habitat**?",
          "A habitat is the physical 'address' where an organism lives; the ecological niche is its complete functional 'profession' or role, including all resource requirements and interactions",
          ["A niche is a physical nest structure; a habitat is an abiotic mineral rock", "There is zero ecological difference; both terms are exact biological synonyms", "A physical habitat only exists inside freshwater lakes or marine ocean biomes"],
          "Hutchinsonian niche encompasses the n-dimensional hypervolume of environmental tolerances, trophic interactions, and functional roles.",
          "Physical address vs functional ecological role."),
    ]
    return finish(seed, 33, S33, pick(seed, v), "concept_explanation", ["interspecific_competition_definition", "habitat_vs_ecological_niche"])


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **Gause's Competitive Exclusion Principle**?",
          "Two species competing for the exact same limiting resources cannot coexist indefinitely in the same ecological niche; the competitively superior species will eliminate the other",
          [
              "All species in an ecosystem must have identical numbers of offspring",
              "Predators must always share their food equally with herbivores",
              "No two species can ever live in the same continent",
          ],
          "Complete competitors cannot coexist; one inevitably outcompetes and excludes the other if niches are identical.",
          "Two species with identical niches cannot coexist."),
        T("In G.F. Gause's classic laboratory experiments with ciliate protists, what happened when *Paramecium aurelia* and *Paramecium caudatum* were cultured together in the same flask with a fixed bacterial food supply?",
          "*Paramecium aurelia* drove *Paramecium caudatum* to complete local **extinction** because it had a higher rate of population growth and gathered bacteria more efficiently",
          ["Both species maintained equal, stable carrying capacities indefinitely", "*P. caudatum* outcompeted *P. aurelia* through faster reproduction", "Both species switched from heterotrophic feeding to mutualistic symbiosis"],
          "Slight competitive superiority in nutrient acquisition led to total competitive displacement and local extinction of *P. caudatum*.",
          "Compare the reproductive rates and bacterial feeding efficiency of the two Paramecium species."),
        T("How do competing species in complex natural ecosystems avoid competitive exclusion and achieve **coexistence**?",
          "By undergoing **resource partitioning** (diverging in diet, foraging time, or spatial zones to occupy distinct sub-niches)",
          ["By refusing to consume any limiting food resources", "By reproducing exclusively during cold winter nights", "By converting from competitors into internal parasites"],
          "Niche differentiation and character displacement partition resources, relaxing direct interspecific competition.",
          "Resource partitioning allows coexistence."),
    ]
    return finish(seed, 34, S34, pick(seed, v), "concept_explanation", ["gauses_principle_statement", "paramecium_experiment_outcome"])


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["upper", "middle", "ground"])
    svg = resource_partitioning_svg(letters, r)
    v = [
        T(f"In the woodland canopy strata, different bird species forage exclusively in the upper canopy (pointer **{letters['upper']}**), mid-trunk (pointer **{letters['middle']}**), or forest floor (pointer **{letters['ground']}**). What ecological strategy is illustrated?",
          "**Spatial resource partitioning (niche stratification)**",
          ["Competitive exclusion leading to extinction", "Predator-prey cyclical oscillation", "Mutualistic endosymbiosis"],
          "Vertical spatial stratification divides the forest into distinct foraging layers, preventing direct competition.",
          "Spatial resource partitioning.", svg, "Forest canopy resource partitioning"),
        T(f"How does spatial stratification at pointers **{letters['upper']}**, **{letters['middle']}**, and **{letters['ground']}** enable multiple insectivorous bird species to coexist peacefully in the exact same woodland?",
          "By foraging in distinct physical zones, their ecological niches no longer directly overlap, drastically reducing interspecific competition",
          ["By having all birds eat tree leaves", "By forcing all birds to share one single worm", "By birds fighting to the death every morning"],
          "Sub-niche division minimizes direct resource contest, satisfying conditions for stable multi-species coexistence.",
          "Reduces niche overlap and competition.", svg, "Forest canopy resource partitioning"),
        T("Which famous ecologist documented this precise canopy spatial partitioning in five species of North American warblers (*Setophaga*) in 1958?",
          "**Robert MacArthur**", ["Charles Darwin", "Gregor Mendel", "Louis Pasteur"],
          "MacArthur's classic 1958 warbler study mapped distinct foraging micro-zones in spruce trees, pioneering modern niche theory.",
          "Robert MacArthur warbler study.", svg, "Forest canopy resource partitioning"),
    ]
    it = pick(seed, v)
    return finish(seed, 35, S35, it, "graph_data_analysis", ["spatial_resource_partitioning_mechanism", "coexistence_through_stratification"])


# --------------------------------------------------------------------------- Builders 36-40
def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does **temporal resource partitioning** allow competing predators or herbivores to share the exact same physical habitat?",
          "By utilizing the same resources at **different times of the day, night, or year** (e.g. diurnal vs nocturnal activity)",
          [
              "By living in two different oceans",
              "By one species eating only rocks",
              "By animals hibernating for 100 years",
          ],
          "Temporal separation shifts active hours (diurnal, crepuscular, nocturnal), avoiding concurrent competitive interactions.",
          "Utilizing resources at different times of day or night."),
        T("Which of the following pairs of African raptors demonstrates classic **temporal resource partitioning** targeting rodent prey in the same grassland?",
          "**Black-shouldered kites (*Elanus caeruleus*)** (hunting during the day) and **barn owls (*Tyto alba*)** (hunting at night)",
          ["Lions and cheetahs hunting at noon", "Vultures and eagles eating the same bone", "Two flamingos in the same lake"],
          "Kites exploit diurnal diurnal rodents while barn owls harvest nocturnal mice in the identical terrestrial biome.",
          "Diurnal kite vs nocturnal barn owl."),
        T("What morphological or physiological adaptations typically accompany temporal divergence into a **nocturnal** ecological niche?",
          "Enhanced low-light retinal rod density, large tapetum lucidum, acute auditory pinnae, and prominent tactile vibrissae (whiskers)",
          ["Bright rainbow-coloured daytime plumage", "Complete loss of all auditory hearing organs", "Physiological inability to breathe cold night air safely"],
          "Sensory specialization (sensory rods, tapetum, sound localization) facilitates nocturnal foraging efficiency.",
          "Rod-rich retinas, tapetum lucidum, and acute hearing."),
    ]
    return finish(seed, 36, S36, pick(seed, v), "concept_explanation", ["temporal_partitioning_definition", "diurnal_nocturnal_raptor_example"])


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **morphological character displacement** resulting from trophic resource partitioning?",
          "Evolutionary divergence in anatomical feeding structures (such as beak size or tooth morphology) where competing species overlap geographically, reducing dietary competition",
          [
              "Animals changing their fur colour to match the season",
              "Animals losing their limbs from disuse",
              "Two species merging their skeletons together",
          ],
          "Allopatric species have similar bill sizes, but sympatric populations diverge to specialize on different seed size classes.",
          "Evolutionary divergence in feeding structures to reduce competition."),
        T("Which classic evolutionary example famously demonstrates **trophic character displacement** in beak depth?",
          "**Darwin's Galapagos ground finches (*Geospiza fortis* and *Geospiza fuliginosa*)** adapting to different seed sizes",
          ["African elephants growing larger ears in deserts", "Polar bears developing white fur in the Arctic", "Giraffes stretching their necks to eat clouds"],
          "Grant & Grant's Daphne Major research proved sympatric finch populations diverge in beak depth to partition small vs large seeds.",
          "Darwin's ground finch beak sizes."),
        T("In the African savanna, how do zebras, blue wildebeest, and Thomson's gazelles exhibit **trophic resource partitioning (grazing succession)**?",
          "Zebras eat the tall, coarse, fibrous grass tops; wildebeest graze the exposed medium-height leafy layer; gazelles feed on the tender protein-rich short herbs at ground level",
          ["Zebras hunt blue wildebeest; wildebeest hunt Thomson's gazelles for protein", "All three savanna species eat exclusively woody acacia tree bark and roots", "None of the three savanna herbivore species consume any grass species"],
          "Non-competing grazing succession: coarse tall grass removal by non-ruminant equids prepares lower nutrient-rich swards for ruminants.",
          "Grazing succession partitions grass height and fiber content."),
    ]
    return finish(seed, 37, S37, pick(seed, v), "concept_explanation", ["character_displacement_concept", "grazing_succession_trophic_partitioning"])


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the ecological definition of a **mutualistic symbiotic relationship (+/+)**?",
          "A close, prolonged interspecific biological interaction in which **both participating species derive net fitness benefits**",
          [
              "An interaction where one species benefits and the other is killed",
              "An interaction where one species benefits while the other is completely unaffected",
              "An interaction where both species suffer severe reproductive harm",
          ],
          "Mutualism represents cooperative reciprocal fitness enhancement (+/+).",
          "Both participating species benefit (+/+)."),
        T("Which of the following is a classic South African indigenous example of **mutualism**?",
          "**Nitrogen-fixing *Rhizobium* bacteria** living in root nodules of indigenous rooibos legumes (*Aspalathus linearis*)",
          ["Ticks feeding on the skin of an African buffalo", "Tapeworms living in the gut of a dog", "Fleas living in the fur of a jackal"],
          "Bacteria fix atmospheric nitrogen into absorbable ammonium for the plant; the legume supplies carbohydrates and anaerobic nodules.",
          "Legume root nodules and Rhizobium bacteria."),
        T("In the mutualism between **Cape sugarbirds (*Promerops cafer*)** and Protea flowers in the Fynbos, what benefit does each partner receive?",
          "The sugarbird receives energy-rich nectar food; the Protea flower achieves cross-pollination by pollen transferred on the bird's forehead",
          ["The bird eats the whole flower; the flower gets nothing", "The flower eats the bird's feathers", "Both species drink ocean water together"],
          "Pollination mutualism trades energetic floral nectar rewards for pollen gamete dispersal across fragmented fynbos patches.",
          "Nectar reward in exchange for cross-pollination."),
    ]
    return finish(seed, 38, S38, pick(seed, v), "concept_explanation", ["mutualism_definition_plus_plus", "rooibos_rhizobium_mutualism"])


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the ecological definition of **commensalism (+/0)**?",
          "A symbiotic relationship in which **one species benefits** while the other host species is **neither helped nor harmed** (neutral)",
          [
              "A relationship where both species are harmed",
              "A relationship where one species kills and eats the other",
              "A relationship where both species benefit equally",
          ],
          "Commensalism features unilateral benefit with neutral host outcome (+/0).",
          "One species benefits, the other is unaffected (+/0)."),
        T("Which of the following is a classic biological example of **commensalism**?",
          "**Epiphytic wild orchids** growing on tree branches in indigenous forests (e.g. Tsitsikamma) to reach sunlight, without parasitising tree sap",
          ["Lions killing an impala for meat", "Malaria parasites destroying red blood cells", "Rhinoceroses fighting over water"],
          "Epiphytes obtain structural perch height to access canopy photosynthetically active radiation without extracting water or sap from the phloem.",
          "Epiphytic orchids perch on trees without harm."),
        T("How do **remora fish (*Echeneis naucrates*)** and oceanic sharks exhibit commensalism?",
          "The remora uses its dorsal suction disc to attach to the shark for free transport and scraps of leftover food, without harming or aiding the shark",
          ["The remora bites the shark's cardiac muscle and kills it", "The shark enzymatically digests the remora every night", "The remora constructs a protective nest inside the shark's stomach"],
          "Phoresy and scavenger feeding (+/0): remoras gain hydrodynamic free transport and feeding crumbs without imposing significant drag or injury on the apex predator.",
          "Remora gains transport and scraps with zero shark impact."),
    ]
    return finish(seed, 39, S39, pick(seed, v), "concept_explanation", ["commensalism_definition_plus_zero", "epiphytic_orchid_tree_commensalism"])


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the ecological definition of **parasitism (+/-)**?",
          "A symbiotic relationship in which **one organism (the parasite) benefits** by living on or inside the host organism, deriving nutrients at the host's direct expense and detriment",
          [
              "A relationship where both species benefit equally",
              "A relationship where neither species is affected",
              "A predator instantly killing and consuming its prey in 1 second",
          ],
          "Parasitism is specialized intimate exploitation (+/-), typically keeping the host alive while harvesting energy.",
          "Parasite benefits at host expense (+/-)."),
        T("What is the difference between an **ectoparasite** and an **endoparasite**?",
          "An ectoparasite lives externally on the outer skin/fur of the host (e.g. ticks, fleas, lice); an endoparasite lives internally inside the host's body tissues or lumen (e.g. tapeworms, liver flukes)",
          [
              "Ectoparasites only live in plants; endoparasites only live in water",
              "Ectoparasites are beneficial; endoparasites are harmless",
              "There is no difference; both words mean bacteria",
          ],
          "Ecto- (external) vs endo- (internal) microhabitat localization across host organ systems.",
          "External skin parasites vs internal tissue parasites."),
        T("Why do most highly adapted parasites **NOT kill their host immediately**, unlike predatory carnivores?",
          "Killing the host immediately destroys the parasite's living home, metabolic food supply, and reproductive dispersal platform",
          ["Because parasites feel emotional affection for their host", "Because parasites are herbivores", "Because parasites cannot digest meat"],
          "Evolutionary fitness in parasites maximizes prolonged host viability to maximize lifetime gamete output and transmission.",
          "Host survival preserves parasite food and habitat."),
    ]
    return finish(seed, 40, S40, pick(seed, v), "concept_explanation", ["parasitism_definition_plus_minus", "ectoparasite_vs_endoparasite_distinction"])


# --------------------------------------------------------------------------- Builders 41-45
def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In an ecological interaction matrix, which symbols correctly designate **Mutualism**, **Commensalism**, and **Parasitism** respectively?",
          "Mutualism: **(+, +)** | Commensalism: **(+, 0)** | Parasitism: **(+, -)**",
          [
              "Mutualism: (+, -) | Commensalism: (+, +) | Parasitism: (0, 0)",
              "Mutualism: (-, -) | Commensalism: (+, 0) | Parasitism: (+, +)",
              "Mutualism: (+, +) | Commensalism: (-, -) | Parasitism: (0, 0)",
          ],
          "Standard Lotka-Volterra interaction signs: mutualism (+/+), commensalism (+/0), parasitism/predation (+/-), competition (-/-).",
          "Mutualism (+/+), Commensalism (+/0), Parasitism (+/-)."),
        T("What are the fitness interaction symbols for **interspecific competition** between two competing species?",
          "**(- , -)** (both species experience reduced fitness, slower growth, or reduced fecundity compared to living alone)",
          ["(+, +)", "(+, 0)", "(0, 0)"],
          "Competition exerts reciprocal negative fitness costs (-/-) due to energy wasted in contesting limited resources.",
          "Competition is mutually costly: (-/-)."),
        T("How does **predation** differ fundamentally from **parasitism** in the interaction matrix?",
          "Both are (+/-), but a predator kills its prey immediately and consumes multiple individuals over its life, whereas a parasite typically maintains a prolonged relationship with one host individual",
          ["Predation is (+/+) for both; parasitism is (-/-) for both participating species", "Predators only consume green plant leaves; parasites consume inorganic mineral rocks", "There is zero difference in interaction sign or prolonged host survival duration"],
          "Predation involves rapid lethal consumption of many prey; parasitism involves protracted sub-lethal exploitation of single hosts.",
          "Lethality and duration of interaction distinguish predation from parasitism."),
    ]
    return finish(seed, 41, S41, pick(seed, v), "concept_explanation", ["interaction_matrix_symbols_error", "competition_negative_negative_sign"])


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does **herding (or flocking / schooling)** in animals function as an effective anti-predator defence?",
          "It provides the **dilution effect** (lower individual probability of being targeted), enhanced collective vigilance ('many eyes'), and predator confusion",
          [
              "It makes the animals invisible to predators",
              "It turns herbivores into carnivores that hunt predators",
              "It stops all animals from needing to drink water",
          ],
          "Group geometry confers mathematical dilution ($1/N$), collective sensory detection, and motion dazzle confusion against attacking predators.",
          "Dilution effect, collective vigilance, and confusion effect."),
        T("What is the **dilution effect** in a large herd of 5,000 blue wildebeest when a solitary lion attacks?",
          "The statistical probability of any specific individual wildebeest being killed in that attack is reduced to only 1 in 5,000 (0.02%)",
          ["The herd dilutes river water to make it safe to drink", "The wildebeest shrink in body size to hide", "The lion refuses to hunt large groups"],
          "Encounter dilution divides single-predator attack mortality across the aggregate group denominator $N$.",
          "Mortality risk per individual is 1/N."),
        T("What is the **'many eyes' hypothesis** in collective vigilance behaviour?",
          "In a large group, more sensory organs are scanning for danger simultaneously, allowing the herd to detect approaching predators earlier while individuals spend more time foraging",
          ["Herd animals grow extra biological eyes on their dorsal backs over lifetimes", "Predators possess multiple compound eyes across their foreheads", "Flocking birds possess four functional eyes per individual bird"],
          "Aggregate group scanning increases detection probability while freeing individuals from constant vigilance to feed.",
          "Collective scanning detects predators faster."),
    ]
    return finish(seed, 42, S42, pick(seed, v), "concept_explanation", ["herding_dilution_effect_mechanism", "many_eyes_vigilance_hypothesis"])


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the major ecological benefit of **cooperative pack hunting** in African wild dogs (*Lycaon pictus*) and lion prides?",
          "It enables the pack to coordinate flanking manoeuvres and successfully bring down prey animals that are vastly larger and heavier than any single individual predator",
          [
              "It makes wild dogs eat grass and fruit",
              "It eliminates the need for water in deserts",
              "It allows animals to hibernate through summer",
          ],
          "Cooperative coursing and encirclement overcome physical prey size thresholds, capturing large ungulates (wildebeest, buffalo).",
          "Brings down prey much larger than single predators."),
        T("Why do African wild dogs achieve an exceptionally high hunting success rate (~80%) compared to solitary predators like leopards (~25%)?",
          "Packs coordinate long-distance coursing endurance, rotating lead chasers to exhaust prey and communicating via vocal tweets to encircle quarry",
          ["Wild dogs use chemical venom to poison prey", "Wild dogs only hunt blind prey", "Wild dogs set physical rope traps"],
          "Relay coursing, high aerobic endurance, and vocal social coordination optimize capture efficiency.",
          "Relay coursing and social coordination yield ~80% success."),
        T("What is a potential disadvantage or cost of group hunting for individual pack members?",
          "Captured food must be shared among many pack members, meaning individuals may receive less meat per kill than a successful solitary hunter",
          ["Pack members forget how to sprint fast during hunts", "Pack members are hormonally forced to stop reproducing", "Hunting cooperatively in groups makes pack members blind"],
          "Intragroup food dilution and scrounging impose energetic costs when kills must feed non-hunting or subordinate members.",
          "Food must be shared among pack members."),
    ]
    return finish(seed, 43, S43, pick(seed, v), "concept_explanation", ["pack_hunting_advantages", "hunting_success_rate_comparison"])


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In a mob of **meerkats (*Suricata suricatta*)** in the Kalahari Desert, what is the role of the designated **sentinel**?",
          "An individual climbs an elevated vantage point (e.g. termite mound) to scan the sky and horizon, sounding distinct vocal alarm calls if predators appear",
          [
              "The sentinel cleans the teeth of all other meerkats",
              "The sentinel captures all the food for the colony",
              "The sentinel digs all the underground burrows alone",
          ],
          "Sentinels provide elevated vigilance oversight, allowing foraging group members to dig for scorpions without constant visual scanning.",
          "Elevated sentinel scans for danger and sounds alarms."),
        T("How do meerkat sentinels communicate the specific nature of a detected threat to the foraging group?",
          "They emit acoustically distinct alarm calls that distinguish between **terrestrial predators** (jackals/snakes) and **aerial predators** (martial eagles)",
          ["They flash coloured lights with their tails", "They run away silently without making a sound", "They write symbols in the sand"],
          "Referential alarm vocalizations elicit specialized antipredator tactics: aerial calls trigger immediate bolting into burrows; terrestrial calls trigger mobbing or freezing.",
          "Distinct vocal calls for aerial vs terrestrial threats."),
        T("Why is sentinel behaviour considered an evolutionary puzzle in altruistic social behaviour?",
          "The sentinel expends time scanning rather than feeding and may draw predator attention to itself, yet its vigilance protects its genetic relatives (**kin selection**)",
          ["Because sentinels are paid human money by conservation rangers daily", "Because sentinels are non-living robotic decoy organisms", "Because sentinels do not possess nervous systems or brains"],
          "Hamilton's rule and inclusive fitness explain sentinel risks: protecting close genetic kin preserves the sentinel's shared alleles.",
          "Kin selection explains sentinel altruism."),
    ]
    return finish(seed, 44, S44, pick(seed, v), "concept_explanation", ["sentinel_behaviour_role", "referential_alarm_calling_acoustics"])


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **eusociality** in social insects such as harvester termites (*Hodotermes mossambicus*) and honeybees (*Apis mellifera*)?",
          "The highest level of social organisation, characterized by cooperative brood care, overlapping generations, and a **division of labour into specialised reproductive and sterile castes**",
          [
              "Solitary living where each individual builds its own nest",
              "Animals fighting each other to the death daily",
              "A flock of birds flying north for winter",
          ],
          "Eusociality requires overlapping adult generations, cooperative nursery care, and reproductive division of labour (queens, workers, soldiers).",
          "Reproductive and sterile castes with cooperative brood care."),
        T("In a termite mound, what are the distinct functional tasks performed by the **soldier caste** versus the **worker caste**?",
          "**Soldiers** have enlarged sclerotized heads and mandibles to defend the mound against ants; **workers** forage for cellulose, build the mound, and tend eggs",
          ["Soldiers lay all the eggs; workers sleep all day", "Soldiers fly away to start colonies; workers sting predators", "Soldiers produce royal jelly"],
          "Morphological caste differentiation: sterile workers maintain infrastructure and nutrition; sterile soldiers provide mechanical or chemical defence.",
          "Soldiers defend; workers forage, build, and nurse."),
        T("Why do sterile worker honeybees sacrifice their lives defending the hive against intruders?",
          "Because worker bees are haplodiploid sisters sharing 75% of their genes with each other, maximizing their **inclusive fitness** by helping the queen reproduce",
          ["Because sterile worker bees cannot feel any physical pain", "Because the queen forces them with physical pheromonal whips daily", "Because sterile worker bees have no central nervous brains"],
          "Haplodiploidy creates a 0.75 sister-sister coefficient of relatedness ($r$), exceeding the 0.50 mother-offspring value, driving altruistic colony defence.",
          "Haplodiploid kin selection and inclusive fitness."),
    ]
    return finish(seed, 45, S45, pick(seed, v), "concept_explanation", ["eusociality_definition_castes", "termite_caste_division_of_labour"])


# --------------------------------------------------------------------------- Builders 46-50
def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **primary ecological succession**?",
          "The sequential colonization and development of an ecological community on a newly exposed, completely sterile abiotic surface where **no soil or previous life exists**",
          [
              "Regrowth of a forest after a mild veldfire",
              "Weeds growing in an abandoned agricultural cornfield",
              "Cutting down all trees in a plantation",
          ],
          "Primary succession begins on completely lifeless, bare mineral substrates (e.g. bare volcanic lava, retreating glacier till, newly formed sand dunes).",
          "Succession starting on bare rock without soil."),
        T("Which hardy organisms act as the **pioneer species** in primary succession on bare granite rock?",
          "**Lichens** (symbiotic fungi and algae) and pioneer mosses",
          ["Tall yellowwood canopy trees (*Podocarpus*)", "Bushveld acacia trees", "Large grazing antelope"],
          "Lichens tolerate extreme desiccation, secrete carbonic/chelating organic acids that weather rock into primitive mineral soil, and trap windblown dust.",
          "Lichens and mosses are pioneer species on bare rock."),
        T("What is the ultimate, stable, self-perpetuating ecological community achieved at the end of ecological succession called?",
          "The **climax community** (e.g. indigenous Knysna Afrotemperate climax forest)",
          ["The pioneer lichen community", "The primary bare-rock sere", "The intermediate woody shrub stage"],
          "The climax community represents the resilient, mature, steady-state equilibrium dictated by regional climate and geology.",
          "The climax community is the stable endpoint."),
    ]
    return finish(seed, 46, S46, pick(seed, v), "concept_explanation", ["primary_succession_definition", "pioneer_species_lichens_role"])


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **secondary ecological succession**?",
          "The recolonization and ecological recovery of a community following a major disturbance (e.g. veldfire, abandoned farmland) where **pre-existing soil and seed banks remain intact**",
          [
              "The first colonization of cooled volcanic lava in the ocean",
              "The growth of lichens on bare granite mountaintops",
              "A planet where life has never existed",
          ],
          "Secondary succession builds on pre-existing organically rich soil and underground propagules/rhizomes following disturbance.",
          "Succession where soil and seed banks already exist."),
        T("Why does **secondary succession** proceed significantly **faster** than primary succession?",
          "Because fertile soil is already present, organic nutrients are available, and viable seeds/rhizomes already exist in the soil seed bank",
          ["Because plants walk into the area from other countries", "Because the sun shines twice as bright after a fire", "Because animals do not eat any plants"],
          "Soil formation from bare rock takes centuries in primary succession; pre-existing pedological substrate accelerates secondary recovery.",
          "Pre-existing soil and seed bank accelerate recovery."),
        T("In the South African Fynbos biome, how does periodic **wildfire** (every 10 to 15 years) drive secondary succession?",
          "Heat and smoke stimulate serotinous cone opening and chemical smoke-responsive germination in underground seed banks, regenerating the community",
          ["Fire destroys all indigenous fynbos plant species permanently", "Fire turns dry fynbos shrubland into a tropical rainforest", "Fire melts surface quartz sand into volcanic basalt lava"],
          "Pyrophytic fynbos taxa rely on smoke chemicals (karrikins) and heat shock to trigger synchronized post-fire germination.",
          "Smoke and heat trigger seed germination in fynbos."),
    ]
    return finish(seed, 47, S47, pick(seed, v), "concept_explanation", ["secondary_succession_definition", "soil_presence_speed_advantage"])


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("As ecological succession progresses from early pioneer stages to a mature climax forest, what general ecological trends occur?",
          "**Soil depth increases**, soil organic matter increases, total biomass increases, and species diversity/structural complexity increase",
          [
              "Soil depth decreases until rock is exposed",
              "Species diversity drops to zero",
              "Total community biomass drops to absolute zero",
          ],
          "Successional pedogenesis enriches soil humic content, supporting taller canopy stratification and higher biodiversity.",
          "Soil depth, organic matter, biomass, and diversity increase."),
        T("What happens to total **community primary productivity ($P$)** relative to total **respiration ($R$)** as succession reaches the climax equilibrium?",
          "The ratio of production to respiration approaches unity ($P/R \\approx 1$), meaning gross primary production equals total ecosystem respiration",
          ["P/R approaches 1000", "Production drops to zero while respiration increases infinitely", "There is no cellular respiration in climax forests"],
          "Mature climax ecosystems channel nearly all gross photosynthate into maintaining existing biomass respiration, stabilizing net growth.",
          "P/R ratio approaches 1 in climax communities."),
        T("Which species in early succession prepare the habitat for subsequent larger shrubs and trees by adding nitrogen and organic humus to the soil?",
          "**Pioneer plants and nitrogen-fixing legumes** (facilitation model of succession)",
          ["Apex carnivore lions", "Deep-sea baleen whales", "Ectoparasitic blood-feeding ticks"],
          "Facilitation: pioneer autotrophs weather rock, deposit detritus, and fix nitrogen, making soil hospitable for later seral species.",
          "Pioneers facilitate subsequent species by enriching soil."),
    ]
    return finish(seed, 48, S48, pick(seed, v), "concept_explanation", ["succession_ecological_trends", "production_respiration_climax_ratio"])


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which major historical technological milestones triggered the dramatic **exponential surge** in the global human population?",
          "The **Agricultural Revolution** (reliable food surplus) followed by the **Industrial and Medical Revolutions** (sanitation, vaccines, antibiotics, plummeting infant mortality)",
          [
              "Humans learning to live underwater in submarines",
              "A total ban on all human medicine",
              "Humans stopping reproduction completely",
          ],
          "Medical advances and public sanitation decoupled death rates from historical Malthusian ceilings, driving explosive exponential growth.",
          "Agricultural, industrial, and medical revolutions lowered death rates."),
        T("Why did human population growth accelerate so rapidly in the 20th century despite birth rates gradually declining in many regions?",
          "Mortality rates (especially infant and child mortality) plummeted dramatically and life expectancy doubled, creating a massive demographic gap where births far exceeded deaths",
          ["Humans began having 50 babies per litter", "Gravity stopped working on humans", "Human gestation shortened to 2 weeks"],
          "Demographic transition lag: mortality plunged worldwide before cultural and educational shifts lowered birth rates.",
          "Plummeting mortality created a massive gap over birth rates."),
        T("What is the **demographic transition model** in human population ecology?",
          "A model describing the historical shift from high birth and death rates (pre-industrial) to low birth and death rates (modern developed society)",
          ["A model predicting that all humans will merge into synthetic robots", "A geological calculation of how much gold remains in Earth's crust", "A strict international law forbidding human cross-border migration"],
          "The 4-stage demographic transition traces societal modernization from high demographic turnover to stable low-turnover equilibria.",
          "Transition from high birth/death rates to low birth/death rates."),
    ]
    return finish(seed, 49, S49, pick(seed, v), "concept_explanation", ["human_exponential_growth_milestones", "demographic_transition_model_definition"])


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    ptype = pick(seed, ["expansive", "stable", "constrictive"])
    letters = pick_letters(r, ["pre", "rep", "post"])
    svg = population_pyramid_svg(letters, ptype, r)

    if ptype == "expansive":
        v = [
            T(f"The population structure shown has a very broad base at pointer **{letters['pre']}** tapering rapidly to a narrow apex at pointer **{letters['post']}**. What type of population pyramid is this, and what does it indicate?",
              "An **expansive (rapid growth) pyramid** typical of developing countries with high birth rates and high infant mortality",
              ["A constrictive pyramid typical of aging countries", "A stable stationary pyramid with zero growth", "An extinct population pyramid"],
              "A wide base reflecting high proportions of children (0-14 years) indicates rapid future population momentum.",
              "Broad base indicates rapid growth in developing nations.", svg, "Expansive rapid growth population pyramid"),
            T(f"In this developing country pyramid, which demographic age tier at pointer **{letters['pre']}** dominates the overall population structure?",
              "The **prereproductive cohort (children aged 0 to 14 years)**",
              ["The postreproductive cohort (seniors aged 65+)", "The retirement cohort aged 80+", "No age cohort exists"],
              "High natality produces a pyramid base heavily weighted toward young prereproductive juveniles.",
              "Dominated by prereproductive children.", svg, "Expansive rapid growth population pyramid"),
            T(f"What economic and healthcare challenges are faced by a nation exhibiting this broad-based pyramid (pointer **{letters['pre']}**)?",
              "A high **youth dependency ratio**, requiring massive investments in primary education, pediatric healthcare, immunizations, and future job creation",
              ["A shortage of primary schools", "Having too many retired grandmothers", "Zero need for schools or hospitals"],
              "High proportions of non-earning dependent youths require intense societal expenditure on schooling and pediatric medicine.",
              "High youth dependency ratio challenges education and health.", svg, "Expansive rapid growth population pyramid"),
        ]
    elif ptype == "constrictive":
        v = [
            T(f"The population pyramid shown has a noticeably **narrow base** at pointer **{letters['pre']}** and a bulging middle/top at pointers **{letters['rep']}** and **{letters['post']}**. What does this constrictive shape signify?",
              "A **contracting / declining population** with very low birth rates and an aging population typical of developed nations",
              ["A rapidly growing population with 10 babies per family", "An extinct population with zero females", "A population consisting entirely of infants"],
              "A constricted base reflects sub-replacement fertility rates (low birth rates) and rising median age.",
              "Narrow base indicates declining aging population.", svg, "Constrictive declining population pyramid"),
            T(f"What primary socio-economic challenge is faced by a country with an aging constrictive population (pointer **{letters['post']}**)?",
              "A high **elderly dependency ratio**, escalating geriatric healthcare costs, pension deficits, and a shrinking working-age labour force",
              ["A desperate shortage of primary school classrooms", "Too many newborn babies crying at night", "Having too many teenage workers"],
              "A shrinking tax base supporting ballooning retirement pensions and geriatric healthcare creates intense fiscal strain.",
              "High elderly dependency ratio and shrinking workforce.", svg, "Constrictive declining population pyramid"),
            T("Which of the following countries exhibits a classic **constrictive population pyramid** in the 21st century?",
              "**Japan, Italy, and Germany**",
              ["Kenya, Uganda, and Somalia", "Nigeria and Chad", "Afghanistan and Mali"],
              "Highly industrialized nations with low fertility rates below 1.5 births per woman exhibit inverted constrictive pyramids.",
              "Japan and Germany exhibit constrictive profiles.", svg, "Constrictive declining population pyramid"),
        ]
    else:  # stable
        v = [
            T(f"The population pyramid shown exhibits almost straight, vertical sides between pointers **{letters['pre']}** and **{letters['rep']}**, tapering only at old age. What demographic profile does this represent?",
              "A **stable / stationary population** with near-zero growth, where birth rates and death rates are in balanced equilibrium",
              ["A booming population with 8% annual growth", "A population crash following a meteor strike", "An empty habitat with zero citizens"],
              "Straight vertical sides indicate consistent cohort sizes from birth through adulthood, reflecting demographic replacement parity.",
              "Vertical sides indicate stable population with balanced rates.", svg, "Stable stationary population pyramid"),
            T("What is the **replacement fertility rate** required for a human population to achieve a stable stationary pyramid?",
              "Approximately **2.1 children per woman** (to replace both parents, with allowance for infant mortality)",
              ["5.0 children per woman", "0.5 children per woman", "10.0 children per woman"],
              "A total fertility rate (TFR) of 2.1 in developed nations ensures steady-state demographic replacement without growth or decline.",
              "Replacement fertility is approximately 2.1.", svg, "Stable stationary population pyramid"),
            T(f"In this stable population, how does the proportion of individuals in the **reproductive age tier (15-44 years)** at pointer **{letters['rep']}** compare to the prereproductive tier (pointer **{letters['pre']}**)?",
              "They are approximately equal in proportion, providing a balanced workforce and stable demographic succession",
              ["The reproductive tier is 100 times larger than children", "There are zero people in the reproductive tier", "Children outnumber adults by 10 to 1"],
              "Even distribution across prereproductive and reproductive cohorts preserves long-term demographic equilibrium.",
              "Approximately equal proportions between tiers.", svg, "Stable stationary population pyramid"),
        ]

    it = pick(seed, v)
    return finish(seed, 50, S50, it, "graph_data_analysis", ["population_pyramid_type_confusion", "dependency_ratio_demographic_error"])


BUILDERS_26_50 = {
    f"{i:02d}_{slug}": fn
    for i, (slug, fn) in enumerate(
        [
            (S26, builder_26), (S27, builder_27), (S28, builder_28), (S29, builder_29), (S30, builder_30),
            (S31, builder_31), (S32, builder_32), (S33, builder_33), (S34, builder_34), (S35, builder_35),
            (S36, builder_36), (S37, builder_37), (S38, builder_38), (S39, builder_39), (S40, builder_40),
            (S41, builder_41), (S42, builder_42), (S43, builder_43), (S44, builder_44), (S45, builder_45),
            (S46, builder_46), (S47, builder_47), (S48, builder_48), (S49, builder_49), (S50, builder_50),
        ],
        26,
    )
}

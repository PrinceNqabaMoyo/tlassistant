"""Grade 11 Life Sciences: Population Ecology Subskills 01-25.

Discrete semantic subskill builders 01 to 25 covering population parameters,
demographic equations, direct/indirect census techniques, quadrat sampling math,
Lincoln-Petersen mark-recapture estimation and assumptions, geometric (J-shaped) growth,
environmental resistance (density-dependent vs independent), and logistic (S-shaped) growth.
Complies with diagram doctrine and CAPS 6-pillar contract.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls11_population_ecology_common import (
    T,
    finish,
    j_shaped_growth_svg,
    num_wrong,
    pick,
    pick_letters,
    quadrat_grid_svg,
    s_shaped_growth_svg,
)

S01 = "population_parameters_natality_mortality_immigration_emigration"
S02 = "population_growth_equation_net_increase_or_decrease_calculation"
S03 = "direct_counting_techniques_aerial_census_and_canopy_photography"
S04 = "indirect_sampling_techniques_faecal_pellets_nests_and_tracks"
S05 = "quadrat_sampling_method_density_calculation_per_square_metre"
S06 = "quadrat_sampling_method_total_habitat_population_extrapolation"
S07 = "mark_recapture_lincoln_petersen_formula_population_calculation"
S08 = "mark_recapture_assumption_closed_population_no_births_deaths"
S09 = "mark_recapture_assumption_tag_retention_and_no_harm_to_animal"
S10 = "mark_recapture_assumption_random_mixing_and_equal_catchability"
S11 = "mark_recapture_experimental_error_sources_trap_shyness_and_loss"
S12 = "mark_recapture_investigation_design_repeat_sampling_reliability"
S13 = "geometric_j_shaped_growth_curve_lag_and_exponential_phases"
S14 = "exponential_growth_conditions_unlimited_resources_no_resistance"
S15 = "population_crash_die_off_overshooting_environmental_carrying_capacity"
S16 = "r_selected_opportunistic_species_life_history_traits_and_boom_bust"
S17 = "density_independent_environmental_resistance_drought_floods_fires"
S18 = "density_dependent_environmental_resistance_disease_starvation_waste"
S19 = "logistic_s_shaped_growth_curve_lag_accelerating_decelerating_phases"
S20 = "carrying_capacity_k_definition_and_dynamic_equilibrium_fluctuations"
S21 = "k_selected_equilibrium_species_life_history_traits_parental_care"
S22 = "logistic_curve_asymptote_environmental_resistance_equilibrium"
S23 = "stable_versus_unstable_populations_around_carrying_capacity"
S24 = "culling_and_wildlife_management_interventions_at_carrying_capacity"
S25 = "population_growth_graph_data_interpretation_and_phase_identification"


# --------------------------------------------------------------------------- Builders 01-05
def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which two demographic parameters increase the total size of a biological population?",
          "**Natality (births)** and **Immigration (individuals entering the population)**",
          [
              "Mortality and Emigration",
              "Natality and Mortality",
              "Immigration and Emigration",
          ],
          "Natality adds new individuals via reproduction while immigration introduces newcomers from other areas.",
          "Natality and immigration increase population size."),
        T("What is the ecological definition of **emigration** in population ecology?",
          "The one-way outward movement of individuals departing their natal population to settle in another habitat",
          [
              "The arrival of new individuals from an outside area",
              "The number of offspring born per thousand individuals per year",
              "The death rate caused by severe winter disease",
          ],
          "Emigration subtracts individuals as they permanently depart the population boundary.",
          "Permanent outward migration from a population."),
        T("Under what demographic condition will a biological population remain perfectly **stable in size**?",
          "When $(Natality + Immigration) = (Mortality + Emigration)$",
          [
              "When natality is ten times higher than mortality",
              "When immigration is completely prevented while mortality reaches zero",
              "When all female individuals stop reproducing",
          ],
          "Zero population growth occurs when gains exactly balance losses.",
          "Gains equal losses: (N + I) = (M + E)."),
    ]
    return finish(seed, 1, S01, pick(seed, v), "concept_explanation", ["population_parameters_confusion", "emigration_vs_immigration_error"])


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    n = r.choice([120, 150, 180, 210, 240])
    m = r.choice([70, 85, 95, 110, 130])
    i = r.choice([25, 30, 40, 50])
    e = r.choice([15, 20, 35, 45])
    gains = n + i
    losses = m + e
    net = gains - losses
    fmt = lambda x: f"{int(x):+d} individuals" if x != 0 else "0 individuals (stable)"

    v = [
        T(f"An elephant population in Addo Elephant National Park recorded Natality = {n}, Mortality = {m}, Immigration = {i}, and Emigration = {e} over one year. What is the overall annual population change?",
          fmt(net),
          num_wrong(net, [n - m, gains + losses, -(gains - losses), net + 50, net - 40], fmt),
          f"Overall population change = (Natality + Immigration) - (Mortality + Emigration) = ({n} + {i}) - ({m} + {e}) = {gains} - {losses} = {net:+d} individuals.",
          "Calculate total gains (N+I) minus total losses (M+E)."),
        T(f"If a bontebok population on a private reserve had Natality = {n} and Immigration = {i}, while Mortality = {m} and Emigration = {e}, did the population increase or decrease?",
          f"{'Increased' if net > 0 else 'Decreased'} by {abs(net)} individuals",
          [
              f"{'Decreased' if net > 0 else 'Increased'} by {abs(net)} individuals",
              f"Remained exactly unchanged at 0 net difference",
              f"Increased by {gains + losses} individuals",
          ],
          f"Since gains ({gains}) {'exceed' if net > 0 else 'are less than'} losses ({losses}), the population {'grew' if net > 0 else 'declined'} by {abs(net)} individuals.",
          "Compare total additions against total subtractions."),
        T(f"In a closed nature reserve where Immigration = 0 and Emigration = 0, {n} births occurred and {m} deaths occurred. What was the overall population growth?",
          fmt(n - m),
          num_wrong(n - m, [n + m, -(n - m), n * 2, m], fmt),
          f"In a closed population, overall change = Natality - Mortality = {n} - {m} = {n - m:+d} individuals.",
          "In closed populations, overall change = Natality - Mortality."),
    ]
    return finish(seed, 2, S02, pick(seed, v), "mathematical_calculation", ["growth_equation_addition_error", "net_population_sign_inversion"])


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which ecological counting technique involves counting every single individual directly in a defined habitat?",
          "**Direct census / Total count** (such as aerial helicopter counts or total photography)",
          [
              "Mark-recapture estimation",
              "Faecal pellet counting",
              "Quadrat sample extrapolation",
          ],
          "A direct census physically tallies 100% of visible organisms across the target area.",
          "Direct census physically counts all individuals."),
        T("Under which biological circumstance is a **direct aerial census** most appropriate and reliable?",
          "Large, slow-moving animals living in open savannas or plains (e.g. African elephants, zebras, white rhinos)",
          [
              "Nocturnal field mice living in dense underground burrows",
              "Microscopic zooplankton living in deep ocean waters",
              "Earthworms distributed throughout agricultural topsoil",
          ],
          "Direct aerial counts require high visibility, large body size, and open canopy vegetation.",
          "Large conspicuous animals in open terrain."),
        T("What is a major practical drawback of conducting a full direct census for wildlife management?",
          "It is extremely expensive, labor-intensive, logistically challenging, and prone to undercounting hidden animals in thick vegetation",
          [
              "It always kills all the wild animals being counted",
              "It requires all wild animals to be kept in glass cages",
              "It is strictly forbidden by nature conservation laws",
          ],
          "High financial cost and visibility limitations make total counts impractical for most species.",
          "High cost and logistically demanding."),
    ]
    return finish(seed, 3, S03, pick(seed, v), "concept_explanation", ["direct_vs_indirect_census_error", "aerial_census_applicability_error"])


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which of the following is classified as an **indirect counting technique** to estimate animal abundance?",
          "Counting **dung piles / faecal pellets**, spoor (footprints), nests, or calls along transect lines",
          [
              "Shooting every animal and weighing them",
              "Capturing every single individual with a helicopter net",
              "Visually tallying all lions in an open enclosure",
          ],
          "Indirect techniques measure signs, artefacts, or acoustic calls left by organisms rather than seeing the animals directly.",
          "Counting spoor, dung, or nests is indirect."),
        T("Why do wildlife biologists monitoring secretive, nocturnal leopards in the Kruger National Park rely heavily on **camera traps** and **scat analysis**?",
          "Leopards are solitary, camouflaged, and elusive nocturnal carnivores that cannot be accurately censused by direct visual observation",
          [
              "Leopards only live in aquatic lakes",
              "Leopards have no footprints or droppings",
              "Direct counts are strictly prohibited for felines",
          ],
          "Crypsis, nocturnal activity, and dense vegetation necessitate non-invasive indirect sampling.",
          "Cryptic nocturnal species require indirect detection."),
        T("What scientific variable must be known to convert the number of faecal pellet groups counted along a transect into an animal population estimate?",
          "The daily defecation rate (number of dung droppings produced per animal per day) and the dung decay/decomposition rate",
          [
              "The body mass of the dominant lion pride leader",
              "The exact age in years of the nearest baobab tree",
              "The atmospheric nitrogen percentage in the air",
          ],
          "Defecation rate and decay rate allow mathematical conversion of pellet count into standing population size.",
          "Daily defecation rate and dung decay rate."),
    ]
    return finish(seed, 4, S04, pick(seed, v), "concept_explanation", ["indirect_sign_sampling_error", "defecation_rate_conversion_misunderstanding"])


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["quadrat", "total_area"])
    svg = quadrat_grid_svg(letters, r)
    quadrat_area = 1.0  # 1 m2
    counts = r.choice([[4, 6, 5], [3, 5, 4], [6, 7, 5], [2, 4, 3]])
    total_found = sum(counts)
    num_quadrats = len(counts)
    mean_density = total_found / (num_quadrats * quadrat_area)
    fmt = lambda x: f"{x:.1f} plants/m²".replace(".", ",")

    v = [
        T(f"In the ecological survey area, three {int(quadrat_area)} m² quadrats (pointer **{letters['quadrat']}**) contained {counts[0]}, {counts[1]}, and {counts[2]} rooibos shrubs (*Aspalathus linearis*). What is the mean **population density** per square metre?",
          fmt(mean_density),
          num_wrong(mean_density, [float(total_found), mean_density * 2, mean_density / 2, float(counts[0])], fmt),
          f"Mean density = Total organisms / Total sampled area = ({counts[0]} + {counts[1]} + {counts[2]}) / ({num_quadrats} x {int(quadrat_area)}) = {total_found} / {num_quadrats} = {mean_density:.1f} plants/m².",
          "Divide total counted plants by the total sampled quadrat area.", svg, "Quadrat sampling grid diagram"),
        T(f"Why must the sample quadrats (pointer **{letters['quadrat']}**) be placed completely at **random** (e.g. using random coordinate generators) across the habitat?",
          "To eliminate investigator sampling bias and ensure every patch of habitat has an equal chance of being selected",
          ["To ensure only the densest patches of flowers are counted", "To avoid walking in muddy soil", "To make sure no plants are stepped on"],
          "Random sampling avoids subjective bias and satisfies the mathematical requirement of representative sampling.",
          "Random placement eliminates investigator bias.", svg, "Quadrat sampling grid diagram"),
        T(f"For which ecological organisms is the **quadrat sampling method** most suitable and accurate?",
          "**Sessile, immobile, or slow-moving organisms** (such as plants, lichens, barnacles, or limpets)",
          ["Fast-flying nocturnal birds and bats", "Migratory wildebeest herds across savannas", "Deep-swimming predatory ocean sharks"],
          "Quadrats require organisms to remain stationary inside the frame during counting.",
          "Stationary or slow-moving organisms.", svg, "Quadrat sampling grid diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 5, S05, it, "graph_data_analysis", ["quadrat_density_calculation_error", "quadrat_suitability_error"])


# --------------------------------------------------------------------------- Builders 06-10
def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["quadrat", "total_area"])
    svg = quadrat_grid_svg(letters, r)
    total_area = r.choice([200, 300, 400, 500])
    quadrat_area = 1.0
    num_q = 5
    counts = r.choice([[3, 5, 4, 6, 2], [4, 4, 5, 3, 4], [2, 3, 2, 4, 4]])
    tot_counted = sum(counts)
    density = tot_counted / (num_q * quadrat_area)
    est_total = int(round(density * total_area))
    fmt = lambda x: f"{int(x)} individuals"

    v = [
        T(f"Ecologists sampled a grassland habitat of total area {total_area} m² (pointer **{letters['total_area']}**). Five 1 m² quadrats yielded a total of {tot_counted} protea seedlings. What is the estimated total protea population across the entire {total_area} m² habitat?",
          fmt(est_total),
          num_wrong(est_total, [tot_counted * num_q, int(density * 100), est_total + 120, est_total - 80], fmt),
          f"Mean density = {tot_counted} / 5 = {density:.1f} plants/m². Estimated total population = Mean density x Total habitat area = {density:.1f} x {total_area} = {est_total} protea seedlings.",
          "Multiply mean density per m² by total habitat area.", svg, "Quadrat total habitat extrapolation diagram"),
        T(f"How can researchers improve the statistical **reliability** of this quadrat population estimate?",
          "By increasing the number of sample quadrats thrown (e.g. from 5 to 30 quadrats) and averaging the results",
          ["By only sampling the corner of the field", "By counting each seedling three times in one quadrat", "By throwing the quadrat where flowers look prettiest"],
          "Larger sample sizes reduce sampling variance and approach the true population mean.",
          "Increase sample size and repeat counts.", svg, "Quadrat total habitat extrapolation diagram"),
        T(f"If the protea plants are heavily **clumped (clustered)** around rocky crevices rather than randomly dispersed, what problem arises in quadrat extrapolation?",
          "The estimate will have high variance and may severely overestimate or underestimate total numbers depending on where quadrats fall",
          ["Plants will spontaneously transform into mobile animals", "The surface area of the wooden quadrat will shrink", "Dung beetles will consume the plastic quadrats"],
          "Clumped spatial dispersion requires stratified or systematic sampling to prevent severe unrepresentative skewing.",
          "Clumped dispersion causes high sampling error.", svg, "Quadrat total habitat extrapolation diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 6, S06, it, "graph_data_analysis", ["quadrat_extrapolation_error", "sample_size_reliability_rule"])


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    m = r.choice([40, 50, 60, 80])
    s = r.choice([30, 45, 50, 60])
    rec = r.choice([5, 6, 8, 10, 12])
    p = int(round((m * s) / rec))
    fmt = lambda x: f"{int(x)} individuals"

    v = [
        T(f"In a study of geometric tortoises (*Psammobates geometricus*) in the Elandsberg Nature Reserve, biologists captured, marked, and released {m} tortoises ($M$). Two weeks later, a second sample of {s} tortoises ($C$) was captured, of which {rec} bore marks ($R$). Calculate the estimated population size ($P$).",
          fmt(p),
          num_wrong(p, [m * rec, s * rec, (m * rec) // s, p + 50, p - 40], fmt),
          f"Lincoln-Petersen formula: $P = \\frac{{M \\times C}}{{R}} = \\frac{{{m} \\times {s}}}{{{rec}}} = \\frac{{{m * s}}}{{{rec}}} = {p}$ tortoises.",
          "Use the formula: P = (M x C) / R."),
        T(f"In the Lincoln-Petersen index formula $P = \\frac{{M \\times C}}{{R}}$, what does variable **$R$** represent?",
          "The number of **previously marked individuals recaptured** in the second sample",
          ["The total population size of the reserve", "The number of animals born between samples", "The total number of animals in the first sample"],
          "$R$ is the recaptured marked subset found within the second catch $C$.",
          "R is marked recaptures in the second sample."),
        T(f"If the second sample of {s} animals contains ZERO marked individuals ($R = 0$), why can the Lincoln-Petersen formula not be evaluated?",
          "Division by zero is mathematically undefined, indicating that the sample size was too small or marked animals did not mix randomly",
          ["Because the population size must be zero in that habitat", "Because all animals have died", "Because the reserve has no borders"],
          "Zero marked recaptures makes the Lincoln index quotient indeterminate; a larger second catch is mandatory.",
          "Division by zero is undefined."),
    ]
    return finish(seed, 7, S07, pick(seed, v), "mathematical_calculation", ["lincoln_index_formula_inversion", "variable_r_misidentification"])


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why must the time interval between the first marking sample ($M$) and the second recapture sample ($C$) be relatively **short** in a mark-recapture study?",
          "To satisfy the assumption of a **closed population**, ensuring negligible births, deaths, immigration, or emigration occur between samples",
          [
              "To prevent the animals from getting tired",
              "Because ecologists run out of funding after 3 days",
              "To ensure all marked animals leave the reserve",
          ],
          "The Lincoln-Petersen model assumes zero demographic turnover (closed population) during the investigation window.",
          "Short interval ensures a closed population."),
        T("If a significant number of young are **born** into the population between the first marking and second recapture, how will this affect the estimated population size ($P$)?",
          "It will dilute the proportion of marked animals in the second sample, causing the calculated population ($P$) to be an **overestimate**",
          ["It will cause the calculated population to be an underestimate", "It has zero effect on the calculation", "It causes P to equal zero"],
          "New unmarked births reduce the ratio $R/C$, inflating the denominator-divided product $(M \\times C)/R$.",
          "Births dilute marked ratio, causing overestimation."),
        T("What assumption regarding population boundaries must hold true for the Lincoln-Petersen estimate to remain scientifically valid?",
          "There must be **no immigration or emigration**; the population boundaries must be closed or geographically contained",
          ["The population must live in a glass terrarium", "Animals must migrate across international borders daily", "The habitat must have zero food"],
          "Open migration violates demographic closure, biasing the ratio of marked to unmarked individuals.",
          "No immigration or emigration during sampling."),
    ]
    return finish(seed, 8, S08, pick(seed, v), "concept_explanation", ["closed_population_assumption_error", "birth_dilution_overestimate_error"])


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What critical physical assumption must be met regarding the **marking method** (e.g. non-toxic paint, ear tags, rings) used on captured animals?",
          "The mark must not harm the animal, must not alter its behaviour, and must not increase its vulnerability to predators",
          [
              "The mark must be bright fluorescent pink so predators can easily kill marked animals",
              "The mark must be heavy enough to slow the animal down",
              "The mark must be easily washed off by light rain",
          ],
          "Marks must be biologically inert and cryptic to predators so survival probability remains identical for marked and unmarked individuals.",
          "Mark must not harm animal or increase predation risk."),
        T("If the tags placed on fish during a mark-recapture study easily **fall off or are shed** before the second sample, what will happen to the calculated population size ($P$)?",
          "Fewer marked fish will be detected ($R$ decreases), causing the formula $P = (M \\times C)/R$ to severely **overestimate** the true population",
          ["The calculated population will underestimate the true number", "The population size will drop to zero", "The calculation is unaffected"],
          "Loss of marks reduces $R$ in the denominator, artificially inflating the estimated population quotient.",
          "Tag loss lowers R, causing severe overestimation."),
        T("Why must researchers use waterproof, non-toxic, indelible markers rather than toxic chemical paints when tagging small frogs or toads?",
          "Amphibian skin is highly permeable to toxins and gases; toxic paint would poison the frogs or impair cutaneous respiration, causing selective mortality",
          ["Because toxic marking paint smells too sweet to predatory flies", "Because captured frogs will swallow the wooden paintbrush", "Because waterproof marking paint converts into frog food"],
          "Permeable amphibian skin absorbs toxins readily; selective death of marked individuals violates equal survival assumptions.",
          "Permeable skin absorbs toxins, killing marked animals."),
    ]
    return finish(seed, 9, S09, pick(seed, v), "concept_explanation", ["tag_loss_overestimate_confusion", "non_toxic_marking_necessity"])


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why must marked animals be allowed **sufficient time** to disperse before the second recapture sample is taken?",
          "To ensure marked individuals mix randomly and homogeneously throughout the entire resident population",
          [
              "To allow marked animals to migrate out of South Africa",
              "To give predators time to consume all marked animals",
              "To let marked animals sleep for three months",
          ],
          "Random mixing ensures every individual in the habitat has an equal catchability probability in sample two.",
          "Allows marked individuals to mix randomly."),
        T("What is the consequence if the second sample is taken immediately from the exact same release spot before animals disperse?",
          "Marked animals will be clustered together, resulting in an artificially high recapture count ($R$) and a severe **underestimate** of the population",
          ["It will cause a massive overestimate", "It will have zero mathematical effect", "It will turn the animals into a new species"],
          "Clustered sampling inflates $R$, deflating $(M \\times C)/R$ into an unrepresentative underestimate.",
          "Clustered recapture inflates R, causing underestimation."),
        T("What assumption does the Lincoln-Petersen index make regarding an animal's probability of being captured in the second sample?",
          "All individuals (marked and unmarked) must have an **equal chance of being caught** (equal catchability)",
          ["Marked animals must be 10 times easier to catch than unmarked animals", "Older animals must always jump into traps first", "Only male animals can be caught"],
          "Heterogeneous catchability invalidates the core proportionality assumption $R/C = M/P$.",
          "Equal catchability for all individuals."),
    ]
    return finish(seed, 10, S10, pick(seed, v), "concept_explanation", ["random_mixing_necessity", "equal_catchability_assumption"])


# --------------------------------------------------------------------------- Builders 11-15
def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What behavioral phenomenon occurs when animals become **'trap-shy'** after their initial capture and marking experience?",
          "Marked animals actively avoid traps in the second sample, resulting in fewer recaptures ($R$) and an **overestimate** of population size",
          [
              "Marked animals break the traps with their teeth",
              "Marked animals love the traps and return repeatedly",
              "Marked animals become completely invisible to cameras",
          ],
          "Learned trap avoidance depresses $R$ in the denominator, inflating the estimated population size $P$.",
          "Trap-shyness lowers recaptures, causing overestimation."),
        T("Conversely, what happens if animals become **'trap-happy'** (attracted to bait food inside traps)?",
          "Marked animals deliberately enter traps for free food, causing an artificially high recapture count ($R$) and an **underestimate** of population size",
          ["The calculated population size increases by 1000%", "The traps explode from overcrowding", "Animals forget where they live"],
          "Trap addiction inflates $R$, leading to mathematical underestimation of total population abundance.",
          "Trap-happy animals inflate R, causing underestimation."),
        T("How can ecologists test whether a mark-recapture estimate is suffering from trap-shyness or trap-happiness?",
          "By employing a different capture methodology for the second sample (e.g. using visual spotlight surveys instead of baited box traps)",
          ["By feeding captured animals twice as much sweet bait", "By shouting loudly at the baited traps every morning", "By painting the surrounding forest vegetation bright yellow"],
          "Decoupling the capture gear eliminates learned behavioural trap conditioning.",
          "Alternative capture method avoids trap conditioning."),
    ]
    return finish(seed, 11, S11, pick(seed, v), "concept_explanation", ["trap_shyness_overestimate_error", "trap_happy_underestimate_error"])


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("To ensure high statistical **reliability** in a mark-recapture investigation, what design practice should researchers follow?",
          "Repeat the sampling procedure multiple times, calculate population estimates for each replication, and determine the mean average",
          ["Take only one sample of two animals and stop", "Throw away data that does not match expectations", "Only sample on sunny Mondays"],
          "Replication reduces random error and establishes confidence intervals around the population mean.",
          "Repeat sampling and calculate the mean average."),
        T("Which of the following would be an example of a controlled variable that must be kept constant between the two sampling sessions?",
          "The sampling effort (same number of traps, same trap type, and same duration of trapping time)",
          ["The exact number of animals caught in each trap", "The air temperature fluctuating from summer to winter", "The species of animal being sampled"],
          "Standardized trapping effort and trap density preserve equal catchability parameters across sessions.",
          "Standardized trapping effort and duration."),
        T("What is the primary ethical guideline enforced in South African nature reserves when tagging indigenous fauna?",
          "Traps must be checked frequently (e.g. at dawn) to prevent starvation, dehydration, exposure, or predation of trapped animals",
          ["Trapped animals must be given protective human clothing", "Trapped animals must be kept in cages for 6 months", "Trapped animals must be fed processed fast food"],
          "Animal welfare protocols mandate humane capture intervals and minimal handling stress.",
          "Frequent trap monitoring prevents animal harm."),
    ]
    return finish(seed, 12, S12, pick(seed, v), "investigation_design", ["sampling_reliability_replication", "controlled_variables_in_sampling"])


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["lag", "exp", "peak", "crash"])
    svg = j_shaped_growth_svg(letters, r)
    v = [
        T(f"In the geometric growth curve, what physiological reason explains why population growth is relatively slow during the initial **lag phase** (pointer **{letters['lag']}**)?",
          "The initial breeding population is small, individuals must acclimatise to the new habitat, and finding reproductive mates takes time",
          ["All individuals are already dead", "Environmental resistance is at its maximum absolute level", "Carrying capacity has been reached"],
          "Few reproductive pairs generate few total offspring initially, despite high intrinsic rate of increase.",
          "Small initial breeding population acclimatising.", svg, "Geometric J-shaped growth curve"),
        T(f"During the **exponential growth phase** (pointer **{letters['exp']}**), why does population size skyrocket so rapidly?",
          "Natality massively exceeds mortality because environmental resources (food, space) are abundant and environmental resistance is minimal",
          ["The carrying capacity line pushes the animals upward", "Animals stop dying from old age", "Immigration from space occurs"],
          "Unconstrained geometric multiplication ($2 \\rightarrow 4 \\rightarrow 8 \\rightarrow 16$) yields explosive numerical surges.",
          "Natality massively exceeds mortality with abundant resources.", svg, "Geometric J-shaped growth curve"),
        T(f"What catastrophic event is depicted at pointer **{letters['crash']}** following the overshoot of the environmental carrying capacity?",
          "A **population crash / die-off** caused by severe resource depletion, starvation, accumulation of toxic wastes, or epidemic disease",
          ["Animals learning to fly away", "The creation of a new national park", "The population entering permanent multi-year hibernation"],
          "Severe overshoot exhausts limiting resources, causing mortality to drastically exceed natality in an ecological crash.",
          "Population crash due to resource depletion.", svg, "Geometric J-shaped growth curve"),
    ]
    it = pick(seed, v)
    return finish(seed, 13, S13, it, "graph_data_analysis", ["lag_phase_slow_growth_reason", "exponential_surge_mechanism"])


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["lag", "exp", "peak", "crash"])
    svg = j_shaped_growth_svg(letters, r)
    v = [
        T(f"Under what specific environmental conditions does a population exhibit **exponential (J-shaped) growth** as seen between pointers **{letters['lag']}** and **{letters['exp']}**?",
          "When resources (food, water, space) are essentially unlimited and there are no limiting predators, diseases, or environmental resistance",
          ["During severe prolonged multi-year droughts", "When the habitat has reached its maximum carrying capacity", "When population density is dangerously overcrowded"],
          "Exponential growth requires ideal, unconstrained environmental conditions with near-zero density-dependent friction.",
          "Unlimited resources and minimal environmental resistance.", svg, "Geometric J-shaped growth curve"),
        T("Why can geometric (J-shaped) exponential growth NEVER continue indefinitely in any natural ecosystem?",
          "All natural environments have finite limiting resources (food, space, nesting sites), which inevitably impose environmental resistance",
          ["Because animals get bored of reproducing", "Because gravity eventually stops animals from multiplying", "Because the sun stops shining"],
          "Thermodynamic and ecological limits prevent infinite expansion within finite spatial boundaries.",
          "Finite resources inevitably halt exponential growth.", svg, "Geometric J-shaped growth curve"),
        T("Which mathematical parameter represents the maximum intrinsic rate of natural increase under ideal, unhindered conditions?",
          "**Biotic potential ($r_{max}$)**", ["Carrying capacity ($K$)", "Environmental resistance", "Mortality index"],
          "Biotic potential is the maximum reproductive capacity of a population under optimal conditions without limiting factors.",
          "Biotic potential is r-max.", svg, "Geometric J-shaped growth curve"),
    ]
    it = pick(seed, v)
    return finish(seed, 14, S14, it, "graph_data_analysis", ["exponential_conditions_unlimited", "biotic_potential_definition"])


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["lag", "exp", "peak", "crash"])
    svg = j_shaped_growth_svg(letters, r)
    v = [
        T(f"At pointer **{letters['peak']}**, the population overshoots the carrying capacity ($K$). Why is this overshoot especially dangerous for the long-term habitat?",
          "Severe overgrazing or overconsumption damages the ecological resource base (e.g. soil erosion, pasture degradation), permanently lowering future carrying capacity",
          ["It causes the planet to stop rotating", "It makes all predators turn into herbivores", "It causes rain to turn into salt"],
          "Severe overshoots degrade primary productivity, reducing the subsequent carrying capacity ($K$) below its original level.",
          "Resource degradation lowers future carrying capacity.", svg, "Geometric J-shaped growth curve"),
        T(f"Which of the following real-world biological populations frequently exhibits a **J-shaped boom-and-bust cycle** culminating at pointer **{letters['crash']}**?",
          "**Locust swarms (*Locusta migratoria*)**, algal blooms in eutrophic dams, and bacterial cultures in closed flasks",
          ["African elephants in dense forests", "Whales in open oceans", "Century-old tortoises on oceanic islands"],
          "Opportunistic r-selected organisms multiply explosively until local resources collapse, causing sudden massive die-offs.",
          "Locust swarms and algal blooms exhibit boom-bust cycles.", svg, "Geometric J-shaped growth curve"),
        T(f"How does an exponential crash (pointer **{letters['crash']}**) differ fundamentally from the equilibrium plateau of an S-shaped curve?",
          "In a crash, population plummets drastically due to mortality far exceeding natality; in an equilibrium plateau, population fluctuates smoothly around carrying capacity ($K$)",
          ["In a crash, all vertebrate animals turn into green plants", "In an equilibrium plateau, no living animals are alive", "There is zero ecological difference between a crash and stable plateau"],
          "Crashes represent catastrophic collapse; plateaus represent balanced dynamic equilibrium ($N+I \\approx M+E$).",
          "Catastrophic collapse vs dynamic equilibrium.", svg, "Geometric J-shaped growth curve"),
    ]
    it = pick(seed, v)
    return finish(seed, 15, S15, it, "graph_data_analysis", ["overshoot_resource_damage_consequence", "boom_and_bust_species_examples"])


# --------------------------------------------------------------------------- Builders 16-20
def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which combination of life-history traits is characteristic of **r-selected (opportunistic) species**?",
          "Small body size, short lifespan, early sexual maturity, large numbers of small offspring, and minimal or no parental care",
          [
              "Large body size, long lifespan, late sexual maturity, single offspring, and intensive parental care",
              "Constant population size held precisely at carrying capacity K",
              "Inability to reproduce unless kept in captivity",
          ],
          "r-selected strategists prioritize rapid reproduction and high biotic potential to exploit temporary or disturbed habitats.",
          "Small size, many offspring, zero parental care."),
        T("Which of the following South African species is a classic example of an **r-selected strategist**?",
          "**Brown locusts (*Locustana pardalina*)** and houseflies",
          ["African bush elephant (*Loxodonta africana*)", "Black rhinoceros (*Diceros bicornis*)", "Chacma baboon (*Papio ursinus*)"],
          "Locusts reproduce en masse during episodic rains and suffer massive population crashes when food diminishes.",
          "Locusts and houseflies are r-strategists."),
        T("Why do r-selected populations experience dramatic 'boom-and-bust' population fluctuations rather than remaining stable at carrying capacity?",
          "Their reproductive strategy emphasizes rapid exponential growth whenever conditions permit, frequently overshooting environmental carrying capacity",
          ["Because r-selected species refuse to eat wild indigenous plants", "Because r-selected species have no functional reproductive organs", "Because r-selected individuals can only survive for 10 seconds"],
          "High reproductive rates without density-dependent feedback mechanisms precipitate severe boom-and-bust cycles.",
          "High reproductive rate causes boom-bust cycles."),
    ]
    return finish(seed, 16, S16, pick(seed, v), "concept_explanation", ["r_selected_traits_identification", "r_strategist_species_examples"])


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the defining characteristic of a **density-independent limiting factor** in population regulation?",
          "It exerts mortality on a fixed proportion of the population regardless of how crowded or sparse the population density happens to be",
          [
              "It only affects populations when they exceed carrying capacity",
              "It increases in severity as population density increases",
              "It is always caused by infectious microbial pathogens",
          ],
          "Density-independent factors (abiotic disasters) cull individuals without regard to population density.",
          "Affects population regardless of density."),
        T("Which of the following is classified as a **density-independent environmental resistance factor**?",
          "A catastrophic **veldfire**, severe regional drought, volcanic eruption, or sudden flash flood",
          ["Infectious tuberculosis transmission", "Intense competition for nesting cavities", "Accumulation of toxic metabolic waste"],
          "Abiotic weather extremes and natural disasters destroy organisms irrespective of population numbers.",
          "Veldfires, droughts, and floods are density-independent."),
        T("If a flash flood kills 40% of a dense mouse population on one bank and 40% of a sparse mouse population on the other bank, what type of factor was the flood?",
          "**Density-independent factor**, because the mortality rate (40%) was identical regardless of population density",
          ["Density-dependent biotic factor", "Biotic mutualistic symbiosis factor", "Intraspecific competitive exclusion limiting factor"],
          "Equal proportional mortality across varied densities defines density-independence.",
          "Equal percentage mortality confirms density-independence."),
    ]
    return finish(seed, 17, S17, pick(seed, v), "concept_explanation", ["density_independent_definition_error", "abiotic_limiting_factors_examples"])


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does a **density-dependent limiting factor** operate as population density increases in an ecosystem?",
          "Its limiting effect intensifies as population density rises, causing mortality to increase or birth rates to decline",
          [
              "Its limiting effect remains completely identical whether density is 1 or 1,000,000",
              "It stops operating whenever animals get hungry",
              "It causes animals to reproduce twice as fast",
          ],
          "Density-dependent factors exert negative feedback that dampens population growth as density climbs.",
          "Limiting impact increases with density."),
        T("Which of the following is a classic biological example of a **density-dependent environmental resistance factor**?",
          "**Infectious disease transmission**, parasitic infestation, competition for food, and increased predation pressure",
          ["A meteor impact hitting a grassland", "A severe frost freezing a lake", "A tsunami washing over a shoreline"],
          "Crowding facilitates pathogen transmission, increases resource competition, and attracts specialized predators.",
          "Disease, food competition, and predation are density-dependent."),
        T("Why does infectious disease (e.g. canine distemper in African wild dogs) spread far more rapidly and lethally in dense populations than in sparse populations?",
          "Higher density increases the frequency of physical contact and aerosol proximity between infected and susceptible individuals",
          ["Because bacteria refuse to infect animals that live alone", "Because dense populations have no immune systems", "Because cold weather only occurs in crowds"],
          "Higher encounter rates facilitate rapid horizontal transmission of contagious pathogens.",
          "Frequent contact in crowds accelerates pathogen transmission."),
    ]
    return finish(seed, 18, S18, pick(seed, v), "concept_explanation", ["density_dependent_mechanism_error", "biotic_limiting_factors_examples"])


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["lag", "accel", "decel", "plat"])
    svg = s_shaped_growth_svg(letters, r)
    v = [
        T(f"In the logistic growth curve, what causes the population to transition from the accelerating phase (pointer **{letters['accel']}**) into the **decelerating phase** (pointer **{letters['decel']}**)?",
          "Environmental resistance (competition for food, space, disease) begins to increase, slowing down the net rate of population growth",
          ["All male animals stop reproducing", "Carrying capacity drops to zero", "Natality instantly reaches zero"],
          "Accumulating density-dependent friction narrows the gap between natality and mortality.",
          "Environmental resistance slows growth rate.", svg, "Logistic S-shaped growth curve"),
        T(f"At pointer **{letters['plat']}**, the population reaches the **equilibrium (plateau) phase**. What is happening to birth and death rates in this phase?",
          "Natality plus immigration approximately equals mortality plus emigration ($(N+I) \\approx (M+E)$), resulting in a stable population fluctuating around carrying capacity ($K$)",
          ["Natality is 100 times higher than mortality", "Mortality is 100 times higher than natality", "No births or deaths occur at all"],
          "The population stabilizes around carrying capacity through dynamic balance between additions and removals.",
          "Natality and mortality balance around K.", svg, "Logistic S-shaped growth curve"),
        T(f"What is the mathematical name given to the sigmoidal population curve illustrated between pointers **{letters['lag']}** and **{letters['plat']}**?",
          "The **Logistic / S-shaped growth curve**",
          ["The Linear straight-line curve", "The J-shaped geometric curve", "The Hyperbolic decline curve"],
          "Sigmoidal growth reflecting density-dependent deceleration to carrying capacity is logistic growth.",
          "Logistic or S-shaped growth curve.", svg, "Logistic S-shaped growth curve"),
    ]
    it = pick(seed, v)
    return finish(seed, 19, S19, it, "graph_data_analysis", ["logistic_growth_phases_identification", "decelerating_phase_mechanism"])


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["lag", "accel", "decel", "plat"])
    svg = s_shaped_growth_svg(letters, r)
    v = [
        T("What is the ecological definition of the **carrying capacity ($K$)** of an ecosystem?",
          "The maximum population size of a species that a specific habitat can sustainably support indefinitely without degrading the environmental resource base",
          [
              "The absolute maximum number of animals that can be crammed into a cage",
              "The number of animals killed by hunters each year",
              "The total volume of drinking water on Earth",
          ],
          "Carrying capacity reflects the maximum sustainable density dictated by available limiting resources.",
          "Maximum sustainable population supported indefinitely.", svg, "Logistic S-shaped growth curve"),
        T(f"At the equilibrium plateau (pointer **{letters['plat']}**), why does the population not remain as a perfectly flat straight line?",
          "Natural populations exhibit dynamic fluctuations above and below carrying capacity due to seasonal rainfall changes, resource cycles, and predator responses",
          ["Because animals cannot count properly", "Because ecologists make mathematical calculation errors every week", "Because carrying capacity changes every 5 seconds"],
          "Seasonal environmental stochasticity causes mild cyclic oscillations around the long-term mean carrying capacity.",
          "Dynamic fluctuations around K due to seasonal changes.", svg, "Logistic S-shaped growth curve"),
        T("Can the carrying capacity ($K$) of an ecosystem ever change over time?",
          "Yes, carrying capacity fluctuates naturally with seasonal rainfall, drought, habitat degradation, or habitat expansion",
          ["No, carrying capacity is an unchangeable constant of physics", "No, carrying capacity is identical for all species on Earth", "Yes, but only if animals become carnivorous"],
          "Changes in limiting factors (such as rainfall or fire) elevate or depress the sustainable equilibrium threshold.",
          "Carrying capacity changes with resource availability.", svg, "Logistic S-shaped growth curve"),
    ]
    it = pick(seed, v)
    return finish(seed, 20, S20, it, "graph_data_analysis", ["carrying_capacity_definition_error", "dynamic_fluctuations_around_k"])


# --------------------------------------------------------------------------- Builders 21-25
def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which combination of life-history traits is characteristic of **K-selected (equilibrium) species**?",
          "Large body size, long lifespan, delayed sexual maturity, small litter size (1-2 offspring), and extensive parental care",
          [
              "Small body size, rapid boom-bust cycles, thousands of eggs, zero parental care",
              "Short lifespan of 3 days and immediate death after spawning",
              "Ability to reproduce exponentially without any food",
          ],
          "K-strategists invest heavily in competitive ability and offspring survival near carrying capacity.",
          "Large size, few young, intensive parental care."),
        T("Which of the following indigenous South African animals is a quintessential **K-selected strategist**?",
          "**African bush elephant (*Loxodonta africana*)** and black rhinoceros (*Diceros bicornis*)",
          ["Mopane moth caterpillar (*Gonimbrasia belina*)", "Cape mosquito (*Culex pipiens*)", "Brown locust (*Locustana pardalina*)"],
          "Elephants have 22-month gestations, single calves, decades of lifespan, and intense maternal investment.",
          "Elephants and rhinos are K-selected."),
        T("Why are K-selected species far more vulnerable to **extinction** caused by human poaching or habitat loss than r-selected species?",
          "Their low reproductive rate, long gestation periods, and delayed sexual maturity mean populations recover very slowly from adult mortality",
          ["Because K-selected animals lack circulating red blood cells", "Because K-selected terrestrial animals only live in water", "Because large K-selected herbivores refuse to eat grass"],
          "Slow demographic recruitment limits recovery capacity following severe population harvest.",
          "Slow reproduction hinders recovery from poaching."),
    ]
    return finish(seed, 21, S21, pick(seed, v), "concept_explanation", ["k_selected_traits_identification", "extinction_vulnerability_k_selected"])


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["lag", "accel", "decel", "plat"])
    svg = s_shaped_growth_svg(letters, r)
    v = [
        T(f"At the asymptote near pointer **{letters['plat']}**, how does **environmental resistance** balance against **biotic potential**?",
          "Environmental resistance equals biotic potential, stabilizing the population growth rate ($dN/dt \\approx 0$)",
          ["Biotic potential is 1000 times greater than environmental resistance", "Environmental resistance drops to zero", "Biotic potential turns into abiotic energy"],
          "The upper ceiling of logistic growth occurs where environmental friction exactly offsets intrinsic reproductive capacity.",
          "Environmental resistance balances biotic potential.", svg, "Logistic S-shaped growth curve"),
        T("What is the term for the collective sum of all limiting environmental factors that prevent a population from achieving its maximum biotic potential?",
          "**Environmental resistance**", ["Carrying capacity", "Biotic potential", "Demographic transition"],
          "Environmental resistance encompasses all density-dependent and density-independent checks on population expansion.",
          "Environmental resistance opposes biotic potential.", svg, "Logistic S-shaped growth curve"),
        T(f"If a prolonged drought permanently reduces available drinking water in a game reserve, what structural change will occur to the horizontal asymptote at pointer **{letters['plat']}**?",
          "The carrying capacity line ($K$) will shift **downward**, forcing the population to equilibrate at a lower sustainable density",
          ["The carrying capacity line will shift upward to infinity", "The curve will convert into a vertical line", "The carrying capacity will remain perfectly unchanged"],
          "Persistent resource depletion lowers the habitat's sustainable carrying capacity ceiling.",
          "Carrying capacity shifts downward.", svg, "Logistic S-shaped growth curve"),
    ]
    it = pick(seed, v)
    return finish(seed, 22, S22, it, "graph_data_analysis", ["environmental_resistance_definition", "carrying_capacity_shift_drought"])


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What distinguishes a **stable population** from an **unstable population** in ecological monitoring?",
          "A stable population fluctuates gently around its carrying capacity without degrading habitat; an unstable population exhibits violent overshoots and crashes that damage the environment",
          [
              "A stable population never has any births or deaths",
              "An unstable population lives only in zoological gardens",
              "A stable population grows exponentially forever",
          ],
          "Stable populations maintain negative feedback damping; unstable populations oscillate violently across damaged thresholds.",
          "Gentle fluctuations around K vs violent crashes."),
        T("What environmental symptom indicates that a fenced herbivore population (e.g. impala or kudu) has become **unstable** and exceeded carrying capacity?",
          "A distinct **browse line** on trees, widespread loss of perennial grasses, bush encroachment, and malnutrition in calves",
          ["The growth of more flowers across the whole reserve", "Rivers turning into drinking milk", "Lions becoming vegetarians"],
          "A visible browse line and vegetation destruction are hallmark signs of ungulate overpopulation.",
          "Browse line and habitat destruction indicate overpopulation."),
        T("How does fencing of private game reserves in South Africa contribute to population instability if ungulates are unmanaged?",
          "Fences block natural migration and dispersal, trapping animals inside a confined area where they cannot escape localized resource depletion",
          ["Boundary fences electrify the underground water table", "Boundary fences make large mammals stop drinking fresh water", "Boundary fences prevent the sun from shining on grass"],
          "Artificially closed boundaries prevent density-dependent emigration, driving localized overgrazing.",
          "Fences prevent natural migratory dispersal."),
    ]
    return finish(seed, 23, S23, pick(seed, v), "concept_explanation", ["stable_vs_unstable_population_error", "browse_line_indicator_significance"])


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why must wildlife managers sometimes employ **culling or translocation** for elephant populations in enclosed conservation areas?",
          "To prevent overabundant elephants from destroying woody canopy trees (e.g. baobabs, marulas) and causing biodiversity loss for other species",
          ["Because elephants produce poisonous oxygen", "To make room for domestic cattle farming", "Because elephants have no natural predators in Africa"],
          "Hyper-dense megaherbivores can transform woodland into shrubland, necessitating demographic intervention in fenced parks.",
          "Prevents tree destruction and biodiversity loss."),
        T("Which humane modern contraceptive intervention is widely utilized in South African reserves as an alternative to lethal elephant culling?",
          "**Immunocontraceptive vaccination** (e.g. Porcine Zona Pellucida / PZP vaccine) targeting breeding cows to block fertilization reversibly",
          ["Feeding male elephants sleeping pills", "Separating male and female elephants into separate provinces", "Injecting antibiotics into waterholes"],
          "PZP immunocontraception stimulates anti-sperm antibodies in cows, reversibly preventing fertilization without social disruption.",
          "Immunocontraception reversibly blocks fertilization."),
        T("What is the ecological objective of establishing **transfrontier conservation areas (Peace Parks)** across southern African borders?",
          "To restore historic wildlife migration corridors, allowing natural dispersion and reducing localized overpopulation pressures in fenced parks",
          ["To build massive shopping malls across international borders", "To capture all wild animals for travelling circuses", "To eliminate all shared rivers between countries"],
          "Ecological corridors reconnect fragmented habitats, re-establishing natural spatial dynamics and regional gene flow.",
          "Transfrontier corridors restore natural migration."),
    ]
    return finish(seed, 24, S24, pick(seed, v), "concept_explanation", ["elephant_management_interventions", "immunocontraception_mechanism_pzp"])


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["lag", "accel", "decel", "plat"])
    svg = s_shaped_growth_svg(letters, r)
    v = [
        T(f"An introduced herd of blesbok (*Damaliscus pygargus phillipsi*) in a nature reserve grew according to the curve shown. Identify the phase indicated at pointer **{letters['accel']}**.",
          "The **accelerating (exponential / geometric) growth phase**",
          ["The lag phase", "The equilibrium plateau phase", "The population extinction phase"],
          "Rapid upward inflection with accelerating positive second derivative represents the accelerating exponential phase.",
          "Accelerating exponential growth phase.", svg, "Population growth curve phase identification"),
        T(f"Identify the growth phase indicated at pointer **{letters['lag']}**.",
          "The **lag phase (establishment / acclimatisation phase)**",
          ["The accelerating phase", "The decelerating phase", "The carrying capacity ceiling"],
          "Initial slow population growth during establishment and mate location constitutes the lag phase.",
          "Lag phase of growth.", svg, "Population growth curve phase identification"),
        T(f"At which phase (indicated by pointer **{letters['decel']}**) does the rate of population growth begin to slow down due to increasing environmental resistance?",
          "The **decelerating growth phase**",
          ["The lag phase", "The accelerating phase", "The crash phase"],
          "Deceleration occurs as population density approaches carrying capacity and resistance factors mount.",
          "Decelerating growth phase.", svg, "Population growth curve phase identification"),
    ]
    it = pick(seed, v)
    return finish(seed, 25, S25, it, "graph_data_analysis", ["phase_identification_accuracy", "inflection_point_deceleration_reason"])


BUILDERS_01_25 = {
    f"{i:02d}_{slug}": fn
    for i, (slug, fn) in enumerate(
        [
            (S01, builder_01), (S02, builder_02), (S03, builder_03), (S04, builder_04), (S05, builder_05),
            (S06, builder_06), (S07, builder_07), (S08, builder_08), (S09, builder_09), (S10, builder_10),
            (S11, builder_11), (S12, builder_12), (S13, builder_13), (S14, builder_14), (S15, builder_15),
            (S16, builder_16), (S17, builder_17), (S18, builder_18), (S19, builder_19), (S20, builder_20),
            (S21, builder_21), (S22, builder_22), (S23, builder_23), (S24, builder_24), (S25, builder_25),
        ],
        1,
    )
}

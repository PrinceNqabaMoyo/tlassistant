"""Evolution by Natural Selection - Grade 12 Life Sciences Term 3
Archetypes 26 to 50:
26-30: Punctuated Equilibrium vs Phyletic Gradualism
31-38: Speciation and Allopatric Divergence
39-45: Mechanisms of Reproductive Isolation
46-50: Artificial Selection (Selective Breeding)

South African CAPS aligned. Zero synthetic shims.
"""

from __future__ import annotations
import random
from typing import Dict, Any, List, Callable

from app.utils.life_sciences.ls12_evolution_natural_selection_common import (
    T,
    pick,
    finish,
    allopatric_speciation_flowchart_svg,
    gradualism_vs_punctuated_equilibrium_svg,
    reproductive_isolation_mechanisms_svg,
    brassica_divergence_svg,
)


# ----------------------------------------------------------------------------
# 26. Punctuated Equilibrium: Definition and Proponents (Eldredge & Gould)
# ----------------------------------------------------------------------------
S26 = "26_punctuated_equilibrium_definition_and_proponents_eldridge_gould"


def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = gradualism_vs_punctuated_equilibrium_svg(r)
    v = [
        T("Which evolutionary model asserts that species experience long periods of evolutionary stability (stasis) interrupted by brief geological intervals of rapid speciation?",
          "**Punctuated equilibrium**, proposed by Niles Eldredge and Stephen Jay Gould in 1972",
          ["Phyletic gradualism, proposed by Charles Darwin in 1859",
           "The law of use and disuse, proposed by Jean-Baptiste Lamarck in 1809",
           "Catastrophism, proposing that living organisms cannot undergo any speciation"],
          "Punctuated equilibrium explains that established species remain largely unchanged for millions of years, with speciation concentrated in geologically rapid events.",
          "Niles Eldredge and Stephen Jay Gould formulated punctuated equilibrium in 1972.", spec),
        T("How did Niles Eldredge and Stephen Jay Gould define the concept of 'stasis' in the punctuated equilibrium model?",
          "A prolonged geological duration during which an established lineage exhibits **little or no net morphological change** in the fossil record",
          ["A state where all organisms in a population stop reproducing and become sterile",
           "A period where organisms mutate into different kingdoms within a single breeding season",
           "The complete cessation of cellular respiration across all living taxa"],
          "Stasis refers to evolutionary equilibrium where stabilizing selection and canalization maintain morphology unchanged across extensive sedimentary strata.",
          "Stasis describes prolonged periods of morphological stability with minimal directional change.", spec),
        T("Why did Eldredge and Gould develop the punctuated equilibrium hypothesis to challenge classical phyletic gradualism?",
          "Because the fossil record overwhelmingly reveals **abrupt appearances of new species followed by long spans of morphological stability**, rather than smooth gradational transitions",
          ["Because Charles Darwin explicitly recanted his natural selection theory before his death",
           "Because molecular genetics proved that organisms do not possess DNA or genes",
           "Because sedimentary rocks were proven to form instantaneously during a single calendar year"],
          "Eldredge and Gould argued that fossil stasis and sudden appearance of species are genuine evolutionary phenomena, not mere geological sampling artifacts.",
          "Punctuated equilibrium accounts for fossil stasis and the abrupt appearance of distinct species.", spec),
    ]
    return finish(seed, 26, S26, pick(seed, v), "concept_explanation", ["punctuated_equilibrium_definition", "eldridge_and_gould_model"])


# ----------------------------------------------------------------------------
# 27. Phyletic Gradualism vs Punctuated Equilibrium Comparison
# ----------------------------------------------------------------------------
S27 = "27_phyletic_gradualism_vs_punctuated_equilibrium_comparison"


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = gradualism_vs_punctuated_equilibrium_svg(r)
    v = [
        T("When comparing phyletic gradualism with punctuated equilibrium, what fundamental difference exists in their explanation of the **rate of evolutionary change**?",
          "Phyletic gradualism posits **slow, steady, continuous morphological change** over vast epochs, whereas punctuated equilibrium posits **long periods of stasis punctuated by rapid speciation bursts**",
          ["Gradualism occurs only in plants, while punctuated equilibrium occurs exclusively in mammals",
           "Gradualism relies on somatic chromosome duplication, while punctuated equilibrium requires Lamarckian use and disuse",
           "Gradualism states species never change, while punctuated equilibrium states species change every generation"],
          "Phyletic gradualism models continuous slow transformation; punctuated equilibrium models discontinuous evolutionary tempo with stability and rapid cladogenesis.",
          "Gradualism posits constant slow change; punctuated equilibrium posits stasis broken by rapid speciation.", spec),
        T("On an evolutionary tree diagram (phylogram), how does the branching geometry of punctuated equilibrium contrast with that of phyletic gradualism?",
          "Punctuated equilibrium produces **vertical lineages of stasis with horizontal, right-angled cladogenetic branching**, whereas gradualism produces **smoothly sloping diagonal lineages**",
          ["Punctuated equilibrium forms concentric closed circles, while gradualism forms single unbranched dots",
           "Punctuated equilibrium produces downward sloping lines, while gradualism produces wavy horizontal waves",
           "Both models produce identical diagrams because evolutionary tempo cannot be depicted on phylogenetic trees"],
          "Vertical lines denote chronological duration with zero anatomical change; horizontal lines denote geologically rapid morphological divergence during speciation.",
          "Right-angled rectangular branches indicate punctuated equilibrium; smooth diagonal branches represent gradualism.", spec),
        T("Under the punctuated equilibrium model, where does the majority of morphological evolutionary divergence take place?",
          "In **small, geographically isolated peripheral populations** undergoing rapid speciation over short geological timeframes",
          ["In the large, central, stable ancestral population across millions of years",
           "Within the gametes of individual animals during their post-reproductive senescence",
           "Exclusively in frozen arctic permafrost where natural selection is completely absent"],
          "Rapid speciation occurs primarily in small peripheral isolates where new mutations and strong directional selection can fix rapidly.",
          "Rapid divergence occurs in small, peripherally isolated populations during speciation episodes.", spec),
    ]
    return finish(seed, 27, S27, pick(seed, v), "comparative_analysis", ["gradualism_vs_punctuated_comparison", "evolutionary_tempo_and_mode"])


# ----------------------------------------------------------------------------
# 28. Fossil Record Gaps Explanation by Punctuated Equilibrium
# ----------------------------------------------------------------------------
S28 = "28_fossil_record_gaps_explanation_punctuated_equilibrium"


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does the punctuated equilibrium model account for the apparent scarcity of intermediate transitional fossils between distinct geological horizons?",
          "Transitional forms evolved **geologically rapidly in small, localized populations**, making the statistical likelihood of their fossil preservation extremely low",
          ["Transitional organisms had entirely soft cartilaginous skeletons that dissolved without trace",
           "Intermediate species never existed because organisms spontaneously materialized via special creation",
           "Volcanic tectonic subduction melted every single transitional fossil prior to human discovery"],
          "Because speciation occurs in small, peripherally isolated groups over brief geological spans, transitional fossils are rare compared to abundant fossils from long periods of stasis in large populations.",
          "Rapid evolution in small, localized populations results in low fossil preservation probability for intermediates."),
        T("How did Charles Darwin's explanation for the absence of complete transitional fossil series differ from that of Eldredge and Gould?",
          "Darwin blamed the **imperfection and incompleteness of the geological record**, whereas Eldredge and Gould argued the fossil record **faithfully preserves actual stasis and rapid speciation**",
          ["Darwin claimed fossils were non-biological mineral crystals, whereas Eldredge and Gould proved they were alive",
           "Darwin argued evolution took place without any physical anatomical change",
           "Darwin denied that fossils had any relevance to biological natural selection"],
          "Darwin viewed gaps as missing pages in the geological book; punctuated equilibrium views the abrupt appearance of species as reflecting real biological cladogenesis.",
          "Darwin saw missing intermediates as geological record imperfection; punctuated equilibrium views abrupt transitions as biologically real."),
        T("Why are fossils from periods of evolutionary stasis significantly more abundant in sedimentary strata than transitional specimens?",
          "Stasis occurs in **large, widespread populations spanning millions of years**, greatly multiplying the opportunities for fossilization and discovery",
          ["Organisms during stasis intentionally buried their dead in deep protective caverns",
           "Stasis only occurs during major ice ages when freezing temperatures preserve tissues perfectly",
           "Organisms during stasis possessed thicker bones than organisms undergoing speciation"],
          "Fossil preservation is directly proportional to population size and temporal duration. Stasis involves billions of individuals over vast epochs.",
          "Large population size and prolonged duration during stasis provide vastly higher fossilization probability."),
    ]
    return finish(seed, 28, S28, pick(seed, v), "scientific_reasoning", ["punctuated_equilibrium_fossil_gaps", "fossil_record_interpretation"])


# ----------------------------------------------------------------------------
# 29. Environmental Triggers for Punctuated Evolutionary Shifts
# ----------------------------------------------------------------------------
S29 = "29_environmental_triggers_for_punctuated_evolutionary_shifts"


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What environmental conditions are most likely to terminate evolutionary stasis and trigger a punctuated burst of rapid speciation?",
          "**Abrupt, severe environmental shifts** (such as climatic upheavals, tectonic rifting, or habitat fragmentation) creating intense novel selective pressures",
          ["Prolonged, perfectly unchanging tropical conditions with constant food supplies",
           "The complete absence of all predatory carnivores and competing herbivores",
           "Constant, invariant ambient temperature and humidity maintained over 100 million years"],
          "Stasis is maintained by stabilizing selection in stable environments. Rapid speciation is catalyzed by environmental disruptions that fragment populations and impose new selective pressures.",
          "Severe environmental disruptions fragment populations and impose novel directional selective pressures."),
        T("How does ecological niche vacancy following an environmental crisis accelerate evolutionary divergence?",
          "It opens **unexploited adaptive zones with reduced competition**, allowing surviving lineages to rapidly diversify through adaptive radiation",
          ["It causes all organisms to revert to single-celled amoeboid body plans",
           "It eliminates meiosis and forces all multicellular organisms to reproduce by binary fission",
           "It stops mutations from occurring in reproductive germline cells"],
          "Vacant ecological niches provide opportunity for surviving populations to adapt rapidly to distinct food sources and microhabitats.",
          "Vacant ecological niches provide unexploited resources, facilitating rapid adaptive diversification."),
        T("Which type of natural selection operates predominantly during the long periods of evolutionary stasis in punctuated equilibrium?",
          "**Stabilizing selection**, which culls phenotypic extremes and preserves the well-adapted mean in an established, stable habitat",
          ["Directional selection, which continuously drives the population phenotype toward a single extreme",
           "Disruptive selection, which eliminates intermediate phenotypes every single generation",
           "Artificial selection, which requires human agricultural intervention to preserve traits"],
          "Stabilizing selection maintains morphological equilibrium by eliminating deleterious mutations and phenotypic extremes in stable environments.",
          "Stabilizing selection maintains the phenotypic optimum during prolonged evolutionary stasis."),
    ]
    return finish(seed, 29, S29, pick(seed, v), "ecological_evolution", ["punctuated_equilibrium_triggers", "stabilizing_selection_stasis"])


# ----------------------------------------------------------------------------
# 30. Phylogenetic Tree Interpretation: Gradualism vs Punctuated
# ----------------------------------------------------------------------------
S30 = "30_phylogenetic_tree_interpretation_gradualism_vs_punctuated"


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = gradualism_vs_punctuated_equilibrium_svg(r)
    v = [
        T("In an evolutionary cladogram where the vertical axis represents geological time and the horizontal axis represents morphological change, what does a **completely vertical lineage** signify?",
          "**Morphological stasis**: the species is persisting through geological time with little or no anatomical change",
          ["Instantaneous speciation into four different taxonomic orders",
           "The immediate extinction of the lineage during that geological interval",
           "Rapid anatomical transformation with zero time elapsing"],
          "A vertical branch indicates time is elapsing (vertical progress) while morphological distance (horizontal coordinate) remains unchanged.",
          "A vertical line on a time-versus-morphology plot represents morphological stasis.", spec),
        T("What does a **sharp, horizontal branch step** on a punctuated equilibrium phylogram represent?",
          "**Rapid cladogenesis and morphological divergence** occurring over a geologically brief interval of time",
          ["The steady, gradual accumulation of micro-mutations over 500 million years",
           "The transition of an organism from an animal into a photosynthesizing plant",
           "The complete loss of all genetic variation in the ancestral species"],
          "A horizontal line represents substantial morphological change (horizontal distance) occurring with almost no vertical (chronological) displacement.",
          "A horizontal branch represents rapid speciation and morphological divergence over a brief geological timeframe.", spec),
        T("How would a lineage evolving via Darwinian phyletic gradualism appear on the same time-versus-morphology coordinate system?",
          "As **smoothly slanting diagonal lines**, indicating continuous and steady anatomical change proportional to elapsed time",
          ["As vertical lines connected by sharp right-angled horizontal steps",
           "As a series of concentric circular loops returning to the origin",
           "As a single horizontal line that terminates abruptly at the base"],
          "Phyletic gradualism is portrayed as diagonal slopes showing uniform, continuous rate of transformation across geological epochs.",
          "Diagonal sloping branches represent continuous, steady transformation under phyletic gradualism.", spec),
    ]
    return finish(seed, 30, S30, pick(seed, v), "diagram_interpretation", ["phylogram_tree_interpretation", "tempo_and_mode_graphics"])


# ----------------------------------------------------------------------------
# 31. Biological Species Concept: Definition and Limitations
# ----------------------------------------------------------------------------
S31 = "31_biological_species_concept_definition_and_limitations"


def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("According to the **biological species concept** formulated by Ernst Mayr, what is the definitive criterion defining a biological species?",
          "A group of organisms that can **interbreed in nature to produce viable, fertile offspring**",
          ["A group of organisms that share identical superficial coat colouration and physical size",
           "Any population of organisms inhabiting the same geographic quadrant on a world map",
           "A group of organisms that share identical dietary trophic levels in an ecosystem"],
          "The biological species concept relies on reproductive isolation and the capacity to interbreed and produce fertile progeny under natural conditions.",
          "A species is a group of interbreeding natural populations producing viable, fertile offspring."),
        T("Which of the following represents a recognized **limitation** of the biological species concept?",
          "It **cannot be applied to extinct fossil organisms** or to organisms that reproduce exclusively **asexually** (e.g. bacteria)",
          ["It cannot be used for any multicellular vertebrate animal species",
           "It only applies to organisms living in polar arctic regions",
           "It cannot distinguish between male and female organisms of the same species"],
          "Because fossil organisms cannot be bred and asexual organisms do not interbreed, reproductive compatibility cannot be empirically verified.",
          "The biological species concept cannot be applied to extinct fossils or obligate asexual organisms."),
        T("Two bird populations look physically distinguishable in plumage but readily mate in nature to produce healthy, fully fertile offspring. According to the biological species concept, they are classified as:",
          "Members of the **same biological species** (potentially distinct subspecies or morphs)",
          ["Two completely distinct biological species belonging to separate genera",
           "Unrelated species that have undergone extreme convergent evolution",
           "Sterile hybrids exhibiting severe post-zygotic reproductive breakdown"],
          "Under the biological species concept, interbreeding to produce fertile offspring confirms that they belong to the same species, regardless of morphological variation.",
          "Fertile offspring production confirms they belong to the same biological species."),
    ]
    return finish(seed, 31, S31, pick(seed, v), "concept_explanation", ["biological_species_concept", "reproductive_compatibility"])


# ----------------------------------------------------------------------------
# 32. Allopatric Speciation: Geographic Isolation Barrier
# ----------------------------------------------------------------------------
S32 = "32_allopatric_speciation_geographic_isolation_barrier"


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = allopatric_speciation_flowchart_svg(r)
    v = [
        T("What is the **initial physical event** that triggers the process of allopatric speciation?",
          "A continuous ancestral population is **divided into two or more geographically isolated subpopulations by an extrinsic physical barrier**",
          ["Individuals spontaneously mutate their reproductive genitalia while occupying the same nest",
           "All female organisms in the population become polyploid during a single breeding season",
           "Predators eat all organisms on one side of a forest in a single afternoon"],
          "Allopatric speciation begins with geographic vicariance or dispersal, creating a physical barrier (e.g. mountain range, river canyon, desert, sea) that divides the range.",
          "Allopatric speciation begins when a geographic physical barrier splits an ancestral population.", spec),
        T("Which of the following geological processes can serve as an effective physical barrier initiating allopatric speciation?",
          "**Continental rifting, mountain range uplift, or river canyon formation** that physically separates populations",
          ["Seasonal leaf shedding in deciduous forest canopies",
           "The daily migration of birds between roosting trees and foraging lawns",
           "The regular lunar tidal cycle along a sandy coastline"],
          "Topographical barriers physically prevent mobile organisms from crossing, preventing interbreeding between separated demes.",
          "Continental drift, mountain uplift, and river canyons serve as physical barriers initiating allopatric divergence.", spec),
        T("Why does geographic isolation NOT by itself constitute completed speciation?",
          "Because geographic separation is an **extrinsic physical condition**; speciation is only complete when **intrinsic reproductive isolating mechanisms** have genetically evolved",
          ["Because organisms always swim across oceans to maintain gene flow",
           "Because geographic barriers dissolve within two or three generations",
           "Because geographic separation prevents natural selection from operating"],
          "If the physical barrier disappears before intrinsic reproductive barriers evolve, the two populations will simply interbreed and merge back into a single gene pool.",
          "Speciation requires the evolution of intrinsic reproductive barriers, not just physical separation.", spec),
    ]
    return finish(seed, 32, S32, pick(seed, v), "speciation_mechanisms", ["allopatric_speciation_barrier", "geographic_isolation"])


# ----------------------------------------------------------------------------
# 33. Allopatric Speciation: Cessation of Gene Flow
# ----------------------------------------------------------------------------
S33 = "33_allopatric_speciation_cessation_of_gene_flow"


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = allopatric_speciation_flowchart_svg(r)
    v = [
        T("What is the direct genetic consequence when an impassable geographic barrier isolates two subpopulations during allopatric speciation?",
          "**Gene flow between the subpopulations ceases entirely**, isolating their respective gene pools from allelic exchange",
          ["Gene flow increases exponentially across the barrier through gamete drift",
           "The mutation rate in both subpopulations drops permanently to zero",
           "Both subpopulations immediately share all newly arisen alleles via horizontal transfer"],
          "The cessation of gene flow is the pivotal genetic condition permitting independent evolutionary trajectories in the divided gene pools.",
          "The geographic barrier stops gene flow, isolating the gene pools from allelic exchange.", spec),
        T("Why is the cessation of gene flow essential for allopatric speciation to proceed?",
          "Because ongoing gene flow would **homogenize allele frequencies**, preventing the two populations from diverging genetically",
          ["Because gene flow causes somatic cells to undergo immediate apoptosis",
           "Because gene flow forces organisms to reproduce exclusively asexually",
           "Because gene flow eliminates all natural selection and genetic drift"],
          "Gene flow acts as an evolutionary homogenizer, swamping local adaptations and maintaining unified species identity across a continuous range.",
          "Gene flow prevents evolutionary divergence by continuously homogenizing the gene pool.", spec),
        T("If a newly mutated beneficial allele arises in Subpopulation A while it is geographically isolated from Subpopulation B, will Subpopulation B acquire this allele?",
          "**No**: because gene flow is completely blocked, new mutations remain confined to the specific isolated gene pool in which they originate",
          ["Yes: alleles travel through atmospheric moisture to reach the second population",
           "Yes: both populations always undergo identical parallel mutations simultaneously",
           "Yes: natural selection transfers alleles teleologically across physical barriers"],
          "Without migration and interbreeding, each isolated gene pool accumulates its own distinct pool of novel mutations.",
          "New mutations remain confined to the isolated gene pool in which they arise due to zero gene flow.", spec),
    ]
    return finish(seed, 33, S33, pick(seed, v), "population_genetics", ["allopatric_cessation_of_gene_flow", "gene_pool_isolation"])


# ----------------------------------------------------------------------------
# 34. Allopatric Speciation: Independent Selection and Mutation
# ----------------------------------------------------------------------------
S34 = "34_allopatric_speciation_independent_selection_and_mutation"


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = allopatric_speciation_flowchart_svg(r)
    v = [
        T("During allopatric speciation, what evolutionary forces drive the isolated subpopulations to diverge phenotypically and genetically over time?",
          "Each subpopulation experiences **different environmental selective pressures**, and natural selection acts on **independent random mutations** in each gene pool",
          ["Both subpopulations experience identical climates and undergo identical mutations",
           "Organisms in both populations consciously choose different anatomical shapes",
           "Natural selection ceases, allowing purely non-biological magic to reshape morphology"],
          "Divergence is driven by different selective regimes (different food, predators, climate) operating on different mutation pools in the separated environments.",
          "Distinct environmental selective pressures and independent mutations drive divergence in isolated gene pools.", spec),
        T("In addition to natural selection, what stochastic mechanism can significantly accelerate genetic divergence in small isolated founder populations?",
          "**Genetic drift**, which causes random fluctuations in allele frequencies independent of adaptive value",
          ["Horizontal gene transfer from extraterrestrial meteorites",
           "Lamarckian inheritance of acquired athletic training",
           "The complete cessation of DNA replication during mitosis"],
          "Genetic drift has a pronounced effect in small populations, causing alleles to become randomly fixed or lost, accelerating divergence from the ancestral gene pool.",
          "Genetic drift accelerates random allelic divergence in small, isolated founder populations.", spec),
        T("Over many generations, how do independent mutations and divergent natural selection alter the gene pools of the separated populations?",
          "They cause the **genotypic frequencies and phenotypic traits** of the two populations to become progressively more dissimilar",
          ["They cause both populations to become genetically identical clones",
           "They reverse all past evolutionary changes and return both groups to single-celled protozoa",
           "They cause both populations to stop possessing nucleic acids"],
          "Independent evolutionary forces result in accumulated genetic differences in mating behavior, physiology, chromosome structure, and morphology.",
          "Cumulative independent mutations and selective pressures increase genetic and phenotypic dissimilarity.", spec),
    ]
    return finish(seed, 34, S34, pick(seed, v), "evolutionary_divergence", ["allopatric_independent_divergence", "differential_selective_pressures"])


# ----------------------------------------------------------------------------
# 35. Allopatric Speciation: Reproductive Isolation Emergence
# ----------------------------------------------------------------------------
S35 = "35_allopatric_speciation_reproductive_isolation_emergence"


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = allopatric_speciation_flowchart_svg(r)
    v = [
        T("What decisive biological milestone confirms that allopatric speciation is complete when two previously separated populations come back into secondary contact?",
          "They have evolved **intrinsic reproductive isolating mechanisms** such that they **cannot interbreed to produce viable, fertile offspring**",
          ["They begin sharing the exact same nesting sites and feeding on the same berries",
           "They immediately fuse back into a single uniform population within one generation",
           "They can interbreed freely and produce hundreds of healthy, fertile grand-offspring"],
          "Speciation is finalized when intrinsic reproductive barriers prevent gene flow even when physical barriers no longer separate the populations.",
          "Speciation is complete when intrinsic reproductive barriers prevent production of viable, fertile offspring.", spec),
        T("If secondary contact occurs and the two populations interbreed freely to produce fertile, vigorous offspring, what does this indicate about their evolutionary status?",
          "Speciation was **incomplete**; they remained variants or races of the **same biological species** and have merged back into a unified gene pool",
          ["Speciation was complete, but they decided to reverse the process voluntarily",
           "They represent two different biological kingdoms that have hybridized",
           "Natural selection has failed and evolution has ceased entirely"],
          "If reproductive isolation has not evolved, secondary contact results in gene flow resumption and hybrid zone fusion back into a single biological species.",
          "Free interbreeding and fertile offspring confirm that speciation did not occur.", spec),
        T("Which of the following summarizes the correct sequence of stages in allopatric speciation?",
          "**Geographic barrier divides population → Gene flow ceases → Independent mutations and divergent selection → Reproductive isolation evolves**",
          ["Reproductive isolation evolves → Geographic barrier forms → Gene flow increases → Speciation completes",
           "Gene flow increases → Populations merge → Geographic barrier forms → Mutations stop",
           "Organisms mutate simultaneously → Geographic barrier forms → Gene flow intensifies → Extinction"],
          "The standard CAPS allopatric speciation sequence: (1) Geographic separation, (2) Cessation of gene flow, (3) Independent divergence, (4) Reproductive isolation.",
          "Sequence: Geographic isolation → Zero gene flow → Independent divergence → Reproductive isolation.", spec),
    ]
    return finish(seed, 35, S35, pick(seed, v), "speciation_completion", ["allopatric_reproductive_isolation", "secondary_contact_resolution"])


# ----------------------------------------------------------------------------
# 36. Speciation Case Study: Galapagos Tortoises Shell Morphs
# ----------------------------------------------------------------------------
S36 = "36_speciation_case_study_galapagos_tortoises_shell_morphs"


def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("On the arid Galapagos islands (such as Española), giant tortoises (*Chelonoidis*) possess **saddleback shells with high front arches and elongated necks**. How did natural selection produce this adaptation?",
          "Vegetation on arid islands consists of **tall prickly-pear cacti**; tortoises with upward-curving shells and longer necks reached higher forage, **survived droughts, and passed these heritable alleles to offspring**",
          ["Tortoises stretched their necks intentionally during life, pulling their carapaces upward into arches",
           "Lava heat melted the front edges of their shells while they basked on volcanic rocks",
           "Humans carved their shells with tools to help them reach cactus fruits"],
          "Arid islands presented selective pressure for high foraging reach. Individuals with flared carapaces and longer necks survived and reproduced preferentially.",
          "Tall cacti selected for saddleback shells and long necks that enabled reaching elevated forage."),
        T("In contrast to saddleback tortoises, why do giant tortoises on humid, lush highland islands (such as Santa Cruz) possess **domed carapaces and short necks**?",
          "Humid highlands have **abundant low ground-level grasses and herbs**, so dome shells provided **optimal structural protection and thermoregulation without needing elevated reach**",
          ["Lush vegetation caused the tortoises' necks to shrink through complete disuse",
           "High rainfall dissolved their neck bones and forced their shells into rounded domes",
           "Dome-shelled tortoises migrated from the Arctic Ocean during the last ice age"],
          "Ground forage favored robust dome shells that shield tortoises against falling rocks and predators, with no selective advantage for elevated reach.",
          "Abundant ground vegetation favored compact dome shells providing protection and thermal efficiency."),
        T("How does the distribution of distinct tortoise shell morphs across the Galapagos archipelago demonstrate allopatric speciation?",
          "Oceanic expanses between islands acted as **geographic barriers preventing gene flow**, allowing each island population to adapt independently to local food ecology",
          ["All tortoises continuously swim between islands every night to mate",
           "The tortoises represent clones propagated from a single individual in 1950",
           "Shell shapes change back and forth every season depending on daily sunlight"],
          "Deep ocean channels isolated tortoise gene pools on separate islands, driving allopatric divergence into distinct morphological taxa.",
          "Deep ocean channels between islands prevented gene flow, driving island-specific allopatric adaptations."),
    ]
    return finish(seed, 36, S36, pick(seed, v), "case_study_analysis", ["galapagos_tortoise_speciation", "ecological_morphometrics"])


# ----------------------------------------------------------------------------
# 37. Speciation Case Study: Baobab Trees Gondwana Separation
# ----------------------------------------------------------------------------
S37 = "37_speciation_case_study_baobab_trees_gondwana_separation"


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Baobab trees (*Adansonia*) exhibit a remarkable global distribution: continental Africa has one widespread species (*A. digitata*), Madagascar has six endemic species, and northwestern Australia has one (*A. gregorii*). What macroevolutionary event explains this distribution?",
          "The **breakup of the supercontinent Gondwanaland** geographically separated ancestral baobab populations, leading to **allopatric speciation on the separated landmasses**",
          ["European colonial sailors planted baobab seeds across the southern hemisphere in 1850",
           "Baobab tree seeds floated across the oceans simultaneously in 1920 without any genetic change",
           "Baobabs spontaneously evolved from three unrelated conifer species on each continent"],
          "Baobab biogeography is a classic example of continental vicariance: Gondwana breakup isolated ancestral populations, which subsequently diverged into distinct species.",
          "The breakup of Gondwanaland separated ancestral baobab populations, driving continental allopatric speciation."),
        T("Why does Madagascar possess **six distinct endemic species** of baobabs, whereas continental Africa has only one?",
          "Madagascar's diverse microclimates and long geological isolation facilitated **adaptive radiation into multiple ecological niches**, while mainland Africa remained more ecologically contiguous",
          ["Madagascar farmers artificially cross-bred baobabs in university greenhouses",
           "Madagascar has higher gravity, causing tree genomes to mutate six times faster",
           "Mainland Africa was completely covered in glaciers until 500 years ago"],
          "Madagascar's varied topography (arid west vs dry south) combined with ancient isolation allowed ancestral baobabs to radiate into multiple specialized ecological niches.",
          "Madagascar's diverse microclimates and ancient isolation permitted adaptive radiation into six endemic species."),
        T("What biogeographical concept is illustrated when related baobab species inhabit separate southern continents that were once physically united?",
          "**Biogeographical vicariance**, where continental drift fragments an ancestral species range into allopatrically diverging lineages",
          ["Convergent evolution from completely unrelated marine algae",
           "Artificial selection driven by industrial agricultural forestry",
           "Lamarckian adaptation where trees decided to live on separate continents"],
          "Vicariance occurs when a physical geological event (such as tectonic plate movement) splits an ancestral distribution, leading to speciation.",
          "Continental drift fragmenting an ancestral range is an example of biogeographical vicariance."),
    ]
    return finish(seed, 37, S37, pick(seed, v), "biogeographical_analysis", ["baobab_biogeography_speciation", "gondwana_continental_drift"])


# ----------------------------------------------------------------------------
# 38. Adaptive Radiation: Finches and Cichlid Fishes
# ----------------------------------------------------------------------------
S38 = "38_adaptive_radiation_finches_and_cichlid_fishes"


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What evolutionary term describes the rapid diversification of a single ancestral species into multiple descendant species, each adapted to exploit a distinct ecological niche?",
          "**Adaptive radiation** (e.g. Darwin's finches on the Galapagos; cichlids in African Great Lakes)",
          ["Phyletic gradualism",
           "Convergent evolution",
           "Artificial selection"],
          "Adaptive radiation occurs when an ancestral lineage rapidly diversifies into an array of species adapted to specialized ecological opportunities.",
          "Adaptive radiation is the rapid diversification of an ancestral lineage into diverse ecological niches."),
        T("Darwin's finches on the Galapagos archipelago evolved diverse beak morphologies (stout crushing beaks, slender probing beaks, curved cactus-feeding beaks) from a single ancestral seed-eating finch. What drove this diversification?",
          "**Natural selection for exploiting different food resources** (seeds, insects, cactus nectar, buds) with minimal interspecific competition",
          ["Finches hammered their beaks against rocks during life to reshape them",
           "Volcanic sulfur gas chemically transformed their beak keratin proteins directly",
           "All finch beaks change shape every winter depending on rainfall volume"],
          "Divergent selection for different food resources allowed finch populations to exploit vacant dietary niches across the islands without direct competition.",
          "Selection for exploiting distinct food niches drove finch beak divergence."),
        T("In the East African Great Lakes (such as Lake Malawi and Lake Victoria), hundreds of endemic cichlid fish species evolved from a few ancestral colonists. Why are these cichlids considered an exemplary model of adaptive radiation?",
          "Because they rapidly evolved **diverse jaw and tooth specializations** to exploit virtually every trophic niche (algae scrapers, snail crushers, fish predators, zooplankton feeders)",
          ["Because all cichlids are identical in diet, morphology, and mating behavior",
           "Because cichlids reproduce exclusively through asexual parthenogenesis",
           "Because cichlids were artificially genetically engineered by modern fisheries biologists"],
          "Cichlids display astonishing trophic diversity derived from modular double-jaw adaptations, radiating rapidly to fill diverse ecological niches in each lake.",
          "Cichlids rapidly radiated to exploit diverse trophic niches through specialized jaw and dental adaptations."),
    ]
    return finish(seed, 38, S38, pick(seed, v), "evolutionary_radiations", ["adaptive_radiation_concept", "trophic_niche_diversification"])


# ----------------------------------------------------------------------------
# 39. Reproductive Isolation: Temporal and Seasonal Breeding
# ----------------------------------------------------------------------------
S39 = "39_reproductive_isolation_temporal_and_seasonal_breeding"


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = reproductive_isolation_mechanisms_svg(r)
    v = [
        T("Two related species of pine trees (*Pinus radiata* and *Pinus muricata*) grow together in the same Californian coastal forest, but *P. radiata* sheds pollen in February while *P. muricata* sheds pollen in April. Which reproductive isolating mechanism prevents their hybridization?",
          "**Temporal (seasonal) isolation**, a pre-zygotic mechanism where different flowering seasons prevent cross-pollination",
          ["Mechanical isolation, where pine cones physically crush all pollen grains",
           "Hybrid sterility, where seeds germinate into adult trees that produce no cones",
           "Behavioural isolation, where female pine trees reject the visual dance of male pines"],
          "Temporal isolation is a pre-zygotic barrier where closely related species do not interbreed because their reproductive periods or seasons do not overlap.",
          "Different mating or flowering times exemplify temporal (seasonal) pre-zygotic isolation.", spec),
        T("Is temporal isolation classified as a pre-zygotic or post-zygotic barrier, and why?",
          "**Pre-zygotic**, because it acts **before fertilisation can take place**, completely preventing the formation of a hybrid zygote",
          ["Post-zygotic, because it causes the hybrid embryo to abort inside the seed",
           "Post-zygotic, because the adult hybrid is sterile and cannot produce pollen",
           "Neither, because temporal isolation only occurs in extinct fossil lineages"],
          "Pre-zygotic barriers operate prior to fertilization (preventing mating or gamete union); post-zygotic barriers operate after zygote formation.",
          "Temporal isolation is pre-zygotic because it prevents zygote formation entirely.", spec),
        T("Two sympatric species of field crickets occupy the same meadow; one species calls and mates exclusively at dawn, while the other mates exclusively at dusk. What isolating barrier maintains their distinct gene pools?",
          "**Temporal (diurnal) isolation**, preventing mating encounters through non-overlapping daily activity periods",
          ["Geographic isolation, because they live on separate continents",
           "Gametic isolation, because sperm cells cannot swim in oxygen",
           "Hybrid breakdown, because second-generation nymphs are feeble"],
          "Diurnal temporal isolation keeps sympatric populations from mating by separating their peak reproductive activity to different times of day.",
          "Different daily mating times represent diurnal temporal isolation.", spec),
    ]
    return finish(seed, 39, S39, pick(seed, v), "prezygotic_isolation", ["temporal_isolation_mechanism", "seasonal_breeding_barriers"])


# ----------------------------------------------------------------------------
# 40. Reproductive Isolation: Behavioural Courtship Displays
# ----------------------------------------------------------------------------
S40 = "40_reproductive_isolation_behavioural_courtship_displays"


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = reproductive_isolation_mechanisms_svg(r)
    v = [
        T("Male fireflies of different species emit unique bioluminescent flash patterns (specific flash duration and interval intervals). Females respond only to the exact flash code of their own species. Which reproductive isolating mechanism does this demonstrate?",
          "**Behavioural isolation**, a pre-zygotic barrier where species-specific courtship signals ensure mating occurs only between conspecifics",
          ["Mechanical isolation, where firefly genitalia are physically locked with wax",
           "Hybrid inviability, where firefly eggs explode during embryonic cleavage",
           "Ecological isolation, where fireflies live on different planetary orbits"],
          "Behavioural isolation operates through species-specific courtship rituals, vocalizations, visual displays, or pheromones that are recognized only by potential mates of the same species.",
          "Species-specific courtship signals exemplify behavioural pre-zygotic isolation.", spec),
        T("Two closely related bird-of-paradise species inhabit the same New Guinea lowland forest. Male displays feature radically different dances, vocalizations, and plumage movements. Females will only mate with males performing the precise display of their species. What barrier prevents hybridization?",
          "**Behavioural (ethological) isolation**, preventing interbreeding through female mate choice based on courtship rituals",
          ["Post-zygotic hybrid sterility, causing all hybrid eggs to be unfertilized",
           "Gametic isolation, where sperm cannot penetrate the oviduct wall",
           "Temporal isolation, where birds mate during different geological eras"],
          "Distinct courtship displays prevent mating between sympatric animal species by serving as ethological recognition locks.",
          "Courtship rituals and mate recognition constitute behavioural isolation.", spec),
        T("Why are behavioural isolating mechanisms particularly effective in preventing wasted reproductive effort in sexually reproducing animals?",
          "They **prevent mating before any gametes or energetic resources are expended**, ensuring individuals invest only in viable, conspecific offspring",
          ["They cause all rival males to die immediately upon seeing a courtship dance",
           "They mutate the female genome so she can lay eggs without any fertilisation",
           "They eliminate all predators from the mating arena during courtship"],
          "Pre-zygotic behavioural mechanisms prevent the significant energetic and survival costs associated with producing sterile or inviable hybrids.",
          "Behavioural isolation prevents wasted energetic expenditure on interspecific matings.", spec),
    ]
    return finish(seed, 40, S40, pick(seed, v), "prezygotic_isolation", ["behavioural_isolation_mechanism", "courtship_signaling"])


# ----------------------------------------------------------------------------
# 41. Reproductive Isolation: Ecological and Habitat Preferences
# ----------------------------------------------------------------------------
S41 = "41_reproductive_isolation_ecological_and_habitat_preferences"


def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = reproductive_isolation_mechanisms_svg(r)
    v = [
        T("Two species of garter snakes (*Thamnophis*) inhabit the same geographic region, but one lives primarily in water while the other is strictly terrestrial. They rarely encounter one another and do not mate. What reproductive isolating mechanism is operating?",
          "**Ecological (habitat) isolation**, a pre-zygotic barrier where species occupy different microhabitats within the same general geographic area",
          ["Allopatric geographic isolation, because they are separated by an ocean",
           "Hybrid sterility, because their offspring cannot produce functional sperm",
           "Mechanical isolation, because their scales physically prevent copulation"],
          "Habitat isolation occurs when two sympatric species live in the same broad geographic region but occupy distinct microhabitats, preventing reproductive encounters.",
          "Occupying different microhabitats in the same region is ecological (habitat) isolation.", spec),
        T("How does ecological (habitat) isolation differ fundamentally from allopatric geographic isolation?",
          "In ecological isolation, species live in the **same general geographic region (sympatry)** but prefer different niches; in allopatric isolation, they are separated by an **impassable extrinsic topographical barrier**",
          ["Ecological isolation occurs only in plants, while allopatric isolation occurs only in birds",
           "Ecological isolation is post-zygotic, while allopatric isolation is pre-zygotic",
           "There is no difference; the two terms are completely identical in meaning"],
          "Allopatric isolation involves extrinsic physical separation (mountains, oceans); ecological isolation occurs sympatrically through behavioral microhabitat preferences.",
          "Ecological isolation is sympatric niche preference; allopatric isolation is extrinsic physical separation.", spec),
        T("Two related species of fig wasps breed in the same forest: one specializes on figs in the high forest canopy, while the other breeds strictly on figs in the shaded understory. Which isolating barrier maintains their genetic distinction?",
          "**Ecological (habitat) isolation**, preventing cross-mating through vertical niche stratification",
          ["Temporal isolation, because one wasp sleeps 23 hours per day",
           "Hybrid inviability, because wasp larvae can only eat meat",
           "Gametic mortality, because fig pollen kills wasp sperm"],
          "Vertical habitat stratification in a forest canopy provides effective reproductive isolation by preventing physical contact during mating periods.",
          "Vertical niche stratification represents ecological habitat isolation.", spec),
    ]
    return finish(seed, 41, S41, pick(seed, v), "prezygotic_isolation", ["ecological_habitat_isolation", "niche_partitioning_barriers"])


# ----------------------------------------------------------------------------
# 42. Reproductive Isolation: Mechanical Incompatibility
# ----------------------------------------------------------------------------
S42 = "42_reproductive_isolation_mechanical_incompatibility"


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = reproductive_isolation_mechanisms_svg(r)
    v = [
        T("In many damselfly species, the male claspers and female abdominal plates match in an intricate 'lock-and-key' structural morphology. Claspers of male Species A physically cannot grasp the thorax of female Species B, preventing copulation. What mechanism is this?",
          "**Mechanical isolation**, a pre-zygotic barrier where structural anatomical differences prevent successful copulation or gamete transfer",
          ["Gametic isolation, where sperm cells cannot fuse with the egg membrane",
           "Hybrid breakdown, where second-generation damselflies cannot fly",
           "Temporal isolation, where damselflies emerge in different geological epochs"],
          "Mechanical isolation occurs when structural or anatomical incompatibilities in reproductive organs physically prevent copulation.",
          "Anatomical lock-and-key mismatch of reproductive organs exemplifies mechanical isolation.", spec),
        T("How does floral morphology in angiosperms frequently establish mechanical reproductive isolation between closely related plant species?",
          "Flowers evolve **specialized shapes, depths, and petal lever mechanisms** that deposit pollen only on specific body parts of specialized pollinators, preventing pollen transfer to other flower species",
          ["Flowers secrete acid that dissolves all insect legs upon landing",
           "Flowers close their petals permanently if a foreign insect approaches",
           "Flowers change into coniferous pine cones if pollinated by bees"],
          "Floral architecture often acts as a mechanical lock-and-key, ensuring that only designated pollinators with matching morphology can transfer pollen to the stigma.",
          "Specialized floral anatomy that fits only specific pollinators exemplifies mechanical isolation.", spec),
        T("Two species of terrestrial snails (*Bradybaena*) cannot mate because their shells spiral in opposite directions (one dextral/right-coiling, the other sinistral/left-coiling), preventing their genital openings from aligning. Which isolating mechanism does this represent?",
          "**Mechanical isolation**, where opposite shell coiling prevents physical anatomical alignment of copulatory organs",
          ["Temporal isolation, because left-coiling snails only breed in winter",
           "Behavioural isolation, because right-coiling snails refuse to look at left-coiling snails",
           "Hybrid sterility, because their hybrid offspring have no shells"],
          "Opposite shell spiral orientation physically misaligns genital apertures, mechanically preventing copulation despite courtship attempts.",
          "Shell coiling direction physically preventing genital alignment is mechanical isolation.", spec),
    ]
    return finish(seed, 42, S42, pick(seed, v), "prezygotic_isolation", ["mechanical_isolation_mechanism", "lock_and_key_anatomy"])


# ----------------------------------------------------------------------------
# 43. Reproductive Isolation: Gametic Incompatibility
# ----------------------------------------------------------------------------
S43 = "43_reproductive_isolation_gametic_incompatibility"


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = reproductive_isolation_mechanisms_svg(r)
    v = [
        T("Red and purple sea urchins (*Strongylocentrotus franciscanus* and *S. purpuratus*) live sympatrically and release millions of sperm and eggs into the same ocean water simultaneously. Yet fertilization between species does not occur. Why?",
          "**Gametic isolation**: species-specific **bindin proteins on sperm surfaces cannot chemically bind to receptor glycoproteins on the egg's vitelline envelope**",
          ["Mechanical isolation: sperm cells are physically too large to fit into ocean currents",
           "Temporal isolation: red urchins release gametes at noon while purple urchins release gametes at midnight",
           "Hybrid sterility: hybrid urchins develop into sterile adults with no spines"],
          "Gametic isolation is a pre-zygotic barrier where molecular incompatibility prevents gametes from recognizing, binding, or fusing with one another.",
          "Molecular failure of sperm surface bindin to attach to egg receptors is gametic isolation.", spec),
        T("When pollen grains of one flowering plant species land on the sticky stigma of a different plant species, what gametic barrier typically prevents fertilization?",
          "The foreign pollen grain **fails to germinate or the pollen tube cannot grow down the style** due to biochemical incompatibility and recognition failure",
          ["The pollen grain immediately mutates into a predatory fungus that destroys the flower",
           "The stigma detaches from the plant and drops to the soil",
           "The flower changes colour to warn the pollinating insect"],
          "Plant pistils possess molecular recognition systems (S-RNases and receptor kinases) that arrest incompatible or interspecific pollen tube growth.",
          "Inability of foreign pollen tubes to germinate or reach the ovary is gametic isolation.", spec),
        T("Why is gametic isolation classified as a pre-zygotic mechanism rather than a post-zygotic mechanism?",
          "Because it acts **before fertilisation and zygote formation occur**, preventing the creation of a hybrid genome",
          ["Because it causes adult hybrids to become completely sterile",
           "Because it only affects somatic cells and never reproductive gametes",
           "Because gametic isolation occurs only after the hybrid organism reaches adulthood"],
          "Any barrier that prevents successful gamete fusion and diploid zygote formation is, by definition, pre-zygotic.",
          "Gametic isolation acts before zygote formation, making it a pre-zygotic barrier.", spec),
    ]
    return finish(seed, 43, S43, pick(seed, v), "prezygotic_isolation", ["gametic_isolation_mechanism", "biochemical_gamete_incompatibility"])


# ----------------------------------------------------------------------------
# 44. Reproductive Isolation: Hybrid Inviability and Breakdown
# ----------------------------------------------------------------------------
S44 = "44_reproductive_isolation_hybrid_inviability_and_breakdown"


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = reproductive_isolation_mechanisms_svg(r)
    v = [
        T("When two distinct species of salamanders (*Ensatina*) occasionally mate, the resulting hybrid zygotes fail to develop normally and abort during early embryonic cleavage. Which reproductive isolating mechanism does this represent?",
          "**Hybrid inviability**, a post-zygotic barrier where incompatible developmental genetic programs cause embryonic death",
          ["Gametic isolation, where sperm cells fail to fertilize the egg",
           "Behavioural isolation, where salamanders refuse to perform courtship rituals",
           "Temporal isolation, where salamanders mate at different times of the year"],
          "Hybrid inviability is a post-zygotic mechanism where cross-fertilization occurs, but genetic disharmony arrests embryonic development.",
          "Embryonic death of hybrid zygotes exemplifies post-zygotic hybrid inviability.", spec),
        T("What is the evolutionary definition of **hybrid breakdown**?",
          "A post-zygotic barrier where **first-generation (F1) hybrids are viable and fertile**, but when they mate with one another or parental species, **the second-generation (F2) offspring are inviable or sterile**",
          ["A process where adult hybrids lose all their limbs upon reaching sexual maturity",
           "A mechanism where hybrid organisms spontaneously mutate back into bacteria",
           "The physical destruction of hybrid embryos by environmental predators"],
          "Hybrid breakdown occurs in subsequent generations (F2 or backcrosses) due to recombination disrupting co-adapted gene complexes.",
          "Hybrid breakdown occurs when F1 hybrids are fertile but F2 offspring are inviable or sterile.", spec),
        T("What is the primary biological difference between pre-zygotic and post-zygotic reproductive barriers?",
          "**Pre-zygotic barriers prevent the formation of a hybrid zygote**, whereas **post-zygotic barriers reduce the viability, development, or fertility of hybrid offspring** after fertilisation has occurred",
          ["Pre-zygotic barriers only affect female organisms, while post-zygotic barriers only affect males",
           "Pre-zygotic barriers occur only in laboratories, while post-zygotic barriers occur only in the wild",
           "Pre-zygotic barriers are reversible, while post-zygotic barriers are strictly permanent"],
          "The zygote is the dividing line: pre-zygotic prevents mating or fertilization; post-zygotic acts on hybrid development, survival, or fertility.",
          "Pre-zygotic barriers prevent zygote formation; post-zygotic barriers act after fertilisation.", spec),
    ]
    return finish(seed, 44, S44, pick(seed, v), "postzygotic_isolation", ["hybrid_inviability_and_breakdown", "postzygotic_barriers"])


# ----------------------------------------------------------------------------
# 45. Reproductive Isolation: Hybrid Sterility (Mule Karyotype)
# ----------------------------------------------------------------------------
S45 = "45_reproductive_isolation_hybrid_sterility_mule_karyotype"


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = reproductive_isolation_mechanisms_svg(r)
    v = [
        T("A male donkey ($2n = 62$) and a female horse ($2n = 64$) mate to produce a vigorous, robust mule. However, mules are almost invariably sterile. What is the fundamental cytogenetic cause of this hybrid sterility?",
          "The mule inherits **$n = 31$ chromosomes from the donkey and $n = 32$ from the horse**, giving an **odd diploid number of $2n = 63$**; the non-homologous chromosomes **cannot pair during prophase I of meiosis**",
          ["Mules produce no testosterone or estrogen hormones throughout their entire life",
           "The mule's reproductive organs are completely absent from its anatomy",
           "Mules suffer from acute heart failure whenever they attempt to mate"],
          "With 63 chromosomes, homologous synapsis cannot occur during prophase I of meiosis. Meiotic arrest prevents the formation of balanced, viable haploid gametes.",
          "Odd chromosome number (2n=63) prevents homologous pairing during prophase I of meiosis, causing sterility.", spec),
        T("Which category of reproductive isolating mechanism does the sterility of the mule exemplify?",
          "**Post-zygotic hybrid sterility**, where a viable, healthy adult hybrid develops but cannot produce functional gametes",
          ["Pre-zygotic mechanical isolation, where copulation is physically impossible",
           "Pre-zygotic behavioural isolation, where horses reject donkey courtship signals",
           "Post-zygotic hybrid inviability, where the embryo dies prior to parturition"],
          "Mules are healthy and robust adults, but their inability to produce fertile gametes classifies them as post-zygotic hybrid sterility.",
          "The sterile mule is the textbook example of post-zygotic hybrid sterility.", spec),
        T("If a male lion ($2n = 38$) and a female tiger ($2n = 38$) produce a liger, male ligers are sterile while female ligers may sometimes be fertile. What general biological rule describes this phenomenon where the heterogametic sex in hybrids is sterile or inviable?",
          "**Haldane's Rule**, stating that when one sex in an interspecific hybrid is sterile or inviable, it is almost always the heterogametic sex ($XY$ or $ZW$)",
          ["Darwin's fitness principle of directional natural selection in populations",
           "Mendel's law of independent assortment",
           "Hardy-Weinberg genetic equilibrium principle"],
          "Haldane's Rule (1922) empirically demonstrates that hybrid sterility and inviability preferentially affect the heterogametic sex.",
          "Haldane's Rule explains why heterogametic hybrid males are typically sterile.", spec),
    ]
    return finish(seed, 45, S45, pick(seed, v), "cytogenetics_speciation", ["hybrid_sterility_mule_karyotype", "meiotic_chromosome_pairing"])


# ----------------------------------------------------------------------------
# 46. Artificial Selection: Definition and Contrast with Natural Selection
# ----------------------------------------------------------------------------
S46 = "46_artificial_selection_definition_and_contrast_with_natural_selection"


def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = brassica_divergence_svg(r)
    v = [
        T("What is the primary difference in the **selective agent** between natural selection and artificial selection (selective breeding)?",
          "In natural selection, **environmental selective pressures** determine survival and reproduction; in artificial selection, **humans** deliberately choose individuals with desirable traits for breeding",
          ["In natural selection, humans direct all matings; in artificial selection, wild predators choose prey",
           "In natural selection, organisms choose their own mutations; in artificial selection, DNA does not exist",
           "There is no difference; both processes are completely identical in agent and goal"],
          "Artificial selection is teleological and goal-oriented (directed by human intent); natural selection is non-teleological, driven by environmental fitness.",
          "Natural selection is driven by environmental pressures; artificial selection is directed by human preference.", spec),
        T("How does the **rate of morphological change** in artificial selection generally compare with natural selection in wild populations?",
          "Artificial selection produces **dramatically faster morphological divergence over few generations**, because humans apply intense, targeted selection on specific traits",
          ["Artificial selection takes billions of years longer than natural selection",
           "Artificial selection produces zero morphological change over any timescale",
           "Both processes operate at exactly one single nucleotide mutation per century"],
          "Human selective breeding can transform phenotypes within decades or centuries (e.g. dog breeds, maize), whereas natural selection typically requires far longer epochs.",
          "Intense human selective breeding drives rapid phenotypic divergence across few generations.", spec),
        T("Why do traits favored under artificial selection (such as extreme milk yield in dairy cows or short snouts in pugs) frequently **impair survival** in the wild?",
          "Because humans select traits for **economic utility or human aesthetic preference**, rather than traits that confer **fitness, predator defense, or self-foraging ability in nature**",
          ["Because artificially selected animals are injected with lethal toxins at birth",
           "Because natural selection intentionally punishes organisms that live with humans",
           "Because domestic animals lack all white blood cells and immune antibodies"],
          "Artificially selected traits often impose severe physiological costs (e.g. respiratory distress in brachycephalic dogs, calcium depletion in high-yield cows) that wild selection would cull.",
          "Artificially selected traits serve human utility or aesthetics rather than survival fitness in nature.", spec),
    ]
    return finish(seed, 46, S46, pick(seed, v), "comparative_analysis", ["artificial_vs_natural_selection", "selective_breeding_principles"])


# ----------------------------------------------------------------------------
# 47. Artificial Selection: Canine Domestication and Dog Breeds
# ----------------------------------------------------------------------------
S47 = "47_artificial_selection_canine_domestication_and_dog_breeds"


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("All domestic dog breeds—from the tiny Chihuahua to the massive Great Dane—exhibit astonishing phenotypic diversity. From which wild ancestor were they artificially bred by humans?",
          "The **grey wolf (*Canis lupus*)**, through thousands of years of human-directed artificial selection",
          ["The spotted hyena (*Crocuta crocuta*)",
           "The African wild dog (*Lycaon pictus*)",
           "The red fox (*Vulpes vulpes*)"],
          "Genetic and paleontological evidence confirms that all domestic dogs belong to the subspecies Canis lupus familiaris, domesticated from ancestral grey wolves.",
          "Domestic dogs were selectively bred by humans from ancestral grey wolves."),
        T("Despite extreme anatomical differences in skull shape, limb length, and coat texture, why are all domestic dog breeds classified within the **same biological species** (*Canis lupus familiaris*)?",
          "Because they retain the genetic capacity to **interbreed and produce viable, fully fertile offspring** (mechanical size constraints permitting)",
          ["Because all dog breeds possess identical superficial body weights",
           "Because dog breeds were created in an industrial laboratory in the year 2000",
           "Because all domestic dogs have identical behavioral instincts without any variation"],
          "Under the biological species concept, the retention of interbreeding capacity and fertile offspring production confirms they remain a single biological species.",
          "Breeds remain a single species because they can interbreed to produce viable, fertile offspring."),
        T("How did early human pastoralists and hunters create distinct working dog breeds such as Border Collies and Bloodhounds?",
          "By **consistently selecting and breeding individuals with specific behavioral mutations** (e.g. herding focus, acute olfactory tracking) over successive generations",
          ["By training adult wolves until their genetic DNA nucleotides physically transformed",
           "By feeding puppies different food dyes to alter their fur colouration",
           "By exposing grey wolves to radioactive isotopes to induce directed mutations"],
          "Artificial selection acts on pre-existing behavioral and morphological variation by allowing only individuals with desired working traits to reproduce.",
          "Consistently breeding individuals with desired working behaviors produced specialized dog breeds."),
    ]
    return finish(seed, 47, S47, pick(seed, v), "case_study_analysis", ["canine_artificial_selection", "domestication_genetics"])


# ----------------------------------------------------------------------------
# 48. Artificial Selection: Agricultural Crops (Brassica oleracea)
# ----------------------------------------------------------------------------
S48 = "48_artificial_selection_agricultural_crops_brassica_oleracea"


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = brassica_divergence_svg(r)
    v = [
        T("Through centuries of selective breeding, farmers transformed the single ancestral wild cabbage/mustard (*Brassica oleracea*) into diverse vegetables. Which vegetable was produced by selectively propagating plants with **enlarged terminal leaf buds**?",
          "**Cabbage**",
          ["Broccoli",
           "Kohlrabi",
           "Brussels sprouts"],
          "Cabbage was developed through artificial selection for enlarged, compacted terminal leaf buds.",
          "Selecting for enlarged terminal leaf buds produced cabbage.", spec),
        T("Which vegetable cultivar of *Brassica oleracea* was created through human selection for **enlarged, edible immature flower buds and fleshy stems**?",
          "**Broccoli** (and cauliflower)",
          ["Kohlrabi",
           "Kale",
           "Cabbage"],
          "Broccoli and cauliflower were artificially selected for proliferation and enlargement of immature flower clusters and succulent stems.",
          "Selecting for enlarged flower buds and fleshy stems produced broccoli and cauliflower.", spec),
        T("How does the artificial radiation of *Brassica oleracea* into cabbage, broccoli, cauliflower, kale, and kohlrabi illustrate the power of artificial selection?",
          "It demonstrates that **selecting for different anatomical structures of a single plant species** can produce dramatically divergent agricultural cultivars without creating new biological species",
          ["It proves that plants can transform into animals if grown in fertile compost",
           "It shows that all agricultural vegetables arose spontaneously from coniferous pine trees",
           "It proves that natural selection never operates on plant populations in the wild"],
          "Brassica oleracea illustrates phenotypic plasticity and high genetic variation: human selection on buds, leaves, flowers, or stems produced distinct cultivars from one species.",
          "Selecting different anatomical structures of wild mustard produced diverse agricultural cultivars.", spec),
    ]
    return finish(seed, 48, S48, pick(seed, v), "agricultural_selection", ["brassica_artificial_selection", "crop_plant_divergence"])


# ----------------------------------------------------------------------------
# 49. Artificial Selection: Cereal Grains: Teosinte to Modern Maize
# ----------------------------------------------------------------------------
S49 = "49_artificial_selection_cereal_grains_teosinte_to_modern_maize"


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Modern cultivated maize (*Zea mays*) was domesticated by indigenous Mesoamerican farmers from a wild Mexican grass called **teosinte**. What crucial mutation was selectively favored to prevent grains from scattering across the ground upon ripening?",
          "A mutation producing a **non-shattering rachis**, ensuring kernels remain firmly attached to the cob for human harvesting rather than wild dispersal",
          ["A mutation turning kernels into liquid nectar to attract hummingbirds",
           "A mutation causing the plant to grow underground like a potato",
           "A mutation preventing the corn plant from performing photosynthesis"],
          "In the wild, shattering ears disperse seeds; for agriculture, farmers selected non-shattering mutations so kernels stay on the ear until harvested.",
          "Selection for a non-shattering rachis retained kernels on the cob for efficient harvesting."),
        T("In addition to non-shattering ears, how did artificial selection alter the protective coverings of individual kernels from teosinte to modern maize?",
          "It eliminated the **hard, stony fruitcases (glumes)** surrounding each teosinte grain, producing **soft, naked kernels** that humans can directly chew and process",
          ["It covered maize kernels in thick armored iron shells that resist bullets",
           "It made maize kernels toxic to all mammals except insects",
           "It replaced starch kernels with pure petroleum hydrocarbon oil"],
          "Teosinte kernels are enclosed in rock-hard stony casing (fruitcase); selection transformed glumes into soft floral bracts (cob husks), leaving exposed naked kernels.",
          "Selection eliminated hard stony fruitcases, yielding exposed, edible naked kernels."),
        T("Why would modern commercial maize (*Zea mays*) be completely incapable of surviving in the wild without ongoing human cultivation?",
          "Because its **kernels are locked inside thick protective husks and do not shatter or disperse naturally**, meaning seeds germinate crowded together and choke each other unless planted by humans",
          ["Because maize plants require synthetic artificial electricity to perform mitosis",
           "Because modern maize lacks roots, stems, leaves, and vascular tissue",
           "Because wild birds immediately consume every single wild maize plant on earth"],
          "The domestic adaptations that make maize ideal for human harvest (non-shattering, sealed inside husks) render it incapable of independent seed dispersal in nature.",
          "Enclosed husks and non-shattering ears prevent natural seed dispersal in the wild."),
    ]
    return finish(seed, 49, S49, pick(seed, v), "cereal_domestication", ["teosinte_to_maize_selection", "crop_seed_dispersal_traits"])


# ----------------------------------------------------------------------------
# 50. Artificial Selection Costs: Inbreeding Depression and Vulnerability
# ----------------------------------------------------------------------------
S50 = "50_artificial_selection_costs_inbreeding_depression_and_vulnerability"


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("While artificial selection produces high-yielding crops and specialized livestock, what major genetic consequence arises from intensive, repeated breeding of close relatives?",
          "**Loss of genetic diversity (gene pool depletion)** and increased homozygosity of **deleterious recessive alleles (inbreeding depression)**",
          ["An exponential increase in genetic variation far beyond wild levels",
           "Complete immunity of all offspring to all viral and bacterial diseases",
           "The permanent elimination of all recessive alleles from the species genome"],
          "Intensive selective breeding drastically narrows the gene pool. Breeding close relatives increases the probability of offspring inheriting identical deleterious recessive alleles.",
          "Narrowing gene pools increases homozygosity of harmful recessive alleles (inbreeding depression)."),
        T("Why are vast agricultural monocultures—where millions of hectares are planted with genetically uniform crop cultivars—exceptionally vulnerable to catastrophic collapse?",
          "Because genetic uniformity means **all individual plants share identical vulnerabilities**; if a novel pathogen strikes, **it can wipe out the entire crop without resistance** (e.g. Irish Potato Famine)",
          ["Because uniform crops attract excessive extraterrestrial radiation",
           "Because uniform plants refuse to absorb water from soil",
           "Because monocultures undergo instantaneous spontaneous combustion in sunlight"],
          "Genetic diversity provides a population with resilient variation against pathogens. Uniform monocultures lack resistant variants, risking catastrophic epidemic loss.",
          "Genetic uniformity leaves entire monoculture populations susceptible to single epidemic pathogens."),
        T("In purebred pedigree domestic dogs (such as German Shepherds suffering from hip dysplasia or Cavalier King Charles Spaniels with syringomyelia), what causes the high prevalence of congenital disorders?",
          "**Artificial selection for extreme breed standards and small founding gene pools**, which inadvertently fixed harmful recessive mutations alongside desired aesthetic traits",
          ["Viral infections transmitted exclusively by human veterinarians during checkups",
           "A total absence of calcium and phosphorus in canine diets",
           "The spontaneous mutation of all canine genes into feline genes"],
          "Small stud books and selection for extreme physical conformation inadvertently co-select and fix deleterious recessive genetic disorders.",
          "Small gene pools and conformation selection fix deleterious recessive health disorders."),
    ]
    return finish(seed, 50, S50, pick(seed, v), "genetic_vulnerabilities", ["artificial_selection_costs", "inbreeding_depression_monocultures"])


# ============================================================================
# ARCHETYPES 26-50 REGISTRY MAPPING
# ============================================================================

BUILDERS_26_50: Dict[str, Callable[..., Dict[str, Any]]] = {
    S26: builder_26,
    S27: builder_27,
    S28: builder_28,
    S29: builder_29,
    S30: builder_30,
    S31: builder_31,
    S32: builder_32,
    S33: builder_33,
    S34: builder_34,
    S35: builder_35,
    S36: builder_36,
    S37: builder_37,
    S38: builder_38,
    S39: builder_39,
    S40: builder_40,
    S41: builder_41,
    S42: builder_42,
    S43: builder_43,
    S44: builder_44,
    S45: builder_45,
    S46: builder_46,
    S47: builder_47,
    S48: builder_48,
    S49: builder_49,
    S50: builder_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

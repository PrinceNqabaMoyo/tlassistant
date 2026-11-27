"""Subskills 01 to 25 for Grade 12 Life Sciences: Evolution by natural selection.

Covers:
- Scientific concepts: biological evolution, microevolution vs macroevolution
- Epistemology: hypothesis vs theory vs scientific law
- Sources of genetic variation: meiosis (crossing over, independent assortment), random fertilization, mutations
- Lamarckism: Law of Use and Disuse, Law of Inheritance of Acquired Characteristics, reasons for rejection
- Lines of evidence for evolution:
  * Fossil record and sedimentary rock stratigraphy
  * Transitional fossils: Archaeopteryx (reptile-bird link) and Tiktaalik (fish-tetrapod link)
  * Comparative anatomy: Homologous structures (pentadactyl limb) vs Analogous structures (convergent evolution)
  * Divergent evolution and adaptive radiation
  * Vestigial structures (coccyx, appendix, plica semilunaris, whale pelvic bones)
  * Biogeography (continental drift, flightless ratite birds)
  * Molecular and biochemical evidence (universal genetic code, cytochrome c homology)
- Darwin's Theory of Natural Selection:
  * Overproduction of offspring and struggle for existence
  * Phenotypic variation and differential reproductive success ("survival of the fittest")
  * Inheritance of advantageous alleles across generations
  * Lamarckism vs Darwinism comparative analysis (giraffe neck length)
  * Contemporary selection: Peppered moth industrial melanism (*Biston betularia*)
  * Contemporary selection: Antibiotic resistance in bacteria (*MRSA*, *MDR-TB*)
  * Contemporary selection: Pesticide / DDT resistance in insects
  * Contemporary selection: Galapagos finch beak morphometrics (*Geospiza fortis*)
  * Modes of selection: directional, stabilizing, disruptive selection
  * Evolutionary fitness concept
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_evolution_natural_selection_common import (
    T,
    finish,
    pick,
    pentadactyl_limb_homology_svg,
    peppered_moth_frequency_svg,
    antibiotic_resistance_selection_svg,
)


# ----------------------------------------------------------------------------
# 01. Evolution Definition: Micro vs Macroevolution
# ----------------------------------------------------------------------------
S01 = "01_evolution_scientific_definition_and_micro_vs_macroevolution"


def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the formal scientific definition of **biological evolution** in modern Life Sciences?",
          "**Descent with modification**: the change in the inherited phenotypic characteristics and allele frequencies of biological populations over successive generations",
          ["The spontaneous generation of living organisms from non-living matter",
           "The rapid mutation of an individual animal's genome within its lifetime",
           "The conscious effort of an organism to adapt to its surroundings"],
          "Evolution is defined genetically as a shift in gene pool allele frequencies over time, producing descent with modification from common ancestors.",
          "Biological evolution is the change in inherited traits of populations over generations."),
        T("How does **microevolution** differ fundamentally in scale from **macroevolution**?",
          "**Microevolution** involves small-scale changes in allele frequencies within a single population over short timeframes, whereas **macroevolution** involves large-scale evolutionary changes resulting in the origin of new species and higher taxonomic groups over geological eras",
          ["Microevolution occurs only in microscopic bacteria, while macroevolution occurs in mammals",
           "Microevolution requires Lamarckian inheritance, while macroevolution uses Darwinian selection",
           "There is no difference; they are completely identical terms"],
          "Microevolution describes intra-population allele shifts (e.g. antibiotic resistance); macroevolution encompasses broad speciation and phylogenetic radiation.",
          "Microevolution is intra-population allele change; macroevolution is large-scale speciation over geological time."),
        T("Which of the following biological phenomena is an empirical example of **microevolution** observable within human lifetimes?",
          "The rapid shift in allele frequencies conferring **antibiotic resistance in *Staphylococcus aureus*** following clinical penicillin use",
          ["The evolutionary origin of flowering plants from green algae",
           "The transition of ancestral aquatic lobe-finned fish into amphibians",
           "The macroevolutionary radiation of mammals after dinosaur extinction"],
          "The emergence of resistant bacterial strains within years is a classic demonstration of observable microevolutionary allele shifts.",
          "Antibiotic resistance evolution in bacteria is a direct example of microevolution."),
    ]
    return finish(seed, 1, S01, pick(seed, v), "concept_explanation", ["biological_evolution_definition", "micro_vs_macroevolution"])


# ----------------------------------------------------------------------------
# 02. Scientific Nature: Hypothesis vs Theory vs Law
# ----------------------------------------------------------------------------
S02 = "02_scientific_nature_of_evolution_hypothesis_theory_and_law"


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In the philosophy of science, what is the precise definition of a **scientific theory** (such as the Theory of Evolution)?",
          "A **well-substantiated, testable explanatory framework** supported by a vast body of verified empirical evidence that explains a major aspect of the natural world",
          ["An unproven hunch, guess, or casual speculation proposed without evidence",
           "A rigid mathematical equation that never changes under any circumstances",
           "A temporary hypothesis that has only been tested once in a laboratory"],
          "In science, a 'theory' is the highest level of explanatory understanding, uniting extensive factual observations, hypotheses, and laws.",
          "A scientific theory is a well-substantiated, testable explanation supported by extensive empirical evidence."),
        T("How does a **scientific hypothesis** differ from a **scientific theory**?",
          "A **hypothesis is a tentative, testable proposed explanation** for a specific phenomenon, whereas a **theory is a comprehensively tested, overarching framework** integrating multiple validated hypotheses",
          ["A hypothesis is always proven true, whereas a theory is always proven false",
           "A hypothesis applies only to physics, while a theory applies to biology",
           "A hypothesis requires no experimentation whatsoever"],
          "Hypotheses are preliminary testable propositions; theories represent mature, rigorously tested syntheses of vast empirical evidence.",
          "A hypothesis is a tentative testable proposition; a theory is a thoroughly tested explanatory framework."),
        T("Why do evolutionary biologists state that 'evolution is both a **fact** and a **theory**'?",
          "The occurrence of inherited change and speciation over geological time is an observable **fact**, while Natural Selection provides the well-substantiated **theory (mechanism)** explaining how it occurs",
          ["Because scientists cannot decide between Darwin and Lamarck",
           "Because the fossil record was proven to be entirely fictional",
           "Because biological evolution violates all known laws of physics and thermodynamics"],
          "The historical reality of descent with modification is an established natural fact; Darwinian natural selection is the explanatory theory.",
          "Evolutionary change is an observed fact; Natural Selection is the explanatory theory."),
    ]
    return finish(seed, 2, S02, pick(seed, v), "epistemology", ["scientific_theory_definition", "fact_vs_theory_evolution"])


# ----------------------------------------------------------------------------
# 03. Sources of Genetic Variation
# ----------------------------------------------------------------------------
S03 = "03_sources_of_genetic_variation_in_populations"


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("State the THREE primary cellular mechanisms that generate **genetic variation** among offspring during sexual reproduction:",
          "**Crossing over** (Prophase I), **Random (independent) assortment of chromosomes** (Metaphase I), and **Random fertilization of gametes**",
          ["Mitotic cytokinesis, protein denaturation, and transpiration",
           "Active transport, osmosis, and capillary adhesion",
           "Transcription, translation, and enzyme denaturation"],
          "Meiotic crossing over shuffles linked alleles, independent assortment generates $2^n$ gametic combinations, and random syngamy compounds zygotic diversity.",
          "Meiotic crossing over, independent assortment, and random fertilization generate genetic variation."),
        T("What is the **sole biological source of entirely NEW genetic alleles** in a population's gene pool upon which natural selection can act?",
          "**Gene (DNA nucleotide) mutations**",
          ["Crossing over during prophase I", "Random assortment of chromosomes", "Mitotic spindle cleavage"],
          "While meiosis reshuffles existing alleles into novel combinations, spontaneous mutations are the exclusive wellspring of novel alleles.",
          "Gene mutations are the sole source of completely new alleles in a gene pool."),
        T("Why is phenotypic and genetic variation within a population essential for the process of natural selection to operate?",
          "Without variation, **all individuals would possess identical survival capabilities**, leaving no selective differential for nature to favor certain traits over others",
          ["Variation ensures that all sexually produced offspring are born completely sterile",
           "Variation forces organisms to stop consuming environmental food",
           "Variation eliminates the need for reproductive gametes"],
          "Natural selection requires differential reproductive success based on heritable variation; a genetically uniform population faces collective extinction under stress.",
          "Heritable variation provides the raw material upon which natural selection acts."),
    ]
    return finish(seed, 3, S03, pick(seed, v), "genetic_variation", ["sources_of_variation_meiosis_mutation", "raw_material_for_selection"])


# ----------------------------------------------------------------------------
# 04. Lamarckism: Law of Use and Disuse
# ----------------------------------------------------------------------------
S04 = "04_lamarckism_law_of_use_and_disuse"


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In 1809, Jean-Baptiste de Lamarck proposed his first evolutionary principle known as the **'Law of Use and Disuse'**. What did this law state?",
          "Organs that are **used frequently and extensively become larger, stronger, and more developed**, while organs that are **not used gradually weaken, shrink, and eventually disappear**",
          ["Organisms mutate their DNA whenever environmental temperature drops",
           "Only organisms with beneficial alleles survive in a struggle for existence",
           "Organisms reproduce exponentially until food resources are exhausted"],
          "Lamarck hypothesized that physiological exertion during an organism's life directly expands body parts, while neglect causes structural atrophy.",
          "Law of Use and Disuse states that used organs enlarge and unused organs degenerate during life."),
        T("Which classic biological example did Lamarck use to illustrate his **Law of Use and Disuse**?",
          "Ancestral short-necked giraffes **continuously stretching their necks** to reach leaves on high acacia tree branches, causing their necks to lengthen during their lifetime",
          ["Peppered moths changing wing color when soot covered tree bark",
           "Bacteria developing resistance after exposure to penicillin",
           "Galapagos finches possessing different beak depths on Daphne Major"],
          "Lamarck argued that continuous muscular stretching during browsing exerted physical force that progressively lengthened the giraffe's neck vertebrae.",
          "Lamarck used giraffes stretching their necks to reach high leaves as his primary example."),
        T("According to Lamarck's Law of Use and Disuse, what was his proposed explanation for the absence of legs in snakes?",
          "Ancestral snakes stopped using their legs when crawling through narrow holes, causing their limbs to **gradually atrophy and disappear through disuse**",
          ["Snakes were born without legs due to a spontaneous homeobox gene mutation",
           "Predators bit off the legs of ancestral snakes until none remained",
           "Legless snakes had higher reproductive fitness during flash floods"],
          "Lamarck claimed that abandoning limb usage in subterranean burrows caused evolutionary limb regression across generations.",
          "Lamarck asserted that snakes lost legs because disuse caused them to shrink and vanish."),
    ]
    return finish(seed, 4, S04, pick(seed, v), "lamarckism", ["law_of_use_and_disuse", "lamarck_giraffe_neck_stretching"])


# ----------------------------------------------------------------------------
# 05. Lamarckism: Inheritance of Acquired Characteristics
# ----------------------------------------------------------------------------
S05 = "05_lamarckism_inheritance_of_acquired_characteristics"


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What was Jean-Baptiste Lamarck's second evolutionary principle, known as the **'Law of Inheritance of Acquired Characteristics'**?",
          "**Phenotypic modifications and structural changes acquired by an organism during its lifetime are directly transmitted to its offspring**",
          ["Only individuals with favorable genetic mutations can reproduce",
           "Offspring inherit 50% of their chromosomes from each biological parent",
           "Acquired traits are destroyed during meiotic reduction division"],
          "Lamarck believed that physical adaptations developed through environmental striving were inherited directly by subsequent generations.",
          "Inheritance of Acquired Characteristics posits that traits acquired during life are inherited by offspring."),
        T("How did Lamarck use his two laws in sequence to explain the evolutionary transition from short-necked ancestors to modern tall giraffes?",
          "Giraffes stretched their necks to reach high leaves, lengthening them (**Use and Disuse**), and this acquired longer neck was **passed on to their offspring**, repeating across generations",
          ["Giraffes with short necks were eaten by lions while long-necked giraffes survived",
           "A single giraffe gave birth to a long-necked mutant that outcompeted all others",
           "Giraffes mated with tall ostriches to produce hybrid long-necked offspring"],
          "Lamarckian evolution: somatic stretching lengthened necks in parent giraffes, which transmitted the acquired length directly to progeny.",
          "Parent giraffes stretched necks during life and transmitted acquired longer necks to progeny."),
        T("Under Lamarckian theory, what would be the expected phenotype of children born to human bodybuilders who developed massive muscular hypertrophy through weightlifting?",
          "The children would be **born with naturally enlarged, muscular physiques without needing to exercise**",
          ["The children would be born with normal, non-muscular infant physiques",
           "The children would be born without any skeletal muscles",
           "The children would inherit altered Y-chromosome nucleotide sequences"],
          "Lamarckism wrongly predicted that somatic muscular adaptations acquired through training would be inherited by offspring at birth.",
          "Lamarckism predicted that muscular adaptations acquired by parents would be inherited at birth."),
    ]
    return finish(seed, 5, S05, pick(seed, v), "lamarckism", ["inheritance_of_acquired_characteristics", "lamarckian_transmission_error"])


# ----------------------------------------------------------------------------
# 06. Scientific Rejection of Lamarckism: Modern Genetics
# ----------------------------------------------------------------------------
S06 = "06_scientific_rejection_of_lamarckism_modern_genetics"


def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why is Lamarck's Theory of Evolution completely **rejected by modern scientific genetics**?",
          "**Acquired phenotypic modifications in somatic cells do NOT alter the DNA nucleotide sequence of gametes (sperm and ova)**, and therefore cannot be inherited by offspring",
          ["Lamarck lived before microscopes were invented by Antonie van Leeuwenhoek",
           "Lamarck only studied plants and never observed animals",
           "DNA molecules break down whenever an animal exercises its muscles"],
          "August Weismann's germ-plasm barrier proved that somatic changes cannot alter germline DNA sequences passed to subsequent generations.",
          "Somatic acquired traits do not alter gametic DNA and cannot be inherited."),
        T("Which famous biological experiment conducted by **August Weismann** in the 1890s decisively disproved Lamarck's inheritance of acquired characteristics?",
          "He **cut off the tails of mice for 22 consecutive generations**, yet every generation of offspring was still born with **normal-length tails**",
          ["He exposed bacteria to ultraviolet radiation to induce mutations",
           "He cross-pollinated smooth and wrinkled pea plants in an Austrian abbey",
           "He measured finch beak depths during a severe Galapagos drought"],
          "Weismann's multi-generational tail amputation demonstrated that physical somatic modifications fail to influence inherited traits.",
          "Weismann's mouse tail amputation experiment disproved the inheritance of acquired traits."),
        T("In modern molecular biology, what cellular barrier prevents acquired somatic changes (e.g. skin tattoos or amputated limbs) from being inherited?",
          "The **separation between somatic cells (body tissues) and germline cells (gametes)**, where only germline DNA is passed to progeny",
          ["The double-layered nuclear membrane of somatic hepatocytes",
           "The Casparian strip of root endodermal cells",
           "The myelin sheath surrounding motor nerve axons"],
          "Genetic inheritance flows strictly through germline gametes; environmental alterations to somatic tissues do not modify gametic genomes.",
          "Only DNA in germline gametes is transmitted to offspring; somatic changes are not inherited."),
    ]
    return finish(seed, 6, S06, pick(seed, v), "lamarckism_rejection", ["weismann_germ_plasm_barrier", "somatic_vs_germline_inheritance"])


# ----------------------------------------------------------------------------
# 07. Fossil Record & Stratigraphy
# ----------------------------------------------------------------------------
S07 = "07_fossil_record_evidence_and_sedimentary_rock_stratigraphy"


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does the geological **fossil record in sedimentary rock strata** provide empirical evidence for biological evolution?",
          "Older sedimentary layers at the bottom contain **simple, primitive ancestral organisms**, while progressively younger upper layers show a chronological transition to **more complex and diverse modern forms**",
          ["All fossil species appear simultaneously in the exact same sedimentary layer",
           "Fossils show that complex mammals existed before any single-celled bacteria",
           "Sedimentary rocks dissolve whenever organic remains are buried in them"],
          "The Law of Superposition and biostratigraphy document an ordered, chronological progression of biological complexity across geological eras.",
          "Sedimentary strata reveal a chronological progression from simple primitive ancestors to complex modern species."),
        T("In sedimentary rock stratigraphy, which fundamental geological law states that in undisturbed rock layers, **the oldest strata lie at the bottom and younger strata lie on top**?",
          "The **Law of Superposition**",
          ["The Law of Independent Assortment", "The Law of Segregation", "The Law of Universal Gravitation"],
          "Nicolaus Steno's Law of Superposition establishes that relative fossil age correlates directly with stratigraphical depth in undisturbed sequences.",
          "The Law of Superposition states that lower sedimentary layers are older than upper layers."),
        T("What radiometric dating technique is commonly utilized by geologists and paleontologists to determine the **absolute age** of volcanic rock strata bracketing fossils?",
          "**Radiometric isotope dating** (e.g. Potassium-Argon / Uranium-Lead decay measuring known half-lives)",
          ["Measuring the temperature of groundwater springs",
           "Counting the number of tree leaves in topsoil",
           "Measuring the pH of ocean rainwater"],
          "Unstable radioactive isotopes decay into stable daughter isotopes at constant half-life rates, providing quantitative calendar ages for rock strata.",
          "Radiometric isotope decay provides absolute dating for fossil-bearing geological strata."),
    ]
    return finish(seed, 7, S07, pick(seed, v), "fossil_evidence", ["sedimentary_stratigraphy_superposition", "radiometric_dating_chronology"])


# ----------------------------------------------------------------------------
# 08. Transitional Fossils: Archaeopteryx (Reptile-Bird Link)
# ----------------------------------------------------------------------------
S08 = "08_transitional_fossils_archaeopteryx_reptile_bird_link"


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why is the fossil organism ***Archaeopteryx lithographica*** classified as a classic **transitional fossil** in evolutionary biology?",
          "It exhibits an anatomical mosaic of **primitive reptilian features** (toothed jaw, long bony tail, claws on forelimbs) and **derived avian (bird) features** (flight feathers, wishbone, wings)",
          ["It is an organism that could breathe both air and water using gills",
           "It is the common ancestor of all living insects and spiders",
           "It lived exclusively in deep marine hydrothermal vent ecosystems"],
          "Transitional fossils display intermediate character states bridging major taxonomic groups, demonstrating evolutionary descent from dinosaurs to birds.",
          "Archaeopteryx displays a mosaic of reptilian traits (teeth, claws, bony tail) and avian traits (feathers, wings)."),
        T("State TWO specific **reptilian skeletal characteristics** retained in the fossil skeleton of *Archaeopteryx*:",
          "**Teeth in the jaws** and a **long bony vertebral tail** (along with claws on wing digits)",
          ["A keratin beak without teeth and a hollow pygostyle",
           "Mammary glands and hair follicles",
           "A three-chambered amphibian heart and moist skin"],
          "Unlike modern toothless birds with fused pygostyles, Archaeopteryx possessed reptilian thecodont teeth and an unfused caudal vertebral column.",
          "Archaeopteryx possessed reptilian teeth, clawed wing digits, and a long bony tail."),
        T("What does the existence of transitional fossils like *Archaeopteryx* prove regarding macroevolutionary transitions?",
          "It demonstrates that **major taxonomic classes (such as birds) evolved gradually from ancestral groups (theropod dinosaurs)** through the accumulation of intermediate traits",
          ["It proves that all living animals originated in the last thousand years",
           "It proves that reptiles were created directly from modern birds",
           "It proves that evolution operates without any genetic changes"],
          "Intermediate fossils physically document macroevolutionary branch points, confirming transitional morphologies predicted by phylogenetic trees.",
          "Transitional fossils confirm that major taxonomic groups evolved from ancestral lineages via intermediate stages."),
    ]
    return finish(seed, 8, S08, pick(seed, v), "fossil_evidence", ["archaeopteryx_transitional_fossil", "reptile_bird_mosaic_anatomy"])


# ----------------------------------------------------------------------------
# 09. Transitional Fossils: Tiktaalik (Fish-Tetrapod Link)
# ----------------------------------------------------------------------------
S09 = "09_transitional_fossils_tiktaalik_fish_tetrapod_transition"


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What macroevolutionary milestone is documented by the transitional fossil ***Tiktaalik roseae*** discovered in 375-million-year-old Devonian rocks?",
          "The evolutionary transition from **aquatic lobe-finned fish to the first four-limbed terrestrial land vertebrates (tetrapods)**",
          ["The transition from single-celled protozoa to multicellular sponges",
           "The origin of modern humans from Australopithecus in Africa",
           "The transition from gymnosperm conifers to flowering angiosperms"],
          "Tiktaalik ('fishapod') documents the anatomical bridge between sarcopterygian fish and early terrestrial amphibians.",
          "Tiktaalik documents the transition from aquatic lobe-finned fish to terrestrial tetrapods."),
        T("State TWO **tetrapod-like morphological adaptations** present in *Tiktaalik* that were absent in earlier aquatic fish:",
          "A **flexible, mobile neck** (loss of opercular bones) and **sturdy fin bones homologous to a wrist, elbow, and shoulder** capable of supporting weight",
          ["Wings with flight feathers and a hollow wishbone",
           "Mammary glands and placenta for nursing young",
           "Compound eyes and a chitinous outer exoskeleton"],
          "Unlike fish with heads fused to shoulders, Tiktaalik had a mobile neck and weight-bearing limb bones that enabled push-ups in shallow swamps.",
          "Tiktaalik possessed a mobile neck and limb bones homologous to a tetrapod wrist and elbow."),
        T("Why was the discovery of *Tiktaalik* considered a major triumph of the **predictive power of evolutionary theory**?",
          "Paleontologists **specifically targeted Devonian sedimentary strata of a precise geological age (~375 Ma) and shallow freshwater environment** where the intermediate was predicted to exist, and found it",
          ["It was discovered purely by accident inside an active basaltic volcano crater yesterday",
           "It matched an ancient mythological sea monster drawing",
           "It proved that terrestrial life originated on the moon"],
          "Neil Shubin and colleagues used phylogenetic predictions and geological maps to select targeted rocks, successfully unearthing the predicted intermediate.",
          "Paleontologists predicted the exact geological age and rock facies to discover Tiktaalik."),
    ]
    return finish(seed, 9, S09, pick(seed, v), "fossil_evidence", ["tiktaalik_fish_tetrapod_transition", "predictive_power_evolution"])


# ----------------------------------------------------------------------------
# 10. Comparative Anatomy: Homologous Structures & Pentadactyl Limb
# ----------------------------------------------------------------------------
S10 = "10_comparative_anatomy_homologous_structures_pentadactyl_limb"


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = pentadactyl_limb_homology_svg(r)
    v = [
        T("In comparative anatomy, what is the precise biological definition of **homologous structures**?",
          "Anatomical structures in different species that share the **same fundamental underlying body plan and embryonic origin**, inherited from a **common ancestor**, though they may perform different functions",
          ["Structures that perform the exact same function but have completely different evolutionary origins",
           "Organs that have completely degenerated and serve no physiological purpose",
           "Structures that are found only in fossil organisms and absent in living animals"],
          "Homology reflects common ancestry: shared developmental and architectural blueprints modified for distinct functions.",
          "Homologous structures share a common ancestral plan and origin, adapted for different functions.", spec),
        T("Which classic anatomical structure across mammals (human arm, bat wing, whale flipper, cat foreleg) represents the textbook example of **homologous organs**?",
          "The **pentadactyl limb** (consisting of the humerus, radius, ulna, carpals, metacarpals, and five phalanges)",
          ["The compound eye with multiple ommatidia",
           "The keratin bill of aquatic ducks and platypuses",
           "The hydrostatic exoskeleton of earthworms"],
          "Despite drastic adaptations for grasping, flight, swimming, or running, all tetrapods share the conserved pentadactyl limb bone arrangement.",
          "The pentadactyl limb across vertebrates is the primary example of homologous structures.", spec),
        T("Why do homologous structures like the pentadactyl limb provide compelling evidence for **divergent evolution**?",
          "It demonstrates that diverse modern vertebrate groups **diverged from a single common ancestral tetrapod**, modifying the ancestral limb plan for different ecological niches",
          ["It proves that bats, humans, and whales mate with each other in nature",
           "It proves that all vertebrate animals must have identical body mass",
           "It proves that bones are made of synthetic plant cellulose"],
          "Conserved bone morphology adapted for grasping, flying, swimming, and running confirms descent with modification from a common ancestor.",
          "Shared skeletal architecture adapted for varied functions confirms divergent evolution from a common ancestor.", spec),
    ]
    return finish(seed, 10, S10, pick(seed, v), "comparative_anatomy", ["homologous_structures_definition", "pentadactyl_limb_divergent_evolution"])


# ----------------------------------------------------------------------------
# 11. Divergent Evolution & Adaptive Radiation
# ----------------------------------------------------------------------------
S11 = "11_divergent_evolution_and_adaptive_radiation"


def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = pentadactyl_limb_homology_svg(r)
    v = [
        T("What is **divergent evolution** in evolutionary biology?",
          "The evolutionary process where two or more related species **become progressively more dissimilar in morphology and function** as they adapt to different ecological niches",
          ["The process where unrelated species develop identical body shapes",
           "The sudden extinction of an entire taxonomic order due to an asteroid",
           "The fusion of two distinct animal genomes into a single hybrid"],
          "Divergent evolution occurs when populations originating from a shared common ancestor accumulate phenotypic differences under divergent selective pressures.",
          "Divergent evolution is related species becoming dissimilar as they adapt to different niches.", spec),
        T("What term designates the rapid divergent evolution of an ancestral species into a **wide variety of descendant species**, each occupying a unique ecological niche?",
          "**Adaptive radiation**", ["Punctuated gradualism", "Convergent mimicry", "Artificial hybridization"],
          "Adaptive radiation occurs when ancestral organisms colonize diverse vacant niches (e.g. Darwin's finches on the Galapagos, Hawaiian honeycreepers).",
          "Adaptive radiation is the rapid diversification of an ancestral lineage into diverse niches.", spec),
        T("How did ancestral terrestrial mammals undergo adaptive radiation regarding their forelimb architecture?",
          "The ancestral pentadactyl limb diverged into a **wing for flight (bats)**, a **flipper for marine propulsion (whales)**, an **elongated arm for tool manipulation (humans)**, and a **sturdy digitigrade leg for running (cats)**",
          ["All terrestrial mammals modified their pentadactyl forelimbs into photosynthetic green leaves",
           "All mammals lost their limbs entirely and became legless",
           "All mammalian limbs fused into a single ventral sucker"],
          "Different functional selection pressures reshuffled bone proportions, transforming the same five-digit limb into wings, flippers, and paws.",
          "Adaptive radiation transformed the ancestral pentadactyl limb into wings, flippers, and paws.", spec),
    ]
    return finish(seed, 11, S11, pick(seed, v), "comparative_anatomy", ["divergent_evolution_definition", "adaptive_radiation_pentadactyl"])


# ----------------------------------------------------------------------------
# 12. Comparative Anatomy: Analogous Structures & Convergent Evolution
# ----------------------------------------------------------------------------
S12 = "12_comparative_anatomy_analogous_structures_convergent_evolution"


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = pentadactyl_limb_homology_svg(r)
    v = [
        T("What is the precise biological definition of **analogous structures** in comparative anatomy?",
          "Structures in different species that perform the **same biological function and appear similar**, but possess **fundamentally different internal anatomical structures and embryonic origins**, resulting from **convergent evolution**",
          ["Structures inherited from a recent common ancestor that have the same bones",
           "Structures that have lost all biological function due to evolutionary disuse",
           "Structures composed entirely of calcium carbonate found only in mollusks"],
          "Analogous structures perform similar tasks (e.g. flight) through different evolutionary pathways without common ancestral origin.",
          "Analogous structures perform similar functions but have different anatomical origins (convergent evolution).", spec),
        T("Which pair of animal organs represents a classic textbook example of **analogous structures**?",
          "The **wings of an insect (composed of chitinous cuticular veins)** and the **wings of a bird (composed of an internal bony pentadactyl skeleton and feathers)**",
          ["The arm of a human and the flipper of a whale",
           "The wing of a bat and the foreleg of a cat",
           "The leaves of an oak tree and the spines of a cactus"],
          "Insect wings and bird wings both enable flight, but insect wings lack bones and develop from epidermal outgrowths, confirming convergent evolution.",
          "The wings of insects and birds are analogous: same flight function, different anatomical origins.", spec),
        T("What is **convergent evolution**, and what environmental factor drives it?",
          "The independent evolution of **similar structural adaptations in unrelated evolutionary lineages** driven by **exposure to similar selective pressures in similar environments**",
          ["The interbreeding of two completely unrelated species to form a fertile hybrid",
           "The gradual loss of complex organs over millions of years of cave dwelling",
           "The rapid mutation of ribosomal RNA during viral epidemics"],
          "Similar hydrodynamic or aerodynamic challenges favor convergent streamline body plans (e.g. sharks, dolphins, ichthyosaurs) in unrelated taxa.",
          "Convergent evolution produces similar adaptations in unrelated taxa under similar selective pressures.", spec),
    ]
    return finish(seed, 12, S12, pick(seed, v), "comparative_anatomy", ["analogous_structures_definition", "convergent_evolution_wings"])


# ----------------------------------------------------------------------------
# 13. Vestigial Structures: Evolutionary Remnants
# ----------------------------------------------------------------------------
S13 = "13_vestigial_structures_evolutionary_remnants"


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In evolutionary anatomy, what is the definition of a **vestigial structure**?",
          "A **reduced, rudimentary anatomical organ or structure** that has lost most or all of its original ancestral function through evolutionary descent",
          ["An organ that is newly evolving to perform a brand-new function in the future",
           "A bone that has fractured and healed incorrectly during an animal's life",
           "A temporary embryonic structure that disappears before birth in all animals"],
          "Vestigial structures are evolutionary baggage: remnants of functional organs in ancestors retained in reduced form.",
          "Vestigial structures are reduced, rudimentary organs that have lost their ancestral function."),
        T("State TWO prominent **vestigial structures in the human body** that provide anatomical evidence of ancestral evolutionary heritage:",
          "The **coccyx (rudimentary tailbone)** and the **vermiform appendix** (or plica semilunaris / wisdom teeth)",
          ["The heart ventricles and pulmonary aorta",
           "The cerebral cortex and spinal cord",
           "The thyroid gland and adrenal cortex"],
          "The human coccyx represents fused remnants of an ancestral tail; the appendix is a reduced remnant of an herbivorous cecum.",
          "Human vestigial structures include the coccyx (tailbone), appendix, and wisdom teeth."),
        T("How do the internal, non-functional **pelvic girdle and femur remnants found buried in the blubber of baleen whales and pythons** support evolution?",
          "They prove that whales and snakes **evolved from four-limbed terrestrial tetrapod ancestors** that possessed functional hind legs for walking",
          ["They prove that whales and snakes are actively evolving legs to walk on land next century",
           "They are caused by modern chemical ocean pollution altering bone development",
           "They show that whales and snakes belong to the same species"],
          "Hidden hindlimb bones in aquatic cetaceans and limbless squamates are inexplicable without descent from four-legged terrestrial ancestors.",
          "Pelvic remnants in whales and pythons demonstrate descent from four-legged terrestrial ancestors."),
    ]
    return finish(seed, 13, S13, pick(seed, v), "vestigial_structures", ["vestigial_structures_definition", "whale_snake_pelvic_remnants"])


# ----------------------------------------------------------------------------
# 14. Biogeographical Evidence: Continental Drift & Ratites
# ----------------------------------------------------------------------------
S14 = "14_biogeographical_evidence_continental_drift_and_ratites"


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **biogeography**, and how does the worldwide geographical distribution of related organisms provide evidence for evolution?",
          "The study of the **geographical distribution of plants and animals**, showing that species are distributed according to their **evolutionary history and the geological movement of tectonic plates (continental drift)**",
          ["The study of how rocks weather into agricultural soils over centuries",
           "The classification of atmospheric weather patterns across continents",
           "The study of ocean currents and their effect on boat navigation"],
          "Biogeography demonstrates that species on isolated landmasses resemble adjacent continental species, modified by evolutionary divergence after continental separation.",
          "Biogeography studies species distribution, reflecting continental drift and common ancestry."),
        T("How does the distribution of large, flightless **ratite birds** across southern continents (Ostrich in Africa, Rhea in South America, Emu in Australia, Kiwi in New Zealand) support evolution?",
          "Their common flightless ancestor lived on the ancient supercontinent of **Gondwana**; when Gondwana broke apart via **continental drift**, the isolated populations diverged into distinct flightless species",
          ["They flew across the wide oceans and deliberately broke their wings upon landing",
           "Human sailors captured ostriches in Africa and selectively bred them in South America",
           "They swam through deep ocean trenches to reach remote southern islands"],
          "Plate tectonics fragmented Gondwana, isolating ratite populations that underwent allopatric divergent evolution into regional endemic ratite species.",
          "Gondwana fragmentation isolated ancestral ratite populations, which diverged into ostriches, rheas, and emus."),
        T("Why are the native mammal faunas of **Australia dominated by marsupials** (kangaroos, koalas), while placental mammals dominate the rest of the world?",
          "Australia broke away from Gondwana **before advanced placental mammals evolved**, allowing isolated ancestral marsupials to undergo extensive adaptive radiation without competition",
          ["Placental mammals cannot survive physiologically in hot arid Australian weather",
           "Marsupials were created on Australia only fifty years ago",
           "Marsupials swam to Australia from South Africa during the Ice Age"],
          "Geographic isolation shielded Australian marsupials from competitive exclusion by placental mammals, enabling them to radiate into all ecological niches.",
          "Early continental isolation allowed Australian marsupials to radiate free from placental competition."),
    ]
    return finish(seed, 14, S14, pick(seed, v), "biogeography", ["biogeographical_evidence", "gondwana_ratite_bird_distribution"])


# ----------------------------------------------------------------------------
# 15. Molecular Evidence: DNA & Cytochrome c
# ----------------------------------------------------------------------------
S15 = "15_molecular_and_biochemical_evidence_dna_and_cytochrome_c"


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does the universality of the **genetic code (DNA, RNA, codons)** across all known living organisms provide evidence for evolution?",
          "All organisms from bacteria to humans share the **exact same four nucleotide bases (A, T, C, G) and identical triplet codon translation rules**, proving descent from a **single universal common ancestor (LUCA)**",
          ["It proves that all living animals were engineered in an artificial factory",
           "It proves that genes cannot mutate or change under any conditions",
           "It shows that DNA is made of inorganic metallic minerals"],
          "A shared triplet genetic code translating identical codons into the same 20 amino acids is compelling evidence of a single common evolutionary origin.",
          "The universal genetic code proves that all living organisms descended from a common ancestor."),
        T("When comparing the amino acid sequence of the respiratory enzyme **cytochrome c** across vertebrates, what pattern reveals evolutionary relatedness?",
          "Species that share a **recent common ancestor have very few amino acid differences** (e.g. humans and chimpanzees have identical sequences), while distantly related species have **many differences**",
          ["All vertebrate animals have completely random, unrelated cytochrome c proteins",
           "Fish and humans share 100% sequence identity, while humans and apes share zero",
           "Cytochrome c is found only in plants and completely absent in animals"],
          "Neutral amino acid substitution rates act as a molecular clock: fewer sequence differences correlate with more recent shared phylogenetic ancestry.",
          "Fewer amino acid differences in cytochrome c indicate more recent common evolutionary ancestry."),
        T("What laboratory technique measures the percentage similarity between the genomes of two species by assessing the thermal melting stability of hybrid double-stranded DNA?",
          "**DNA-DNA hybridization**", ["Amniocentesis", "Karyotyping", "Gram staining"],
          "DNA-DNA hybridization heats hybrid strands; higher thermal denaturation temperatures reflect greater base-pair complementarity and closer phylogenetic kinship.",
          "DNA-DNA hybridization measures genetic similarity and evolutionary relatedness between species."),
    ]
    return finish(seed, 15, S15, pick(seed, v), "molecular_evidence", ["universal_genetic_code_common_ancestor", "cytochrome_c_amino_acid_homology"])


# ----------------------------------------------------------------------------
# 16. Darwin's Theory: Overproduction & Struggle for Existence
# ----------------------------------------------------------------------------
S16 = "16_darwin_theory_overproduction_and_struggle_for_existence"


def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What was Charles Darwin's first fundamental observation regarding the **reproductive capacity** of all living biological species?",
          "Species produce **vastly more offspring than the environment can support (overproduction)**, leading to geometric population potential",
          ["Organisms produce exactly one offspring per breeding lifetime",
           "Species only reproduce when environmental resources are unlimited",
           "Organisms reproduce without requiring any food or energy"],
          "Darwin noted (influenced by Thomas Malthus) that fecundity vastly exceeds environmental carrying capacity, creating inevitable competition.",
          "Darwin's first observation: species produce far more offspring than the environment can support."),
        T("What inevitable ecological consequence arises from the overproduction of offspring combined with **finite environmental resources (food, water, space)**?",
          "A fierce **struggle for existence (competition)** where only a small fraction of individuals survive to adulthood",
          ["The immediate expansion of the Earth's physical landmass",
           "The voluntary cessation of all future reproduction by parents",
           "The conversion of carnivores into herbivorous grazers"],
          "Limited food, territory, and water combined with exponential fecundity inevitably creates intense intraspecific and interspecific competition for survival.",
          "Limited environmental resources create an inevitable struggle for existence among offspring."),
        T("Which British economist's essay on human population growth inspired Charles Darwin to formulate his concept of the 'struggle for existence'?",
          "**Thomas Robert Malthus** (Essay on the Principle of Population)",
          ["Adam Smith (Wealth of Nations)", "Karl Marx (Das Kapital)", "John Maynard Keynes (Macroeconomics)"],
          "Malthus's demonstration that populations grow geometrically while food supplies grow arithmetically provided the catalyst for Darwin's natural selection.",
          "Thomas Malthus's essay on population growth inspired Darwin's struggle for existence."),
    ]
    return finish(seed, 16, S16, pick(seed, v), "darwinism", ["overproduction_of_offspring", "struggle_for_existence_competition"])


# ----------------------------------------------------------------------------
# 17. Darwin's Theory: Variation & Differential Survival
# ----------------------------------------------------------------------------
S17 = "17_darwin_theory_phenotypic_variation_and_differential_survival"


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What was Darwin's second key observation regarding the individuals composing any sexually reproducing natural population?",
          "Individuals within a population exhibit **heritable phenotypic variation** in physical, physiological, and behavioral traits",
          ["All individuals are born as exact genetic clones of each other",
           "Individuals can voluntarily choose their own eye color and height",
           "All organisms possess identical survival adaptations to every predator"],
          "Darwin recognized that natural populations are not uniform: individuals display substantial heritable variations in form, physiology, and behavior.",
          "Darwin observed that individuals in a population exhibit heritable phenotypic variation."),
        T("In Darwinian evolutionary theory, what is the precise meaning of the phrase **'survival of the fittest'** (differential survival)?",
          "Individuals possessing **heritable traits best suited to local environmental selective pressures** are more likely to survive, reproduce, and pass their traits to offspring",
          ["Only the physically largest, strongest, and most aggressive animals survive",
           "Organisms that exercise the most during their lifetime live the longest",
           "Individuals that migrate to the coldest polar regions survive best"],
          "Evolutionary fitness is reproductive success: possessing adaptations that facilitate survival and producing viable offspring under specific environmental pressures.",
          "Survival of the fittest means individuals with advantageous traits survive and reproduce more successfully."),
        T("What acts as the **selective agent** that determines which individual phenotypes survive and reproduce in natural selection?",
          "**Environmental selective pressures** (predators, disease pathogens, droughts, temperature extremes, food competition)",
          ["Human farmers selectively breeding cattle in a barn",
           "The conscious intellectual desire of the animal to improve its species",
           "A random numerical lottery drawn by atmospheric air currents"],
          "Abiotic factors (climate, water) and biotic interactions (predators, parasites, competitors) act as the natural filter favoring adaptive phenotypes.",
          "Environmental pressures (predators, climate, food scarcity) act as natural selective agents."),
    ]
    return finish(seed, 17, S17, pick(seed, v), "darwinism", ["phenotypic_variation_darwin", "differential_survival_reproductive_fitness"])


# ----------------------------------------------------------------------------
# 18. Darwin's Theory: Inheritance of Favorable Alleles
# ----------------------------------------------------------------------------
S18 = "18_darwin_theory_inheritance_of_favorable_alleles"


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the generational consequence when individuals with advantageous phenotypic traits survive and reproduce at higher rates?",
          "They pass the **alleles for their favorable adaptations to their offspring**, causing the **frequency of favorable alleles to increase in the gene pool over successive generations**",
          ["All unfavorable alleles immediately disappear within one single night",
           "The offspring are born as completely different taxonomic classes",
           "The population stops experiencing any further genetic mutations"],
          "Differential reproduction shifts gene pool frequencies: favorable alleles become more prevalent over time, driving adaptive evolution of the population.",
          "Surviving individuals pass advantageous alleles to offspring, increasing their frequency in the gene pool."),
        T("In Darwinian natural selection, what entity **evolves** over time?",
          "The **population** evolves over generations; individual organisms do **NOT** evolve during their lifetimes",
          ["The individual organism evolves during its own lifetime",
           "Only dead fossilized bones evolve underground",
           "The physical planetary crust evolves into organic tissue"],
          "A fundamental biological law: natural selection acts on individual phenotypes, but evolution occurs only at the level of populations over generations.",
          "Populations evolve over generations; individual organisms do not evolve."),
        T("How does modern population genetics (the **Modern Synthesis**) integrate Charles Darwin's theory with Gregor Mendel's genetics?",
          "It defines evolution as the **change in allele frequencies in a population's gene pool over time**, explaining Darwinian variation through **Mendelian alleles and DNA mutations**",
          ["It proves that Mendel was completely wrong about dominant and recessive alleles",
           "It proves that Lamarckian use and disuse is the primary driver of genetics",
           "It combines biology with astrology to predict future speciation events"],
          "The Modern Synthesis fused Darwinian selection with Mendelian population genetics, providing the molecular mechanism of inheritance Darwin lacked.",
          "The Modern Synthesis explains Darwinian selection as changes in gene pool allele frequencies over time."),
    ]
    return finish(seed, 18, S18, pick(seed, v), "darwinism", ["inheritance_of_favorable_alleles", "populations_evolve_not_individuals"])


# ----------------------------------------------------------------------------
# 19. Natural Selection vs Lamarckism: Giraffe Neck Length
# ----------------------------------------------------------------------------
S19 = "19_natural_selection_vs_lamarckism_giraffes_neck_length"


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does **Darwin's Theory of Natural Selection** explain how modern giraffes evolved long necks?",
          "Ancestral populations had **pre-existing phenotypic variation** in neck length; during food scarcity, **longer-necked giraffes reached high leaves, survived, and reproduced**, passing long-neck alleles to offspring",
          ["All giraffes had identical short necks that lengthened because they stretched them during life",
           "Short-necked giraffes decided to stop eating leaves and became zebras",
           "A chemical in acacia leaves mutated short-necked giraffe embryos into long-necked giraffes"],
          "Darwinism relies on pre-existing heritable variation: natural selection favored longer-necked variants during drought, shifting population allele frequency.",
          "Darwinism: pre-existing neck length variation resulted in differential survival of longer-necked variants."),
        T("In contrast, what erroneous mechanism was proposed by **Lamarck** to explain giraffe neck elongation?",
          "Short-necked ancestors **stretched their necks during their lifetime** to reach higher leaves, causing their necks to lengthen (**use and disuse**), and passed this **acquired longer neck to their offspring**",
          ["Long-necked giraffes migrated from the Arctic Circle to Africa",
           "Giraffes mated with tall trees to produce long-necked hybrids",
           "Giraffes were created with long necks and never changed"],
          "Lamarck incorrectly invoked somatic stretching during life and the transmission of acquired characteristics, which is genetically impossible.",
          "Lamarckism: stretching during life lengthened necks, and this acquired trait was passed to offspring."),
        T("Complete the CAPS comparison matrix: Lamarck attributed evolutionary change to **internal need and striving during an individual's life**, whereas Darwin attributed it to:",
          "**Pre-existing heritable genetic variation and environmental selective pressures acting on populations over generations**",
          ["Spontaneous generation of new body parts from swamp mud",
           "The total absence of any competition between organisms",
           "The inheritance of surgically amputated limbs"],
          "The essential divide: Lamarckian adaptation is individual somatic striving; Darwinian adaptation is population differential survival based on variation.",
          "Darwin attributed change to pre-existing heritable variation and differential survival over generations."),
    ]
    return finish(seed, 19, S19, pick(seed, v), "darwin_vs_lamarck", ["giraffe_neck_darwin_vs_lamarck", "pre_existing_variation_vs_striving"])


# ----------------------------------------------------------------------------
# 20. Contemporary Selection: Peppered Moth Industrial Melanism
# ----------------------------------------------------------------------------
S20 = "20_contemporary_selection_peppered_moth_industrial_melanism"


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = peppered_moth_frequency_svg(r)
    v = [
        T("In the classic study of the Peppered Moth (***Biston betularia***) in 19th-century Britain, why did the dark (melanic) moth morph rapidly increase in frequency in industrial areas?",
          "Industrial coal soot blackened tree trunks and killed pale lichens, making **dark moths camouflaged against bird predators while light moths were heavily predated**",
          ["The soot caused an immediate, targeted genetic mutation turning white wings black",
           "Light moths absorbed coal dust through their wings and turned black during life",
           "Dark moths were immune to freezing winter snow storms"],
          "Industrial melanism is a classic demonstration of natural selection: selective bird predation shifted morph frequency in response to soot camouflage.",
          "Soot-blackened trees camouflaged dark moths from bird predators, increasing dark morph survival and allele frequency.", spec),
        T("What happened to the morph frequencies of *Biston betularia* after the passage of the Clean Air Acts in the 1950s reduced soot pollution and allowed pale lichens to regrow?",
          "The frequency of the **light-colored morph increased significantly**, while the dark melanic morph declined, reversing the previous evolutionary trend",
          ["All peppered moths went extinct within two years",
           "Both dark and light morphs merged into a single yellow morph",
           "The dark moths continued increasing until reaching 100% in all forests"],
          "Reversal of environmental selection pressure demonstrated that natural selection is dynamic: clean bark restored the camouflage advantage to light morphs.",
          "Clean air allowed lichens to regrow, restoring the selective advantage to light-colored moths.", spec),
        T("Did the coal soot pollution *cause* the mutation for the dark wing allele in the peppered moth population?",
          "**No**: the dark melanic allele was **already present at very low frequency as a pre-existing rare mutation** before the industrial revolution; pollution simply acted as the **selective pressure** favoring it",
          ["Yes: coal smoke chemicals mutated every single moth caterpillar directly into dark adults",
           "Yes: the adult moths consciously painted their wings black to match the trees",
           "No: dark moths were imported from tropical South American rainforests"],
          "Crucial evolutionary concept: environmental selective agents do NOT induce the mutations that confer survival; they merely select among pre-existing variants.",
          "The dark allele existed as a rare pre-existing mutation; soot pollution acted as the selective agent favoring it.", spec),
    ]
    return finish(seed, 20, S20, pick(seed, v), "contemporary_selection", ["peppered_moth_industrial_melanism", "selective_predation_camouflage"])


# ----------------------------------------------------------------------------
# 21. Contemporary Selection: Antibiotic Resistance in Bacteria
# ----------------------------------------------------------------------------
S21 = "21_contemporary_selection_antibiotic_resistance_in_bacteria"


def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = antibiotic_resistance_selection_svg(r)
    v = [
        T("Explain how a bacterial population (e.g. *Staphylococcus aureus* or *Mycobacterium tuberculosis*) evolves **resistance to antibiotic drugs** through natural selection:",
          "A rare **random mutation confers pre-existing resistance** in a few bacteria $\\rightarrow$ Antibiotic application kills susceptible bacteria $\\rightarrow$ **Resistant bacteria survive, multiply, and pass resistance alleles to offspring** $\\rightarrow$ Entire population becomes resistant (MRSA, MDR-TB)",
          ["The antibiotic physically trains bacteria to build stronger cell walls during their lifetime",
           "Bacteria drink the antibiotic as a nutritious beverage to grow larger",
           "The human body's immune system turns into resistant bacteria"],
          "Antibiotics exert massive selective pressure: non-resistant strains perish, leaving resistant mutants to proliferate unimpeded.",
          "Antibiotics kill sensitive bacteria; pre-existing resistant mutants survive and multiply, dominating the population.", spec),
        T("Why is failing to complete a full prescribed course of antibiotics a major driver of antibiotic resistance evolution?",
          "It kills only the most sensitive bacteria, leaving **partially resistant bacteria alive to mutate, multiply, and establish a fully resistant bacterial population**",
          ["It causes the human patient to become allergic to all food",
           "It makes the antibiotic chemically convert into a dangerous viral pathogen",
           "It allows red blood cells to escape into the urinary tract"],
          "Sub-lethal antibiotic exposure selectively eliminates weak competitors, providing ideal growth conditions for partially resistant strains to evolve full resistance.",
          "Stopping antibiotics early leaves partially resistant bacteria alive to multiply and spread resistance.", spec),
        T("Does the clinical application of penicillin or methicillin *induce or cause* the genetic mutation for resistance in bacteria?",
          "**No**: the mutation occurs **randomly and spontaneously prior to antibiotic exposure**; the antibiotic acts strictly as a **selective agent** that eliminates non-resistant individuals",
          ["Yes: antibiotics chemically rewrite bacterial plasmid DNA to create resistance",
           "Yes: bacteria consciously decide to mutate when they detect penicillin",
           "No: bacteria never possess DNA and mutate through RNA only"],
          "Luria and Delbrück's fluctuation test proved that mutations are random and pre-adaptive; environmental antibiotics merely select among existing variants.",
          "Mutations for resistance arise randomly before drug exposure; antibiotics act as the selective filter.", spec),
    ]
    return finish(seed, 21, S21, pick(seed, v), "contemporary_selection", ["antibiotic_resistance_natural_selection", "mrsa_mdr_tb_evolution"])


# ----------------------------------------------------------------------------
# 22. Contemporary Selection: Pesticide / DDT Resistance in Insects
# ----------------------------------------------------------------------------
S22 = "22_contemporary_selection_pesticide_resistance_in_insects"


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("When agricultural farmers spray crops with a chemical insecticide (e.g. DDT or organophosphates), why does the chemical become **progressively less effective over several seasons**?",
          "Insects with **rare pre-existing mutations (e.g. detoxifying enzymes or insensitive nerve receptors) survive spraying**, reproduce, and pass resistance alleles to progeny, until the **entire insect population is resistant**",
          ["The insecticide evaporates into the upper stratosphere within one hour",
           "The crop plants absorb the insecticide and convert it into glucose sugar",
           "Insects consciously learn to hold their breath whenever tractor sprayers arrive"],
          "Repeated insecticide spraying acts as an intense selective filter, concentrating resistance alleles in pest populations within a few generations.",
          "Insecticides kill susceptible pests; resistant mutants survive and pass resistance alleles to offspring.", None),
        T("In malaria-endemic regions of South Africa (e.g. Limpopo, Mpumalanga), how has natural selection influenced *Anopheles* mosquito populations exposed to indoor residual spraying (IRS)?",
          "It has driven the **natural selection of DDT- and pyrethroid-resistant mosquito strains**, necessitating rotation with alternative chemical insecticide classes",
          ["It has caused all mosquitoes to transform into harmless dragonflies",
           "It has eliminated all mosquito populations permanently from Africa",
           "It has forced mosquitoes to feed exclusively on plant nectar"],
          "Chemical vector control exerts powerful directional selection, driving rapid emergence of kdr target-site mutations in *Anopheles* vectors.",
          "Continuous spraying selects for insecticide-resistant Anopheles mosquito strains.", None),
        T("State ONE agricultural strategy to prevent or delay the evolution of pesticide resistance in crop pests:",
          "**Rotating between chemical pesticides with different biochemical modes of action** and planting untreated **refuge zones** to preserve susceptible alleles",
          ["Spraying ten times higher chemical concentrations every single day without rotation",
           "Flooding all agricultural fields with boiling saltwater",
           "Covering all outdoor farm fields with airtight plastic tarps"],
          "Pesticide rotation and planting untreated refuges maintain susceptible alleles in the gene pool, diluting homozygous resistance genotypes.",
          "Rotating pesticide classes and maintaining untreated refuge zones delays resistance evolution.", None),
    ]
    return finish(seed, 22, S22, pick(seed, v), "contemporary_selection", ["pesticide_ddt_resistance", "refuge_zones_resistance_management"])


# ----------------------------------------------------------------------------
# 23. Contemporary Selection: Galapagos Finch Beak Evolution (Grant Study)
# ----------------------------------------------------------------------------
S23 = "23_contemporary_selection_galapagos_finch_beak_evolution"


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In their famous long-term field study on the Galapagos island of Daphne Major, what did Peter and Rosemary Grant observe in medium ground finches (***Geospiza fortis***) during the **severe 1977 drought**?",
          "Small, soft seeds became scarce and only large, hard woody seeds (*Tribulus cistoides*) remained; **finches with deeper, larger beaks cracked the hard seeds, survived, and passed large-beak alleles to offspring**, increasing mean beak depth in the next generation",
          ["Finches with small beaks stretched their beaks longer during the drought",
           "All finches on the island died of starvation within one week",
           "Finches transformed into marine seabirds and began catching fish"],
          "The Grants documented real-time directional selection: drought favored large-beaked variants capable of cracking tough drought-resistant seeds.",
          "Drought favored finches with deeper, larger beaks capable of cracking tough seeds, increasing mean beak size.", None),
        T("What happened to the mean beak depth of *Geospiza fortis* finches on Daphne Major when exceptionally heavy rainfall returned during the **1982–1983 El Niño event**?",
          "Small, soft seeds became abundant again; **smaller-beaked finches survived better and reproduced more**, causing mean population beak depth to **decrease**",
          ["Beak depth increased five times larger than before",
           "All finches developed serrated teeth like reptiles",
           "The finches stopped reproducing and went extinct"],
          "Changing ecological conditions reversed the selective advantage, demonstrating that natural selection tracks dynamic environmental shifts.",
          "Abundant soft seeds during El Niño favored smaller beaks, reducing mean population beak depth.", None),
        T("What critical scientific principle regarding natural selection was demonstrated by the Grants' multi-decade study of Galapagos finches?",
          "Natural selection is a **measurable, dynamic, and reversible process** that can produce significant evolutionary change **within observable ecological timeframes**",
          ["Natural selection operates only over millions of years and cannot be observed",
           "Bird beak shapes are determined entirely by random chance and not by food",
           "Evolution occurs through Lamarckian use and disuse in birds"],
          "The Grants proved that natural selection acts rapidly and measurably on natural populations in response to real-time climatic oscillations.",
          "Natural selection is directly observable and measurable in wild populations across seasonal shifts.", None),
    ]
    return finish(seed, 23, S23, pick(seed, v), "contemporary_selection", ["grant_finch_beak_study", "directional_selection_drought_el_nino"])


# ----------------------------------------------------------------------------
# 24. Modes of Natural Selection: Directional, Stabilizing, Disruptive
# ----------------------------------------------------------------------------
S24 = "24_types_of_natural_selection_stabilizing_directional_disruptive"


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How do the three classical modes of natural selection—**Directional, Stabilizing, and Disruptive selection**—differ in their effect on a population's phenotypic distribution curve?",
          "**Directional**: favors one extreme phenotype, shifting the mean curve; **Stabilizing**: favors intermediate phenotypes, narrowing the curve; **Disruptive**: favors both phenotypic extremes over the intermediate, creating a bimodal curve",
          ["Directional eliminates all phenotypes; Stabilizing causes immediate speciation; Disruptive eliminates mutations",
           "All three modes produce identical changes in the phenotypic distribution curve",
           "Directional occurs only in plants, while Stabilizing occurs only in bacteria"],
          "Directional shifts the distribution toward an optimum extreme; stabilizing reduces variance around an intermediate mean; disruptive splits the mean into two modes.",
          "Directional shifts mean to one extreme; Stabilizing favors the intermediate; Disruptive favors both extremes."),
        T("Which mode of natural selection is illustrated by human birth weight, where infants of **intermediate weight (~3,0 to 3,5 kg)** have higher survival rates than very small or very large babies?",
          "**Stabilizing selection**", ["Directional selection", "Disruptive selection", "Artificial selection"],
          "Stabilizing selection penalizes extremes: low-birth-weight babies face hypothermia/infections, while oversized babies face birth canal dystocia.",
          "Human birth weight is a classic example of stabilizing selection favoring intermediate phenotypes.", None),
        T("Which mode of natural selection is illustrated by African seedcracker finches (*Pyrenestes ostrinus*), where birds with **either very large beaks (for hard seeds) or very small beaks (for soft seeds)** survive, while intermediate-beaked birds starve?",
          "**Disruptive (diversifying) selection**",
          ["Stabilizing selection", "Directional selection", "Lamarckian selection"],
          "Disruptive selection favors both extreme morphs when resources are bimodal, penalizing intermediate morphs that are inefficient at cracking both seed types.",
          "Bimodal seed availability drives disruptive selection, favoring large and small beaks over intermediate ones.", None),
    ]
    return finish(seed, 24, S24, pick(seed, v), "selection_modes", ["modes_of_natural_selection", "directional_stabilizing_disruptive"])


# ----------------------------------------------------------------------------
# 25. Evolutionary Fitness & Selective Pressures
# ----------------------------------------------------------------------------
S25 = "25_fitness_concept_and_adaptation_to_selective_pressures"


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In evolutionary biology, what is the precise scientific definition of an organism's **fitness (Darwinian fitness)**?",
          "The **relative reproductive success** of an individual: measured by the **proportion of viable, fertile offspring** contributed to the gene pool of the next generation",
          ["The physical strength, muscle mass, and running speed of an animal",
           "The chronological lifespan of an organism in calendar years",
           "The total number of food calories consumed per day"],
          "Fitness is strictly a measure of genetic contribution to future generations: an organism that lives long but leaves no offspring has an evolutionary fitness of zero.",
          "Darwinian fitness is measured by the relative contribution of fertile offspring to the next generation."),
        T("Why does an animal with immense muscular strength and longevity have an evolutionary fitness of **ZERO** if it is biologically sterile?",
          "Because it **contributes zero alleles to the next generation's gene pool**, leaving no evolutionary legacy regardless of physical prowess",
          ["Because its bones cannot be preserved in sedimentary rocks",
           "Because natural selection only operates on microorganisms",
           "Because sterility causes immediate cellular decomposition"],
          "Natural selection tracks allele frequencies across generations; without reproductive transmission, phenotypic traits cannot propagate.",
          "A sterile individual has zero fitness because it cannot pass alleles to subsequent generations."),
        T("What is a biological **adaptation** in the context of natural selection?",
          "An **inherited structural, physiological, or behavioral trait** that enhances an organism's ability to survive and reproduce under specific selective pressures",
          ["A physical injury or scar sustained during an animal's adult lifetime",
           "A chemical pollutant absorbed from contaminated river water",
           "A deliberate mental decision to change biological species"],
          "Adaptations are heritable features shaped by historical natural selection that enhance organismal function and reproductive fitness in a specific environment.",
          "An adaptation is an inherited trait that enhances survival and reproductive success in an environment."),
    ]
    return finish(seed, 25, S25, pick(seed, v), "fitness_adaptation", ["darwinian_fitness_definition", "adaptation_selective_pressures"])


# ----------------------------------------------------------------------------
# BUILDERS DICTIONARY & SUBSKILLS REGISTRATION (01 - 25)
# ----------------------------------------------------------------------------
BUILDERS_01_25 = {
    S01: builder_01,
    S02: builder_02,
    S03: builder_03,
    S04: builder_04,
    S05: builder_05,
    S06: builder_06,
    S07: builder_07,
    S08: builder_08,
    S09: builder_09,
    S10: builder_10,
    S11: builder_11,
    S12: builder_12,
    S13: builder_13,
    S14: builder_14,
    S15: builder_15,
    S16: builder_16,
    S17: builder_17,
    S18: builder_18,
    S19: builder_19,
    S20: builder_20,
    S21: builder_21,
    S22: builder_22,
    S23: builder_23,
    S24: builder_24,
    S25: builder_25,
}

SUBSKILLS_01_25 = list(BUILDERS_01_25.keys())

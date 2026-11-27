"""Grade 12 Life Sciences: Genetics and Inheritance - Archetypes 01 to 25.

Fully compliant with South African National Curriculum Standards:
- Topic: Genetics and inheritance (Chapter 5)
- Subskills 01 to 25
- Vector 2D / Graph SVG diagrams
- 100% deterministic Python logic, zero LLM calls
- Complies with 6-Pillar Generator Contract and Strict Anti-Leak Law
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_genetics_inheritance_common import (
    T,
    finish,
    pick,
    punnett_monohybrid_svg,
    punnett_dihybrid_svg,
    abo_blood_chart_svg,
    sex_chromosomes_svg,
)

# ----------------------------------------------------------------------------
# 01. Genetic Terminology
# ----------------------------------------------------------------------------
S01 = "01_genetic_terminology_genes_alleles_loci_homozygous_heterozygous"


def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What biological term describes alternative forms of a specific gene that occupy the identical locus on homologous chromosomes?",
          "**Alleles**", ["Chromatids", "Codons", "Histones"],
          "Alleles are nucleotide sequence variants of the same gene located at corresponding loci on homologous chromosomes.",
          "Alleles represent alternative versions of the same gene."),
        T("Which term designates an individual possessing two identical alleles at a given gene locus (e.g. $TT$ or $tt$)?",
          "**Homozygous** (pure-breeding)", ["Heterozygous", "Hemizygous", "Polygenic"],
          "An organism with two identical alleles for a locus is homozygous.",
          "Homozygous refers to identical alleles."),
        T("What genetic term describes an organism that possesses two different alleles for a specific trait (e.g. $Tt$)?",
          "**Heterozygous** (hybrid)", ["Homozygous", "Aneuploid", "Polyploid"],
          "A heterozygote contains non-identical alleles at a specific homologous locus.",
          "Heterozygous indicates differing alleles."),
    ]
    return finish(seed, 1, S01, pick(seed, v), "concept_explanation", ["alleles_definition", "homozygous_vs_heterozygous"])


# ----------------------------------------------------------------------------
# 02. Genotype versus Phenotype
# ----------------------------------------------------------------------------
S02 = "02_genotype_versus_phenotype_definitions_and_distinctions"


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How is an organism's **phenotype** defined in genetics?",
          "The observable physical and physiological appearance or characteristics of an organism, determined by its genotype and environment",
          ["The complete list of all base pairs in nuclear chromatin",
           "The exact sequence of transfer RNA molecules",
           "The total number of pairs of autosomes"],
          "Phenotype is the expressed observable morphological or physiological trait produced by gene expression interacting with the environment.",
          "Phenotype refers to physical appearance or expression."),
        T("What does the genetic term **genotype** represent?",
          "The specific genetic composition or allele combination of an organism for a particular trait (e.g. $Bb$)",
          ["The external coloration and height of the mature organism",
           "The metabolic rate under environmental stress",
           "The total mass of synthesized ribosomal proteins"],
          "Genotype is the symbolic allele constitution present at specific gene loci in an organism's genome.",
          "Genotype represents the underlying allele combination."),
        T("If a pea plant has the genotype $Tt$ for stem length where tall ($T$) is completely dominant over dwarf ($t$), what is its phenotype?",
          "**Tall stem**", ["Dwarf stem", "Medium intermediate height", "Branching shrub"],
          "Under complete dominance, the presence of one dominant allele ($T$) produces the tall phenotype.",
          "The dominant allele $T$ masks the recessive allele $t$."),
    ]
    return finish(seed, 2, S02, pick(seed, v), "concept_explanation", ["genotype_vs_phenotype", "dominant_phenotype_masking"])


# ----------------------------------------------------------------------------
# 03. Mendel's Experiments & Seven Traits
# ----------------------------------------------------------------------------
S03 = "03_mendels_experiments_seven_pea_traits_and_true_breeding_p1"


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    traits = [
        ("plant height", "tall ($T$)", "dwarf ($t$)"),
        ("seed shape", "round ($R$)", "wrinkled ($r$)"),
        ("seed colour", "yellow ($Y$)", "green ($y$)"),
        ("pod shape", "inflated ($I$)", "constricted ($i$)"),
    ]
    r = random.Random(seed)
    chosen_trait, dom, rec = traits[r.randint(0, len(traits) - 1)]

    v = [
        T(f"Why did Gregor Mendel select garden pea plants (*Pisum sativum*) for his foundational hybridization investigations?",
          "They have distinct contrasting characteristics, short life cycles, produce abundant offspring, and can easily be self- or cross-pollinated",
          ["They possess only two chromosomes and reproduce exclusively by vegetative cloning",
           "They are polyploid organisms with over 200 alleles per locus",
           "They produce seeds without requiring meiotic division"],
          "Garden peas offered clear binary polymorphic traits, rapid generations, and controllable pollination.",
          "Pea plants grow quickly and display clear contrasting traits."),
        T(f"In Mendel's experiments on {chosen_trait}, what happened when he cross-pollinated true-breeding {dom} plants with true-breeding {rec} plants to produce the $F_1$ generation?",
          f"**100% of the $F_1$ offspring displayed the {dom} phenotype**",
          [f"100% of the offspring displayed the {rec} phenotype",
           f"50% were {dom} and 50% were {rec}",
           "Offspring exhibited an intermediate blended phenotype"],
          f"Crossing homozygous dominant with homozygous recessive produces 100% heterozygous $F_1$ displaying the dominant trait.",
          f"All $F_1$ hybrids show the dominant phenotype."),
        T("What procedure did Mendel perform on the pea flowers to prevent self-pollination during artificial cross-fertilization?",
          "**Emasculation** (removing the immature anthers before pollen release)",
          ["Removing all sepals and petals", "Boiling the stigmas in alcohol", "Exposing the ovules to ultraviolet light"],
          "Mendel excised the immature stamens (anthers) to prevent self-pollination before dusting with desired pollen.",
          "Removing anthers prevents premature self-pollination."),
    ]
    return finish(seed, 3, S03, pick(seed, v), "concept_explanation", ["mendel_experimental_design", "true_breeding_p1_generation"])


# ----------------------------------------------------------------------------
# 04. Mendel's First Law of Segregation
# ----------------------------------------------------------------------------
S04 = "04_mendels_first_law_of_segregation_meiotic_separation_of_alleles"


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("State **Mendel's First Law of Inheritance (the Law of Segregation)**.",
          "Each characteristic is controlled by two alleles which separate during meiosis so that each gamete contains only one allele for that characteristic",
          ["Genes on different chromosomes pair up permanently during interphase",
           "All dominant alleles migrate to one pole while recessive alleles migrate to the opposite pole",
           "Offspring always inherit two copies of each allele exclusively from the male parent"],
          "Mendel's Principle of Segregation asserts that allele pairs separate during anaphase of meiosis into separate haploid gametes.",
          "Alleles separate during gamete formation so each gamete carries one allele."),
        T("During which meiotic stage does the physical separation (segregation) of homologous alleles occur?",
          "**Anaphase I** (when homologous chromosome pairs separate)",
          ["Telophase II", "Prophase I", "Interphase S-phase"],
          "Homologous chromosomes bearing maternal and paternal alleles segregate to opposite poles during Anaphase I.",
          "Segregation occurs when homologous chromosomes separate in Anaphase I."),
        T("If an individual has the heterozygous genotype $Aa$, what percentage of their mature haploid gametes will carry the recessive allele $a$?",
          "**50%**", ["25%", "75%", "100%"],
          "Meiotic segregation produces equal numbers of gametes carrying allele $A$ (50%) and allele $a$ (50%).",
          "Equal segregation yields a 1:1 gamete ratio (50% each)."),
    ]
    return finish(seed, 4, S04, pick(seed, v), "concept_explanation", ["law_of_segregation", "meiotic_allele_separation"])


# ----------------------------------------------------------------------------
# 05. Mendel's Second Law of Dominance
# ----------------------------------------------------------------------------
S05 = "05_mendels_second_law_of_dominance_masking_of_recessive_alleles"


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("State **Mendel's Law of Dominance**.",
          "When two homozygous organisms with contrasting characteristics are crossed, only the dominant characteristic appears in the $F_1$ generation while the recessive characteristic is masked",
          ["All traits in offspring are intermediate mixtures of parental traits",
           "Recessive alleles are permanently destroyed when paired with dominant alleles",
           "Gametes must receive dominant alleles in order to be viable"],
          "The Law of Dominance explains that in a heterozygote, the dominant allele masks the phenotypic expression of the recessive allele.",
          "In a heterozygote, the dominant allele masks the recessive allele."),
        T("Under what condition is a **recessive allele** expressed in an organism's phenotype?",
          "Only when the organism is **homozygous recessive** (possessing two copies of the recessive allele, e.g. $tt$)",
          ["Whenever a dominant allele is present in the genotype",
           "Only during embryonic development and never in adulthood",
           "Only in male individuals carrying an active Y chromosome"],
          "Recessive traits require two recessive alleles to be phenotypically observable.",
          "Recessive phenotypes only show when homozygous."),
        T("Why does a recessive phenotype reappear in the $F_2$ generation when heterozygous $F_1$ individuals are crossed?",
          "The recessive alleles segregate during gamete formation and can reunite as homozygous recessive ($tt$) in 25% of the offspring",
          ["The dominant alleles undergo reverse mutation back into recessive alleles",
           "The environment alters the genetic code of the zygote",
           "Meiosis forces half of all chromosomes to dissolve"],
          "Segregation and random fertilization allow recessive alleles to pair together ($tt$) with a probability of 1 in 4.",
          "Recessive alleles segregate cleanly and pair up in 25% of F2 zygotes."),
    ]
    return finish(seed, 5, S05, pick(seed, v), "concept_explanation", ["law_of_dominance", "recessive_allele_expression"])


# ----------------------------------------------------------------------------
# 06. Monohybrid Cross: Homozygous Dominant x Recessive
# ----------------------------------------------------------------------------
S06 = "06_monohybrid_cross_complete_dominance_homozygous_dominant_x_recessive"


def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = punnett_monohybrid_svg(("B", "B"), ("b", "b"), ("Bb", "Bb", "Bb", "Bb"), "Black ($BB$) x Brown ($bb$) Fur", r)
    v = [
        T("In guinea pigs, black fur ($B$) is completely dominant over brown fur ($b$). In a cross between a homozygous black guinea pig ($BB$) and a homozygous brown guinea pig ($bb$), what is the expected genotypic ratio of the $F_1$ generation?",
          "**100% $Bb$ (heterozygous)**",
          ["50% $BB$ : 50% $bb$", "25% $BB$ : 50% $Bb$ : 25% $bb$", "75% $Bb$ : 25% $bb$"],
          "All offspring receive allele $B$ from the homozygous black parent and allele $b$ from the brown parent.",
          "All F1 offspring inherit B and b.", svg, "Monohybrid Cross F1 Generation"),
        T("In the monohybrid cross shown between homozygous dominant ($BB$) and homozygous recessive ($bb$), what percentage of the $F_1$ offspring will have black fur?",
          "**100% black fur**",
          ["75% black fur", "50% black fur", "25% black fur"],
          "Because $B$ is dominant over $b$, all $Bb$ individuals exhibit black fur.",
          "Heterozygous Bb produces 100% dominant black phenotype.", svg, "Monohybrid Cross F1 Generation"),
        T("What gametes are produced by the homozygous black parent ($BB$)?",
          "**100% of gametes carry allele $B$**",
          ["50% carry $B$ and 50% carry $b$", "100% carry allele $b$", "Gametes carry both $BB$ together"],
          "A homozygous $BB$ individual produces gametes carrying only allele $B$.",
          "Homozygous dominant individuals produce only dominant allele gametes.", svg, "Monohybrid Cross F1 Generation"),
    ]
    return finish(seed, 6, S06, pick(seed, v), "genetic_cross", ["monohybrid_cross_homozygous_parents", "f1_uniformity"])


# ----------------------------------------------------------------------------
# 07. Monohybrid Cross: F1 Self-Cross (3:1 Phenotypic Ratio)
# ----------------------------------------------------------------------------
S07 = "07_monohybrid_cross_complete_dominance_heterozygous_f1_self_cross_3_to_1"


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = punnett_monohybrid_svg(("T", "t"), ("T", "t"), ("TT", "Tt", "Tt", "tt"), "Tall ($Tt$) x Tall ($Tt$)", r)
    v = [
        T("Two heterozygous tall pea plants ($Tt$) are crossed. What is the expected **phenotypic ratio** among their $F_2$ offspring?",
          "**3 Tall : 1 Dwarf**",
          ["1 Tall : 2 Medium : 1 Dwarf", "1 Tall : 1 Dwarf", "4 Tall : 0 Dwarf"],
          "Genotypes $TT$ (1) and $Tt$ (2) yield tall plants (3/4), while $tt$ (1) yields dwarf plants (1/4).",
          "Monohybrid heterozygote crosses yield a classic 3:1 phenotypic ratio.", svg, "Monohybrid Cross F2 Generation"),
        T("In the cross between two heterozygous individuals ($Tt \\times Tt$), what is the expected **genotypic ratio** of the offspring?",
          "**1 $TT$ : 2 $Tt$ : 1 $tt$** (or $25\\% : 50\\% : 25\\%$)",
          ["3 $Tt$ : 1 $tt$", "1 $TT$ : 1 $tt$", "100% $Tt$"],
          "The Punnett square generates 1 homozygous dominant ($TT$), 2 heterozygous ($Tt$), and 1 homozygous recessive ($tt$).",
          "The genotypic ratio is 1:2:1.", svg, "Monohybrid Cross F2 Generation"),
        T("If 400 offspring seeds are collected from the cross between two heterozygous tall plants ($Tt \\times Tt$), approximately how many plants are expected to be dwarf ($tt$)?",
          "**100 plants** ($25\\%$ of 400)",
          ["300 plants", "200 plants", "50 plants"],
          "The probability of the dwarf phenotype ($tt$) is $1/4$. $400 \\times 0.25 = 100$.",
          "Calculate 25% of 400.", svg, "Monohybrid Cross F2 Generation"),
    ]
    return finish(seed, 7, S07, pick(seed, v), "genetic_cross", ["monohybrid_f2_ratios", "phenotypic_vs_genotypic_ratio"])


# ----------------------------------------------------------------------------
# 08. Test Cross / Backcross
# ----------------------------------------------------------------------------
S08 = "08_test_cross_backcross_to_determine_unknown_dominant_genotype"


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary scientific purpose of performing a **test cross** (or backcross)?",
          "To determine whether an organism showing a dominant phenotype is homozygous dominant ($TT$) or heterozygous ($Tt$)",
          ["To determine whether an allele is sex-linked or autosomal",
           "To create new mutations in the gene sequence",
           "To convert a recessive phenotype into a dominant one"],
          "Crossing an individual of unknown dominant genotype with a homozygous recessive individual reveals its underlying genotype.",
          "A test cross determines if a dominant individual is homozygous or heterozygous."),
        T("With which genotype must an organism showing a dominant phenotype always be crossed in a standard test cross?",
          "A **homozygous recessive** individual ($tt$)",
          ["A homozygous dominant individual ($TT$)",
           "A heterozygous individual ($Tt$)",
           "Any random individual showing the dominant phenotype"],
          "A homozygous recessive partner contributes only recessive alleles, ensuring the unknown parent's alleles determine offspring phenotypes.",
          "Always cross with a homozygous recessive individual."),
        T("A black sheep showing the dominant black fleece phenotype ($B$) is test-crossed with a white sheep ($bb$). If the offspring consist of 5 black lambs and 6 white lambs, what was the genotype of the black parent?",
          "**Heterozygous ($Bb$)**",
          ["Homozygous dominant ($BB$)", "Homozygous recessive ($bb$)", "Co-dominant ($B_1 B_2$)"],
          "The presence of white offspring ($bb$) proves that the black parent provided a recessive allele $b$, confirming genotype $Bb$.",
          "White offspring prove the dominant parent carries the recessive allele."),
    ]
    return finish(seed, 8, S08, pick(seed, v), "genetic_cross", ["test_cross_principles", "determining_unknown_genotype"])


# ----------------------------------------------------------------------------
# 09. Incomplete Dominance
# ----------------------------------------------------------------------------
S09 = "09_incomplete_dominance_intermediate_blending_snapdragons_1_2_1_ratio"


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = punnett_monohybrid_svg(("R", "W"), ("R", "W"), ("RR", "RW", "RW", "WW"), "Pink ($RW$) x Pink ($RW$) Snapdragons", r)
    v = [
        T("How is **incomplete dominance** defined in genetics?",
          "A pattern of inheritance where neither allele is completely dominant over the other, resulting in an intermediate or blended phenotype in the heterozygote",
          ["A pattern where both alleles are simultaneously and fully expressed without blending",
           "A condition where the recessive allele destroys the dominant allele",
           "A cross where all alleles are located on the Y chromosome"],
          "In incomplete dominance (e.g. snapdragon flower colour), heterozygotes ($RW$) display an intermediate blended phenotype (pink).",
          "Incomplete dominance produces an intermediate blended phenotype.", svg, "Incomplete Dominance in Snapdragons"),
        T("In snapdragons (*Antirrhinum*), red flower colour ($RR$) and white flower colour ($WW$) exhibit incomplete dominance. When two pink-flowered plants ($RW$) are crossed, what are the expected phenotypic and genotypic ratios of the offspring?",
          "**1 Red ($RR$) : 2 Pink ($RW$) : 1 White ($WW$)** (both ratios are identical at 1:2:1)",
          ["3 Red : 1 White", "3 Pink : 1 White", "100% Pink"],
          "Because each genotype produces a distinct phenotype ($RR$=red, $RW$=pink, $WW$=white), phenotypic and genotypic ratios are both 1:2:1.",
          "In incomplete dominance, phenotypic and genotypic ratios are both 1:2:1.", svg, "Incomplete Dominance in Snapdragons"),
        T("What cross will produce an offspring generation where 100% of the plants have pink flowers ($RW$)?",
          "**Homozygous red ($RR$) crossed with homozygous white ($WW$)**",
          ["Pink ($RW$) crossed with pink ($RW$)",
           "Pink ($RW$) crossed with red ($RR$)",
           "White ($WW$) crossed with white ($WW$)"],
          "Crossing pure red ($RR$) with pure white ($WW$) ensures all zygotes inherit one $R$ and one $W$ allele, yielding 100% pink ($RW$).",
          "Cross pure red with pure white to obtain 100% pink.", svg, "Incomplete Dominance in Snapdragons"),
    ]
    return finish(seed, 9, S09, pick(seed, v), "genetic_cross", ["incomplete_dominance_mechanism", "snapdragon_flower_colour"])


# ----------------------------------------------------------------------------
# 10. Co-Dominance
# ----------------------------------------------------------------------------
S10 = "10_co_dominance_simultaneous_expression_roan_coat_colour_cattle"


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = punnett_monohybrid_svg(("C^R", "C^W"), ("C^R", "C^W"), ("C^R C^R", "C^R C^W", "C^R C^W", "C^W C^W"), "Roan ($C^R C^W$) x Roan ($C^R C^W$) Cattle", r)
    v = [
        T("How does **co-dominance** differ fundamentally from incomplete dominance?",
          "In co-dominance, both alleles are equally and simultaneously expressed in the phenotype without blending; in incomplete dominance, an intermediate blended phenotype is produced",
          ["Co-dominance involves alleles on the sex chromosomes, while incomplete dominance is autosomal",
           "Co-dominance produces only recessive phenotypes in all generations",
           "In co-dominance, only one allele is active while the other is silenced"],
          "Co-dominance exhibits distinct simultaneous expression of both alleles (e.g. roan cattle with distinct red and white hairs).",
          "Co-dominance expresses both alleles simultaneously without blending.", svg, "Co-dominance in Cattle Coat Colour"),
        T("In Shorthorn cattle, coat colour exhibits co-dominance. Homozygous red ($C^R C^R$) crossed with homozygous white ($C^W C^W$) produces roan offspring ($C^R C^W$). If a roan bull ($C^R C^W$) is mated with a white cow ($C^W C^W$), what phenotypes are expected among the calves?",
          "**50% Roan ($C^R C^W$) and 50% White ($C^W C^W$)**",
          ["100% Roan", "75% Roan and 25% Red", "25% Red, 50% Roan, 25% White"],
          "The roan bull contributes gametes $C^R$ (50%) and $C^W$ (50%); the white cow contributes $C^W$ (100%). Offspring are 50% $C^R C^W$ and 50% $C^W C^W$.",
          "Crossing roan (CR CW) with white (CW CW) yields half roan and half white.", svg, "Co-dominance in Cattle Coat Colour"),
        T("Which human genetic trait represents a classic example of **co-dominance**?",
          "**ABO blood group AB ($I^A I^B$)**",
          ["Albinism", "Sickle cell anaemia carrier state", "Down syndrome"],
          "In blood type AB ($I^A I^B$), both allele $I^A$ and allele $I^B$ produce their respective cell surface antigens simultaneously.",
          "Blood type AB expresses both A and B antigens equally.", svg, "Co-dominance in Cattle Coat Colour"),
    ]
    return finish(seed, 10, S10, pick(seed, v), "genetic_cross", ["co_dominance_principles", "roan_cattle_coat_colour"])


# ----------------------------------------------------------------------------
# 11. Multiple Alleles: ABO System
# ----------------------------------------------------------------------------
S11 = "11_multiple_alleles_abo_blood_system_three_alleles_ia_ib_i"


def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = abo_blood_chart_svg(r)
    v = [
        T("What is meant by the genetic term **multiple alleles**?",
          "A situation where more than two alternative alleles govern a single gene locus within a population, although an individual can only inherit two of them",
          ["When a single gene controls more than ten unrelated phenotypic traits",
           "When multiple genes on different chromosomes control one continuous trait",
           "When an organism has more than two sets of complete chromosomes"],
          "Multiple alleles means three or more allele forms exist in the population for one locus (e.g. $I^A$, $I^B$, $i$).",
          "Multiple alleles refers to more than two alleles existing for a gene locus in a population.", svg, "ABO Blood System"),
        T("Which three alleles control human ABO blood groups, and what are their dominance relationships?",
          "**Alleles $I^A$, $I^B$, and $i$**; alleles $I^A$ and $I^B$ are co-dominant to each other, and both are completely dominant over allele $i$",
          ["Alleles $A$, $B$, and $O$; allele $O$ is dominant over both $A$ and $B$",
           "Alleles $X$, $Y$, and $Z$; all three alleles exhibit incomplete dominance",
           "Alleles $I^1$, $I^2$, and $I^3$; all three alleles are recessive"],
          "$I^A$ and $I^B$ are co-dominant, producing AB blood group; both are dominant over recessive allele $i$ (type O).",
          "IA and IB are co-dominant; both dominate over i.", svg, "ABO Blood System"),
        T("How many alleles for the ABO blood group can a single normal diploid human inherit?",
          "**Two alleles** (one from the biological mother and one from the biological father)",
          ["Three alleles inherited from both parents", "One allele only from the mother", "Four alleles across two loci"],
          "Despite multiple alleles existing in the population, diploid individuals possess only two homologous chromosomes and thus inherit two alleles.",
          "Diploid individuals inherit exactly two alleles per locus.", svg, "ABO Blood System"),
    ]
    return finish(seed, 11, S11, pick(seed, v), "concept_explanation", ["multiple_alleles_definition", "abo_blood_group_alleles"])


# ----------------------------------------------------------------------------
# 12. ABO Blood Groups: Genotype to Phenotype Mapping
# ----------------------------------------------------------------------------
S12 = "12_abo_blood_groups_six_genotypes_to_four_phenotypes_mapping"


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = abo_blood_chart_svg(r)
    v = [
        T("How many different **genotypes** and **phenotypes** exist for the human ABO blood group system?",
          "**6 genotypes** ($I^A I^A$, $I^A i$, $I^B I^B$, $I^B i$, $I^A I^B$, $ii$) corresponding to **4 phenotypes** (Type A, Type B, Type AB, Type O)",
          ["4 genotypes corresponding to 6 phenotypes",
           "3 genotypes corresponding to 3 phenotypes",
           "8 genotypes corresponding to 4 phenotypes"],
          "The three alleles combine into 6 distinct diploid genotypes yielding 4 clinical blood groups.",
          "6 genotypes code for 4 phenotypes.", svg, "ABO Blood Groups Mapping"),
        T("What is the ONLY genotype that produces human **blood group O**?",
          "**$ii$ (homozygous recessive)**",
          ["$I^A i$", "$I^B i$", "$I^A I^B$"],
          "Blood group O is recessive; it is expressed only when both inherited alleles are $i$.",
          "Blood group O is strictly homozygous recessive ii.", svg, "ABO Blood Groups Mapping"),
        T("A person with blood group A can possess which possible genotype(s)?",
          "**$I^A I^A$ (homozygous) or $I^A i$ (heterozygous)**",
          ["Only $I^A I^A$ (homozygous)", "Only $I^A i$ (heterozygous)", "$I^A I^B$ or $ii$"],
          "Because $I^A$ is completely dominant over $i$, both homozygous $I^A I^A$ and heterozygous $I^A i$ exhibit Type A blood.",
          "Type A blood can be homozygous IA IA or heterozygous IA i.", svg, "ABO Blood Groups Mapping"),
    ]
    return finish(seed, 12, S12, pick(seed, v), "concept_explanation", ["abo_genotypes_and_phenotypes", "blood_group_o_recessive"])


# ----------------------------------------------------------------------------
# 13. Monohybrid Cross: Blood Groups
# ----------------------------------------------------------------------------
S13 = "13_monohybrid_cross_blood_groups_heterozygous_parents_punnett_square"


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = punnett_monohybrid_svg(("I^A", "i"), ("I^B", "i"), ("I^A I^B", "I^A i", "I^B i", "ii"), "Heterozygous Type A ($I^A i$) x Heterozygous Type B ($I^B i$)", r)
    v = [
        T("A man who is heterozygous for blood group A ($I^A i$) marries a woman who is heterozygous for blood group B ($I^B i$). What blood phenotypes are possible among their children?",
          "**All four blood groups are possible: Type AB, Type A, Type B, and Type O** (each with a probability of $25\\%$)",
          ["Only Type AB and Type O", "Only Type A and Type B", "100% Type AB"],
          "Punnett square cross of $I^A i \\times I^B i$ produces $I^A I^B$ (AB), $I^A i$ (A), $I^B i$ (B), and $ii$ (O) in equal 25% ratios.",
          "Heterozygous A x heterozygous B can yield all 4 blood types.", svg, "Blood Group Cross"),
        T("In the cross between a heterozygous Type A parent ($I^A i$) and a heterozygous Type B parent ($I^B i$), what is the probability that their first child will have blood group O?",
          "**$25\\%$ (1 in 4 chance)**",
          ["$50\\%$ (1 in 2 chance)", "$0\\%$ (impossible)", "$75\\%$ (3 in 4 chance)"],
          "Both parents carry the recessive allele $i$. The probability of combining $i$ from both parents is $0.5 \\times 0.5 = 0.25$ ($25\\%$).",
          "There is a 25% probability of child having genotype ii.", svg, "Blood Group Cross"),
        T("A mother with blood group O ($ii$) has a child with blood group O ($ii$). Which blood group could the biological father NOT possibly have?",
          "**Blood group AB ($I^A I^B$)**",
          ["Blood group A ($I^A i$)", "Blood group B ($I^B i$)", "Blood group O ($ii$)"],
          "A father with blood group AB can only pass allele $I^A$ or allele $I^B$; he cannot contribute the required recessive allele $i$.",
          "A man with blood group AB cannot father a child with blood group O.", svg, "Blood Group Cross"),
    ]
    return finish(seed, 13, S13, pick(seed, v), "genetic_cross", ["blood_group_punnett_cross", "pedigree_blood_inference"])


# ----------------------------------------------------------------------------
# 14. Paternity Dispute Resolution
# ----------------------------------------------------------------------------
S14 = "14_paternity_dispute_resolution_using_abo_blood_group_exclusion"


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How are ABO blood groups utilized in forensic science and legal paternity disputes?",
          "They can definitively **exclude (rule out)** an accused man from being the biological father, but cannot prove with certainty that a non-excluded man is the father",
          ["They provide 100% conclusive proof identifying the exact biological father",
           "They determine whether the child was born premature",
           "They can only be used if both mother and child are homozygous dominant"],
          "Blood typing functions by exclusion: if a man lacks the paternal allele present in the child, he is ruled out; however, millions of men share identical blood types.",
          "Blood groups can exclude potential fathers but cannot conclusively identify one."),
        T("A mother has blood group A ($I^A i$) and her baby has blood group B ($I^B i$). The accused man has blood group O ($ii$). Can he be the biological father?",
          "**No, he is definitively excluded** because he does not possess allele $I^B$, which the child had to inherit from the biological father",
          ["Yes, because blood group O is the universal donor",
           "Yes, because allele i is present in the mother",
           "It cannot be determined without a DNA fingerprint"],
          "The child's genotype is $I^B i$. Since the mother provided allele $i$, the father had to supply allele $I^B$. A man with genotype $ii$ has no $I^B$ allele.",
          "The biological father must contribute the IB allele."),
        T("Why is **DNA profiling** preferred over ABO blood testing in modern court paternity confirmation?",
          "DNA profiling examines unique highly variable short tandem repeats (STRs), providing over $99.9\\%$ conclusive identification rather than mere exclusion",
          ["DNA profiling requires only hair samples and no laboratory equipment",
           "ABO blood types mutate into new groups every generation",
           "Blood grouping is illegal in South African legal proceedings"],
          "DNA profiles compare multiple STR loci, producing unmatched statistical discrimination.",
          "DNA profiling gives statistical certainty exceeding 99.9%."),
    ]
    return finish(seed, 14, S14, pick(seed, v), "scientific_investigation", ["paternity_testing_exclusion", "abo_blood_legal_limitations"])


# ----------------------------------------------------------------------------
# 15. Rhesus Blood Factor
# ----------------------------------------------------------------------------
S15 = "15_rhesus_blood_factor_rh_positive_vs_rh_negative_inheritance"


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How is the human **Rhesus (Rh) blood factor** inherited?",
          "Through complete dominance: Rh-positive ($Rh^+$ or $D$) is dominant over Rh-negative ($Rh^-$ or $d$)",
          ["Through incomplete dominance resulting in an intermediate Rh value",
           "Through sex-linked inheritance on the non-homologous segment of the X chromosome",
           "Through co-dominance where both alleles produce separate antibodies"],
          "Rh factor inheritance is controlled by complete dominance: $DD$ and $Dd$ are $Rh^+$, while $dd$ is $Rh^-$.",
          "Rh-positive is completely dominant over Rh-negative."),
        T("What is the genotype of an individual who has **Rh-negative blood**?",
          "**$dd$ (homozygous recessive)**",
          ["$DD$ (homozygous dominant)", "$Dd$ (heterozygous)", "$D^R D^W$ (co-dominant)"],
          "Rh-negative individuals lack the D antigen on erythrocytes and are homozygous recessive ($dd$).",
          "Rh-negative individuals must be homozygous recessive."),
        T("If both parents are heterozygous Rh-positive ($Dd$), what percentage of their children is expected to be Rh-negative ($dd$)?",
          "**$25\\%$ (1 in 4)**", ["$0\\%$", "$50\\%$", "$75\\%$"],
          "A monohybrid cross of $Dd \\times Dd$ yields a 3:1 ratio (75% $Rh^+$ : 25% $Rh^-$).",
          "Heterozygous parents yield 25% homozygous recessive offspring."),
    ]
    return finish(seed, 15, S15, pick(seed, v), "concept_explanation", ["rhesus_factor_inheritance", "rh_positive_vs_negative"])


# ----------------------------------------------------------------------------
# 16. Erythroblastosis Fetalis
# ----------------------------------------------------------------------------
S16 = "16_erythroblastosis_fetalis_maternal_fetal_rh_incompatibility"


def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Under what parental combination can **erythroblastosis fetalis** (haemolytic disease of the newborn) occur?",
          "An **Rh-negative mother ($Rh^-$)** carrying an **Rh-positive fetus ($Rh^+$)** inherited from an Rh-positive father",
          ["An Rh-positive mother carrying an Rh-negative fetus",
           "Both mother and father being Rh-negative",
           "Both mother and father being Rh-positive"],
          "Maternal-fetal Rh incompatibility arises when an $Rh^-$ mother carries an $Rh^+$ fetus.",
          "An Rh-negative mother carrying an Rh-positive fetus creates incompatibility."),
        T("Why does erythroblastosis fetalis typically affect the **second and subsequent** Rh-positive pregnancies rather than the first?",
          "During the first birth, fetal $Rh^+$ blood enters maternal circulation stimulating anti-Rh antibody production; in later pregnancies, these maternal antibodies cross the placenta and destroy fetal red blood cells",
          ["The first baby destroys the placenta permanently",
           "Rh antibodies require twenty years to travel through maternal lymph nodes",
           "The second fetus always carries two additional Y chromosomes"],
          "Sensitization occurs during the first delivery. Memory B cells produce anti-Rh IgG antibodies that cross the placenta during subsequent $Rh^+$ pregnancies.",
          "Maternal sensitization occurs during the first birth, creating antibodies that cross the placenta in later pregnancies."),
        T("What medical intervention is administered to an Rh-negative mother shortly after delivery of an Rh-positive baby to prevent sensitization?",
          "**Anti-Rh immunoglobulin injection (RhoGAM)** to destroy fetal $Rh^+$ red blood cells before maternal antibodies can be generated",
          ["A complete whole-body blood transfusion for the mother",
           "Antibiotics to sterilize the amniotic fluid",
           "Insulin injections to stabilize placental glucose"],
          "RhoGAM clears fetal Rh-positive erythrocytes before the maternal immune system recognizes the antigen.",
          "RhoGAM injection destroys fetal Rh+ cells before the mother develops antibodies."),
    ]
    return finish(seed, 16, S16, pick(seed, v), "scientific_investigation", ["erythroblastosis_fetalis_mechanism", "rh_incompatibility_prevention"])


# ----------------------------------------------------------------------------
# 17. Sex Determination & Human Karyotype
# ----------------------------------------------------------------------------
S17 = "17_sex_determination_human_karyotype_autosomes_vs_gonosomes_xx_xy"


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = sex_chromosomes_svg(r)
    v = [
        T("In a normal human diploid somatic cell ($2n = 46$), how many chromosomes are **autosomes** and how many are **gonosomes (sex chromosomes)**?",
          "**44 autosomes (22 pairs)** and **2 gonosomes (1 pair: XX in females, XY in males)**",
          ["46 autosomes and 0 gonosomes",
           "23 autosomes and 23 gonosomes",
           "40 autosomes and 6 gonosomes"],
          "Humans have 22 pairs of non-sex chromosomes (autosomes) and 1 pair of sex chromosomes (gonosomes).",
          "There are 44 autosomes (22 pairs) and 2 gonosomes.", svg, "Human Sex Chromosomes"),
        T("Which parent's gamete genetically determines the biological sex of a human child?",
          "The **father's sperm cell**, because males are heterogametic and produce 50% X-bearing and 50% Y-bearing sperm",
          ["The mother's ovum, because females produce two types of eggs",
           "Both parents equally contribute either X or Y alleles at random",
           "Environmental temperature during fertilization determines the sex"],
          "Females only contribute X chromosomes. The father contributes either an X (producing female XX) or a Y (producing male XY).",
          "The father's sperm determines sex because sperm carry either X or Y.", svg, "Human Sex Chromosomes"),
        T("What is the primary genetic factor on the Y chromosome that triggers male sex differentiation in human embryos?",
          "The **SRY gene** (Sex-determining Region Y) encoding testis-determining factor",
          ["The CFTR chloride channel gene locus", "The beta-globin autosomal locus", "The haemophilia clotting locus"],
          "The SRY gene on the short arm of the Y chromosome directs undifferentiated embryonic gonads to develop into testes.",
          "The SRY gene initiates male development.", svg, "Human Sex Chromosomes"),
    ]
    return finish(seed, 17, S17, pick(seed, v), "concept_explanation", ["sex_determination_karyotype", "autosomes_vs_gonosomes"])


# ----------------------------------------------------------------------------
# 18. Monohybrid Cross: Sex Determination
# ----------------------------------------------------------------------------
S18 = "18_monohybrid_cross_sex_determination_50_percent_probability_punnett"


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = punnett_monohybrid_svg(("X", "X"), ("X", "Y"), ("XX", "XX", "XY", "XY"), "Sex Determination: Mother ($XX$) x Father ($XY$)", r)
    v = [
        T("In human sex determination, what is the theoretical probability of a couple having a female child ($XX$) at each conception?",
          "**$50\\%$ (or 1 in 2)**", ["$25\\%$", "$75\\%$", "$100\\%$"],
          "Crossing $XX \\times XY$ produces $2\\ XX : 2\\ XY$, which simplifies to a 1:1 ratio ($50\\%$ female : $50\\%$ male).",
          "Each conception has an independent 50% probability of being female.", svg, "Sex Determination Cross"),
        T("If a couple already has four daughters in a row, what is the probability that their fifth child will be a boy?",
          "**$50\\%$**, because each fertilization is an independent event unaffected by previous outcomes",
          ["$100\\%$", "$12.5\\%$", "$6.25\\%$"],
          "Every fertilization event is statistically independent; the probability of male offspring remains 1 in 2 ($50\\%$).",
          "Prior births do not alter the 50% probability of subsequent births.", svg, "Sex Determination Cross"),
        T("What are the gametes produced by the mother and father in a sex determination cross?",
          "Mother produces **100% X-bearing ova**; Father produces **50% X-bearing sperm and 50% Y-bearing sperm**",
          ["Mother produces 50% X and 50% Y; Father produces 100% Y",
           "Both parents produce 50% X and 50% Y gametes",
           "Mother produces 100% Y-bearing ova; Father produces 100% X-bearing sperm"],
          "Females are homogametic ($XX \\rightarrow X$); males are heterogametic ($XY \\rightarrow X$ or $Y$).",
          "Mothers produce X eggs; fathers produce 50% X and 50% Y sperm.", svg, "Sex Determination Cross"),
    ]
    return finish(seed, 18, S18, pick(seed, v), "genetic_cross", ["sex_determination_punnett", "independent_probability_events"])


# ----------------------------------------------------------------------------
# 19. Sex-Linked Inheritance Principles
# ----------------------------------------------------------------------------
S19 = "19_sex_linked_inheritance_x_chromosome_non_homologous_region"


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = sex_chromosomes_svg(r)
    v = [
        T("What is a **sex-linked characteristic** in human genetics?",
          "A trait controlled by a gene located on the non-homologous portion of a sex chromosome (usually the X chromosome)",
          ["A trait that only develops after sexual maturity in puberty",
           "Any trait inherited exclusively from the maternal grandmother",
           "A trait controlled by genes located on autosome pair 21"],
          "Sex-linked genes are located on sex chromosomes, predominantly on the X chromosome which is larger than the Y.",
          "Sex-linked genes are carried on the sex chromosomes (chiefly the X chromosome).", svg, "Sex Chromosomes Non-Homologous Region"),
        T("Why do genes located on the non-homologous segment of the X chromosome have NO corresponding allele on the Y chromosome in males?",
          "Because the Y chromosome is significantly smaller and lacks homologous gene loci for that segment",
          ["Because the Y chromosome dissolves during fertilization",
           "Because the alleles on the Y chromosome are always deleted by crossing over",
           "Because male cells undergo only mitotic divisions"],
          "The mammalian Y chromosome is largely heterochromatic and lacks counterparts for hundreds of X-linked loci.",
          "The smaller Y chromosome lacks homologous loci present on the X.", svg, "Sex Chromosomes Non-Homologous Region"),
        T("Why can a human male NEVER be a carrier of an X-linked recessive genetic condition?",
          "Males are **hemizygous ($X^b Y$)**, possessing only one X chromosome; if they inherit the recessive allele, they will fully express the disorder",
          ["Males do not possess an active X chromosome in somatic cells",
           "Carrier status only occurs in individuals with four alleles per locus",
           "Male immune systems eliminate recessive alleles"],
          "A carrier has a recessive allele masked by a dominant partner ($X^B X^b$). Males have no second X to mask the allele.",
          "Males have only one X chromosome and cannot carry without expressing.", svg, "Sex Chromosomes Non-Homologous Region"),
    ]
    return finish(seed, 19, S19, pick(seed, v), "concept_explanation", ["sex_linkage_principles", "male_hemizygosity"])


# ----------------------------------------------------------------------------
# 20. Haemophilia Inheritance: Carrier Cross
# ----------------------------------------------------------------------------
S20 = "20_haemophilia_inheritance_carrier_mother_and_unaffected_father_cross"


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = punnett_monohybrid_svg(("X^H", "X^h"), ("X^H", "Y"), ("X^H X^H", "X^H X^h", "X^H Y", "X^h Y"), "Haemophilia Cross: Carrier Mother ($X^H X^h$) x Normal Father ($X^H Y$)", r)
    v = [
        T("Haemophilia is a sex-linked recessive blood-clotting disorder ($X^h$). If a carrier mother ($X^H X^h$) marries an unaffected father ($X^H Y$), what percentage of their **sons** is expected to have haemophilia?",
          "**$50\\%$ of sons ($X^h Y$)**",
          ["$100\\%$ of sons", "$25\\%$ of sons", "$0\\%$ of sons"],
          "Sons receive $Y$ from the father and either $X^H$ (50% normal) or $X^h$ (50% haemophiliac) from the carrier mother.",
          "Sons have a 50% chance of inheriting the mutant Xh allele from a carrier mother.", svg, "Haemophilia Carrier Cross"),
        T("In the cross between a carrier mother ($X^H X^h$) and an unaffected father ($X^H Y$), what percentage of their **daughters** will be carriers of haemophilia?",
          "**$50\\%$ of daughters ($X^H X^h$)**",
          ["$0\\%$ of daughters", "$100\\%$ of daughters", "$25\\%$ of daughters"],
          "All daughters receive $X^H$ from the father. Half receive $X^H$ from the mother ($X^H X^H$, normal) and half receive $X^h$ ($X^H X^h$, carrier).",
          "Half of the daughters will be carriers.", svg, "Haemophilia Carrier Cross"),
        T("Can an unaffected father ($X^H Y$) ever have a daughter with haemophilia ($X^h X^h$) when mating with any female?",
          "**No**, because the father always passes a dominant normal allele ($X^H$) to every daughter, preventing them from being homozygous recessive",
          ["Yes, if the mother is a carrier",
           "Yes, if the child inherits two Y chromosomes",
           "Yes, but only if mitotic crossing over occurs in the placenta"],
          "A female requires two $X^h$ alleles to be affected. An $X^H Y$ father always contributes $X^H$ to daughters, ensuring they are at least unaffected carriers.",
          "Normal fathers always give XH to daughters, protecting them from haemophilia.", svg, "Haemophilia Carrier Cross"),
    ]
    return finish(seed, 20, S20, pick(seed, v), "genetic_cross", ["haemophilia_carrier_cross", "sex_linked_offspring_ratios"])


# ----------------------------------------------------------------------------
# 21. Haemophilia: Male Vulnerability
# ----------------------------------------------------------------------------
S21 = "21_haemophilia_male_hemizygosity_and_increased_male_vulnerability"


def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why are sex-linked recessive conditions like haemophilia observed far more frequently in human **males** than in females?",
          "Males have only one X chromosome; therefore, a single recessive allele on the X chromosome is expressed, whereas females require two recessive alleles",
          ["Males possess higher blood pressure which activates the mutant gene",
           "The haemophilia allele is located exclusively on the Y chromosome",
           "Females possess antibodies that destroy defective clotting factors"],
          "Males are hemizygous ($X^h Y$). In females ($X^H X^h$), the dominant $X^H$ allele produces adequate clotting factor VIII.",
          "Males have only one X chromosome and cannot mask a recessive allele."),
        T("Under what specific parental genotype conditions can a **female** baby be born with haemophilia ($X^h X^h$)?",
          "The father MUST have haemophilia ($X^h Y$) and the mother MUST be either a carrier ($X^H X^h$) or have haemophilia ($X^h X^h$)",
          ["Both parents must be completely normal and non-carriers",
           "The father must be normal and the mother must be a carrier",
           "The mother must be homozygous dominant for blood group O"],
          "To be $X^h X^h$, the daughter must receive $X^h$ from the father (who must be affected) and $X^h$ from the mother.",
          "A haemophiliac female requires an affected father and at least a carrier mother."),
        T("What physiological deficiency causes prolonged bleeding in individuals diagnosed with haemophilia?",
          "Deficiency in clotting factor VIII or IX, impairing the blood coagulation cascade and fibrin mesh formation",
          ["Excessive production of red blood cells in the bone marrow",
           "Rapid destruction of hemoglobin by digestive enzymes",
           "Absence of white blood cells in lymphatic tissue"],
          "Haemophilia A involves a mutation in the F8 gene coding for coagulation factor VIII.",
          "Haemophilia is caused by a lack of functional clotting factors."),
    ]
    return finish(seed, 21, S21, pick(seed, v), "concept_explanation", ["male_hemizygosity_vulnerability", "haemophilia_clotting_cascade"])


# ----------------------------------------------------------------------------
# 22. Red-Green Colour Blindness
# ----------------------------------------------------------------------------
S22 = "22_red_green_colour_blindness_sex_linked_recessive_pedigree_and_punnett"


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = punnett_monohybrid_svg(("X^B", "X^b"), ("X^b", "Y"), ("X^B X^b", "X^b X^b", "X^B Y", "X^b Y"), "Colour Blindness: Carrier Mother ($X^B X^b$) x Colour-Blind Father ($X^b Y$)", r)
    v = [
        T("Red-green colour blindness is caused by a sex-linked recessive allele ($X^b$). A colour-blind man ($X^b Y$) marries a woman who has normal vision but whose father was colour-blind ($X^B X^b$). What proportion of their children is predicted to be colour-blind?",
          "**$50\\%$ of all children ($1\\ X^b X^b : 1\\ X^b Y$)**",
          ["$25\\%$ of all children", "$75\\%$ of all children", "$0\\%$ of all children"],
          "Punnett cross yields $X^B X^b$ (normal carrier girl), $X^b X^b$ (colour-blind girl), $X^B Y$ (normal boy), $X^b Y$ (colour-blind boy). 2 out of 4 are colour-blind.",
          "Half of all children (one daughter and one son) will be colour-blind.", svg, "Colour Blindness Cross"),
        T("If a colour-blind woman ($X^b X^b$) marries a man with normal vision ($X^B Y$), what will be the vision phenotypes of their sons and daughters?",
          "**$100\\%$ of their sons will be colour-blind ($X^b Y$) and $100\\%$ of their daughters will have normal vision ($X^B X^b$)**",
          ["All sons normal, all daughters colour-blind",
           "50% of sons normal, 50% of daughters colour-blind",
           "All children will be colour-blind"],
          "Every son inherits $X^b$ from the mother and $Y$ from the father (all colour-blind). Every daughter inherits $X^B$ from the father (all normal carriers).",
          "All sons inherit the mother's mutant X, while daughters are protected by the father's X.", svg, "Colour Blindness Cross"),
        T("Why did a female carrier ($X^B X^b$) have normal vision despite carrying the mutant colour-blindness allele?",
          "The dominant allele ($X^B$) codes for sufficient functional photopigments in retinal cone cells, compensating for the defective allele",
          ["The recessive allele was eliminated by the optic nerve",
           "Retinal rod cells take over colour perception completely",
           "The Y chromosome provided duplicate photopigments"],
          "Normal trichromatic vision requires one dominant $X^B$ allele producing functional opsin proteins.",
          "The dominant XB allele produces sufficient functional photopigments.", svg, "Colour Blindness Cross"),
    ]
    return finish(seed, 22, S22, pick(seed, v), "genetic_cross", ["colour_blindness_cross", "retinal_photopigments_opsin"])


# ----------------------------------------------------------------------------
# 23. Mendel's Third Law of Independent Assortment
# ----------------------------------------------------------------------------
S23 = "23_mendels_third_law_of_independent_assortment_meiotic_orientation"


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("State **Mendel's Law of Independent Assortment**.",
          "Alleles of two or more different genes assort independently of one another during gamete formation, provided the genes are on different chromosomes",
          ["All dominant alleles must always enter the same gamete together",
           "Alleles on the same chromosome never separate during meiosis",
           "Recessive alleles segregate only in the second generation"],
          "Mendel's Third Law states that the segregation of alleles of one gene is completely independent of the segregation of alleles of another gene.",
          "Alleles of different genes assort independently during gamete formation."),
        T("Which meiotic mechanism is the physical basis of independent assortment?",
          "The **random alignment and orientation of homologous chromosome bivalents** at the equator during **Metaphase I**",
          ["The splitting of centromeres in Anaphase II",
           "The replication of DNA during Interphase",
           "The condensation of chromatin into visible chromosomes during Prophase I"],
          "During Metaphase I, maternal and paternal chromosomes orient randomly towards either pole, generating $2^n$ gametic combinations.",
          "Random orientation of bivalents at the equator during Metaphase I causes independent assortment."),
        T("Under what genetic circumstance does Mendel's Law of Independent Assortment NOT apply?",
          "When two genes are located close together on the same chromosome (**gene linkage**)",
          ["When both traits are governed by complete dominance",
           "When one parent is homozygous recessive",
           "When the organism reproduces by sexual reproduction"],
          "Linked genes on the same chromosome tend to be inherited together as a unit unless separated by crossing over.",
          "Linked genes on the same chromosome violate independent assortment."),
    ]
    return finish(seed, 23, S23, pick(seed, v), "concept_explanation", ["law_of_independent_assortment", "metaphase_i_chromosome_orientation"])


# ----------------------------------------------------------------------------
# 24. Dihybrid Cross: Gamete Formation (FOIL Method)
# ----------------------------------------------------------------------------
S24 = "24_dihybrid_cross_gamete_formation_foil_method_four_gamete_types"


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("An organism has the dihybrid genotype $BbEe$ (where $B$ is black/brown and $E$ is erect/drooping ears). Using the principle of independent assortment, what **four gametes** are produced in equal proportions?",
          "**$BE$, $Be$, $bE$, and $be$** ($25\\%$ each)",
          ["$Bb$, $Ee$, $BE$, and $be$", "$BB$, $bb$, $EE$, and $ee$", "$BE$ and $be$ only"],
          "Each gamete receives one allele from each gene pair. Combining $(B \\text{ or } b)$ with $(E \\text{ or } e)$ yields $BE, Be, bE, be$.",
          "Use FOIL: First (BE), Outside (Be), Inside (bE), Last (be)."),
        T("How many different types of gametes can be formed by a parent with the genotype $AABb$?",
          "**2 types of gametes: $AB$ and $Ab$** ($50\\%$ each)",
          ["4 types of gametes", "1 type of gamete", "8 types of gametes"],
          "Gene A is homozygous ($A$), while gene B can contribute either $B$ or $b$. The possible combinations are $AB$ and $Ab$.",
          "Since locus A is homozygous, only two combinations can form: AB and Ab."),
        T("What is the genotype of gametes produced by a true-breeding homozygous double recessive parent ($rryy$)?",
          "**100% $ry$**",
          ["50% $rr$ and 50% $yy$", "25% $RY$, 25% $Ry$, 25% $rY$, 25% $ry$", "100% $rryy$"],
          "A parent with genotype $rryy$ can only donate an allele $r$ and an allele $y$ to each haploid gamete.",
          "Homozygous recessive parents produce only ry gametes."),
    ]
    return finish(seed, 24, S24, pick(seed, v), "genetic_cross", ["dihybrid_gamete_formation", "foil_method_gametes"])


# ----------------------------------------------------------------------------
# 25. Dihybrid Cross: 16-Cell Punnett Square (9:3:3:1 Ratio)
# ----------------------------------------------------------------------------
S25 = "25_dihybrid_cross_16_cell_punnett_square_classic_9_3_3_1_ratio"


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    top_g = ["RY", "Ry", "rY", "ry"]
    side_g = ["RY", "Ry", "rY", "ry"]
    grid = [
        ["RRYY", "RRYy", "RrYY", "RrYy"],
        ["RRYy", "RRyy", "RrYy", "Rryy"],
        ["RrYY", "RrYy", "rrYY", "rrYy"],
        ["RrYy", "Rryy", "rrYy", "rryy"],
    ]
    svg = punnett_dihybrid_svg(top_g, side_g, grid, r)

    v = [
        T("In garden peas, round seed shape ($R$) is dominant to wrinkled ($r$), and yellow seed colour ($Y$) is dominant to green ($y$). What is the expected **phenotypic ratio** among the $F_2$ offspring when two heterozygous dihybrids ($RrYy$) are crossed?",
          "**9 Round Yellow : 3 Round Green : 3 Wrinkled Yellow : 1 Wrinkled Green**",
          ["1 Round Yellow : 1 Round Green : 1 Wrinkled Yellow : 1 Wrinkled Green",
           "9 Wrinkled Green : 3 Wrinkled Yellow : 3 Round Green : 1 Round Yellow",
           "12 Round Yellow : 4 Wrinkled Green"],
          "The classic Mendelian dihybrid phenotypic ratio from a $RrYy \\times RrYy$ cross is 9:3:3:1.",
          "Dihybrid heterozygous cross produces the classic 9:3:3:1 phenotypic ratio.", svg, "Dihybrid 16-Cell Punnett Square"),
        T("In the 16-cell dihybrid Punnett square shown, what fraction of the total offspring is expected to be homozygous recessive for BOTH traits ($rryy$)?",
          "**$1/16$ ($6.25\\%$)**",
          ["$3/16$ ($18.75\\%$)", "$9/16$ ($56.25\\%$)", "$4/16$ ($25\\%$)"],
          "Only 1 of the 16 cells contains the double homozygous recessive genotype $rryy$.",
          "Only 1 out of 16 cells is rryy.", svg, "Dihybrid 16-Cell Punnett Square"),
        T("Out of 1600 $F_2$ offspring produced by crossing two double heterozygous pea plants ($RrYy \\times RrYy$), approximately how many are expected to have round green seeds?",
          "**300 plants** ($3/16$ of 1600)",
          ["900 plants", "100 plants", "400 plants"],
          "The probability of round green seeds ($R\\_yy$) is $3/16$. $(3/16) \\times 1600 = 300$.",
          "Calculate 3/16 of 1600.", svg, "Dihybrid 16-Cell Punnett Square"),
    ]
    return finish(seed, 25, S25, pick(seed, v), "genetic_cross", ["dihybrid_16_cell_punnett", "dihybrid_9_3_3_1_ratio"])


BUILDERS_01_25: Dict[str, Any] = {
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

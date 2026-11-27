"""Grade 12 Life Sciences: Genetics and Inheritance - Archetypes 26 to 50.

Fully compliant with South African National Curriculum Standards:
- Topic: Genetics and inheritance (Chapter 5)
- Subskills 26 to 50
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
    pedigree_chart_svg,
    punnett_dihybrid_svg,
    recombinant_plasmid_svg,
)

# ----------------------------------------------------------------------------
# 26. Dihybrid Cross: Probabilities
# ----------------------------------------------------------------------------
S26 = "26_dihybrid_cross_calculating_genotypic_and_phenotypic_probabilities"


def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    top_g = ["AB", "Ab", "aB", "ab"]
    side_g = ["AB", "Ab", "aB", "ab"]
    grid = [
        ["AABB", "AABb", "AaBB", "AaBb"],
        ["AABb", "AAbb", "AaBb", "Aabb"],
        ["AaBB", "AaBb", "aaBB", "aaBb"],
        ["AaBb", "Aabb", "aaBb", "aabb"],
    ]
    svg = punnett_dihybrid_svg(top_g, side_g, grid, r)

    v = [
        T("In a dihybrid cross between two double heterozygotes ($AaBb \\times AaBb$), what is the mathematical probability that an offspring will inherit the double heterozygous genotype $AaBb$?",
          "**$4/16$ (or $1/4$, $25\\%$)**",
          ["$1/16$ ($6.25\\%$)", "$9/16$ ($56.25\\%$)", "$2/16$ ($12.5\\%$)"],
          "The diagonal combinations in the 16-cell grid yield exactly 4 cells containing $AaBb$.",
          "There are 4 cells with AaBb out of 16.", svg, "Dihybrid Genotypic Probabilities"),
        T("In the 16-cell dihybrid cross shown ($AaBb \\times AaBb$), how many of the 16 offspring cells are predicted to show BOTH dominant phenotypes ($A\\_B\\_$)?",
          "**9 cells ($9/16$)**",
          ["3 cells ($3/16$)", "1 cell ($1/16$)", "16 cells (all)"],
          "The classic 9:3:3:1 ratio has 9 offspring exhibiting both dominant characteristics.",
          "Nine cells display both dominant traits.", svg, "Dihybrid Genotypic Probabilities"),
        T("What is the probability of an offspring inheriting the completely homozygous dominant genotype $AABB$ in a cross of $AaBb \\times AaBb$?",
          "**$1/16$ ($6.25\\%$)**",
          ["$4/16$ ($25\\%$)", "$2/16$ ($12.5\\%$)", "$8/16$ ($50\\%$)"],
          "Only one cell (top-left) combines gamete $AB$ with gamete $AB$, giving genotype $AABB$.",
          "Only 1 out of 16 cells is AABB.", svg, "Dihybrid Genotypic Probabilities"),
    ]
    return finish(seed, 26, S26, pick(seed, v), "genetic_cross", ["dihybrid_probability_calculations", "dihybrid_genotype_fractions"])


# ----------------------------------------------------------------------------
# 27. Dihybrid Test Cross (1:1:1:1 Ratio)
# ----------------------------------------------------------------------------
S27 = "27_dihybrid_test_cross_double_heterozygote_x_double_recessive_1_1_1_1"


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the expected **phenotypic ratio** resulting from a dihybrid test cross between a double heterozygote ($AaBb$) and a homozygous double recessive individual ($aabb$)?",
          "**1 : 1 : 1 : 1** (equal $25\\%$ proportions of each phenotype)",
          ["9 : 3 : 3 : 1", "3 : 1", "1 : 2 : 1"],
          "The heterozygous parent produces 4 gamete types ($AB, Ab, aB, ab$) in equal proportions, while the tester contributes only $ab$. Offspring are 1 $AaBb$ : 1 $Aabb$ : 1 $aaBb$ : 1 $aabb$.",
          "A dihybrid test cross yields a 1:1:1:1 ratio."),
        T("A plant breeder crosses a tall purple-flowered pea plant ($TtPp$) with a dwarf white-flowered plant ($ttpp$). If 800 seeds are produced, approximately how many plants are expected to be dwarf and purple-flowered ($ttPp$)?",
          "**200 plants** ($25\\%$ of 800)",
          ["400 plants", "600 plants", "50 plants"],
          "Under the 1:1:1:1 ratio, each phenotypic class represents $1/4$ ($25\\%$) of the total. $800 \\times 0.25 = 200$.",
          "Calculate 25% of 800 seeds."),
        T("If a dihybrid test cross between an individual showing both dominant traits and a double recessive tester yields 100% offspring showing both dominant traits, what was the genotype of the tested parent?",
          "**Homozygous dominant for both traits ($AABB$)**",
          ["Heterozygous for both traits ($AaBb$)",
           "Heterozygous for one trait and homozygous for the other ($AaBB$)",
           "Homozygous recessive for both traits ($aabb$)"],
          "Only a homozygous $AABB$ parent contributes only $AB$ gametes, ensuring all test-cross offspring are $AaBb$ (showing both dominant traits).",
          "A 100% dominant outcome proves the tested parent was homozygous AABB."),
    ]
    return finish(seed, 27, S27, pick(seed, v), "genetic_cross", ["dihybrid_test_cross", "one_one_one_one_ratio"])


# ----------------------------------------------------------------------------
# 28. Pedigree Symbols & Conventions
# ----------------------------------------------------------------------------
S28 = "28_pedigree_symbols_and_conventions_males_females_mating_generations"


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    gen1 = [("I-1", "M", False), ("I-2", "F", False)]
    gen2 = [("II-1", "F", False), ("II-2", "M", True), ("II-3", "F", False), ("II-4", "M", False)]
    gen3 = [("III-1", "F", True), ("III-2", "M", False)]
    svg = pedigree_chart_svg("Symbol Conventions", gen1, gen2, gen3, r)

    v = [
        T("In standard genetic pedigree charts, which geometric symbols represent **males** and **females** respectively?",
          "**Squares represent males** and **circles represent females**",
          ["Circles represent males and triangles represent females",
           "Diamonds represent males and squares represent females",
           "Triangles represent males and circles represent females"],
          "By international genetic nomenclature conventions, squares denote biological males and circles denote biological females.",
          "Squares denote males; circles denote females.", svg, "Pedigree Symbol Conventions"),
        T("How are generations and individuals within each generation designated in a pedigree diagram?",
          "Generations are designated by **Roman numerals (I, II, III)** and individuals from left to right are numbered with **Arabic numerals (1, 2, 3...)**",
          ["Generations by letters (A, B, C) and individuals by Greek letters",
           "Generations by years and individuals by age",
           "Generations by percentages and individuals by fractions"],
          "Generations use Roman numerals (I, II, III); individuals on each generation line are numbered sequentially (1, 2, 3...).",
          "Roman numerals indicate generations; Arabic numerals indicate individuals.", svg, "Pedigree Symbol Conventions"),
        T("What does a **solid shaded symbol** (filled black) indicate in a pedigree diagram?",
          "An individual who is **affected by (expresses)** the genetic condition being investigated",
          ["An individual who has passed away from old age",
           "An individual who is adopted",
           "An individual with an unknown genotype"],
          "Shading signifies phenotypic expression of the investigated trait.",
          "Shaded symbols represent affected individuals.", svg, "Pedigree Symbol Conventions"),
    ]
    return finish(seed, 28, S28, pick(seed, v), "concept_explanation", ["pedigree_symbols_conventions", "pedigree_generation_numbering"])


# ----------------------------------------------------------------------------
# 29. Pedigree Interpretation: Autosomal Dominant
# ----------------------------------------------------------------------------
S29 = "29_pedigree_interpretation_autosomal_dominant_trait_evidence"


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    gen1 = [("I-1", "M", True), ("I-2", "F", False)]
    gen2 = [("II-1", "F", True), ("II-2", "M", False), ("II-3", "M", True), ("II-4", "F", False)]
    gen3 = [("III-1", "M", True), ("III-2", "F", False)]
    svg = pedigree_chart_svg("Huntington's Disease (Autosomal Dominant)", gen1, gen2, gen3, r)

    v = [
        T("Which key observation in a family pedigree provides definitive evidence that a trait is **autosomal dominant**?",
          "The condition appears in **every generation without skipping**, and every affected child has at least one affected parent",
          ["The condition appears only in males and skips three generations",
           "Two affected parents have only affected children in 100% of cases",
           "Unaffected parents frequently have affected offspring"],
          "Autosomal dominant traits show vertical transmission (no skipped generations) and affected individuals possess an affected parent.",
          "Autosomal dominant traits do not skip generations.", svg, "Autosomal Dominant Pedigree"),
        T("In the pedigree shown for an autosomal dominant trait, if two affected parents (individuals II-3 and II-4) have an unaffected child (III-2), what does this prove about the parents' genotypes?",
          "Both parents MUST be **heterozygous ($Hh$)**, because the unaffected child inherited a recessive allele ($h$) from each parent",
          ["Both parents are homozygous dominant ($HH$)",
           "The trait is located on the Y chromosome",
           "The mother is a carrier and the father is hemizygous"],
          "If the condition were recessive, unaffected parents could have affected children, but two affected parents could never produce an unaffected child.",
          "Two affected parents producing an unaffected child proves the trait is dominant and both parents are heterozygous.", svg, "Autosomal Dominant Pedigree"),
        T("What is the genotype of all unaffected individuals in an autosomal dominant pedigree (where $H$ is the dominant mutant allele)?",
          "**Homozygous recessive ($hh$)**",
          ["Heterozygous ($Hh$)", "Homozygous dominant ($HH$)", "Hemizygous ($H Y$)"],
          "Because $H$ is dominant, any individual without the disorder must completely lack allele $H$ and have genotype $hh$.",
          "Unaffected individuals must be homozygous recessive hh.", svg, "Autosomal Dominant Pedigree"),
    ]
    return finish(seed, 29, S29, pick(seed, v), "diagram_interpretation", ["pedigree_autosomal_dominant", "pedigree_evidence_deduction"])


# ----------------------------------------------------------------------------
# 30. Pedigree Interpretation: Autosomal Recessive
# ----------------------------------------------------------------------------
S30 = "30_pedigree_interpretation_autosomal_recessive_trait_carrier_parents"


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    gen1 = [("I-1", "M", False), ("I-2", "F", False)]
    gen2 = [("II-1", "F", False), ("II-2", "M", True), ("II-3", "F", False), ("II-4", "M", False)]
    gen3 = [("III-1", "F", True), ("III-2", "M", False)]
    svg = pedigree_chart_svg("Albinism (Autosomal Recessive)", gen1, gen2, gen3, r)

    v = [
        T("What observation in a pedigree provides conclusive evidence that a trait is **autosomal recessive**?",
          "Two unaffected parents have an **affected child**, indicating the condition **skips generations** and both parents are carriers",
          ["The condition appears in every generation without exception",
           "Only males are affected while females are completely immune",
           "Affected individuals always have two affected parents"],
          "An affected child born to phenotypically normal parents proves the parents are heterozygous carriers ($Aa$) of a recessive allele.",
          "Unaffected parents producing an affected child proves the trait is recessive.", svg, "Autosomal Recessive Pedigree"),
        T("In the pedigree shown, unaffected parents I-1 and I-2 have an affected son (II-2) with albinism ($aa$). What are the genotypes of parents I-1 and I-2?",
          "Both parents are **heterozygous carriers ($Aa$)**",
          ["Both parents are homozygous dominant ($AA$)",
           "Father is $Aa$ and mother is $aa$",
           "Father is $aa$ and mother is $AA$"],
          "To produce an $aa$ child, each parent must contribute one recessive allele $a$. Since neither parent is albino, both are $Aa$.",
          "Both unaffected parents must be carriers (Aa).", svg, "Autosomal Recessive Pedigree"),
        T("If two unaffected carrier parents ($Aa \\times Aa$) plan to have another child, what is the probability that this child will have the recessive condition?",
          "**$25\\%$ (or 1 in 4)**", ["$50\\%$", "$75\\%$", "$0\\%$"],
          "A monohybrid cross of two carriers yields a 1 in 4 chance ($25\\%$) of an affected homozygous recessive ($aa$) child.",
          "Carrier parents have a 25% chance of an affected child.", svg, "Autosomal Recessive Pedigree"),
    ]
    return finish(seed, 30, S30, pick(seed, v), "diagram_interpretation", ["pedigree_autosomal_recessive", "carrier_parents_deduction"])


# ----------------------------------------------------------------------------
# 31. Pedigree Interpretation: X-Linked Recessive
# ----------------------------------------------------------------------------
S31 = "31_pedigree_interpretation_x_linked_recessive_trait_haemophilia"


def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    gen1 = [("I-1", "M", False), ("I-2", "F", False)]
    gen2 = [("II-1", "F", False), ("II-2", "M", True), ("II-3", "F", False), ("II-4", "M", False)]
    gen3 = [("III-1", "M", True), ("III-2", "F", False)]
    svg = pedigree_chart_svg("Haemophilia (X-Linked Recessive)", gen1, gen2, gen3, r)

    v = [
        T("Which pattern in a pedigree strongly suggests **X-linked recessive inheritance** (such as haemophilia)?",
          "The condition occurs **predominantly in males** and is transmitted from carrier mothers to their sons, frequently skipping generations",
          ["Affected fathers transmit the condition directly to 100% of their sons",
           "Females are affected ten times more frequently than males",
           "Every affected individual has two affected parents"],
          "X-linked recessive traits show transmission through unaffected carrier females ($X^H X^h$) to affected sons ($X^h Y$).",
          "X-linked recessive traits affect males predominantly and pass from carrier mothers to sons.", svg, "X-Linked Recessive Pedigree"),
        T("In the pedigree shown, why can an affected father (II-2 with $X^h Y$) NEVER pass an X-linked recessive disorder to his biological son (III-2)?",
          "Because the father contributes only his **Y chromosome** to his sons, while the son receives his X chromosome exclusively from his mother",
          ["Because the father's X chromosome dissolves during meiosis",
           "Because the son's immune system rejects paternal mutations",
           "Because males do not inherit alleles from fathers"],
          "Fathers contribute a Y chromosome to sons and an X chromosome to daughters. Sons never receive an X chromosome from their father.",
          "Fathers contribute Y to sons, never their X chromosome.", svg, "X-Linked Recessive Pedigree"),
        T("If an affected female ($X^h X^h$) appears in an X-linked recessive pedigree, what MUST be true about her father's phenotype?",
          "Her father **MUST be affected ($X^h Y$)**",
          ["Her father must be an unaffected carrier",
           "Her father must be homozygous dominant",
           "Her father's phenotype is irrelevant"],
          "An affected female must inherit $X^h$ from her father; since males have only one X, a father carrying $X^h$ is inevitably affected ($X^h Y$).",
          "An affected daughter must have an affected father.", svg, "X-Linked Recessive Pedigree"),
    ]
    return finish(seed, 31, S31, pick(seed, v), "diagram_interpretation", ["pedigree_x_linked_recessive", "criss_cross_inheritance"])


# ----------------------------------------------------------------------------
# 32. Deducing Genotypes from Pedigree Evidence
# ----------------------------------------------------------------------------
S32 = "32_deducing_individual_genotypes_from_pedigree_evidence_step_by_step"


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    gen1 = [("I-1", "M", False), ("I-2", "F", False)]
    gen2 = [("II-1", "F", False), ("II-2", "M", True), ("II-3", "F", False), ("II-4", "M", False)]
    gen3 = [("III-1", "F", True), ("III-2", "M", False)]
    svg = pedigree_chart_svg("Genotype Deduction", gen1, gen2, gen3, r)

    v = [
        T("In an autosomal recessive pedigree, unaffected individual II-3 marries unaffected individual II-4 and they have an affected child (III-1 with genotype $nn$). Provide the genetic evidence determining the genotype of individual II-3.",
          "Individual II-3 must be **heterozygous ($Nn$)** because she is unaffected (has dominant allele $N$) and contributed a recessive allele ($n$) to affected child III-1",
          ["Individual II-3 is homozygous dominant ($NN$) because she is unaffected",
           "Individual II-3 is homozygous recessive ($nn$) because her child is affected",
           "Individual II-3 is hemizygous ($N Y$)"],
          "Deduction requires stating: (1) Unaffected phenotype means at least one dominant allele $N$; (2) Affected child ($nn$) required inheriting allele $n$ from II-3.",
          "State the dominant allele from phenotype and the recessive allele from the affected offspring.", svg, "Pedigree Genotype Deduction"),
        T("What is the first step recommended by examiners when analyzing an unfamiliar genetic pedigree?",
          "Identify individuals showing the recessive phenotype and assign their homozygous recessive genotypes (e.g. $nn$)",
          ["Assume all males are homozygous dominant",
           "Cross out all female symbols",
           "Assign all individuals a heterozygous genotype"],
          "Recessive phenotypes directly reveal genotypes ($nn$), providing unambiguous anchor points to trace alleles.",
          "Start by assigning homozygous recessive genotypes to all affected individuals.", svg, "Pedigree Genotype Deduction"),
        T("In the pedigree shown, why cannot the genotype of unaffected individual II-1 be determined with complete certainty?",
          "Individual II-1 could be either **homozygous dominant ($NN$) or heterozygous ($Nn$)**, as both genotypes produce the unaffected phenotype",
          ["Because females do not possess identifiable genotypes",
           "Because individual II-1 has no children to verify her alleles",
           "Because mutation rates in generation II exceed 50%"],
          "When both parents are carriers ($Nn \\times Nn$), an unaffected child has a $1/3$ chance of being $NN$ and a $2/3$ chance of being $Nn$.",
          "Unaffected offspring of carrier parents can be either NN or Nn.", svg, "Pedigree Genotype Deduction"),
    ]
    return finish(seed, 32, S32, pick(seed, v), "scientific_investigation", ["pedigree_step_by_step_deduction", "genotypic_ambiguity_carriers"])


# ----------------------------------------------------------------------------
# 33. Calculating Offspring Probabilities from Pedigree Lineages
# ----------------------------------------------------------------------------
S33 = "33_calculating_offspring_probabilities_from_pedigree_lineages"


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("A man whose father was albino ($aa$) marries a woman whose mother was albino ($aa$). Neither the man nor the woman has albinism. What is the probability that their first child will have albinism?",
          "**$25\\%$ (1 in 4)**", ["$50\\%$", "$0\\%$", "$75\\%$"],
          "Both parents inherited an allele $a$ from their respective albino parents, making both heterozygous ($Aa$). Crossing $Aa \\times Aa$ gives a $25\\%$ chance of an $aa$ child.",
          "Both parents are obligate carriers (Aa), yielding a 25% risk for offspring."),
        T("A woman who is a known carrier of haemophilia ($X^H X^h$) marries an unaffected man ($X^H Y$). What is the probability that their first child will be a **haemophiliac boy**?",
          "**$25\\%$ (1 in 4 of all children)**", ["$50\\%$", "$12.5\\%$", "$0\\%$"],
          "The probability of having a boy is $1/2$. The probability that a boy inherits $X^h$ is $1/2$. Overall probability: $1/2 \\times 1/2 = 1/4$ ($25\\%$).",
          "Multiply the probability of male sex (1/2) by the risk of inheriting Xh (1/2)."),
        T("If a man with Huntington's chorea (heterozygous $Hh$) marries an unaffected woman ($hh$), what percentage of their children is predicted to inherit the disease allele?",
          "**$50\\%$ (1 in 2)**", ["$25\\%$", "$75\\%$", "$100\\%$"],
          "A cross of $Hh \\times hh$ yields $50\\%\\ Hh$ (affected) and $50\\%\\ hh$ (unaffected).",
          "Heterozygous dominant x homozygous recessive yields 50% affected offspring."),
    ]
    return finish(seed, 33, S33, pick(seed, v), "scientific_investigation", ["pedigree_risk_probabilities", "multiplication_rule_genetics"])


# ----------------------------------------------------------------------------
# 34. Albinism: Autosomal Recessive
# ----------------------------------------------------------------------------
S34 = "34_albinism_autosomal_recessive_melanin_deficiency_inheritance"


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What biochemical defect underlies the genetic condition of **albinism**?",
          "Absence or defect of the enzyme tyrosinase, preventing the synthesis of the dark pigment melanin in skin, hair, and eyes",
          ["Excessive destruction of hemoglobin by the spleen",
           "Overproduction of keratin in the epidermal layer",
           "Deficiency of insulin receptors on hepatocytes"],
          "Albinism is an autosomal recessive disorder caused by mutations in the tyrosinase gene, halting melanin pigment synthesis.",
          "Albinism is caused by lack of melanin synthesis due to defective tyrosinase."),
        T("Which mode of inheritance governs human albinism?",
          "**Autosomal recessive**", ["Autosomal dominant", "Sex-linked recessive", "Co-dominant"],
          "Albinism is located on an autosome (chromosome 11) and requires two recessive alleles ($aa$) to be expressed.",
          "Albinism is an autosomal recessive condition."),
        T("Why are individuals with albinism at heightened risk of developing skin cancers in sunny climates like South Africa?",
          "Melanin absorbs ultraviolet (UV) radiation; lacking melanin, epidermal cell DNA is exposed to damaging mutagenic UV-B rays",
          ["Their blood contains no white blood cells",
           "Their skin cannot secrete sweat for thermoregulation",
           "They produce toxic melanin derivatives when heated"],
          "Melanin serves as a photoprotective shield against UV-induced thymine dimer mutations in keratinocyte DNA.",
          "Melanin protects DNA from UV radiation damage."),
    ]
    return finish(seed, 34, S34, pick(seed, v), "concept_explanation", ["albinism_biochemistry", "autosomal_recessive_inheritance"])


# ----------------------------------------------------------------------------
# 35. Cystic Fibrosis: Autosomal Recessive
# ----------------------------------------------------------------------------
S35 = "35_cystic_fibrosis_autosomal_recessive_cftr_gene_inheritance"


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What physiological pathology characterizes the autosomal recessive condition **cystic fibrosis**?",
          "Mutations in the CFTR gene result in defective chloride ion channels, producing abnormally thick and sticky mucus that obstructs respiratory and digestive tracts",
          ["Defective beta-globin chains leading to sickle-shaped erythrocytes",
           "Progressive loss of myelin sheath around motor neurons",
           "Failure of blood clotting following vascular injury"],
          "The CFTR gene codes for a transmembrane chloride conductor; defective transport causes dehydrated, viscous mucus clogging the bronchi and pancreatic ducts.",
          "Cystic fibrosis produces thick, sticky mucus clogging lungs and pancreas."),
        T("If two healthy parents discover they are both carriers of cystic fibrosis ($Cc$), what is the probability that their child will be a healthy carrier ($Cc$)?",
          "**$50\\%$ (2 in 4)**", ["$25\\%$", "$75\\%$", "$0\\%$"],
          "A cross of $Cc \\times Cc$ yields $1\\ CC$ (normal), $2\\ Cc$ (carriers), and $1\\ cc$ (affected). Carriers represent $2/4 = 50\\%$.",
          "Heterozygous carriers represent 50% of the offspring from two carrier parents."),
        T("Why is genetic testing for cystic fibrosis carrier status important in high-risk populations?",
          "It identifies asymptomatic carriers ($Cc$) before conception, enabling informed reproductive choices and early neonatal management",
          ["It permanently cures the genetic mutation in the parents' somatic cells",
           "It guarantees that children will inherit only dominant alleles",
           "It prevents all infectious respiratory diseases"],
          "Carrier screening allows prospective parents to assess recurrence risks and plan prenatal diagnostics.",
          "Carrier screening informs reproductive planning before conception."),
    ]
    return finish(seed, 35, S35, pick(seed, v), "concept_explanation", ["cystic_fibrosis_cftr_gene", "autosomal_recessive_carrier_risk"])


# ----------------------------------------------------------------------------
# 36. Huntington's Chorea: Autosomal Dominant
# ----------------------------------------------------------------------------
S36 = "36_huntingtons_chorea_autosomal_dominant_late_onset_neurodegeneration"


def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What unique clinical feature of **Huntington's chorea** (an autosomal dominant disorder) poses significant genetic counselling challenges?",
          "**Late onset of symptoms** (typically appearing between ages 35 and 50), often after affected individuals have already had children and passed on the allele",
          ["Symptoms only appear during infancy and vanish by adolescence",
           "It affects only individuals who carry two Y chromosomes",
           "It can be completely cured by dietary adjustments"],
          "Huntington's disease allele ($H$) causes adult-onset striatal neurodegeneration. Because symptoms manifest after reproductive years, the allele is frequently transmitted.",
          "Late adult onset means carriers often have children before knowing they carry the gene."),
        T("If an individual inherits one copy of the Huntington's allele ($Hh$), what is the likelihood that they will develop the disease in their lifetime?",
          "**$100\\%$ (near complete penetrance)**, because Huntington's chorea is governed by complete autosomal dominance",
          ["$25\\%$", "$50\\%$", "$0\\%$ unless exposed to radiation"],
          "Huntington's chorea is a dominant condition; inheriting a single allele ($H$) is sufficient to cause neurodegeneration.",
          "A single dominant Huntington allele causes the disease."),
        T("What molecular mutation is responsible for Huntington's disease on chromosome 4?",
          "An excessive expansion of **CAG trinucleotide repeats** (polyglutamine tract) within the huntingtin gene",
          ["A deletion of the entire centromere",
           "A point mutation replacing adenine with uracil",
           "A fusion between chromosome 21 and chromosome 14"],
          "Huntington's disease involves unstable CAG repeats ($>36$ repeats produces toxic mutant huntingtin protein aggregates).",
          "Huntington's disease is caused by an expansion of CAG trinucleotide repeats."),
    ]
    return finish(seed, 36, S36, pick(seed, v), "concept_explanation", ["huntingtons_disease_autosomal_dominant", "late_onset_genetic_counselling"])


# ----------------------------------------------------------------------------
# 37. Continuous vs Discontinuous Variation
# ----------------------------------------------------------------------------
S37 = "37_continuous_vs_discontinuous_variation_polygenic_traits_vs_monogenic"


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does **continuous variation** differ from **discontinuous variation** in human populations?",
          "Continuous variation exhibits a **range of phenotypes** with no distinct categories (e.g. human height, skin colour); discontinuous variation exhibits **distinct separate categories** with no intermediates (e.g. ABO blood groups)",
          ["Continuous variation is only found in plants while discontinuous variation is only found in animals",
           "Continuous variation is caused entirely by mutations while discontinuous variation is non-genetic",
           "Discontinuous variation always shows a bell-shaped normal distribution curve"],
          "Continuous traits (polygenic) form a spectrum influenced by environmental factors. Discontinuous traits (monogenic) fall into distinct non-overlapping classes.",
          "Continuous variation forms a spectrum; discontinuous variation falls into distinct categories."),
        T("Which of the following human traits represents an example of **discontinuous variation**?",
          "**ABO blood groups** (or tongue rolling ability)",
          ["Human adult height", "Body mass index", "Skin pigmentation tone"],
          "Blood types (A, B, AB, O) and ability to roll the tongue are clear distinct categories with no intermediate phenotypes.",
          "Blood groups are distinct categories with no intermediates."),
        T("What genetic mechanism typically underlies traits displaying **continuous variation**?",
          "**Polygenic inheritance** (multiple gene loci exerting additive effects) interacting with environmental influences",
          ["A single monogenic gene locus with complete Mendelian dominance",
           "Inversion of the entire Y chromosome",
           "Absence of meiotic crossing over"],
          "Polygenic traits involve multiple genes contributing additively to create a continuous bell-shaped phenotypic distribution.",
          "Polygenic inheritance (multiple genes acting together) produces continuous variation."),
    ]
    return finish(seed, 37, S37, pick(seed, v), "concept_explanation", ["continuous_vs_discontinuous_variation", "polygenic_inheritance"])


# ----------------------------------------------------------------------------
# 38. Biotechnology: Definition & Scope
# ----------------------------------------------------------------------------
S38 = "38_biotechnology_definition_traditional_versus_modern_genetic_engineering"


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the broad scientific definition of **biotechnology**?",
          "The use of biological organisms, biological systems, or cellular processes to produce goods, services, and technologies for human benefit",
          ["The computer simulation of cellular respiration",
           "The study of fossilised dinosaurs and evolutionary timelines",
           "The extraction of crude oil using mechanical drills"],
          "Biotechnology harnesses living organisms (microbes, plants, animals) or cellular components to manufacture commercial and medical products.",
          "Biotechnology uses living organisms to create useful products for humans."),
        T("Which activity is an example of **traditional biotechnology** rather than modern genetic engineering?",
          "**Fermentation of malted barley by yeast (*Saccharomyces*) to brew beer**",
          ["Inserting human insulin genes into bacterial plasmids",
           "Creating herbicide-resistant genetically modified maize",
           "Reproductive cloning of mammals using somatic cell nuclear transfer"],
          "Traditional biotechnology utilizes natural living organisms without direct recombinant DNA gene editing.",
          "Fermentation by yeast is a traditional biotechnology."),
        T("How does modern **genetic engineering (recombinant DNA technology)** differ from traditional selective breeding?",
          "Genetic engineering can transfer specific individual genes across unrelated species boundaries; selective breeding is limited to sexual crosses within the same species",
          ["Genetic engineering takes several centuries to produce measurable results",
           "Selective breeding directly manipulates plasmid vectors",
           "Genetic engineering cannot modify plant genomes"],
          "Genetic modification enables precise transgenic gene insertion across phylogenetic kingdoms (e.g. bacterial Bt gene into maize plants).",
          "Genetic engineering transfers specific genes directly across species boundaries."),
    ]
    return finish(seed, 38, S38, pick(seed, v), "concept_explanation", ["biotechnology_definition", "traditional_vs_modern_biotech"])


# ----------------------------------------------------------------------------
# 39. Recombinant DNA: Restriction Enzymes
# ----------------------------------------------------------------------------
S39 = "39_recombinant_dna_technology_restriction_enzymes_and_sticky_ends"


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = recombinant_plasmid_svg(r)
    v = [
        T("What is the biochemical role of **restriction endonucleases (restriction enzymes)** in recombinant DNA technology?",
          "They recognize specific palindromic DNA nucleotide sequences and cleave the phosphodiester bonds at specific restriction sites",
          ["They join fragmented DNA strands together by condensation reactions",
           "They transcribe mRNA into functional polypeptides",
           "They unwind the double helix during DNA replication"],
          "Restriction enzymes act as molecular scissors, cutting DNA molecules at specific palindromic recognition sequences.",
          "Restriction enzymes cut DNA at specific palindromic recognition sites.", svg, "Recombinant DNA Cleavage"),
        T("What are **sticky ends** produced by certain restriction enzyme digestions?",
          "Short single-stranded overhangs of unpaired nucleotides that can readily form complementary hydrogen bonds with matching cohesive ends",
          ["Blunt fragments that cannot bond with any other nucleic acid",
           "Lipid droplets that coat the outside of bacterial vectors",
           "Protein caps that seal damaged chromatin"],
          "Staggered cleavage generates complementary single-stranded overhanging sticky ends that anneal via base pairing.",
          "Sticky ends are single-stranded overhanging ends that form complementary base pairs.", svg, "Recombinant DNA Cleavage"),
        T("Why must the **same restriction enzyme** be used to cut both the donor human DNA and the bacterial plasmid vector?",
          "To ensure both DNA fragments possess complementary sticky ends that can anneal together",
          ["To sterilize the bacterial culture against viral infections",
           "To prevent the donor gene from transcribing RNA",
           "To double the size of the bacterial ribosome"],
          "Using identical restriction enzymes produces complementary overhanging base sequences that pair seamlessly.",
          "Using the same enzyme ensures matching complementary sticky ends.", svg, "Recombinant DNA Cleavage"),
    ]
    return finish(seed, 39, S39, pick(seed, v), "scientific_investigation", ["restriction_enzymes_role", "sticky_ends_complementarity"])


# ----------------------------------------------------------------------------
# 40. Recombinant DNA: Plasmids & DNA Ligase
# ----------------------------------------------------------------------------
S40 = "40_recombinant_dna_vectors_bacterial_plasmids_and_dna_ligase"


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = recombinant_plasmid_svg(r)
    v = [
        T("What is a **plasmid** and why is it utilized as a vector in genetic engineering?",
          "A small, circular, self-replicating extrachromosomal DNA molecule in bacteria that can transport foreign genes into a host organism",
          ["A structural protein in the bacterial cell wall that prevents lysis",
           "A specialised ribosome that synthesizes viral coats",
           "The main nucleoid chromosome of a eukaryotic nucleus"],
          "Plasmids are autonomous circular DNA vectors that accept foreign gene inserts and replicate inside bacterial hosts.",
          "Plasmids are small circular bacterial DNA molecules used as cloning vectors.", svg, "Plasmid Vector and DNA Ligase"),
        T("What is the function of the enzyme **DNA ligase** in constructing a recombinant plasmid?",
          "It catalyses the formation of covalent phosphodiester bonds, permanently sealing the sugar-phosphate backbone between the foreign gene and the plasmid vector",
          ["It hydrolyses hydrogen bonds to unzip the double helix",
           "It cuts the plasmid open at the restriction site",
           "It digests the bacterial cell membrane during transformation"],
          "DNA ligase acts as molecular glue, sealing nicks in the sugar-phosphate backbone between annealed DNA fragments.",
          "DNA ligase seals the sugar-phosphate backbone between gene and plasmid.", svg, "Plasmid Vector and DNA Ligase"),
        T("What term designates the uptake and incorporation of foreign recombinant plasmids into a bacterial host cell?",
          "**Bacterial transformation**", ["Mitotic cytokinesis", "Meiotic crossing over", "Spermatogenesis"],
          "Transformation is the process by which bacteria absorb foreign genetic material from their surroundings.",
          "Transformation is the uptake of foreign plasmids by bacterial cells.", svg, "Plasmid Vector and DNA Ligase"),
    ]
    return finish(seed, 40, S40, pick(seed, v), "scientific_investigation", ["plasmid_vector_role", "dna_ligase_molecular_glue"])


# ----------------------------------------------------------------------------
# 41. Industrial Production of Human Insulin
# ----------------------------------------------------------------------------
S41 = "41_industrial_production_of_human_insulin_using_transformed_e_coli"


def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = recombinant_plasmid_svg(r)
    v = [
        T("Why was the commercial production of human insulin via recombinant *Escherichia coli* a major medical breakthrough?",
          "It produces authentic human insulin that does not trigger allergic reactions, unlike animal insulin previously harvested from pig or cattle pancreases",
          ["It permanently cures diabetes with a single pill",
           "It eliminates the need for blood glucose monitoring",
           "It allows insulin to be synthesized without requiring amino acids"],
          "Recombinant human insulin eliminated immunological rejection and shortages associated with porcine and bovine insulin extracts.",
          "Recombinant insulin is chemically identical to human insulin and avoids allergic reactions.", svg, "Human Insulin Production"),
        T("Place the following steps of recombinant insulin production in correct chronological order:\n1. Cut human DNA and plasmid with restriction enzyme\n2. Seal insulin gene into plasmid using DNA ligase\n3. Transform *E. coli* bacteria with recombinant plasmid\n4. Culture bacteria in fermenters and harvest insulin",
          "**1 $\\rightarrow$ 2 $\\rightarrow$ 3 $\\rightarrow$ 4**",
          ["4 $\\rightarrow$ 3 $\\rightarrow$ 2 $\\rightarrow$ 1",
           "2 $\\rightarrow$ 1 $\\rightarrow$ 4 $\\rightarrow$ 3",
           "3 $\\rightarrow$ 1 $\\rightarrow$ 2 $\\rightarrow$ 4"],
          "The recombinant pipeline: restriction cleavage (1) $\\rightarrow$ ligation (2) $\\rightarrow$ transformation (3) $\\rightarrow$ fermentation and purification (4).",
          "Cut DNA -> ligate plasmid -> transform bacteria -> culture and harvest.", svg, "Human Insulin Production"),
        T("Why are bacteria such as *E. coli* ideal host organisms for biotechnology protein synthesis?",
          "They have rapid generation times, simple nutritional requirements, reproduce asexually to form identical clones, and readily express plasmid genes",
          ["They possess eukaryotic nuclei wrapped around multiple histone proteins",
           "They do not require enzymes to synthesize proteins",
           "They live inside human blood cells permanently"],
          "Bacteria double rapidly under optimized bioreactor conditions, mass-producing target proteins cost-effectively.",
          "Bacteria reproduce rapidly and easily express cloned foreign genes.", svg, "Human Insulin Production"),
    ]
    return finish(seed, 41, S41, pick(seed, v), "scientific_investigation", ["recombinant_insulin_pipeline", "biotechnology_medical_benefits"])


# ----------------------------------------------------------------------------
# 42. Genetically Modified Crops: Bt Maize
# ----------------------------------------------------------------------------
S42 = "42_genetically_modified_crops_bt_maize_insect_resistance_endotoxin"


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What genetic modification was engineered into **Bt maize** grown extensively in South Africa?",
          "A gene from the soil bacterium *Bacillus thuringiensis* was inserted, causing the maize to produce a crystal Cry protein endotoxin toxic to the stalk borer insect larva",
          ["A fish gene that prevents leaves from freezing during winter frost",
           "A fungal gene that produces synthetic penicillin in the root nodules",
           "A viral coat gene that accelerates chlorophyll synthesis"],
          "Bt maize expresses the *Bacillus thuringiensis* endotoxin, which binds to gut receptors of pest larvae (e.g. African stalk borer), protecting the crop without chemical spraying.",
          "Bt maize expresses a bacterial endotoxin toxic to stalk borer larvae."),
        T("What is a primary agricultural and environmental benefit of cultivating Bt maize for South African commercial and smallholder farmers?",
          "**Significant reduction in chemical pesticide application**, lowering production costs and preventing insecticide runoff into aquatic ecosystems",
          ["Maize plants grow three times taller and do not require water",
           "The maize grain tastes like chocolate and requires no cooking",
           "The crop completely eliminates the need for nitrogenous fertilizer"],
          "Bt maize minimizes broad-spectrum organophosphate spraying, conserving beneficial non-target insects.",
          "Bt maize reduces chemical pesticide use and insecticide environmental toxicity."),
        T("How does the Bt endotoxin specifically kill the African stalk borer larva (*Busseola fusca*)?",
          "The alkaline pH in the insect larva midgut activates the Cry crystal protein, which perforates the gut epithelium, causing cell lysis and starvation",
          ["It poisons the insect's nervous system by inhibiting acetylcholine",
           "It suffocates the larva by blocking its spiracles",
           "It freezes the insect's hemolymph solid"],
          "The Cry protein binds specifically to cadherin receptors in the alkaline insect midgut, creating lethal pores.",
          "Cry toxin binds to midgut receptors, creating pores in the gut lining."),
    ]
    return finish(seed, 42, S42, pick(seed, v), "scientific_investigation", ["bt_maize_mechanism", "cry_endotoxin_pest_resistance"])


# ----------------------------------------------------------------------------
# 43. GMO Benefits: Food Security & Golden Rice
# ----------------------------------------------------------------------------
S43 = "43_gmo_benefits_drought_tolerance_yield_enhancement_golden_rice"


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What nutritional deficiency was **Golden Rice** engineered to prevent in developing nations?",
          "**Vitamin A deficiency** (preventing childhood blindness and immune impairment) by inserting genes that synthesize beta-carotene (provitamin A) in the edible endosperm",
          ["Iron deficiency anaemia by adding haemoglobin to rice roots",
           "Iodine deficiency goitre by extracting ocean salt",
           "Protein-energy malnutrition by producing synthetic ovalbumin"],
          "Golden Rice was biofortified with daffodil and bacterial genes directing beta-carotene biosynthesis in rice endosperm.",
          "Golden Rice produces beta-carotene to combat Vitamin A deficiency."),
        T("How can genetically modified crops directly enhance **food security** in drought-prone regions of Sub-Saharan Africa?",
          "By inserting drought-tolerance genes (e.g. DroughtGard maize) that maintain cellular turgor and metabolic yield under severe water deficit",
          ["By enabling crops to grow in total darkness inside mineshafts",
           "By eliminating the need for sunlight during photosynthesis",
           "By allowing plants to absorb atmospheric nitrogen directly without soil"],
          "Drought-tolerant transgenic cultivars reduce crop failure risk during dry spells, stabilizing staple food availability.",
          "Drought-tolerant GMOs stabilize food production in semi-arid regions."),
        T("Which of the following is another well-documented agronomic benefit of genetically modified crops?",
          "**Extended shelf-life and reduced post-harvest spoilage** (e.g. Flavr Savr tomato by silencing polygalacturonase)",
          ["Total eradication of all plant pathogenic fungi globally",
           "Plants that can reproduce without producing seeds or flowers",
           "Crops that generate electrical currents for rural homes"],
          "Gene silencing techniques delay fruit softening, reducing food waste along the supply chain.",
          "Extended shelf-life reduces post-harvest food waste."),
    ]
    return finish(seed, 43, S43, pick(seed, v), "scientific_investigation", ["golden_rice_vitamin_a", "gmo_food_security_benefits"])


# ----------------------------------------------------------------------------
# 44. GMO Concerns: Superweeds & Biodiversity
# ----------------------------------------------------------------------------
S44 = "44_gmo_socio_economic_and_environmental_concerns_superweeds_biodiversity"


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What ecological risk is associated with the widespread use of herbicide-resistant genetically modified crops (e.g. Roundup Ready crops)?",
          "Cross-pollination and gene flow from transgenic crops to wild relatives, creating herbicide-resistant **'superweeds'**",
          ["Immediate extinction of all honeybees within 24 hours",
           "Complete salinisation of groundwater aquifers",
           "Depletion of atmospheric carbon dioxide levels"],
          "Pollen transfer can introduce herbicide tolerance genes into related weed species, necessitating harsher chemical controls.",
          "Gene flow can produce herbicide-resistant superweeds."),
        T("What socio-economic concern is frequently raised by smallholder farmers regarding proprietary genetically modified seeds?",
          "High recurring costs of patented seeds and terminator technology that prevent farmers from saving and replanting seeds, increasing dependence on multinational seed corporations",
          ["GMO seeds cannot grow in African soils",
           "GMO crops attract locust swarms exclusively",
           "Government regulations mandate giving away crops for free"],
          "Patented seeds require annual purchase and technology fees, creating financial vulnerability for resource-poor farmers.",
          "High annual seed costs create dependence on seed corporations."),
        T("How might the cultivation of insect-resistant GMO crops potentially affect non-target biodiversity?",
          "Pollen containing endotoxins could potentially harm beneficial insects or non-target caterpillars feeding on wild flora adjacent to crop fields",
          ["It chemically converts adult butterflies into predatory carnivores",
           "It causes earthworms to cease burrowing in topsoil",
           "It reduces soil mineral content to zero"],
          "Studies evaluate whether transgenic pollen drift impacts non-target species, requiring buffer zones around GMO fields.",
          "Transgenic insecticidal toxins may affect non-target beneficial insect populations."),
    ]
    return finish(seed, 44, S44, pick(seed, v), "scientific_investigation", ["gmo_ecological_concerns", "superweeds_gene_flow"])


# ----------------------------------------------------------------------------
# 45. Reproductive Cloning: SCNT
# ----------------------------------------------------------------------------
S45 = "45_reproductive_cloning_scnt_somatic_cell_nuclear_transfer_dolly"


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What was the pioneering technique utilized in 1996 to clone **Dolly the sheep**, the first cloned adult mammal?",
          "**Somatic Cell Nuclear Transfer (SCNT)**: transferring a diploid nucleus from an adult somatic cell into an enucleated ovum",
          ["Artificial insemination of a surrogate ewe with irradiated sperm",
           "In vitro fertilization of two haploid polar bodies",
           "Polymerase chain reaction amplification of sheep zygote DNA"],
          "SCNT involves removing the nucleus from a donor egg (enucleation) and replacing it with the nucleus of an adult somatic cell, followed by electrical stimulation.",
          "SCNT transfers an adult diploid nucleus into an enucleated egg."),
        T("In the cloning of Dolly the sheep, from which individual did Dolly inherit her nuclear genetic identity?",
          "The **Finn-Dorset ewe that donated the diploid somatic nucleus** from her mammary gland cell",
          ["The Scottish Blackface ewe that donated the enucleated ovum",
           "The surrogate mother ewe that carried the pregnancy to term",
           "Equal genetic contributions from all three sheep"],
          "Nuclear DNA determines genetic identity; Dolly was a genetic clone of the sheep providing the somatic nucleus.",
          "Dolly is genetically identical to the nucleus donor sheep."),
        T("What is the primary commercial or agricultural objective of **reproductive cloning** in livestock?",
          "To replicate and propagate elite livestock individuals displaying exceptional traits (e.g. champion milk yield or disease resistance) with 100% genetic fidelity",
          ["To generate brand-new wild species that can survive in arid desert biomes",
           "To replace all natural sexual reproduction in wild animals",
           "To eliminate the need for livestock vaccination programs"],
          "Cloning preserves proven high-value agricultural genomes that would be scrambled by meiotic recombination.",
          "Reproductive cloning copies elite prize livestock with exact genetic fidelity."),
    ]
    return finish(seed, 45, S45, pick(seed, v), "scientific_investigation", ["scnt_cloning_mechanism", "dolly_the_sheep_nuclear_donor"])


# ----------------------------------------------------------------------------
# 46. Therapeutic Cloning
# ----------------------------------------------------------------------------
S46 = "46_therapeutic_cloning_embryonic_stem_cells_and_tissue_regeneration"


def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How does **therapeutic cloning** differ fundamentally from reproductive cloning?",
          "Therapeutic cloning creates an early embryo strictly to harvest **embryonic stem cells** for medical tissue repair, without implanting it into a uterus to produce a baby",
          ["Therapeutic cloning produces identical living quadruplets",
           "Therapeutic cloning involves modifying genes using CRISPR",
           "Therapeutic cloning creates clones that live only in test tubes"],
          "Therapeutic cloning produces patient-matched stem cells for degenerative diseases; reproductive cloning implants the embryo to produce a live-born organism.",
          "Therapeutic cloning harvests stem cells for medicine without creating a baby."),
        T("What is the major immunological advantage of therapeutic cloning for patients requiring tissue or organ transplantation?",
          "The cultured stem cells possess the **patient's own nuclear genome**, preventing immunological rejection by the patient's immune system",
          ["The cells are immune to all viral and bacterial infections",
           "The transplanted tissue produces antibodies that destroy cancer cells",
           "The cells undergo infinite mitosis without aging"],
          "Because the clone carries the recipient's nuclear DNA, the tissue is recognized as self, eliminating the need for immunosuppressive drugs.",
          "Patient-matched cloned tissue prevents organ rejection."),
        T("Which degenerative human conditions hold promising therapeutic applications for stem cell therapy?",
          "**Type 1 diabetes** (islet cell regeneration), **Parkinson's disease** (dopamine neurons), and **spinal cord injuries** (motor neuron repair)",
          ["Common bacterial ear infections and seasonal viral influenza",
           "Refractive myopia and minor skin abrasions",
           "Iron deficiency anaemia and scurvy"],
          "Pluripotent stem cells can differentiate into insulin-secreting beta cells, dopaminergic neurons, and cardiomyocytes.",
          "Stem cell therapy targets Parkinson's, Type 1 diabetes, and spinal cord injury."),
    ]
    return finish(seed, 46, S46, pick(seed, v), "scientific_investigation", ["therapeutic_cloning_principles", "preventing_tissue_rejection"])


# ----------------------------------------------------------------------------
# 47. Stem Cells: Embryonic vs Adult
# ----------------------------------------------------------------------------
S47 = "47_stem_cells_pluripotent_embryonic_versus_multipotent_adult_stem_cells"


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What biological property defines **embryonic stem cells** as **pluripotent**?",
          "They have the capacity to divide indefinitely and differentiate into almost **any cell type** in the human body",
          ["They can only form one specific tissue type, such as epidermis",
           "They can develop into a complete human organism including placenta",
           "They have lost the ability to perform cellular respiration"],
          "Pluripotent embryonic stem cells (from the blastocyst inner cell mass) can form all three germ layers (ectoderm, mesoderm, endoderm).",
          "Pluripotent embryonic stem cells can differentiate into almost any cell type."),
        T("How do **adult stem cells** (such as hematopoietic stem cells in bone marrow) differ from embryonic stem cells?",
          "They are **multipotent**, restricted to differentiating into a limited range of specialised cell types within a specific tissue",
          ["They possess only half the normal diploid chromosome number",
           "They cannot undergo mitotic cell division",
           "They have no nuclear membrane or genetic code"],
          "Adult stem cells maintain and repair specific tissues (e.g. bone marrow stem cells produce blood cell lineages only).",
          "Adult stem cells are multipotent and restricted to specific tissue lineages."),
        T("What is the primary ethical dilemma surrounding research using human **embryonic stem cells**?",
          "Harvesting stem cells from the 5-day-old blastocyst results in the **destruction of the human embryo**, which some view as destroying potential human life",
          ["The transplanted stem cells frequently transform into venomous toxins",
           "The procedure requires radioactive isotopes",
           "Embryos are cloned from extinct animal species"],
          "The moral status of the pre-implantation blastocyst is the central debate between regenerative medical benefits and embryo protection.",
          "Ethical debates centre on the destruction of the pre-implantation embryo."),
    ]
    return finish(seed, 47, S47, pick(seed, v), "concept_explanation", ["pluripotent_vs_multipotent_stem_cells", "stem_cell_ethical_debates"])


# ----------------------------------------------------------------------------
# 48. Human Genome Project & Personalized Medicine
# ----------------------------------------------------------------------------
S48 = "48_human_genome_project_goals_findings_and_personalized_medicine"


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What was the primary scientific milestone achieved by the international **Human Genome Project (HGP)** completed in 2003?",
          "Sequencing the entire human nuclear genome of approximately **3 billion base pairs** and mapping the physical loci of around 20 000–25 000 genes",
          ["Synthesizing an artificial human being in a laboratory test tube",
           "Curing all human viral and bacterial infectious diseases",
           "Proving that human DNA does not undergo mutations"],
          "The HGP decoded the 3.2 billion base pair human reference genome, identifying human gene numbers and chromosomal locations.",
          "The HGP sequenced all 3 billion base pairs of the human genome."),
        T("How has genomic sequencing fostered the development of **pharmacogenomics and personalized medicine**?",
          "Medications and drug dosages can be tailored to a patient's individual genetic profile, maximizing clinical efficacy and minimizing adverse drug reactions",
          ["Patients can choose their baby's eye colour in pharmacies",
           "All pharmaceuticals are replaced by herbal infusions",
           "Every hospital patient receives identical medication"],
          "Genetic variants in drug-metabolizing enzymes (e.g. cytochrome P450) determine individual pharmaceutical responses.",
          "Personalized medicine tailors treatments to individual genetic profiles."),
        T("What ethical and privacy concern has emerged from widespread commercial human genomic testing?",
          "**Genetic discrimination** by insurance companies or employers based on an individual's genetic predisposition to late-onset diseases",
          ["Laboratory computers becoming infected with biological human viruses",
           "Patients losing their blood type after sequencing",
           "Loss of human speech capabilities"],
          "Privacy laws (e.g. GINA) protect citizens against genetic discrimination by health insurers and employers.",
          "Genetic discrimination based on pre-existing disease predispositions is an ethical concern."),
    ]
    return finish(seed, 48, S48, pick(seed, v), "scientific_investigation", ["human_genome_project_milestones", "personalized_medicine_ethics"])


# ----------------------------------------------------------------------------
# 49. Genetic Counselling & Prenatal Diagnosis
# ----------------------------------------------------------------------------
S49 = "49_genetic_counselling_amniocentesis_karyotyping_and_risk_assessment"


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary role of a certified **genetic counsellor**?",
          "To assess family histories and pedigrees, calculate the mathematical risk of inherited disorders, and explain diagnostic and management options objectively without coercion",
          ["To mandate which couples are legally permitted to marry",
           "To edit defective genes out of embryonic DNA before birth",
           "To prescribe hormonal birth control pills directly"],
          "Genetic counsellors provide non-directive medical information, helping families understand inheritance risks and make informed decisions.",
          "Genetic counsellors assess genetic risks and explain options without dictating choices."),
        T("What invasive prenatal diagnostic procedure samples fetal cells from the amniotic fluid to analyze the fetal karyotype?",
          "**Amniocentesis**", ["Mammography", "Endoscopy", "Dialysis"],
          "Amniocentesis inserts a needle into the amniotic sac under ultrasound guidance, harvesting shed fetal cells for karyotype analysis.",
          "Amniocentesis extracts amniotic fluid containing fetal cells for karyotyping."),
        T("Under what circumstance is prenatal genetic screening or counselling strongly advised for prospective parents?",
          "Advanced maternal age ($\\ge 35$ years), a family history of chromosomal abnormalities or single-gene disorders, or previous children with genetic conditions",
          ["Whenever the two biological parents have different natural hair colours",
           "If the parents are of identical blood groups",
           "Whenever conception occurs during winter"],
          "Advanced maternal age significantly elevates non-disjunction risks (e.g. Down syndrome); family pedigrees identify carrier statuses.",
          "Advanced maternal age and family history of genetic disorders warrant genetic counselling."),
    ]
    return finish(seed, 49, S49, pick(seed, v), "scientific_investigation", ["genetic_counselling_role", "amniocentesis_prenatal_testing"])


# ----------------------------------------------------------------------------
# 50. Mitochondrial DNA: Maternal Lineage & African Origins
# ----------------------------------------------------------------------------
S50 = "50_mitochondrial_dna_mtdna_maternal_inheritance_and_african_origins"


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why is **mitochondrial DNA (mtDNA)** inherited strictly along the **maternal lineage** in humans?",
          "During fertilization, the sperm's mitochondria in the midpiece are shed or degraded, so the zygote receives all its mitochondria exclusively from the mother's ovum",
          ["Mitochondria in males do not possess DNA molecules",
           "Maternal antibodies destroy paternal mitochondria in the testis",
           "mtDNA undergoes crossing over with the Y chromosome"],
          "Sperm contribute only nuclear DNA; the large maternal ovum cytoplasm supplies 100% of the zygote's mitochondria.",
          "The ovum provides all mitochondria to the zygote; sperm mitochondria are discarded."),
        T("Why is mitochondrial DNA a powerful molecular clock for tracing human evolutionary history and maternal lineages?",
          "mtDNA does **not undergo meiotic crossing over** and accumulates mutations at a steady, measurable rate",
          ["mtDNA mutates a million times faster than nuclear DNA every hour",
           "mtDNA contains no adenine or thymine bases",
           "mtDNA is identical in all vertebrate species"],
          "Because mtDNA passes intact without meiotic recombination, differences represent sequence mutations accumulated over generations.",
          "mtDNA does not recombine and mutates at a steady rate, acting as a molecular clock."),
        T("How does global mitochondrial DNA research support the **'Out of Africa' hypothesis** for the origin of anatomically modern humans (*Homo sapiens*)?",
          "Indigenous African populations exhibit the **highest genetic diversity in mtDNA**, indicating they represent the oldest, ancestral human lineage ('Mitochondrial Eve')",
          ["African populations possess completely different codons from other humans",
           "Mitochondria were first synthesized in African soil",
           "All non-African populations possess circular nuclear chromosomes"],
          "Populations residing the longest accumulate the greatest mutational diversity; the deepest mtDNA branches root exclusively in Africa.",
          "Highest mtDNA diversity in African populations proves humans originated in Africa."),
    ]
    return finish(seed, 50, S50, pick(seed, v), "concept_explanation", ["mtdna_maternal_inheritance", "mitochondrial_eve_out_of_africa"])


BUILDERS_26_50: Dict[str, Any] = {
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

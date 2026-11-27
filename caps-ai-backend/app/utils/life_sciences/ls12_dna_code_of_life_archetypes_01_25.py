"""Grade 12 Life Sciences: DNA – The Code of Life Subskills 01-25.

Discrete semantic subskill builders 01 to 25 covering nucleotide monomer structure,
purines vs pyrimidines, phosphodiester bonds, Watson-Crick double helix, Chargaff's rules,
Franklin's X-ray diffraction, nuclear vs extranuclear DNA (mtDNA/cpDNA), RNA structure & classes,
DNA vs RNA comparison, semi-conservative replication mechanism, and gel electrophoresis foundations.
Complies with diagram doctrine and CAPS 6-pillar contract.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls12_dna_code_of_life_common import (
    T,
    dna_double_helix_svg,
    dna_profile_gel_svg,
    finish,
    nucleotide_diagram_svg,
    num_wrong,
    pick,
    pick_letters,
    replication_fork_svg,
)

S01 = "nucleotide_structure_phosphate_deoxyribose_nitrogenous_base"
S02 = "purines_adenine_guanine_versus_pyrimidines_thymine_cytosine"
S03 = "phosphodiester_bonds_and_sugar_phosphate_backbone_polarity"
S04 = "complementary_base_pairing_hydrogen_bonds_two_vs_three"
S05 = "antiparallel_orientation_5_prime_to_3_prime_double_helix"
S06 = "chargaffs_rules_base_percentage_calculations_purine_pyrimidine_ratio"
S07 = "historical_discovery_franklin_photo_51_watson_crick_model"
S08 = "nuclear_dna_chromatin_network_histone_proteins_and_genes"
S09 = "mitochondrial_dna_mtdna_maternal_inheritance_and_tracing"
S10 = "chloroplast_dna_cpdna_extranuclear_photosynthetic_inheritance"
S11 = "rna_chemical_structure_ribose_sugar_and_uracil_single_strand"
S12 = "messenger_rna_mrna_linear_transcript_and_codons"
S13 = "transfer_rna_trna_cloverleaf_anticodon_and_amino_acid_site"
S14 = "ribosomal_rna_rrna_structural_and_catalytic_peptidyl_role"
S15 = "comparative_table_dna_versus_rna_sugar_bases_strands_location"
S16 = "microscopic_localization_nuclear_versus_cytoplasmic_nucleic_acids"
S17 = "semi_conservative_dna_replication_timing_in_interphase_s_phase"
S18 = "dna_helicase_unwinding_unzipping_and_hydrogen_bond_breakage"
S19 = "dna_replication_fork_leading_and_lagging_template_strands"
S20 = "dna_polymerase_free_nucleotide_pairing_and_sugar_phosphate_bonding"
S21 = "semi_conservative_principle_conserving_one_parental_and_one_new_strand"
S22 = "biological_significance_of_dna_replication_genetic_fidelity"
S23 = "dna_profiling_non_coding_vntr_and_str_short_tandem_repeats"
S24 = "dna_profiling_pcr_amplification_and_restriction_digestion"
S25 = "gel_electrophoresis_agarose_matrix_molecular_size_separation"


# --------------------------------------------------------------------------- Builders 01-05
def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["phosphate", "sugar", "base"])
    svg = nucleotide_diagram_svg(letters, r)
    v = [
        T(f"In the deoxyribonucleotide monomer, which chemical component is designated by pointer **{letters['sugar']}**?",
          "The 5-carbon pentose sugar **deoxyribose** ($C_5H_{10}O_4$)",
          ["A phosphate group", "A nitrogenous purine base", "A 6-carbon glucose molecule"],
          "Deoxyribose is the central 5-carbon aldopentose lacking an oxygen atom at position 2'.",
          "Central pentose sugar deoxyribose.", svg, "Deoxyribonucleotide monomer structure"),
        T(f"What chemical group is indicated at pointer **{letters['phosphate']}**, and what overall electrical charge does it confer to nucleic acids?",
          "A **phosphate group ($PO_4^{3-}\\text{)}$**, conferring a net negative electrical charge to the DNA molecule",
          ["An amino acid group with a positive charge", "A lipid fatty acid with a neutral charge", "A ribose sugar with no charge"],
          "Ionized phosphate groups impart a polyanionic negative charge, enabling electrophoretic migration.",
          "Phosphate group confers a negative charge.", svg, "Deoxyribonucleotide monomer structure"),
        T(f"Identify the constituent at pointer **{letters['base']}** that encodes genetic hereditary information through its sequence.",
          "A **nitrogenous base** (Adenine, Thymine, Guanine, or Cytosine)",
          ["A branched glycerol lipid molecule", "A covalent phosphate ester bridge", "A folded polypeptide amino acid chain"],
          "The linear sequence of four nitrogenous bases constitutes the digital genetic alphabet.",
          "Nitrogenous base carries genetic information.", svg, "Deoxyribonucleotide monomer structure"),
    ]
    it = pick(seed, v)
    return finish(seed, 1, S01, it, "diagram_interpretation", ["nucleotide_components_confusion", "phosphate_charge_error"])


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["phosphate", "sugar", "base"])
    svg = nucleotide_diagram_svg(letters, r)
    v = [
        T("What is the fundamental structural difference between **purine** bases and **pyrimidine** bases in nucleic acids?",
          "Purines (**Adenine and Guanine**) have a large **double-ring** structure, whereas pyrimidines (**Thymine and Cytosine**) have a smaller **single-ring** structure",
          [
              "Purines have a single ring; pyrimidines have a double ring",
              "Purines contain sulphur atoms; pyrimidines contain iron atoms",
              "Purines only occur in RNA; pyrimidines only occur in DNA",
          ],
          "Purines consist of fused six- and five-membered heterocyclic rings; pyrimidines consist of single six-membered rings.",
          "Purines have double rings; pyrimidines have single rings.", svg, "Purine vs pyrimidine chemical structure"),
        T("Which nitrogenous bases found in DNA belong strictly to the **pyrimidine** family?",
          "**Thymine (T)** and **Cytosine (C)** (as well as Uracil in RNA)",
          ["Adenine and Guanine", "Adenine and Thymine", "Guanine and Cytosine"],
          "Cut the Py: Cytosine, Uracil, and Thymine are single-ring pyrimidines.",
          "Thymine and Cytosine are pyrimidines.", svg, "Purine vs pyrimidine chemical structure"),
        T("Why must a purine base always pair with a pyrimidine base across the DNA double helix?",
          "To maintain a constant, uniform diameter of **2.0 nanometres** along the entire length of the DNA ladder",
          ["To allow DNA to fold into a triple helix", "To make DNA soluble in pure alcohol", "Because two purines would repel each other by magnetism"],
          "A three-ring span (two-ring purine + one-ring pyrimidine) preserves an exact 2 nm helical width.",
          "Maintains uniform 2.0 nm helical diameter.", svg, "Purine vs pyrimidine chemical structure"),
    ]
    it = pick(seed, v)
    return finish(seed, 2, S02, it, "concept_explanation", ["purine_pyrimidine_ring_count_inversion", "pyrimidine_bases_identification"])


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which strong covalent chemical bond links adjacent nucleotides together along a single strand of DNA?",
          "A **phosphodiester bond** (linking the phosphate group at carbon 5' of one nucleotide to the hydroxyl group at carbon 3' of the next sugar)",
          [
              "A weak hydrogen bond",
              "A peptide bond",
              "An ionic salt bridge",
          ],
          "Phosphodiester covalent linkages form the invariant structural spine of each nucleic acid polymer.",
          "Phosphodiester bond links adjacent nucleotides."),
        T("What is meant by the **sugar-phosphate backbone** of a DNA strand?",
          "The alternating, repeating chain of deoxyribose sugars and phosphate groups that forms the outer structural railing of the double helix",
          ["A chain of amino acids held by peptide bonds", "A layer of fatty acids coating the chromosomes", "A solid rod of calcium phosphate"],
          "The invariant sugar-phosphate polymers run along the exterior, shielding internal bases.",
          "Alternating chain of deoxyribose and phosphate."),
        T("Why does a single DNA strand possess inherent **directional polarity (5' to 3')**?",
          "One end terminates in a free 5'-phosphate group, while the opposite end terminates in a free 3'-hydroxyl group on the deoxyribose sugar",
          ["Because nuclear DNA is magnetically attracted to the North Pole", "Because bio-electricity flows along chromosomes", "Because one terminal end is made of pure nitrogen"],
          "Chemical asymmetry of the pentose ring dictates distinct 5'-phosphate and 3'-OH functional termini.",
          "5'-phosphate and 3'-hydroxyl termini create polarity."),
    ]
    return finish(seed, 3, S03, pick(seed, v), "concept_explanation", ["phosphodiester_vs_hydrogen_bond", "strand_polarity_5_to_3_error"])


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["h_bonds_2", "h_bonds_3", "antiparallel"])
    svg = dna_double_helix_svg(letters, r)
    v = [
        T(f"According to Watson-Crick complementary base pairing, how many weak hydrogen bonds form between Guanine and Cytosine at pointer **{letters['h_bonds_3']}**?",
          "**Three hydrogen bonds** ($C \\equiv G$)",
          ["Two hydrogen bonds", "One covalent bond", "Four ionic bonds"],
          "Guanine and Cytosine form three hydrogen bonds, conferring higher thermal stability than A=T pairs.",
          "Three hydrogen bonds link G and C.", svg, "Complementary base pairing diagram"),
        T(f"How many hydrogen bonds join Adenine to Thymine at pointer **{letters['h_bonds_2']}**?",
          "**Two hydrogen bonds** ($A = T$)",
          ["Three hydrogen bonds", "Zero bonds", "Five peptide bonds"],
          "Adenine and Thymine form exactly two complementary hydrogen bonds.",
          "Two hydrogen bonds link A and T.", svg, "Complementary base pairing diagram"),
        T("Why are the opposing strands of DNA held together by **weak hydrogen bonds** rather than strong covalent bonds?",
          "Weak hydrogen bonds allow the two strands to be easily unzipped and separated by enzymes during DNA replication and transcription",
          ["Because hydrogen is the only gas in the human body", "To prevent DNA from dissolving in cellular water", "Because covalent bonds would cause chromosomes to break"],
          "Reversible strand separation during replication and gene expression requires low-energy hydrogen bond cleavage.",
          "Allows easy unzipping for replication and transcription.", svg, "Complementary base pairing diagram"),
    ]
    it = pick(seed, v)
    return finish(seed, 4, S04, it, "diagram_interpretation", ["hydrogen_bond_count_error", "gc_vs_at_stability_confusion"])


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["h_bonds_2", "h_bonds_3", "antiparallel"])
    svg = dna_double_helix_svg(letters, r)
    v = [
        T(f"In the DNA double helix schematic, what is meant by the **antiparallel orientation** indicated at pointer **{letters['antiparallel']}**?",
          "The two opposing strands run in opposite chemical directions: one strand runs in the 5' $\\rightarrow$ 3' direction, while the complementary strand runs in the 3' $\\rightarrow$ 5' direction",
          ["Both strands run in exactly the same direction from top to bottom", "One strand is made of protein while the other is made of sugar", "The strands cross each other at right angles like a plus sign"],
          "Complementary DNA strands are antiparallel: their 5'-to-3' phosphodiester vectors point in opposite directions.",
          "Opposite strand directions: 5'->3' and 3'->5'.", svg, "Antiparallel DNA double helix"),
        T("If a template strand of DNA has the sequence $5'-\\text{A-T-G-C-C-A}-3'$, what is the complementary antiparallel sequence on the opposite strand?",
          "$3'-\\text{T-A-C-G-G-T}-5'$",
          ["$5'-\\text{T-A-C-G-G-T}-3'$", "$3'-\\text{U-A-C-G-G-U}-5'$", "$5'-\\text{A-T-G-C-C-A}-3'$"],
          "Complementary pairing (A=T, C=G) paired with reversed polarity yields 3'-TACGGT-5'.",
          "Complementary bases with opposite 3'->5' polarity.", svg, "Antiparallel DNA double helix"),
        T("Why is the antiparallel orientation critical for the functioning of DNA polymerase during replication?",
          "DNA polymerase enzymes can only add new nucleotides in one direction: to the free **3'-OH end**, synthesizing exclusively in the 5' $\\rightarrow$ 3' direction",
          ["DNA polymerase enzymes can only move backwards", "Because the cell nucleus only rotates to the left", "To prevent mRNA transcripts from entering the parent double helix"],
          "Catalytic site constraints force DNA polymerase to synthesize strictly from 5' to 3', requiring leading and lagging mechanisms.",
          "DNA polymerase synthesizes strictly 5' to 3'.", svg, "Antiparallel DNA double helix"),
    ]
    it = pick(seed, v)
    return finish(seed, 5, S05, it, "concept_explanation", ["antiparallel_strand_direction_error", "complementary_sequence_polarity_inversion"])


# --------------------------------------------------------------------------- Builders 06-10
def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    pct_a = r.choice([18, 22, 28, 32])
    pct_t = pct_a
    pct_gc = 100 - (pct_a + pct_t)
    pct_g = pct_gc // 2
    pct_c = pct_g
    fmt = lambda x: f"{int(x)}%"

    v = [
        T(f"Chemical analysis of a double-stranded human DNA sample revealed that **{pct_a}%** of the bases are **Adenine**. According to Chargaff's rules, what percentage of the bases are **Cytosine**?",
          fmt(pct_c),
          num_wrong(pct_c, [pct_a, 100 - pct_a, pct_gc, pct_a * 2], fmt),
          f"According to Chargaff's rules: %A = %T = {pct_a}%. Total A+T = {pct_a*2}%. Remaining G+C = 100% - {pct_a*2}% = {pct_gc}%. Since %G = %C, %Cytosine = {pct_gc} / 2 = {pct_c}%.",
          "A = T, G = C, and all four bases sum to 100%."),
        T(f"If a double-stranded DNA segment contains **{pct_g}% Guanine**, what percentage of the bases must be **Thymine**?",
          fmt(pct_t),
          num_wrong(pct_t, [pct_g, 100 - pct_g, pct_a + 10, pct_g * 2], fmt),
          f"%G = %C = {pct_g}%. Total G+C = {pct_g*2}%. Remaining A+T = 100% - {pct_g*2}% = {100-pct_g*2}%. Therefore %Thymine = {pct_t}%.",
          "Calculate total G+C then divide remaining percentage by 2 for Thymine."),
        T("What is the fundamental conclusion established by **Erwin Chargaff's rules** across all double-stranded DNA?",
          "The ratio of total purines to total pyrimidines is always exactly **1:1** ($A + G = T + C$)",
          ["All organisms have exactly 50% Adenine", "DNA contains equal amounts of all four bases (25% each)", "RNA and DNA have identical base percentages"],
          "Complementary pairing obligates stoichiometric equivalence between total purines and total pyrimidines.",
          "Purines equal pyrimidines: (A + G) = (T + C)."),
    ]
    return finish(seed, 6, S06, pick(seed, v), "mathematical_calculation", ["chargaff_calculation_error", "purine_pyrimidine_equivalence_confusion"])


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which British biophysicist captured **Photo 51**, the critical X-ray diffraction photograph that revealed the helical structure and physical dimensions of DNA?",
          "**Rosalind Franklin** (working at King's College London)",
          ["James Watson", "Francis Crick", "Gregor Mendel"],
          "Rosalind Franklin's pristine X-ray crystallography revealed the helical cross pattern and 3.4 nm helical periodicity.",
          "Rosalind Franklin captured Photo 51."),
        T("What crucial structural deduction did James Watson and Francis Crick make based on Franklin's X-ray data and Chargaff's base ratios in 1953?",
          "DNA is configured as a **double helix** with complementary nitrogenous bases paired in the center and antiparallel sugar-phosphate backbones",
          ["DNA is a single straight protein rod", "DNA is a spherical triple helix", "DNA contains amino acids instead of sugars"],
          "Watson and Crick synthesized the chemical model of an antiparallel double helix with purine-pyrimidine base pairs.",
          "Antiparallel double helix model."),
        T("Why was Rosalind Franklin not awarded the Nobel Prize alongside Watson, Crick, and Wilkins in 1962?",
          "She had tragically died of ovarian cancer in 1958 at age 37, and Nobel Prizes are never awarded posthumously",
          ["She voluntarily refused to accept the Nobel award", "She was proven completely wrong about DNA structure", "The Nobel committee misplaced her nomination application"],
          "Franklin passed away in 1958; Nobel committee bylaws strictly prohibit posthumous nominations.",
          "Franklin died before the 1962 award."),
    ]
    return finish(seed, 7, S07, pick(seed, v), "concept_explanation", ["franklin_contribution_photo_51", "watson_crick_double_helix_model"])


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Where is the vast majority of human genetic material located inside the eukaryotic cell?",
          "Inside the **nucleus** as nuclear DNA, organized into a chromatin network of 46 chromosomes",
          ["Inside the vacuoles", "Floating free in blood plasma", "Inside lysosomes"],
          "Nuclear DNA constitutes the eukaryotic genomic library packaged within the nuclear envelope.",
          "Inside the nucleus as nuclear DNA."),
        T("What proteins act as molecular spools around which nuclear DNA double helices wrap to form **nucleosomes**?",
          "**Histone proteins**", ["Keratin proteins", "Hemoglobin proteins", "Collagen proteins"],
          "Octamers of basic histone proteins compact 2 meters of linear DNA into the microscopic cell nucleus.",
          "Histone proteins compact DNA."),
        T("What is the ecological and genetic definition of a **gene**?",
          "A specific segment of DNA located at a particular locus on a chromosome that encodes the sequence for a functional polypeptide or RNA molecule",
          ["An entire condensed mitotic chromosome", "A single complementary nitrogenous base", "A molecule of glucose glycogen stored inside hepatic liver cells"],
          "A gene is the fundamental functional unit of heredity encoding a polypeptide product.",
          "A DNA segment encoding a functional protein."),
    ]
    return finish(seed, 8, S08, pick(seed, v), "concept_explanation", ["nuclear_dna_localization", "histone_packaging_role"])


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Why is **mitochondrial DNA (mtDNA)** inherited exclusively from the biological **mother (maternal inheritance)**?",
          "The ovum (egg cell) supplies all the cytoplasm and organelles to the zygote, while the sperm's mitochondria in the tail are shed and degraded at fertilization",
          [
              "Because female cells have no nuclear DNA",
              "Because sperm cells contain zero DNA of any kind",
              "Because fathers destroy their mitochondria before mating",
          ],
          "Maternal inheritance: zygotic cytoplasm derives almost exclusively from the ovum; sperm mitochondria are tagged with ubiquitin and digested.",
          "Maternal inheritance via the egg cytoplasm."),
        T("How do geneticists and anthropologists utilize mitochondrial DNA (mtDNA) to trace ancient human evolutionary lineages?",
          "mtDNA does not undergo crossing over / genetic recombination during meiosis, accumulating mutations at a steady molecular clock rate along maternal lines",
          ["mtDNA changes its sequence every 5 minutes", "mtDNA is identical in all species of animals", "mtDNA can be seen without a microscope"],
          "Non-recombining uniparental transmission enables maternal phylogeographic reconstructions (Mitochondrial Eve).",
          "Non-recombining maternal lineage molecular clock."),
        T("What structural shape does mitochondrial DNA exhibit inside the mitochondrial matrix?",
          "A small, double-stranded **circular DNA** molecule (lacking associated histone proteins, resembling bacterial DNA)",
          ["A giant linear chromosome with 4 centromeric arms", "A single-stranded helical spiral protein rod", "A rigid square crystalline protein lattice"],
          "Endosymbiotic origin: circular covalently closed plasmid-like DNA reflecting ancestral alphaproteobacterial ancestry.",
          "Circular double-stranded molecule."),
    ]
    return finish(seed, 9, S09, pick(seed, v), "concept_explanation", ["mtdna_maternal_inheritance_reason", "mtdna_evolutionary_tracing_value"])


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Where is **extranuclear DNA** found in photosynthetic green plant cells, in addition to the cell nucleus?",
          "Inside **chloroplasts (cpDNA)** and **mitochondria (mtDNA)**",
          ["Inside the central vacuole only", "In the cellulose cell wall", "Inside the ribosomes only"],
          "Plastids and mitochondria maintain autonomous relic circular genomes from ancestral endosymbionts.",
          "In chloroplasts (cpDNA) and mitochondria (mtDNA)."),
        T("What evolutionary theory explains why both chloroplasts and mitochondria possess their own distinct circular DNA genomes and 70S ribosomes?",
          "The **Endosymbiotic Theory** (they originated as free-living prokaryotes engulfed by ancestral eukaryotic host cells)",
          ["The Lamarckian Theory of Acquired Characteristics", "The Big Bang Theory", "The Spontaneous Generation Theory"],
          "Lynn Margulis's endosymbiotic model accounts for organellar circular genomes, double membranes, and binary fission.",
          "The Endosymbiotic Theory."),
        T("What essential biological proteins are encoded by genes located on **chloroplast DNA (cpDNA)**?",
          "Proteins involved in photosynthetic electron transport and the large subunit of the carbon-fixing enzyme **RuBisCO**",
          ["Digestive protease enzymes for extracellular meat digestion", "Structural keratin proteins for mammalian hair and fur", "Respiratory hemoglobin for oxygen transport in blood"],
          "cpDNA encodes core photosystem subunits, chloroplast tRNAs, and the catalytic core of ribulose-1,5-bisphosphate carboxylase.",
          "Encodes photosynthetic enzymes like RuBisCO."),
    ]
    return finish(seed, 10, S10, pick(seed, v), "concept_explanation", ["cpdna_localization_in_plants", "endosymbiotic_theory_evidence"])


# --------------------------------------------------------------------------- Builders 11-15
def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What are the two major chemical differences between an **RNA nucleotide** and a **DNA nucleotide**?",
          "RNA contains the pentose sugar **ribose** (with a 2'-OH group) and the nitrogenous base **Uracil (U)** instead of Thymine",
          [
              "RNA contains deoxyribose sugar and Thymine base",
              "RNA contains glucose sugar and nitrogen gas",
              "RNA lacks any phosphate groups",
          ],
          "RNA utilizes ribose ($C_5H_{10}O_5$) instead of deoxyribose ($C_5H_{10}O_4$) and substitutes Uracil for Thymine.",
          "Ribose sugar and Uracil instead of Thymine."),
        T("Which nitrogenous base in RNA pairs complementarily with **Adenine** during transcription?",
          "**Uracil (U)**", ["Thymine (T)", "Cytosine (C)", "Guanine (G)"],
          "In RNA, uracil pyrimidine lacks a 5-methyl group and forms two hydrogen bonds with adenine.",
          "Uracil pairs with Adenine in RNA."),
        T("How does the physical strand architecture of RNA generally differ from DNA in living cells?",
          "RNA is typically **single-stranded** and much shorter in length, whereas DNA is a long, double-stranded helix",
          ["RNA forms a rigid triple-stranded solid cylinder", "RNA is 100 times longer than nuclear genomic DNA", "RNA completely lacks a sugar-phosphate backbone"],
          "RNA functions as relatively short, transient single-stranded functional transcripts.",
          "RNA is single-stranded and shorter than DNA."),
    ]
    return finish(seed, 11, S11, pick(seed, v), "concept_explanation", ["rna_vs_dna_chemical_differences", "uracil_adenine_complementarity"])


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the primary biological function of **messenger RNA (mRNA)** in the cell?",
          "It carries the genetic code transcribed from DNA in the nucleus out through nuclear pores to the ribosomes in the cytoplasm for translation",
          [
              "It transports amino acids to the mitochondria",
              "It forms the rigid structure of the cell wall",
              "It breaks down glucose during glycolysis",
          ],
          "mRNA serves as the mobile information intermediary linking nuclear genes to cytoplasmic protein synthesis machinery.",
          "Carries genetic message from nucleus to ribosome."),
        T("What is a consecutive triplet of nitrogenous bases on an mRNA molecule called?",
          "A **codon**", ["An anticodon", "A nucleotide", "A peptide bond"],
          "mRNA information is organized into three-nucleotide reading units called codons.",
          "A base triplet on mRNA is a codon."),
        T("How many nitrogenous bases in an mRNA molecule are required to code for a single amino acid in a polypeptide chain?",
          "**Three bases (a triplet codon)**", ["One base", "Two bases", "Four bases"],
          "A triplet code is the minimum combination ($4^3 = 64$) mathematically sufficient to encode the 20 standard amino acids.",
          "Three bases code for one amino acid."),
    ]
    return finish(seed, 12, S12, pick(seed, v), "concept_explanation", ["mrna_function_definition", "codon_triplet_concept"])


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the structural shape and function of **transfer RNA (tRNA)** in protein synthesis?",
          "A folded **cloverleaf-shaped RNA** that picks up a specific amino acid in the cytoplasm and delivers it to the ribosome via its complementary **anticodon**",
          [
              "A long double-stranded rod that stores genes in the nucleus",
              "A circular ring that synthesizes ATP inside mitochondria",
              "A hollow tube that pumps water out of the cell",
          ],
          "tRNA acts as a physical molecular adapter, translating mRNA codon language into amino acid primary sequence.",
          "Cloverleaf adapter delivering amino acids to ribosomes."),
        T("What is the triplet of exposed nitrogenous bases located at the base of a tRNA molecule called?",
          "An **anticodon**", ["A codon", "A promoter", "A terminator"],
          "The tRNA anticodon triplet forms antiparallel complementary base pairs with the mRNA codon.",
          "Base triplet on tRNA is an anticodon."),
        T("If an mRNA codon reads $5'-\\text{G-A-G}-3'$, what will be the complementary sequence of the incoming **tRNA anticodon**?",
          "$3'-\\text{C-U-C}-5'$",
          ["$3'-\\text{C-T-C}-5'$", "$5'-\\text{G-A-G}-3'$", "$3'-\\text{A-U-A}-5'$"],
          "Complementary RNA pairing rules: G pairs with C, A pairs with U; thus GAG codon pairs with CUC anticodon.",
          "Anticodon CUC pairs with codon GAG."),
    ]
    return finish(seed, 13, S13, pick(seed, v), "concept_explanation", ["trna_cloverleaf_anticodon_role", "anticodon_codon_complementarity"])


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is **ribosomal RNA (rRNA)**, and where is it synthesized inside the eukaryotic nucleus?",
          "A structural and catalytic RNA component that combines with proteins to form **ribosomes**, synthesized in the **nucleolus**",
          [
              "An enzyme that digests starch in the stomach",
              "A hormone secreted by the thyroid gland",
              "A structural lipid found in cell membranes",
          ],
          "rRNA is transcribed and assembled with ribosomal proteins in the dense subnuclear nucleolus.",
          "Forms ribosomes with proteins, made in nucleolus."),
        T("What critical enzymatic catalytic role is performed by ribosomal RNA during translation (as a **ribozyme**)?",
          "It catalyses the formation of the **peptide bond** between adjacent amino acids (peptidyl transferase activity)",
          ["It breaks down DNA into nucleotides", "It hydrolyzes ATP into glucose", "It turns RNA into DNA"],
          "The ribosome is a ribozyme: 28S/23S rRNA directly catalyses the condensation reaction forming peptide bonds.",
          "rRNA catalyses peptide bond formation as a ribozyme."),
        T("What two structural subunits assemble together to form a functional eukaryotic ribosome?",
          "The **large ribosomal subunit (60S)** and the **small ribosomal subunit (40S)**",
          ["The alpha subunit and the beta subunit", "The nuclear membrane and the plasma membrane", "The chloroplast and the mitochondrion"],
          "Small and large ribonucleoprotein complexes clamp onto mRNA during initiation to orchestrate translation.",
          "Large and small ribosomal subunits."),
    ]
    return finish(seed, 14, S14, pick(seed, v), "concept_explanation", ["rrna_nucleolus_origin", "peptidyl_transferase_catalytic_role"])


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which of the following correctly summarizes a key difference between **DNA** and **RNA**?",
          "DNA contains **deoxyribose** sugar and **Thymine**, and is double-stranded; RNA contains **ribose** sugar and **Uracil**, and is single-stranded",
          [
              "DNA contains ribose sugar; RNA contains deoxyribose sugar",
              "DNA is single-stranded; RNA is double-stranded",
              "DNA contains Uracil; RNA contains Thymine",
          ],
          "Core diagnostic triad: sugar (deoxyribose vs ribose), pyrimidine (T vs U), and strandedness (double vs single).",
          "DNA: deoxyribose, T, double; RNA: ribose, U, single."),
        T("Where in a human cell can **RNA** be found, compared to nuclear DNA?",
          "RNA is found in the **nucleus, cytoplasm, and at ribosomes**; nuclear DNA is confined strictly to the **nucleus**",
          ["RNA is only found in bones; DNA is found in fingernails", "DNA is found in blood; RNA is found in urine", "Both are only found in dead cells"],
          "Nuclear DNA is sequestered within the envelope; mRNA and tRNA shuttle across nuclear pores into the cytosol.",
          "RNA is in nucleus, cytoplasm, and ribosomes; DNA is in nucleus."),
        T("How does the lifespan and molecular stability of DNA compare to mRNA in living cells?",
          "DNA is exceptionally **stable and permanent** across the cell's lifespan; mRNA is **transient and rapidly degraded** after translation",
          ["DNA is destroyed every 5 minutes; mRNA lasts for 80 years", "Both DNA and mRNA have a lifespan of exactly 1 second", "mRNA is permanently locked inside skeletal bone marrow"],
          "Genomic DNA must endure for generational inheritance; mRNA transcripts are labile to allow dynamic gene expression modulation.",
          "DNA is permanent; mRNA is transiently degraded."),
    ]
    return finish(seed, 15, S15, pick(seed, v), "concept_explanation", ["dna_vs_rna_tabular_comparison", "molecular_stability_differences"])


# --------------------------------------------------------------------------- Builders 16-20
def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("During which specific sub-phase of the eukaryotic cell cycle does **DNA replication** occur?",
          "The **S-phase (Synthesis phase) of Interphase**, before the onset of mitosis or meiosis",
          ["During metaphase of mitosis", "During anaphase of meiosis II", "During cytokinesis"],
          "Genome duplication occurs strictly during interphase S-phase, generating sister chromatids prior to karyokinesis.",
          "S-phase of interphase before division."),
        T("Why must DNA replication occur **before** a somatic cell undergoes mitosis?",
          "To ensure that each of the two resulting daughter cells receives an exact, identical copy of the complete genetic complement (46 chromosomes)",
          ["To divide the chromosome number in half", "To create new species of cells", "To convert DNA into protein"],
          "Pre-mitotic replication guarantees genetic continuity and equal chromosomal partitioning between progeny cells.",
          "Ensures identical genetic copies in daughter cells."),
        T("What would be the catastrophic consequence if a cell divided by mitosis WITHOUT first replicating its DNA?",
          "Daughter cells would receive only half the necessary genetic information, resulting in fatal genetic deficiencies and cell death",
          ["The daughter cells would become giant unspecialized cells", "The daughter cells would live forever without aging", "The daughter cells would synthesize pure metallic gold"],
          "Failure of replication causes severe aneuploidy, gene loss, and immediate non-viability.",
          "Daughter cells receive incomplete genome and die."),
    ]
    return finish(seed, 16, S16, pick(seed, v), "concept_explanation", ["dna_replication_timing_s_phase", "mitotic_fidelity_necessity"])


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["helicase", "free_nucleotide", "template", "daughter"])
    svg = replication_fork_svg(letters, r)
    v = [
        T(f"During DNA replication, what is the enzymatic action of **DNA helicase** at pointer **{letters['helicase']}**?",
          "It unwinds the double helix and unzips the two strands by breaking the **weak hydrogen bonds** between complementary base pairs",
          ["It forms new peptide bonds between sugars", "It glues DNA fragments into chromosomes", "It converts DNA into RNA"],
          "Helicase utilizes ATP hydrolysis to break hydrogen bonds, unwinding parental duplex into single-stranded templates.",
          "Unwinds and unzips DNA by breaking hydrogen bonds.", svg, "DNA replication fork mechanism"),
        T(f"What structure is formed at pointer **{letters['helicase']}** as the two parental DNA strands unwind and separate?",
          "The **replication fork**",
          ["The nuclear pore", "The ribosome", "The transcription bubble"],
          "The Y-shaped junction of unwound parental duplex is the replication fork.",
          "Y-shaped replication fork.", svg, "DNA replication fork mechanism"),
        T("What provides the chemical energy required by DNA helicase to break the hydrogen bonds between paired bases?",
          "Hydrolysis of **ATP (adenosine triphosphate)** molecules",
          ["Sunlight shining through the skin", "Body heat from running", "Gravity pulling on chromosomes"],
          "Helicase is an ATP-dependent molecular motor driving directional strand separation.",
          "ATP hydrolysis powers helicase.", svg, "DNA replication fork mechanism"),
    ]
    it = pick(seed, v)
    return finish(seed, 17, S17, it, "diagram_interpretation", ["dna_helicase_function_error", "replication_fork_identification"])


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["helicase", "free_nucleotide", "template", "daughter"])
    svg = replication_fork_svg(letters, r)
    v = [
        T(f"In the replication fork, what role do the separated parental strands at pointer **{letters['template']}** play?",
          "Both original parental strands serve as **templates (moulds)** against which new complementary daughter strands are built",
          ["They are chopped into pieces and digested as waste", "They turn into tRNA molecules", "They are pumped out of the cell"],
          "Template-directed synthesis: each parental strand directs the sequence alignment of complementary incoming nucleotides.",
          "Each parental strand serves as a template.", svg, "DNA replication fork mechanism"),
        T(f"Where do the free deoxyribonucleotides at pointer **{letters['free_nucleotide']}** originate in the living cell?",
          "They are dissolved free in the **nucleoplasm** of the nucleus, synthesised by cellular metabolism or absorbed from digested nutrients",
          ["They are made in the lungs during breathing", "They enter through the cell wall from rain", "They are stored in red blood cells"],
          "Activated deoxynucleotide triphosphates (dNTPs) reside in the nucleoplasm pool.",
          "Free nucleotides in the nucleoplasm.", svg, "DNA replication fork mechanism"),
        T(f"Why is one new strand synthesised continuously while the other is synthesised discontinuously (in Okazaki fragments)?",
          "Because DNA polymerase can only synthesize in the **5' to 3' direction**, requiring the lagging strand to be copied backwards in short segments as the fork opens",
          ["Because the lagging DNA strand has no replication enzymes", "Because one parental strand has zero nitrogenous bases", "Because the cell nucleus only contains one single cytoplasmic ribosome"],
          "Antiparallel geometry restricts polymerase synthesis, forcing leading continuous and lagging discontinuous replication.",
          "Polymerase 5'->3' constraint creates Okazaki fragments.", svg, "DNA replication fork mechanism"),
    ]
    it = pick(seed, v)
    return finish(seed, 18, S18, it, "diagram_interpretation", ["template_strand_role_error", "leading_vs_lagging_mechanism"])


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["helicase", "free_nucleotide", "template", "daughter"])
    svg = replication_fork_svg(letters, r)
    v = [
        T(f"Which critical enzyme catalyses the pairing of free nucleotides and forms new phosphodiester bonds to build daughter strand **{letters['daughter']}**?",
          "**DNA polymerase**",
          ["RNA polymerase", "Amylase", "Pepsin"],
          "DNA polymerase matches complementary dNTPs and catalyses phosphodiester backbone linkage.",
          "DNA polymerase builds new daughter strands.", svg, "DNA replication fork mechanism"),
        T("What enzymatic proofreading activity is performed by DNA polymerase during replication to prevent mutations?",
          "It proofreads newly added bases, detects mismatches, and uses $3' \\rightarrow 5'$ exonuclease activity to excise incorrect nucleotides and replace them",
          ["It burns incorrect bases with acid", "It destroys the entire nucleus if one base is wrong", "It turns incorrect bases into glucose"],
          "Exonucleolytic proofreading reduces intrinsic replication error rates from $10^{-4}$ to $10^{-7}$.",
          "3'->5' exonuclease proofreading corrects mismatches.", svg, "DNA replication fork mechanism"),
        T("Which enzyme subsequently joins the discontinuous Okazaki fragments on the lagging strand into a continuous covalent DNA backbone?",
          "**DNA ligase**", ["DNA helicase", "RNA primase", "Lipase"],
          "DNA ligase catalyses phosphodiester bond closure between adjacent Okazaki fragments.",
          "DNA ligase seals Okazaki fragments.", svg, "DNA replication fork mechanism"),
    ]
    it = pick(seed, v)
    return finish(seed, 19, S19, it, "diagram_interpretation", ["dna_polymerase_role_error", "proofreading_mechanism_concept"])


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["helicase", "free_nucleotide", "template", "daughter"])
    svg = replication_fork_svg(letters, r)
    v = [
        T("Why is DNA replication scientifically described as **semi-conservative**?",
          "Each newly formed daughter DNA molecule consists of **one conserved original parental template strand** and **one newly synthesised strand**",
          [
              "Both original parental strands stay together in one molecule while the other is completely new",
              "DNA replication only conserves half of the chromosomes while deleting the rest",
              "Both strands of both daughter molecules are 100% brand new",
          ],
          "Meselson-Stahl experiment proved that each daughter duplex retains one intact parental template strand.",
          "Conserves one parental and one newly made strand.", svg, "Semi-conservative replication principle"),
        T("Which famous 1958 experiment proved that DNA replication is semi-conservative rather than conservative or dispersive?",
          "The **Meselson-Stahl experiment** using heavy $^{15}N$ and light $^{14}N$ isotope nitrogen density gradient centrifugation",
          ["Gregor Mendel's pea plant crosses", "Louis Pasteur's swan-neck flask experiment", "Charles Darwin's finch beak measurements"],
          "Equilibrium density gradient ultracentrifugation resolved intermediate hybrid $^{15}N-^{14}N$ bands, proving semi-conservative replication.",
          "Meselson-Stahl nitrogen isotope experiment.", svg, "Semi-conservative replication principle"),
        T("At the completion of semi-conservative replication of one parental DNA molecule, what is the exact yield?",
          "**Two identical daughter DNA molecules**, each containing one conserved parental strand and one newly synthesised strand",
          ["One giant quadruplex DNA molecule", "Four single-stranded messenger RNA molecules in total", "Eight fragmented deoxyribose nucleotides"],
          "Accurate semi-conservative copying produces two identical sister chromatid duplexes.",
          "Two identical daughter DNA double helices.", svg, "Semi-conservative replication principle"),
    ]
    it = pick(seed, v)
    return finish(seed, 20, S20, it, "concept_explanation", ["semi_conservative_definition_error", "meselson_stahl_experiment_evidence"])


# --------------------------------------------------------------------------- Builders 21-25
def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the paramount biological significance of **semi-conservative DNA replication** for multicellular organisms?",
          "It preserves **genetic fidelity and continuity**, ensuring that all somatic cells produced by mitosis possess identical genetic instructions",
          [
              "It creates a brand new species every time a cell divides",
              "It produces food energy for cellular respiration",
              "It causes all cells to mutate randomly",
          ],
          "High-fidelity replication safeguards genomic identity across cell generations during growth, tissue renewal, and wound repair.",
          "Maintains genetic fidelity across somatic generations."),
        T("What medical consequence can arise if a replication error escapes DNA polymerase proofreading and persists uncorrected?",
          "A **gene mutation** that may disrupt vital cell cycle regulation genes (oncogenes or tumor suppressor genes), potentially triggering **cancer**",
          ["The person turns into a plant", "The cell immediately produces gold crystals", "The cell turns into pure water"],
          "Uncorrected replication errors drive somatic oncogenic transformations and genetic diseases.",
          "Can cause gene mutations leading to cancer."),
        T("How does semi-conservative replication contribute to **growth and tissue repair** in human biology?",
          "It allows damaged or dead cells to be replaced by new cells that contain the exact same genetic instructions as the uninjured tissue",
          ["It allows human somatic cells to grow wings", "It prevents the cardiac pacemaker from beating rapidly", "It converts skeletal muscle tissue into bone"],
          "Somatic regeneration relies on identical daughter cell lineages produced via error-free replication and mitosis.",
          "Enables replacement of dead cells with identical copies."),
    ]
    return finish(seed, 21, S21, pick(seed, v), "concept_explanation", ["biological_significance_replication", "replication_errors_cancer_link"])


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What percentage of the human genome consists of **non-coding DNA** (variable number tandem repeats / STRs) rather than protein-coding genes?",
          "Approximately **98% to 98.5%** of human DNA is non-coding",
          ["Less than 0.1%", "Exactly 50%", "100% of all DNA codes for proteins"],
          "Only ~1.5% of the 3.2 billion base pairs codes for exons; the vast majority comprises introns, regulatory elements, and hypervariable repeats.",
          "~98% of human DNA is non-coding."),
        T("Why do forensic scientists analyze **short tandem repeats (STRs)** in non-coding DNA rather than coding genes for DNA profiling?",
          "Non-coding STR regions are hypervariable and unique to each individual (except identical twins), whereas coding genes are largely identical across all humans",
          ["Because non-coding DNA is made of protein", "Because coding genes cannot be cut with enzymes", "Because non-coding DNA glows in the dark"],
          "Neutral repetitive microsatellites accumulate high polymorphic variation without selective lethality.",
          "STRs in non-coding DNA are hypervariable and unique."),
        T("What is a **short tandem repeat (STR)** in molecular genetics?",
          "A repeating sequence of 2 to 6 base pairs (e.g. AGAT AGAT AGAT) repeated multiple times at specific chromosomal loci, with repeat counts differing between individuals",
          ["A broken telomere fragment of a condensed mitotic chromosome arm tip", "A bacteriophage virus that infects bacterial cells", "A storage carbohydrate polymer found in potato tubers"],
          "Microsatellite loci exhibit length polymorphism based on variable tandem reiterations of short oligonucleotide motifs.",
          "Repeating 2-6 base pair units with variable length."),
    ]
    return finish(seed, 22, S22, pick(seed, v), "concept_explanation", ["non_coding_dna_percentage_error", "str_hypervariability_purpose"])


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the role of the **Polymerase Chain Reaction (PCR)** in forensic DNA profiling?",
          "It rapidly amplifies tiny trace amounts of DNA (e.g. from a single hair root or microscopic blood droplet) into millions of identical copies for analysis",
          [
              "It cuts DNA into fragments using chemical knives",
              "It separates DNA fragments by electrical charge",
              "It photographs chromosomes under electron microscopes",
          ],
          "In vitro enzymatic amplification using thermostable Taq polymerase generates sufficient DNA mass from trace crime scene evidence.",
          "PCR amplifies trace DNA into millions of copies."),
        T("Which biological enzymes act as 'molecular scissors' to cut DNA at specific palindromic recognition sequences?",
          "**Restriction endonucleases (restriction enzymes)**",
          ["DNA polymerases", "Salivary amylases", "Lipases"],
          "Bacterial restriction enzymes recognize specific 4-8 bp palindromes and cleave phosphodiester bonds to generate RFLPs.",
          "Restriction endonucleases cut DNA at specific sites."),
        T("Why do different individuals yield DNA fragments of different lengths when their DNA is cut with the same restriction enzyme?",
          "Because individuals differ in the number of tandem repeats between restriction sites, creating **Restriction Fragment Length Polymorphisms (RFLPs)**",
          ["Because restriction endonuclease enzymes get tired", "Because every human has different numbers of kidneys", "Because some individuals have synthetic plastic in their DNA"],
          "Length polymorphism between conserved cleavage flanks generates individualized fragment size spectra.",
          "Variable repeat numbers yield different fragment lengths."),
    ]
    return finish(seed, 23, S23, pick(seed, v), "concept_explanation", ["pcr_amplification_role", "restriction_enzyme_function"])


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("In **gel electrophoresis**, what physical property causes digested DNA fragments to migrate through the agarose gel matrix?",
          "DNA fragments are negatively charged (due to phosphate groups) and are repelled from the negative cathode towards the **positive anode (+)**",
          [
              "DNA fragments are attracted to magnetic fields",
              "DNA fragments float on top of water due to surface tension",
              "Gravity pulls DNA fragments sideways",
          ],
          "Anionic phosphate backbones drive electrophoretic migration toward the positive electrode in an electric field.",
          "Negative DNA migrates toward positive anode."),
        T("Why do **smaller DNA fragments** migrate faster and travel farther through the agarose gel than larger fragments?",
          "Smaller fragments navigate through the microscopic pores of the agarose gel meshwork with less frictional resistance than bulky larger fragments",
          ["Smaller fragments have more positive charge", "Smaller fragments are pushed by water pumps", "Larger fragments dissolve completely"],
          "Molecular sieving: the polymer gel matrix retards large macromolecules while permitting rapid transit of short fragments.",
          "Smaller fragments move faster through gel pores."),
        T("How are invisible DNA bands visualized on the gel slab following electrophoresis?",
          "By staining with a fluorescent DNA-binding dye (e.g. ethidium bromide or GelRed) and viewing under **ultraviolet (UV) light**",
          ["By shining an ordinary pocket flashlight in a dark room", "By smelling the agarose gel after electrophoresis", "By tasting the crystallized agarose buffer salt"],
          "Fluorophores intercalate between stacked base pairs and fluoresce brightly under transilluminated UV excitation.",
          "Fluorescent dye visualized under UV light."),
    ]
    return finish(seed, 24, S24, pick(seed, v), "concept_explanation", ["gel_electrophoresis_charge_migration", "molecular_sieving_size_separation"])


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["match_lane", "cs_lane"])
    svg = dna_profile_gel_svg(letters, "forensic", r)
    v = [
        T(f"In the forensic gel profile, DNA from the crime scene is loaded in lane **{letters['cs_lane']}**. Which suspect's DNA profile matches the crime scene evidence exactly (pointer **{letters['match_lane']}**)?",
          "**Suspect 2 (S2)**",
          ["Suspect 1 (S1)", "Suspect 3 (S3)", "The Victim (V)"],
          "Suspect 2 exhibits 100% band-for-band identity across every single molecular weight marker of the crime scene lane.",
          "Suspect 2 matches all crime scene bands.", svg, "Forensic DNA gel electrophoresis matching"),
        T(f"What strict legal standard of evidence is required in a criminal court when comparing suspect bands to crime scene DNA (lane **{letters['cs_lane']}**)?",
          "**100% of all bands must match identically**; if even a single band is missing or in a different position, the suspect is excluded as the source",
          ["At least 50% of the bands must look similar", "Only the top band needs to match", "The suspect is guilty if they have any DNA at all"],
          "Exclusionary principle: a single confirmed discordant band completely excludes the suspect as the biological source.",
          "100% of bands must match identically.", svg, "Forensic DNA gel electrophoresis matching"),
        T(f"Why are DNA profiles from the victim (lane V) always run alongside crime scene evidence in forensic investigations?",
          "To identify and rule out victim-derived biological material (e.g. victim's blood) mixed in the crime scene sample",
          ["To prove that the crime victim was genetically human", "To determine the victim's natural hair colour", "Because crime victims have no nuclear chromosomes"],
          "Victim reference profiles deconvolve mixed stain profiles, isolating foreign suspect alleles.",
          "Differentiates victim DNA from perpetrator DNA.", svg, "Forensic DNA gel electrophoresis matching"),
    ]
    it = pick(seed, v)
    return finish(seed, 25, S25, it, "graph_data_analysis", ["forensic_band_matching_accuracy", "100_percent_matching_rule"])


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

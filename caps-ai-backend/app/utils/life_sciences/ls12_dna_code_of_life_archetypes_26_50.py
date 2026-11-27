"""Grade 12 Life Sciences: DNA – The Code of Life Subskills 26-50.

Discrete semantic subskill builders 26 to 50 covering forensic matching, paternity testing,
DNA profiling ethics and limitations, central dogma, transcription mechanism (RNA polymerase,
template strand, nuclear export), triplet genetic code, translation at ribosomes (tRNA anticodons,
peptide bond synthesis, translocation, stop codons), polypeptide folding, and gene mutations
including sickle cell anaemia beta-globin missense pathology.
Complies with diagram doctrine and CAPS 6-pillar contract.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls12_dna_code_of_life_common import (
    T,
    dna_profile_gel_svg,
    finish,
    num_wrong,
    pick,
    pick_letters,
    transcription_svg,
    translation_ribosome_svg,
)

S26 = "forensic_investigation_crime_scene_dna_suspect_band_matching"
S27 = "paternity_testing_maternal_and_paternal_band_origin_deduction"
S28 = "dna_profiling_ethical_legal_privacy_and_database_considerations"
S29 = "dna_profiling_limitations_identical_twins_and_sample_contamination"
S30 = "interpreting_complex_autoradiogram_band_patterns"
S31 = "central_dogma_of_molecular_biology_dna_transcription_translation"
S32 = "transcription_rna_polymerase_binding_promoter_unwinding_locus"
S33 = "transcription_template_sense_versus_non_template_antisense_strand"
S34 = "transcription_free_ribonucleotide_complementary_pairing_au_gc"
S35 = "mrna_transcript_detachment_pre_mrna_splicing_and_nuclear_export"
S36 = "the_triplet_genetic_code_64_codons_degenerate_and_universal"
S37 = "reading_mrna_codon_tables_and_wheels_to_deduce_amino_acids"
S38 = "translation_ribosomal_subunits_assembly_at_aug_start_codon"
S39 = "translation_trna_anticodon_complementary_codon_pairing"
S40 = "translation_peptide_bond_formation_via_condensation_reaction"
S41 = "translation_ribosome_translocation_codon_by_codon_along_mrna"
S42 = "translation_termination_uaa_uag_uga_stop_codons_release_factor"
S43 = "polypeptide_chain_folding_primary_secondary_tertiary_structure"
S44 = "decoding_full_nucleic_acid_triplet_sequences_dna_mrna_trna_protein"
S45 = "gene_mutation_definition_and_environmental_mutagens_uv_radiation"
S46 = "point_mutation_silent_mutation_wobble_position_codon_redundancy"
S47 = "point_mutation_missense_mutation_single_amino_acid_substitution"
S48 = "point_mutation_nonsense_mutation_premature_stop_codon_truncation"
S49 = "frameshift_mutation_nucleotide_insertion_or_deletion_cascade"
S50 = "sickle_cell_anaemia_mutation_b_globin_gag_to_gtg_valine_substitution"


# --------------------------------------------------------------------------- Builders 26-30
def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["match_lane", "cs_lane"])
    svg = dna_profile_gel_svg(letters, "forensic", r)
    v = [
        T(f"In a burglary investigation, biological evidence was collected from a broken window. The gel profile shows the crime scene sample at **{letters['cs_lane']}**. Which suspect is definitively matched as the source of this evidence (lane **{letters['match_lane']}**)?",
          "**Suspect 2 (S2)**",
          ["Suspect 1 (S1)", "Suspect 3 (S3)", "Neither suspect matches"],
          "Every single DNA band in Suspect 2 aligns horizontally and matches the crime scene lane with 100% precision.",
          "Suspect 2 matches all crime scene bands.", svg, "Forensic DNA profile matching"),
        T(f"Why is **Suspect 1 (S1)** completely excluded as a potential perpetrator despite sharing two bands with lane **{letters['cs_lane']}**?",
          "Because several other bands do not match; any non-matching band completely excludes that individual from being the single source of the DNA",
          ["Because Suspect 1 is too young", "Because Suspect 1 has no blood", "Because two matching bands proves innocence automatically"],
          "Exclusionary principle: an individual cannot have bands not present in their biological profile; mismatching bands rule out identity.",
          "Non-matching bands exclude Suspect 1.", svg, "Forensic DNA profile matching"),
        T(f"What biological tissue samples left at a crime scene can be utilized by SAPS forensic laboratories to generate lane **{letters['cs_lane']}**?",
          "Blood, semen, saliva (on cigarette butts/envelopes), hair roots, skin epithelial flakes, or bone fragments",
          ["Cut hair shafts without dermal roots", "Mature red blood cells with no cell nucleus", "Sterile urine with zero cellular DNA content"],
          "Any nucleated human biological cell yields genomic DNA suitable for STR profiling.",
          "Nucleated cells (blood, semen, saliva, hair roots).", svg, "Forensic DNA profile matching"),
    ]
    it = pick(seed, v)
    return finish(seed, 26, S26, it, "graph_data_analysis", ["forensic_matching_suspect_identification", "exclusion_criteria_rule"])


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["match_lane", "cs_lane"])
    svg = dna_profile_gel_svg(letters, "paternity", r)
    v = [
        T(f"In the paternity testing gel profile (lane M = Mother, lane C = Child), which of the three potential fathers (P1, P2, or P3) is the **biological father** of the child (lane **{letters['match_lane']}**)?",
          "**Male 2 (P2)**",
          ["Male 1 (P1)", "Male 3 (P3)", "None of the three males"],
          "Every band in the child that does not come from the biological mother must originate from the biological father; Male 2 matches all paternal bands.",
          "Male 2 matches all child paternal bands.", svg, "Paternity DNA profile matching"),
        T(f"What is the fundamental genetic rule used to interpret the child's bands in lane C relative to the mother in lane **{letters['cs_lane']}**?",
          "A child inherits **50% of its nuclear DNA from its biological mother** and **50% from its biological father**; therefore, every single band in the child must be present in either the mother or the father",
          [
              "All child bands must come 100% from the father",
              "Child bands mutate and do not need to match either parent",
              "Only male children inherit bands from the father",
          ],
          "Mendelian inheritance: half of the diploid homologous chromosomes derive from the maternal egg and half from the paternal sperm.",
          "Child receives 50% from mother and 50% from father.", svg, "Paternity DNA profile matching"),
        T("Why can **Male 1 (P1)** be definitively ruled out as the biological father?",
          "He lacks the specific DNA bands present in the child that were not inherited from the mother",
          ["Because his autoradiogram bands are too dark", "Because he has fewer somatic chromosomes", "Because the male is older than the mother"],
          "Non-maternal child bands must match the true father; absence of these bands excludes Male 1.",
          "Lacks required paternal bands found in child.", svg, "Paternity DNA profile matching"),
    ]
    it = pick(seed, v)
    return finish(seed, 27, S27, it, "graph_data_analysis", ["paternity_interpretation_rule", "biological_father_identification"])


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What major **ethical and privacy concern** surrounds the creation of national criminal DNA databases (such as the South African National Forensic DNA Database / NFDD)?",
          "Potential unauthorized access, invasion of genetic privacy, misuse of familial search data, or planting of fabricated biological evidence",
          [
              "DNA profiles changing every month",
              "DNA databases causing computers to crash",
              "DNA databases being banned by the United Nations",
          ],
          "Civil liberties debates center on genetic privacy, data security, indefinite retention of innocent profiles, and unauthorized surveillance.",
          "Genetic privacy and potential misuse of databases."),
        T("Under South African legislation (the 'DNA Act' / Criminal Law Forensic Procedures Amendment Act), from whom may reference DNA samples be routinely taken for forensic indexing?",
          "Persons arrested and charged with schedule 8 serious criminal offences (such as murder, rape, armed robbery, and kidnapping)",
          ["Every child entering primary school", "Anyone who applies for a driver's licence", "Foreign tourists landing at airports"],
          "The DNA Act authorizes non-intimate buccal swab sampling from suspects arrested for serious schedule 8 violent crimes.",
          "Suspects arrested for schedule 8 serious crimes."),
        T("How does a standard forensic STR DNA profile differ from a full whole-genome medical sequencing test in terms of medical privacy?",
          "Forensic STR profiles evaluate non-coding tandem repeats that reveal personal identity but **do not reveal medical conditions, genetic diseases, or physical traits** (except biological sex)",
          ["Forensic STR profiles reveal how many years a person will live", "Forensic STR profiles reveal intelligence and personal diet", "There is zero difference between forensic STR profiling and whole-genome sequencing"],
          "Non-coding microsatellites preserve medical privacy by avoiding diagnostic coding loci.",
          "STR markers identify person without revealing disease risks."),
    ]
    return finish(seed, 28, S28, pick(seed, v), "concept_explanation", ["dna_database_ethical_concerns", "forensic_str_vs_medical_genome"])


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Which category of individuals share **100% identical nuclear DNA profiles**, creating an acknowledged limitation for forensic DNA identification?",
          "**Identical (monozygotic) twins** (developed from a single fertilized zygote that split into two)",
          ["Fraternal (dizygotic) twins", "Brothers and sisters born 1 year apart", "Fathers and biological sons"],
          "Monozygotic twins derive from one clonal zygote and share identical STR genotypes across standard forensic panels.",
          "Identical (monozygotic) twins share identical DNA profiles."),
        T("How can forensic scientists distinguish between identical twins if standard STR DNA profiling cannot separate them?",
          "By analyzing **fingerprint dermal ridge minutiae** (which develop randomly in the womb) or looking for ultra-rare somatic point mutations via deep whole-genome sequencing",
          ["By weighing them on a bathroom scale", "By checking their blood type", "Identical twins can never be distinguished by any science"],
          "Friction ridge patterns are epigenetic and unique; ultra-deep sequencing can resolve de novo post-twinning mutations.",
          "Physical fingerprints and rare somatic mutations."),
        T("What forensic contamination risk can produce a false match or inconclusive gel profile in a criminal investigation?",
          "Cross-contamination of crime scene evidence with microscopic DNA from investigating officers, dirty forensic tools, or laboratory reagents",
          ["Nuclear DNA turning into liquid water when touched", "Restriction enzymes becoming poisonous to human skin cells", "Electric current leaking out of the agarose gel"],
          "Extreme PCR sensitivity means trace external sloughed epithelial cells can contaminate forensic samples.",
          "Cross-contamination with external DNA sources."),
    ]
    return finish(seed, 29, S29, pick(seed, v), "concept_explanation", ["identical_twins_dna_limitation", "contamination_risks_in_forensics"])


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["match_lane", "cs_lane"])
    svg = dna_profile_gel_svg(letters, "forensic", r)
    v = [
        T(f"In the autoradiogram, why are some DNA bands located near the top of the gel while others have migrated all the way near pointer **{letters['match_lane']}** at the bottom?",
          "Bands near the top contain **larger DNA fragments** (moving slowly through gel pores); bands near the bottom contain **smaller DNA fragments** (moving rapidly)",
          ["Top bands are made of sugar; bottom bands are made of protein", "Top bands have positive charges; bottom bands have negative charges", "Bottom bands were pushed by air bubbles"],
          "Gel electrophoresis resolves fragments inversely proportional to molecular weight: small fragments migrate farthest toward the anode.",
          "Top: large fragments; Bottom: small fragments.", svg, "Autoradiogram band pattern interpretation"),
        T(f"If a crime scene sample (lane **{letters['cs_lane']}**) displays two distinct bands at a single STR locus, what does this indicate about the contributor's genotype?",
          "The individual is **heterozygous** at that locus, having inherited different repeat length alleles from each biological parent",
          ["The sample must be a mixture of two people", "The individual has Down syndrome", "The DNA has been destroyed by acid"],
          "Heterozygosity at an autosomal microsatellite locus yields two distinct electrophoretic bands.",
          "Heterozygous individual with two different alleles.", svg, "Autoradiogram band pattern interpretation"),
        T("What is meant by an **allelic ladder** routinely run in gel electrophoresis lanes alongside casework samples?",
          "A standardized sizing reference ladder containing known STR allele sizes, used to calibrate and determine the exact fragment size of unknown samples",
          ["A physical wooden ladder used to climb into the laboratory", "A chemical reagent that destroys all non-human bacterial DNA", "A fluorescent dye that changes colour with blood pressure"],
          "Allelic ladders provide molecular weight calibration to assign accurate discrete repeat numbers.",
          "Standardized sizing ladder to calibrate fragment lengths.", svg, "Autoradiogram band pattern interpretation"),
    ]
    it = pick(seed, v)
    return finish(seed, 30, S30, it, "graph_data_analysis", ["fragment_migration_size_relationship", "heterozygosity_band_count"])


# --------------------------------------------------------------------------- Builders 31-35
def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the **Central Dogma of Molecular Biology** formulated by Francis Crick?",
          "The unidirectional flow of genetic information: **DNA $\\rightarrow$ mRNA (Transcription) $\\rightarrow$ Protein (Translation)**",
          [
              "Protein $\\rightarrow$ mRNA $\\rightarrow$ DNA",
              "DNA $\\rightarrow$ Carbohydrate $\\rightarrow$ Lipid",
              "Amino acid $\\rightarrow$ Nucleotide $\\rightarrow$ Glucose",
          ],
          "The central dogma describes directional information transfer from genomic nucleic acids to functional polypeptides.",
          "DNA -> mRNA (transcription) -> Protein (translation)."),
        T("Where do the two major stages of protein synthesis (**Transcription** and **Translation**) occur inside a eukaryotic human cell?",
          "**Transcription** occurs inside the **nucleus**; **Translation** occurs in the **cytoplasm** at the **ribosomes**",
          ["Both occur inside mitochondria", "Transcription occurs in saliva; translation occurs in hair", "Both occur inside the cell wall"],
          "Spatial compartmentalisation: nuclear transcription generates mRNA; cytoplasmic translation synthesizes proteins.",
          "Transcription in nucleus; translation at cytoplasmic ribosomes."),
        T("Why can transcription NOT occur directly in the cytoplasm alongside translation in human cells?",
          "Nuclear DNA is permanently housed inside the protective double membrane of the nucleus and is too large to pass through nuclear pores",
          ["Because the cytoplasm contains no liquid water", "Because chromosomal DNA dissolves in cytoplasm", "Because cytoplasmic ribosomes destroy nuclear DNA rapidly"],
          "Nuclear sequestration shields genomic master blueprints from cytoplasmic nucleases.",
          "DNA is too large to exit the nuclear envelope."),
    ]
    return finish(seed, 31, S31, pick(seed, v), "concept_explanation", ["central_dogma_pathway_definition", "cellular_compartmentalisation_stages"])


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["polymerase", "template", "mrna"])
    svg = transcription_svg(letters, r)
    v = [
        T(f"During stage 1 of protein synthesis (transcription), which enzyme designated by pointer **{letters['polymerase']}** unwinds the DNA gene locus and builds the complementary mRNA transcript?",
          "**RNA polymerase**",
          ["DNA polymerase", "Helicase", "Amylase"],
          "RNA polymerase binds the promoter, separates DNA strands, and catalyses ribonucleotide polymerisation.",
          "RNA polymerase synthesizes mRNA.", svg, "Transcription in the nucleus"),
        T(f"To which specific non-coding sequence of DNA does RNA polymerase (pointer **{letters['polymerase']}**) bind to initiate transcription of a gene?",
          "The **promoter region**",
          ["The anticodon loop", "The nuclear pore", "The centromere"],
          "Promoter motifs (e.g. TATA box) direct RNA polymerase to the transcription start site.",
          "Binds to the gene promoter region.", svg, "Transcription in the nucleus"),
        T("How does RNA polymerase break the double helix to expose the gene sequence during transcription?",
          "It breaks the **weak hydrogen bonds** between complementary nitrogenous bases across the target gene segment",
          ["It slices the sugar-phosphate backbone with acid", "It heats the DNA to 100 °C", "It removes all phosphate groups"],
          "Local unwinding breaks base-pairing hydrogen bonds, creating a transient transcription bubble.",
          "Breaks hydrogen bonds to unwind DNA bubble.", svg, "Transcription in the nucleus"),
    ]
    it = pick(seed, v)
    return finish(seed, 32, S32, it, "diagram_interpretation", ["rna_polymerase_role_error", "promoter_binding_site"])


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["polymerase", "template", "mrna"])
    svg = transcription_svg(letters, r)
    v = [
        T(f"In the transcription bubble, how many of the two exposed DNA strands are actually copied into mRNA at pointer **{letters['template']}**?",
          "**Only ONE strand (the template / antisense strand)** is copied, while the other non-template strand remains uncopied",
          ["Both strands are copied into two separate mRNAs", "Neither strand is copied", "Three strands are copied"],
          "Asymmetric transcription: only the $3' \\rightarrow 5'$ template strand directs complementary mRNA assembly.",
          "Only one strand serves as the template.", svg, "Transcription in the nucleus"),
        T(f"In which chemical direction does RNA polymerase synthesize the growing mRNA transcript (pointer **{letters['mrna']}**)?",
          "In the **5' $\\rightarrow$ 3' direction** (reading the template DNA strand in the 3' $\\rightarrow$ 5' direction)",
          ["In the 3' -> 5' direction", "In both directions simultaneously", "From the middle outwards"],
          "Like all nucleic acid polymerases, RNA polymerase adds new ribonucleotides strictly to the 3'-OH end.",
          "Synthesizes strictly 5' to 3'.", svg, "Transcription in the nucleus"),
        T("What would happen if both DNA strands of a gene were transcribed simultaneously into mRNA?",
          "Two completely different mRNAs would be produced, coding for two completely different proteins, and the complementary mRNAs would bind together into useless double-stranded RNA",
          ["The cell would synthesize twice as much functional protein", "The nuclear envelope would immediately rupture and explode", "Both chromosomal DNA strands would convert into solid yellow metallic gold"],
          "Transcribing both strands causes antisense pairing and nonsensical contradictory polypeptide translation.",
          "Produces contradictory proteins and double-stranded RNA.", svg, "Transcription in the nucleus"),
    ]
    it = pick(seed, v)
    return finish(seed, 33, S33, it, "diagram_interpretation", ["template_strand_asymmetry_error", "transcription_directionality_5_to_3"])


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["polymerase", "template", "mrna"])
    svg = transcription_svg(letters, r)
    v = [
        T("If a triplet on the template DNA strand reads $3'-\\text{T-A-C}-5'$, what complementary codon will be transcribed onto the mRNA strand?",
          "$5'-\\text{A-U-G}-3'$",
          ["$5'-\\text{A-T-G}-3'$", "$3'-\\text{U-A-C}-5'$", "$5'-\\text{C-A-U}-3'$"],
          "Complementary RNA pairing: DNA T pairs with RNA A, DNA A pairs with RNA U, DNA C pairs with RNA G; thus TAC -> AUG.",
          "DNA TAC transcribes to mRNA AUG.", svg, "Transcription in the nucleus"),
        T("If a template DNA sequence is $3'-\\text{C-C-G-A-A-T}-5'$, what is the resulting mRNA transcript sequence?",
          "$5'-\\text{G-G-C-U-U-A}-3'$",
          ["$5'-\\text{G-G-C-T-T-A}-3'$", "$3'-\\text{C-C-G-U-U-A}-5'$", "$5'-\\text{A-A-U-C-C-G}-3'$"],
          "C pairs with G, G pairs with C, A pairs with U, T pairs with A; CCGAAT -> GGCUUA.",
          "mRNA sequence is GGCUUA.", svg, "Transcription in the nucleus"),
        T("Where do the free RNA nucleotides used to construct the mRNA transcript at pointer **{letters['mrna']}** come from?",
          "They are dissolved in the **nucleoplasm** of the nucleus, having entered as nutrients or been recycled from degraded RNAs",
          ["They are synthesized by mitochondria inside leg muscles", "They are inhaled as vapour through the respiratory trachea", "They are stored permanently inside dental tooth enamel"],
          "Free ribonucleotide triphosphates (ATP, UTP, CTP, GTP) reside in the nucleoplasm pool.",
          "Free ribonucleotides from the nucleoplasm.", svg, "Transcription in the nucleus"),
    ]
    it = pick(seed, v)
    return finish(seed, 34, S34, it, "diagram_interpretation", ["dna_to_mrna_transcription_rules", "uracil_substitution_for_thymine"])


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["polymerase", "template", "mrna"])
    svg = transcription_svg(letters, r)
    v = [
        T(f"Once RNA polymerase reaches the termination signal of a gene, what happens to the newly formed mRNA transcript at pointer **{letters['mrna']}**?",
          "The mRNA detaches completely from the DNA template, the DNA double helix zips back together, and the mRNA exits the nucleus through **nuclear pores** into the cytoplasm",
          ["The mRNA becomes permanently glued to the chromosome", "The mRNA turns into DNA", "The mRNA is destroyed inside the nucleus"],
          "Post-transcriptional processing: transcript release, duplex rewinding, and active export through nuclear pore complexes.",
          "mRNA detaches and exits through nuclear pores.", svg, "Transcription in the nucleus"),
        T("What modification occurs during RNA splicing in eukaryotic cells before the pre-mRNA transcript leaves the nucleus?",
          "Non-coding **introns are excised and removed**, and protein-coding **exons are spliced together** to form mature mRNA",
          ["All exons are destroyed and only introns are kept", "The whole mRNA is chopped into individual bases", "The mRNA is converted into pure fat"],
          "Spliceosomal excision of non-coding introns yields the continuous translatable coding exon sequence.",
          "Introns are removed; exons are spliced together.", svg, "Transcription in the nucleus"),
        T("Why are the nuclear pores in the nuclear envelope large enough to permit mRNA to pass through, but too small for DNA chromosomes?",
          "Mature single-stranded mRNA is a relatively thin, flexible single polymer, whereas chromosomal DNA is an enormous double helix compacted with histones",
          ["Because nuclear pores have teeth that bite large chromosomal DNA", "Because nuclear DNA is liquid and mRNA is volatile gas", "Because condensed chromosomes only move during sleep"],
          "Nuclear pore complexes selectively gate molecular export based on ribonucleoprotein transit signals and size.",
          "Flexible single-stranded mRNA fits through pores.", svg, "Transcription in the nucleus"),
    ]
    it = pick(seed, v)
    return finish(seed, 35, S35, it, "diagram_interpretation", ["mrna_release_and_nuclear_export", "intron_exon_splicing_concept"])


# --------------------------------------------------------------------------- Builders 36-40
def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("How many different triplet codons exist in the universal genetic code, and how many standard amino acids do they specify?",
          "**64 codons** ($4^3 = 64$) specifying **20 standard amino acids** (plus 3 stop signals)",
          ["20 codons specifying 64 amino acids", "4 codons specifying 4 amino acids", "100 codons specifying 10 amino acids"],
          "Four bases taken three at a time yield 64 combinatorial permutations for 20 amino acids.",
          "64 codons specify 20 amino acids."),
        T("What is meant by the statement that the genetic code is **degenerate (redundant)**?",
          "Most amino acids are coded for by **more than one codon** (e.g. Leucine is specified by 6 different codons: UUA, UUG, CUU, CUC, CUA, CUG)",
          ["The genetic code breaks down and causes illness in everyone", "Codons change their meaning every year", "Only one codon exists for all proteins"],
          "Degeneracy provides genetic buffering against harmful effects of point mutations at third codon wobble positions.",
          "Multiple codons specify the same amino acid."),
        T("What does it mean that the genetic code is **universal** across the biological kingdom?",
          "The same specific triplet codon codes for the exact same amino acid in virtually all living organisms, from bacteria to plants to humans",
          ["All living organisms possess the exact same number of genes", "Every vertebrate animal has the exact same blood group type", "All living organisms consume the exact same food"],
          "Shared ancestry: AUG codes for methionine in human hepatocytes and *E. coli* cells alike.",
          "Same codons code for same amino acids across all life."),
    ]
    return finish(seed, 36, S36, pick(seed, v), "concept_explanation", ["genetic_code_degeneracy_concept", "universal_nature_of_code"])


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the universal **start codon** on mRNA that initiates translation in human cells, and which amino acid does it encode?",
          "**AUG**, which encodes the amino acid **Methionine (Met)**",
          ["UAA, encoding Glycine", "UGA, encoding Valine", "CCC, encoding Proline"],
          "Initiator AUG establishes the reading frame and installs N-terminal methionine.",
          "AUG codes for Methionine as the start codon."),
        T("Which three mRNA codons do NOT code for any amino acid and serve strictly as **stop (termination) signals**?",
          "**UAA, UAG, and UGA**",
          ["AUG, CUG, and GUG", "AAA, UUU, and GGG", "CCC, GGG, and UUU"],
          "Ochre (UAA), Amber (UAG), and Opal (UGA) stop codons recruit release factors, halting translation.",
          "UAA, UAG, and UGA are stop codons."),
        T("If an mRNA sequence contains the codon **$5'-\\text{U-U-U}-3'$**, which amino acid does it specify according to standard genetic code tables?",
          "**Phenylalanine (Phe)**", ["Alanine (Ala)", "Glutamic acid (Glu)", "Tryptophan (Trp)"],
          "Nirenberg and Matthaei's 1961 poly-U experiment proved that UUU uniquely directs phenylalanine incorporation.",
          "UUU codes for Phenylalanine."),
    ]
    return finish(seed, 37, S37, pick(seed, v), "concept_explanation", ["start_codon_aug_methionine", "stop_codons_uaa_uag_uga"])


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["ribosome", "trna", "codon", "polypeptide"])
    svg = translation_ribosome_svg(letters, r)
    v = [
        T(f"In the translation schematic, which cellular organelle designated by pointer **{letters['ribosome']}** coordinates translation in the cytoplasm?",
          "The **ribosome** (composed of rRNA and ribosomal proteins)",
          ["The Golgi apparatus", "The centrosome", "The smooth endoplasmic reticulum"],
          "Ribosomes are the macromolecular ribonucleoprotein factories translating mRNA into polypeptides.",
          "The ribosome translates mRNA.", svg, "Translation at the ribosome"),
        T(f"At which end of the mRNA transcript does the small ribosomal subunit initially attach during initiation?",
          "The **5' cap end** of the mRNA molecule",
          ["The 3' poly-A tail end", "In the exact dead-centre", "At the stop codon"],
          "Eukaryotic translation initiation factors bind the 5' m7G cap and scan to the first AUG start codon.",
          "Initiation begins at the 5' end.", svg, "Translation at the ribosome"),
        T("What must occur before the large ribosomal subunit docks to complete the initiation complex?",
          "The initiator tRNA carrying Methionine (anticodon $3'-\\text{U-A-C}-5'$) must pair with the $5'-\\text{A-U-G}-3'$ start codon on the mRNA",
          ["All other mRNA codons must first be erased", "The cell must immediately divide by mitosis", "The nuclear envelope membrane must dissolve completely first"],
          "Base pairing between start codon and initiator Met-tRNA triggers large 60S subunit joining.",
          "Initiator tRNA must pair with AUG start codon.", svg, "Translation at the ribosome"),
    ]
    it = pick(seed, v)
    return finish(seed, 38, S38, it, "diagram_interpretation", ["ribosome_identification_translation", "translation_initiation_5_prime"])


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["ribosome", "trna", "codon", "polypeptide"])
    svg = translation_ribosome_svg(letters, r)
    v = [
        T(f"At pointer **{letters['trna']}**, what molecule acts as the physical translator delivering specific amino acids to matching codons?",
          "**Transfer RNA (tRNA)** with its specific complementary **anticodon**",
          ["Messenger RNA (mRNA)", "Ribosomal RNA (rRNA)", "DNA polymerase"],
          "tRNA cloverleafs harbor specific anticodons that decode mRNA codons into corresponding amino acids.",
          "tRNA with anticodon delivers amino acids.", svg, "Translation at the ribosome"),
        T(f"If the mRNA codon at pointer **{letters['codon']}** is **GAG**, what is the anticodon sequence on the matching tRNA?",
          "**CUC**", ["CAC", "CTC", "GAG"],
          "Watson-Crick RNA base pairing: G pairs with C, A pairs with U, G pairs with C; thus GAG codon pairs with CUC anticodon.",
          "Anticodon CUC pairs with codon GAG.", svg, "Translation at the ribosome"),
        T("What enzyme attaches the correct amino acid to its cognate tRNA molecule in the cytoplasm prior to translation?",
          "**Aminoacyl-tRNA synthetase** (charging the tRNA via ATP hydrolysis)",
          ["DNA ligase joining enzyme", "Gastric pepsin digestive enzyme", "Hepatic glycogen synthase enzyme"],
          "Aminoacyl-tRNA synthetases ensure translational fidelity by esterifying correct amino acids to matching tRNAs.",
          "Aminoacyl-tRNA synthetase charges tRNA with amino acid.", svg, "Translation at the ribosome"),
    ]
    it = pick(seed, v)
    return finish(seed, 39, S39, it, "diagram_interpretation", ["trna_anticodon_complementarity_error", "aminoacyl_trna_charging"])


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["ribosome", "trna", "codon", "polypeptide"])
    svg = translation_ribosome_svg(letters, r)
    v = [
        T(f"What chemical bond joins adjacent amino acids together into the growing chain at pointer **{letters['polypeptide']}**?",
          "A **peptide bond** (formed by a condensation / dehydration reaction between an amino group and a carboxyl group)",
          ["A phosphodiester bond", "A glycosidic bond", "A weak hydrogen bond"],
          "Ribosomal peptidyl transferase links carboxyl (-COOH) to amino (-NH2) groups, eliminating water.",
          "Peptide bond formed by condensation.", svg, "Translation at the ribosome"),
        T(f"What type of chemical reaction occurs when each peptide bond is formed in polypeptide **{letters['polypeptide']}**?",
          "A **condensation (dehydration synthesis) reaction**, releasing a molecule of water ($H_2O$)",
          ["A hydrolysis reaction adding water", "An oxidation reaction adding oxygen", "A radioactive decay reaction"],
          "Peptide synthesis removes a hydroxyl (-OH) from one amino acid and a proton (-H) from the next, yielding $H_2O$.",
          "Condensation reaction releases water.", svg, "Translation at the ribosome"),
        T("What is the growing polymer of amino acids called before it folds into its final functional three-dimensional shape?",
          "A **polypeptide chain**", ["A polysaccharide", "A polynucleotide", "A triglyceride"],
          "Linear polymers of peptide-linked amino acids are polypeptides until folded into active protein conformations.",
          "A polypeptide chain.", svg, "Translation at the ribosome"),
    ]
    it = pick(seed, v)
    return finish(seed, 40, S40, it, "diagram_interpretation", ["peptide_bond_formation_concept", "condensation_reaction_water_release"])


# --------------------------------------------------------------------------- Builders 41-45
def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["ribosome", "trna", "codon", "polypeptide"])
    svg = translation_ribosome_svg(letters, r)
    v = [
        T(f"During elongation, what mechanical movement does the ribosome (pointer **{letters['ribosome']}**) perform after a peptide bond is formed?",
          "It **translocates (shifts)** exactly three nucleotides (one codon) forward along the mRNA in the 5' $\\rightarrow$ 3' direction",
          ["It falls off the mRNA and dissolves", "It moves backwards by 10 codons", "It jumps to a different chromosome"],
          "GTP-dependent ribosomal translocation moves the deacylated tRNA to the E-site and advances the next codon into the A-site.",
          "Translocates one codon forward (5'->3').", svg, "Translation at the ribosome"),
        T("What happens to an empty (deacylated) tRNA molecule after its amino acid has been linked to the polypeptide chain?",
          "It shifts to the ribosome's E-site (exit site), detaches, and returns to the cytoplasm to be recharged with another amino acid",
          ["It is permanently destroyed by enzymes", "It turns into an mRNA molecule", "It is excreted as metabolic waste in urine"],
          "Uncharged tRNAs are recycled in the cytosol by aminoacyl-tRNA synthetases for repeated rounds of translation.",
          "Detaches from E-site and is recharged in cytoplasm.", svg, "Translation at the ribosome"),
        T("What cellular energy molecule directly fuels the elongation and translocation steps during translation at the ribosome?",
          "**GTP (guanosine triphosphate)**", ["Glucose", "Vitamin D", "Sodium chloride"],
          "Elongation factors EF-Tu and EF-G utilize GTP hydrolysis to verify codon-anticodon pairing and power translocation.",
          "GTP hydrolysis powers translocation.", svg, "Translation at the ribosome"),
    ]
    it = pick(seed, v)
    return finish(seed, 41, S41, it, "diagram_interpretation", ["ribosomal_translocation_step", "trna_recycling_mechanism"])


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    letters = pick_letters(r, ["ribosome", "trna", "codon", "polypeptide"])
    svg = translation_ribosome_svg(letters, r)
    v = [
        T("What happens when the translating ribosome encounters a **stop codon (UAA, UAG, or UGA)** on the mRNA transcript?",
          "A **release factor protein** binds to the stop codon, causing the completed polypeptide chain to be released and the ribosomal subunits to dissociate",
          ["The ribosome produces a special stop amino acid", "The ribosome catches fire from heat", "The mRNA turns into a chromosome"],
          "Stop codons have no cognate tRNAs; release factors hydrolyze the peptidyl-tRNA bond, freeing the completed polypeptide.",
          "Release factor frees polypeptide and subunits dissociate.", svg, "Translation termination at stop codon"),
        T(f"What happens to the completed polypeptide chain (pointer **{letters['polypeptide']}**) immediately following termination?",
          "It detaches and folds into its specific secondary, tertiary, or quaternary 3D functional conformation (often in the rough ER)",
          ["It is immediately broken down into glucose", "It turns into a molecule of DNA", "It remains attached to the ribosome forever"],
          "Nascent polypeptides fold spontaneously and via molecular chaperones into bioactive functional tertiary structures.",
          "Detaches and folds into functional 3D protein.", svg, "Translation termination at stop codon"),
        T("What happens to the mRNA molecule after multiple ribosomes (**polysomes / polyribosomes**) have translated it?",
          "It is eventually degraded by cellular ribonucleases into free ribonucleotides that can be recycled for future transcription",
          ["It turns into a permanent mineral fossil in the cell", "It enters the nucleus and becomes a new coding gene", "It remains intact in the cytoplasm forever without breaking"],
          "Cellular mRNA turnover limits expression duration, recycling ribonucleotides into the nucleoplasm pool.",
          "Degraded and recycled by ribonucleases.", svg, "Translation termination at stop codon"),
    ]
    it = pick(seed, v)
    return finish(seed, 42, S42, it, "concept_explanation", ["translation_termination_release_factor", "polypeptide_release_and_folding"])


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the **primary structure** of a protein?",
          "The unique linear sequence of amino acids held together by covalent peptide bonds in a polypeptide chain",
          ["The folding into alpha-helices held by hydrogen bonds", "The association of multiple polypeptide subunits", "The three-dimensional globular shape"],
          "Primary structure is the genetically dictated linear amino acid order specified by the gene's codon sequence.",
          "Linear sequence of amino acids in polypeptide."),
        T("What determines the final functional three-dimensional shape (tertiary structure) of a protein?",
          "Interactions between amino acid **R-groups (side chains)**, including hydrophobic interactions, hydrogen bonds, ionic bonds, and disulfide bridges",
          ["The colour of the cell nucleus", "The amount of water drunk by the person", "The temperature of the room"],
          "Thermodynamic folding is governed by side-chain chemistry, directing polar residues outward and non-polar residues inward.",
          "R-group interactions dictate tertiary 3D folding."),
        T("Why is the precise three-dimensional tertiary shape of an **enzyme** indispensable for its biological function?",
          "It creates an exquisitely shaped **active site** that is precisely complementary in shape and charge to its specific substrate (lock-and-key model)",
          ["Because protein enzymes must fit inside hollow marrow bones", "To make cellular enzymes taste sweet to substrates", "Because all globular enzymes are identical spheres"],
          "Enzymatic catalysis requires precise geometric alignment of catalytic residues with the transition state substrate.",
          "Shapes complementary active site for substrate binding."),
    ]
    return finish(seed, 43, S43, pick(seed, v), "concept_explanation", ["primary_structure_definition", "tertiary_structure_active_site_link"])


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("Given the template DNA triplet $3'-\\text{T-A-C}-5'$, state the corresponding mRNA codon, the tRNA anticodon, and the amino acid carried.",
          "mRNA codon: **5'-AUG-3'** | tRNA anticodon: **3'-UAC-5'** | Amino acid: **Methionine**",
          [
              "mRNA codon: 5'-UAC-3' | tRNA anticodon: 3'-AUG-5' | Amino acid: Valine",
              "mRNA codon: 5'-ATG-3' | tRNA anticodon: 3'-TAC-5' | Amino acid: Proline",
              "mRNA codon: 5'-GUA-3' | tRNA anticodon: 3'-CAU-5' | Amino acid: Leucine",
          ],
          "DNA TAC -> mRNA AUG -> tRNA UAC -> Methionine.",
          "DNA TAC -> mRNA AUG -> tRNA UAC -> Methionine."),
        T("If a tRNA anticodon is $3'-\\text{G-G-A}-5'$, what was the original triplet on the **template DNA strand**?",
          "**3'-GGA-5'** (via mRNA codon 5'-CCU-3' which transcribes from DNA 3'-GGA-5')",
          ["3'-CCT-5'", "3'-TTC-5'", "3'-UUA-5'"],
          "tRNA anticodon 3'-GGA-5' pairs with mRNA 5'-CCU-3', which was transcribed from template DNA 3'-GGA-5'.",
          "Template DNA is 3'-GGA-5'."),
        T("Why are genetic code amino acid tables always indexed by **mRNA codons** rather than tRNA anticodons or DNA triplets?",
          "Because the mRNA codon is the direct genetic message read by the ribosome during translation to direct amino acid incorporation",
          ["Because tRNA anticodons are not used in biology", "Because chromosomal DNA has no nucleotide base letters", "Because messenger RNA was discovered before DNA"],
          "Universal genetic code tables catalog the mRNA messenger sequence directly translated at the ribosome.",
          "Tables index mRNA codons directly read by ribosomes."),
    ]
    return finish(seed, 44, S44, pick(seed, v), "concept_explanation", ["decoding_triplet_relationships", "dna_mrna_trna_mapping_accuracy"])


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is the biological definition of a **gene mutation**?",
          "A permanent change in the sequence of nitrogenous bases in a DNA molecule or gene",
          ["A normal cell dividing into two identical cells", "A person exercising and gaining muscle mass", "The digestion of food in the stomach"],
          "Mutations represent heritable alterations in nucleotide sequence arising from replication errors or unrepaired damage.",
          "Permanent change in the DNA nucleotide sequence."),
        T("Which of the following environmental agents is a potent physical **mutagen** capable of causing DNA mutations and skin cancer?",
          "**Ultraviolet (UV) radiation from sunlight**, ionizing X-rays, and gamma radiation",
          ["Pure drinking water", "Warm atmospheric nitrogen", "Plant cellulose"],
          "UV photons excite adjacent pyrimidines, forming covalently linked cyclobutane pyrimidine dimers that distort the double helix.",
          "Ultraviolet (UV) radiation is a physical mutagen."),
        T("How do chemical mutagens like those present in **tobacco smoke (e.g. benzopyrene)** induce DNA mutations?",
          "They form bulky chemical adducts on guanine bases, causing DNA polymerase to insert incorrect bases during replication",
          ["They freeze the condensed chromosomes into ice", "They chemically convert DNA into pure water", "They make all mutated cells synthesize vitamin C"],
          "Reactive electrophilic metabolites covalently bind DNA bases, generating mispairing adducts during replication.",
          "Chemical adducts cause mispairing during replication."),
    ]
    return finish(seed, 45, S45, pick(seed, v), "concept_explanation", ["gene_mutation_definition", "mutagenic_agents_examples"])


# --------------------------------------------------------------------------- Builders 46-50
def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is a **silent (synonymous) point mutation**?",
          "A single base substitution that changes a codon into a different codon that still codes for the **exact same amino acid**, producing zero change in the resulting protein",
          [
              "A mutation that stops the cell from making any sound",
              "A mutation that deletes an entire chromosome",
              "A mutation that turns an amino acid into a sugar",
          ],
          "Due to code degeneracy (wobble redundancy), synonymous substitutions alter the nucleotide without altering the polypeptide sequence.",
          "Base change coding for the same amino acid."),
        T("If a wild-type mRNA codon **$5'-\\text{G-G-U}-3'$** (coding for Glycine) mutates to **$5'-\\text{G-G-C}-3'$**, what is the phenotypic effect on the protein?",
          "**No effect (silent mutation)**, because GGC also codes for Glycine; the amino acid sequence remains 100% identical",
          ["The protein is completely destroyed", "The protein causes sickle cell anaemia", "The cell dies immediately"],
          "Both GGU and GGC encode glycine, preserving identical wild-type primary and tertiary protein structure.",
          "Silent mutation: GGC still codes for Glycine."),
        T("At which position of a codon do silent mutations most frequently occur without altering the encoded amino acid?",
          "At the **third base position (the 'wobble' position)** of the codon",
          ["At the first base position only", "At the promoter region", "At the stop codon only"],
          "Crick's wobble hypothesis: conformational flexibility at codon position 3 accommodates non-standard pairing without altering amino acid identity.",
          "Third base (wobble) position of codon."),
    ]
    return finish(seed, 46, S46, pick(seed, v), "concept_explanation", ["silent_mutation_mechanism", "wobble_position_redundancy"])


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is a **missense point mutation**?",
          "A single nucleotide substitution that changes a codon so that it codes for a **different amino acid**, altering one amino acid in the polypeptide chain",
          [
              "A mutation that deletes ten chromosomes",
              "A mutation that converts DNA into pure fat",
              "A mutation that produces zero changes in any protein",
          ],
          "Missense substitutions alter codon specificity, incorporating a different amino acid into the nascent chain.",
          "Single base substitution altering one amino acid."),
        T("Can a missense mutation ever be neutral or harmless to the organism?",
          "Yes, if the new amino acid has similar chemical properties to the original (e.g. substituting one hydrophobic amino acid for another) in a non-critical region of the protein",
          ["No, every missense mutation causes instant death", "Yes, but only in plants, never in humans", "No, all mutations turn into cancer"],
          "Conservative missense substitutions involving chemically homologous side-chains outside active sites often preserve functional activity.",
          "Harmless if substitute has similar properties."),
        T("Under what circumstance does a missense mutation cause severe, debilitating genetic disease?",
          "When the substitution changes an amino acid in a critical functional region (such as the active site of an enzyme or a hemoglobin binding pocket)",
          ["When the person eats citrus fruit", "When the person sleeps deeply at night", "When the point mutation occurs in dead keratin hair shaft cells"],
          "Non-conservative substitutions in catalytic active sites or structural domains alter 3D conformation, obliterating biological function.",
          "Disrupts critical active site or structural folding."),
    ]
    return finish(seed, 47, S47, pick(seed, v), "concept_explanation", ["missense_mutation_definition", "conservative_vs_non_conservative_missense"])


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is a **nonsense point mutation**?",
          "A single nucleotide substitution that prematurely converts an amino acid-coding codon into a **stop codon (UAA, UAG, or UGA)**, terminating translation prematurely",
          [
              "A mutation that makes an animal talk nonsense",
              "A mutation that doubles the length of the protein",
              "A mutation that adds 100 amino acids",
          ],
          "Nonsense substitutions generate in-frame premature termination codons, halting ribosomal translation prematurely.",
          "Premature stop codon truncates protein."),
        T("What is the consequence of a nonsense mutation on the resulting protein structure?",
          "A **truncated (abnormally shortened) polypeptide** that is almost always completely non-functional and rapidly degraded by the cell",
          ["A giant protein that is twice as strong", "A protein that glows in the dark", "A protein that turns into bone"],
          "Truncated proteins lack vital C-terminal functional domains, suffering misfolding and proteasomal degradation.",
          "Truncated, non-functional protein product."),
        T("Which genetic disorder can be caused by a nonsense mutation creating a premature stop codon in the dystrophin gene?",
          "**Duchenne Muscular Dystrophy (DMD)**", ["Down syndrome", "Type 1 diabetes", "Turner syndrome"],
          "Premature termination in the giant dystrophin gene results in absence of functional cytoskeletal anchoring, causing severe muscle wasting.",
          "Duchenne muscular dystrophy from premature stop."),
    ]
    return finish(seed, 48, S48, pick(seed, v), "concept_explanation", ["nonsense_mutation_definition", "truncated_protein_consequence"])


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What is a **frameshift mutation**, and what causes it?",
          "The **insertion or deletion of a number of nucleotides that is NOT a multiple of three**, shifting the entire triplet reading frame downstream from that point",
          [
              "The substitution of one base for another without changing the length",
              "A cell moving from one tissue to another",
              "A chromosome changing its colour",
          ],
          "Indels not divisible by 3 disrupt the triplet reading cadence, scrambling all downstream codons.",
          "Insertion/deletion shifts triplet reading frame."),
        T("Why are frameshift mutations almost universally **catastrophic** for the protein encoded by that gene?",
          "Every single codon downstream from the insertion or deletion is scrambled into incorrect amino acids, frequently creating a premature stop codon that truncates the protein",
          ["Because frameshift mutations only occur in dead cells", "Because they turn all proteins into water", "Because they cause the nucleus to dissolve"],
          "Frame disruption alters the entire downstream primary amino acid sequence, guaranteeing catastrophic loss of tertiary structure.",
          "Scrambles all downstream codons into incorrect amino acids."),
        T("If an insertion of exactly **three consecutive nucleotides** occurs inside an exon, why does this NOT cause a frameshift mutation?",
          "Because three bases represent one complete codon; it simply inserts one additional amino acid without disrupting the reading frame of all downstream codons",
          ["Because three inserted bases cannot fit into the helix", "Because the cell destroys all nucleotide groups of three DNA bases", "Because three inserted bases convert into lipid fat"],
          "In-frame indels add or remove integer codon units, preserving the downstream reading frame fidelity.",
          "Insertion of 3 bases preserves downstream reading frame."),
    ]
    return finish(seed, 49, S49, pick(seed, v), "concept_explanation", ["frameshift_mutation_definition", "catastrophic_downstream_effect"])


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    v = [
        T("What specific molecular mutation causes **Sickle Cell Anaemia** in the human beta-globin gene?",
          "A **single point missense mutation** where Adenine is replaced by Thymine (**GAG $\\rightarrow$ GTG** on DNA, transcribing **GAG $\\rightarrow$ GUG** on mRNA), substituting **Valine for Glutamic acid**",
          [
              "The deletion of ten chromosomes from red blood cells",
              "An insertion of 500 bases in the insulin gene",
              "A nonsense mutation destroying all hemoglobin",
          ],
          "A single transversion (A -> T at codon 6) substitutes hydrophobic valine for hydrophilic glutamic acid in beta-globin.",
          "GAG -> GTG mutation substitutes Valine for Glutamic acid."),
        T("Why does substituting hydrophilic **Glutamic acid** with hydrophobic **Valine** at position 6 cause red blood cells to deform into sickles under low oxygen?",
          "The hydrophobic valine creates a sticky hydrophobic patch on deoxygenated HbS molecules, causing them to polymerize into long, rigid, insoluble fiber crystals that distort the cell",
          ["Valine causes the cell membrane to melt", "Valine makes red blood cells turn into bone", "Valine digests all the hemoglobin"],
          "Deoxy-HbS polymerizes into 14-strand helical fibers that deform erythrocytes into fragile, rigid sickle shapes that occlude microcapillaries.",
          "Hydrophobic valine forms sticky patches, polymerizing HbS."),
        T("What clinical symptoms and complications afflict individuals homozygous for the sickle cell allele ($Hb^S Hb^S$)?",
          "Severe chronic anaemia, painful **vaso-occlusive crises** (capillary blockages), tissue ischaemia, organ damage, and elevated stroke risk",
          ["Complete loss of all scalp hair and fingernails", "Extreme gigantism and growing over 3 meters tall in youth", "Permanent congenital blindness from birth"],
          "Rigid sickled erythrocytes sickle and clog microcirculation, causing painful infarcts and rapid haemolytic clearance (anaemia).",
          "Vaso-occlusive crises, ischaemia, and severe anaemia."),
    ]
    return finish(seed, 50, S50, pick(seed, v), "concept_explanation", ["sickle_cell_molecular_mutation", "valine_substitution_polymerization_mechanism"])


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

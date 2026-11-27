"""Grade 12 Life Sciences: Meiosis - Subskills 01 to 25.

Grounding:
- curriculum_docs_auto/LifeSciences_Gr12/Term 1/03. Meiosis.md (62 KB)
- Chromosomal organization (chromosomes, chromatids, centromere, homologous pairs, ploidy)
- Pre-meiotic interphase S-phase DNA replication
- Prophase I synapsis, bivalent formation, chiasmata, and crossing over
- Campbell Curated Plate: 'meiosis_crossing_over' (subskills 13 to 25 with dynamic pin isolation)
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_meiosis_common import (
    build_chromosome_structure_overview_svg,
    build_curated_crossing_over_plate_spec,
    build_diploid_vs_haploid_schematic_svg,
    build_metaphase_i_vs_metaphase_ii_svg,
)


def build_subskill_01(seed: int) -> Dict[str, Any]:
    """01_chromosomal_organization_chromatids_centromere: Structural anatomy of a replicated double-stranded chromosome."""
    rng = random.Random(seed)
    svg = build_chromosome_structure_overview_svg(seed)
    arm_ratio = 1.6 + ((seed % 5) * 0.1)

    return {
        "subskill_id": "01_chromosomal_organization_chromatids_centromere",
        "title": "Chromosomal Organization: Chromatids and Centromere",
        "question_text": (
            f"A replicated metaphase chromosome exhibits a long arm to short arm ratio of {arm_ratio:.1f}:1 joined at the primary constriction. "
            "Describe the structural relationship between the two sister chromatids composing a replicated chromosome, "
            "identify the proteinaceous structure at the centromere responsible for spindle attachment, and state the exact cell cycle phase "
            "during which single-stranded chromosomes duplicate into double-stranded structures."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "arm_ratio": arm_ratio,
            "labels": ["Sister Chromatids", "Centromere", "Kinetochore", "Short Arm p", "Long Arm q"]
        },
        "marking_schema": [
            {"points": 1, "description": "Sister chromatids are two genetically identical DNA molecules joined together at the centromere."},
            {"points": 1, "description": "Kinetochores are specialized multiprotein complexes assembled at the centromere that bind spindle microtubules."},
            {"points": 1, "description": "DNA replication occurs during the S-phase (Synthesis phase) of Interphase prior to the onset of meiosis."}
        ],
        "hints": [
            {"tier": 1, "text": "Recall what happens to DNA during the Synthesis phase of Interphase and what holds the two identical copies together."},
            {"tier": 2, "text": "Sister chromatids are identical copies formed in S-phase, held at the centromere where kinetochore proteins anchor spindle fibers."},
            {"tier": 3, "text": "State that sister chromatids are genetically identical copies, kinetochores attach spindle microtubules, and replication occurs in S-phase of Interphase."}
        ],
        "correct_answer": (
            "The two sister chromatids are 100% genetically identical copies of the same chromosome, produced through semi-conservative DNA replication during the S-phase of Interphase. "
            "They remain physically tethered together at a condensed heterochromatin region termed the centromere. "
            "Assembled on the outer surface of the centromere are disc-shaped protein complexes called kinetochores, which serve as the attachment points for spindle microtubules during cell division."
        )
    }


def build_subskill_02(seed: int) -> Dict[str, Any]:
    """02_homologous_chromosome_pairs_bivalents: Concept of maternal and paternal homologous pairs."""
    rng = random.Random(seed)
    svg = build_diploid_vs_haploid_schematic_svg(seed)
    pair_num = 1 + (seed % 22)

    return {
        "subskill_id": "02_homologous_chromosome_pairs_bivalents",
        "title": "Homologous Chromosome Pairs and Bivalents",
        "question_text": (
            f"In a human somatic cell karyotype, chromosome pair {pair_num} represents a homologous pair. "
            "Define the term 'homologous chromosome pair', contrast the origin of the two chromosomes in the pair, "
            "and explain why homologous chromosomes may carry different alleles despite possessing identical gene loci."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "pair_num": pair_num,
            "labels": ["Homologous Pair", "Maternal Origin", "Paternal Origin", "Gene Loci", "Alleles"]
        },
        "marking_schema": [
            {"points": 1, "description": "Definition: Chromosomes of identical length, centromere position, and banding pattern that carry the same sequence of gene loci."},
            {"points": 1, "description": "Biparental origin: One chromosome is inherited from the biological mother (maternal) via the ovum, and one from the biological father (paternal) via the sperm."},
            {"points": 1, "description": "Allelic variation: While gene loci are identical, maternal and paternal lineages may carry different nucleotide sequence variants (alleles) for those genes."}
        ],
        "hints": [
            {"tier": 1, "text": "One comes from your mother and one from your father. They code for the same traits, but maybe different versions."},
            {"tier": 2, "text": "Homologues have identical size and gene loci. One is maternal, one paternal. They can have different alleles (e.g. eye color variants)."},
            {"tier": 3, "text": "Define homologous chromosomes by shared loci and size, state maternal and paternal origins, and explain that alleles are alternative forms of the same gene."}
        ],
        "correct_answer": (
            "A homologous chromosome pair consists of two chromosomes that are identical in length, centromere location, and chromosomal banding pattern, and which carry the identical sequence of gene loci along their arms. "
            "One chromosome is derived from the biological mother (maternal chromosome) via the egg, and the other is derived from the biological father (paternal chromosome) via the sperm. "
            "Although the gene loci are identical, the two chromosomes can carry different alleles (alternative nucleotide forms of the same gene, e.g. allele B for brown eyes vs allele b for blue eyes) due to independent ancestral mutations."
        )
    }


def build_subskill_03(seed: int) -> Dict[str, Any]:
    """03_diploid_vs_haploid_states: Somatic cells vs gametes, autosomes vs gonosomes."""
    rng = random.Random(seed)
    svg = build_diploid_vs_haploid_schematic_svg(seed)
    somatic_2n = 46
    gamete_n = 23

    return {
        "subskill_id": "03_diploid_vs_haploid_states",
        "title": "Diploid (2n) vs Haploid (n) Ploidy States and Karyotype Composition",
        "question_text": (
            f"Human somatic cells maintain a diploid chromosome number of 2n = {somatic_2n}, whereas mature gametes are haploid (n = {gamete_n}). "
            "Differentiate between diploid (2n) and haploid (n) states regarding homologous chromosome sets, "
            "and classify the 46 human chromosomes into autosomes and gonosomes, stating their respective pair numbers."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "somatic_2n": somatic_2n,
            "gamete_n": gamete_n,
            "labels": ["Diploid 2n", "Haploid n", "Autosomes (Pairs 1–22)", "Gonosomes (Pair 23)"]
        },
        "marking_schema": [
            {"points": 1, "description": "Diploid (2n): Contains two complete sets of chromosomes organized into homologous pairs (one maternal, one paternal)."},
            {"points": 1, "description": "Haploid (n): Contains only one single chromosome from each homologous pair (no pairs present)."},
            {"points": 1, "description": "Classification: Pairs 1–22 (44 chromosomes) are autosomes regulating general body characteristics; Pair 23 (2 chromosomes: XX or XY) are sex chromosomes (gonosomes)."}
        ],
        "hints": [
            {"tier": 1, "text": "Diploid means two sets (pairs); haploid means half a set (single chromosomes). Autosomes are pairs 1-22; sex chromosomes are pair 23."},
            {"tier": 2, "text": "Somatic cells have 2n=46 (2 sets). Gametes have n=23 (1 set). 22 pairs are autosomes, and 1 pair is gonosomes (XX/XY)."},
            {"tier": 3, "text": "Define diploid as having two complete homologous sets and haploid as having one set. State 44 autosomes (pairs 1–22) and 2 gonosomes (pair 23)."}
        ],
        "correct_answer": (
            "A diploid cell (2n = 46) contains two complete sets of chromosomes organized into 23 homologous pairs, where each pair comprises one maternal and one paternal chromosome. "
            "A haploid cell (n = 23) contains only a single representative chromosome from each homologous pair, with zero pairing. "
            "In humans: Pairs 1 through 22 (44 chromosomes) are autosomes, which govern general non-sex-linked somatic traits and anatomical development. "
            "Pair 23 consists of the gonosomes (sex chromosomes): XX in biological females and XY in biological males, which determine biological chromosomal sex."
        )
    }


def build_subskill_04(seed: int) -> Dict[str, Any]:
    """04_interphase_s_phase_dna_replication: Pre-meiotic S-phase chromosome replication."""
    rng = random.Random(seed)
    svg = build_chromosome_structure_overview_svg(seed)
    mass_pg = 6.0 + ((seed % 5) * 0.4)

    return {
        "subskill_id": "04_interphase_s_phase_dna_replication",
        "title": "Pre-Meiotic Interphase and S-Phase DNA Duplication",
        "question_text": (
            f"Prior to entering Meiosis I, a primary spermatocyte in G1 phase possesses a diploid chromosome count of 46 and a DNA mass of {mass_pg:.1f} pg. "
            "Explain the biochemical events occurring during the S-phase of Interphase, describe how this alters the physical appearance "
            "of chromosomes, and state the resulting DNA mass and chromosome count entering Prophase I."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "mass_pg": mass_pg,
            "labels": ["G1 Unreplicated", "S-Phase Replication", "Double-Stranded", "DNA Mass Doubling"]
        },
        "marking_schema": [
            {"points": 1, "description": "Biochemical event: DNA polymerase mediates semi-conservative replication, unwinding double helices and synthesizing complementary strands."},
            {"points": 1, "description": "Morphological transformation: Single-stranded chromosomes become double-stranded chromosomes, each consisting of two identical sister chromatids joined at the centromere."},
            {"points": 1, "description": f"Quantitative accounting: Chromosome count remains 46 (counted by centromeres), but DNA mass doubles from {mass_pg:.1f} pg to {mass_pg * 2:.1f} pg."}
        ],
        "hints": [
            {"tier": 1, "text": "Does copying DNA change the number of centromeres? How many chromosomes are counted?"},
            {"tier": 2, "text": "Chromosome count stays at 46 because each chromosome now has 2 sister chromatids held by 1 centromere. DNA mass doubles."},
            {"tier": 3, "text": "Explain semi-conservative replication producing two sister chromatids. Chromosome number remains 46, but DNA mass doubles."}
        ],
        "correct_answer": (
            "During the S-phase (Synthesis phase) of pre-meiotic Interphase, nuclear DNA undergoes semi-conservative replication: DNA helicase unzips the parental double helix, and DNA polymerase synthesizes complementary daughter strands. "
            "Morphological change: Unreplicated single-stranded chromatin threads are transformed into double-stranded chromosomes, each composed of two genetically identical sister chromatids attached at a shared centromere. "
            f"Quantitative values entering Prophase I: The chromosome number remains exactly 46 (because chromosome count is determined by the number of functional centromeres), but the total nuclear DNA mass doubles from {mass_pg:.1f} pg to {mass_pg * 2:.1f} pg."
        )
    }


def build_subskill_05(seed: int) -> Dict[str, Any]:
    """05_meiosis_overview_two_successive_divisions: Meiosis I (reduction) vs Meiosis II (equational)."""
    rng = random.Random(seed)
    svg = build_metaphase_i_vs_metaphase_ii_svg(seed)

    return {
        "subskill_id": "05_meiosis_overview_two_successive_divisions",
        "title": "Overview of Meiosis: Two Successive Nuclear Divisions",
        "question_text": (
            "Meiosis comprises two sequential nuclear divisions: Meiosis I and Meiosis II, following a single round of DNA replication. "
            "Explain why Meiosis I is designated as a 'reduction division' while Meiosis II is termed an 'equational division', "
            "stating the ploidy transition (2n or n) and chromosomal structures separated in each respective division."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Meiosis I (Reduction)", "Meiosis II (Equational)", "2n to n", "Homologue vs Chromatid"]
        },
        "marking_schema": [
            {"points": 1, "description": "Meiosis I (reduction division): Halves the chromosome number from diploid (2n) to haploid (n) by separating homologous chromosome pairs."},
            {"points": 1, "description": "Meiosis II (equational division): Maintains the haploid chromosome number (n to n) by splitting centromeres and separating sister chromatids, analogous to mitosis."},
            {"points": 1, "description": "Final cellular yield: Produces four genetically non-identical haploid (n) daughter cells from one initial diploid (2n) precursor cell."}
        ],
        "hints": [
            {"tier": 1, "text": "In which division is the chromosome number cut in half? What gets pulled apart in each division?"},
            {"tier": 2, "text": "Meiosis I reduces ploidy (2n -> n) by separating homologous pairs. Meiosis II separates sister chromatids without changing ploidy (n -> n)."},
            {"tier": 3, "text": "Define Meiosis I as reductional (2n to n separating homologues) and Meiosis II as equational (n to n separating sister chromatids), yielding 4 haploid gametes."}
        ],
        "correct_answer": (
            "Meiosis I is termed a 'reduction division' because it halves the chromosome number from the diploid state (2n = 46) to the haploid state (n = 23). "
            "This reduction occurs because homologous chromosome pairs are separated into two distinct daughter cells, with centromeres remaining intact. "
            "Meiosis II is termed an 'equational division' because it maintains the haploid chromosome count (n = 23 → n = 23). "
            "In this second division, centromeres divide and sister chromatids separate into individual daughter chromosomes, mirroring mitotic mechanics, resulting in four genetically distinct haploid gametes."
        )
    }


def build_subskill_06(seed: int) -> Dict[str, Any]:
    """06_meiosis_significance_chromosome_constancy: Biological necessity of halving chromosomes for fertilization constancy."""
    rng = random.Random(seed)
    gen_n = 4 + (seed % 4)

    return {
        "subskill_id": "06_meiosis_significance_chromosome_constancy",
        "title": "Biological Significance: Maintaining Chromosome Number Constancy",
        "question_text": (
            f"Consider a hypothetical scenario where gametes were produced by mitosis rather than meiosis across {gen_n} successive generations. "
            "Calculate what would happen mathematically to the species chromosome number if gametogenesis occurred by mitosis, "
            "and explain how meiosis ensures chromosome constancy across generations during sexual reproduction."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": build_diploid_vs_haploid_schematic_svg(seed),
            "seed": seed,
            "gen_n": gen_n,
            "labels": ["Chromosome Constancy", "Halving Effect", "Fertilisation Restoration", "Polyploidy Prevention"]
        },
        "marking_schema": [
            {"points": 1, "description": "Mitotic failure: If gametes were diploid (2n=46), fertilization would double the chromosome count each generation (46 → 92 → 184 → 368)."},
            {"points": 1, "description": "Meiotic halving: Meiosis halves the chromosome number in gametes (n = 23 in sperm, n = 23 in ovum)."},
            {"points": 1, "description": "Fertilization restoration: Fusion of haploid gametes (syngamy: n + n = 2n) restores the precise species-specific diploid number (46), preserving chromosomal stability."}
        ],
        "hints": [
            {"tier": 1, "text": "If sperm and egg each had 46 chromosomes, how many would the baby have? And the grandchild?"},
            {"tier": 2, "text": "Without meiosis, fertilization would double chromosomes every generation (46 to 92 to 184). Meiosis halves it so 23 + 23 = 46."},
            {"tier": 3, "text": "Explain exponential doubling under mitotic gametes, and state that meiotic reduction to n allows syngamy to restore 2n constancy."}
        ],
        "correct_answer": (
            "If gametes were produced by mitosis, each gamete would be diploid (46 chromosomes). "
            "Fertilization would result in an immediate doubling of chromosomes in every generation: Generation 1 = 92 (tetraploid), Generation 2 = 184, Generation 3 = 368, leading to catastrophic genetic imbalance and developmental arrest. "
            "Meiosis prevents this by halving the chromosome complement during gametogenesis, producing haploid gametes (sperm n = 23, ovum n = 23). "
            "Upon fertilization, the fusion of the two haploid pronuclei (n + n = 2n) accurately restores the diploid species chromosome number of 46, ensuring stability across infinite generations."
        )
    }


def build_subskill_07(seed: int) -> Dict[str, Any]:
    """07_meiosis_site_of_occurrence_gametogenesis: Animal gonads vs plant sporangia."""
    rng = random.Random(seed)
    svg = build_diploid_vs_haploid_schematic_svg(seed)

    return {
        "subskill_id": "07_meiosis_site_of_occurrence_gametogenesis",
        "title": "Sites of Meiosis in Animals and Flowering Plants",
        "question_text": (
            "Meiosis occurs exclusively within specialized reproductive organs to generate haploid reproductive cells. "
            "Identify the precise anatomical organs where meiosis occurs in human males and females (and the specific processes named), "
            "and state the corresponding reproductive organs and haploid structures formed in angiosperm flowering plants."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Testes / Spermatogenesis", "Ovaries / Oogenesis", "Anthers / Pollen", "Ovules / Embryo Sac"]
        },
        "marking_schema": [
            {"points": 1, "description": "Human male: Testes (seminiferous tubules) undergo spermatogenesis to produce haploid spermatozoa."},
            {"points": 1, "description": "Human female: Ovaries undergo oogenesis to produce haploid ova (egg cells)."},
            {"points": 1, "description": "Angiosperms: Anthers of stamens produce microspores / haploid pollen grains; ovules within the ovary produce megaspores / haploid embryo sacs."}
        ],
        "hints": [
            {"tier": 1, "text": "Where do sperm and eggs get made in humans? Where does pollen get made in a flower?"},
            {"tier": 2, "text": "Humans: Testes (spermatogenesis) and Ovaries (oogenesis). Plants: Anthers (pollen) and Ovules (embryo sac/egg)."},
            {"tier": 3, "text": "Name the testes and ovaries with spermatogenesis and oogenesis, and anthers and ovules producing pollen and embryo sacs in angiosperms."}
        ],
        "correct_answer": (
            "In humans: "
            "- Males: Meiosis occurs within the seminiferous tubules of the testes during spermatogenesis, producing four viable haploid sperm per primary spermatocyte. "
            "- Females: Meiosis occurs within the ovaries during oogenesis, producing one mature haploid ovum and non-functional polar bodies. "
            "In angiosperm plants: "
            "- Male floral organs: Meiosis occurs in the pollen sacs of anthers, producing haploid microspores that develop into pollen grains. "
            "- Female floral organs: Meiosis occurs within the ovules of the ovary, producing a haploid megaspore that develops into the embryo sac."
        )
    }


def build_subskill_08(seed: int) -> Dict[str, Any]:
    """08_prophase_i_centrosomes_and_spindle: Early Prophase I events: chromatin, centrosomes, spindle, nuclear envelope."""
    rng = random.Random(seed)
    svg = build_metaphase_i_vs_metaphase_ii_svg(seed)

    return {
        "subskill_id": "08_prophase_i_centrosomes_and_spindle",
        "title": "Early Prophase I Mechanics: Chromatin Condensation and Spindle Assembly",
        "question_text": (
            "Prophase I is the longest and most biochemically complex stage of meiosis. "
            "Describe the four major structural events occurring within the cell during early Prophase I, "
            "focusing on chromatin structure, the centrosomes and asters, the nuclear membrane, and the developing spindle apparatus."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Chromatin Condensation", "Centrosome Migration", "Spindle Assembly", "Nuclear Breakdown"]
        },
        "marking_schema": [
            {"points": 1, "description": "Chromatin condensation: Diffuse chromatin coils, condenses, and supercoils with histone proteins to become visible as distinct double-stranded chromosomes."},
            {"points": 1, "description": "Centrosome migration: Duplicated centrosomes with centrioles radiate aster microtubules and migrate toward opposite cellular poles."},
            {"points": 1, "description": "Envelope & spindle: The nucleolus disappears, the nuclear envelope disintegrates into vesicles, and spindle microtubules polymerize across the cytoplasm."}
        ],
        "hints": [
            {"tier": 1, "text": "What happens to the loose DNA threads so they can move? What happens to the nucleus wall and the centrioles?"},
            {"tier": 2, "text": "Chromatin condenses into thick chromosomes, centrosomes move to opposite poles, nuclear envelope breaks down, and spindle forms."},
            {"tier": 3, "text": "Detail chromatin condensation, centrosome migration with asters, nuclear envelope breakdown, and spindle microtubule assembly."}
        ],
        "correct_answer": (
            "During early Prophase I: "
            "1. Chromatin condensation: Diffuse interphase chromatin fibers supercoil tightly around histone octamers, shortening and thickening into distinct, microscopically visible double-stranded chromosomes. "
            "2. Centrosome migration: The two duplicated centrosomes radiate short astral microtubules (asters) and migrate toward opposite poles of the cell. "
            "3. Spindle apparatus assembly: Microtubules polymerize between the separating centrosomes, forming the meiotic bipolar spindle fibers. "
            "4. Nuclear envelope breakdown: The nucleolus disappears, and the nuclear envelope disintegrates into membrane vesicles, allowing cytoplasmic spindle microtubules to interact with chromosomal kinetochores."
        )
    }


def build_subskill_09(seed: int) -> Dict[str, Any]:
    """09_prophase_i_synapsis_and_bivalent_formation: Synaptonemal complex, bivalents / tetrads."""
    rng = random.Random(seed)
    svg = build_chromosome_structure_overview_svg(seed)

    return {
        "subskill_id": "09_prophase_i_synapsis_and_bivalent_formation",
        "title": "Synapsis Mechanism and Bivalent (Tetrad) Formation in Prophase I",
        "question_text": (
            "During Prophase I of meiosis, homologous chromosomes undergo the process of synapsis. "
            "Define 'synapsis', describe the proteinaceous structure that zippers homologous pairs together, "
            "and explain why a bivalent is also referred to as a 'tetrad'."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Synapsis", "Synaptonemal Complex", "Bivalent", "Tetrad (4 Chromatids)"]
        },
        "marking_schema": [
            {"points": 1, "description": "Synapsis definition: The intimate, point-for-point longitudinal pairing of homologous maternal and paternal chromosomes during Prophase I."},
            {"points": 1, "description": "Synaptonemal complex: A tripartite protein ladder-like scaffold that zips aligned homologous chromosomes together tightly."},
            {"points": 1, "description": "Tetrad terminology: Termed a bivalent because it contains 2 chromosomes; termed a tetrad because each chromosome is replicated, comprising 4 chromatids."}
        ],
        "hints": [
            {"tier": 1, "text": "Synapsis is the pairing up. Why 'bi' (two) and why 'tetra' (four)?"},
            {"tier": 2, "text": "Synapsis pairs homologous chromosomes via the synaptonemal complex. Bivalent = 2 chromosomes; Tetrad = 4 chromatids."},
            {"tier": 3, "text": "Define synapsis, cite the synaptonemal complex, and explain that a bivalent contains 2 homologous chromosomes while a tetrad contains 4 chromatids."}
        ],
        "correct_answer": (
            "Synapsis is the intimate physical alignment and lengthwise pairing of homologous maternal and paternal chromosomes during Prophase I of meiosis. "
            "This precise gene-for-gene alignment is stabilized by the synaptonemal complex, a proteinaceous scaffold resembling a zipper that tethers the non-sister chromatids together at an exact distance of ~100 nm. "
            "Nomenclature: The paired structure is called a bivalent because it consists of two homologous chromosomes. "
            "It is also termed a tetrad because each of the two homologous chromosomes consists of two sister chromatids, resulting in a total of four chromatids aligned side-by-side."
        )
    }


def build_subskill_10(seed: int) -> Dict[str, Any]:
    """10_prophase_i_chiasmata_and_crossing_over_mechanism: Physical breaking and swapping at chiasmata."""
    rng = random.Random(seed)
    svg = build_chromosome_structure_overview_svg(seed)

    return {
        "subskill_id": "10_prophase_i_chiasmata_and_crossing_over_mechanism",
        "title": "Chiasmata Formation and the Crossing Over Mechanism",
        "question_text": (
            "Following synapsis in Prophase I, non-sister chromatids form chiasmata. "
            "Describe the physical process of crossing over step-by-step, including the role of chiasmata, "
            "and explain why crossing over occurs between non-sister chromatids rather than between sister chromatids."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Crossing Over", "Non-Sister Chromatids", "Chiasma Point", "Endonuclease Cleavage"]
        },
        "marking_schema": [
            {"points": 1, "description": "Step 1: Non-sister chromatids of a bivalent overlap and touch, forming an X-shaped cross-over junction called a chiasma."},
            {"points": 1, "description": "Step 2: Endonuclease enzymes break DNA strands at corresponding identical loci, and ligases cross-rejoin reciprocal maternal and paternal segments."},
            {"points": 1, "description": "Non-sister distinction: Crossing over between sister chromatids would exchange 100% identical alleles, producing zero genetic variation; non-sister exchange swaps maternal and paternal alleles."}
        ],
        "hints": [
            {"tier": 1, "text": "What happens when non-sister chromatids cross over at an X-shaped spot? What if identical twins swapped identical shirts?"},
            {"tier": 2, "text": "Chiasma is the X-shaped crossover point where DNA breaks and swaps. Sister chromatids are identical, so swapping between them creates no new combinations."},
            {"tier": 3, "text": "Describe chiasma formation, enzymatic breakage/rejoining between non-sister chromatids, and explain that sister chromatid exchange yields zero allelic variation."}
        ],
        "correct_answer": (
            "1. Chiasma formation: During late Prophase I, homologous chromosomes begin to repel slightly but remain held together at points of contact called chiasmata (singular: chiasma), where non-sister chromatids overlap. "
            "2. Breakage and exchange: Recombination enzymes (endonucleases) introduce double-strand breaks at identical homologous loci on non-sister chromatids. "
            "3. Reciprocal rejoining: DNA ligases cross-connect the broken segments, resulting in an exact reciprocal exchange of genetic material between the maternal and paternal chromatids. "
            "Why non-sister chromatids: Sister chromatids are genetically identical duplicates formed in S-phase. Exchanging segments between sister chromatids would merely swap identical DNA sequences, creating zero new allelic combinations. "
            "Crossing over between non-sister chromatids swaps different maternal and paternal alleles, generating recombinant chromatids."
        )
    }


def build_subskill_11(seed: int) -> Dict[str, Any]:
    """11_crossing_over_genetic_variation_significance: Evolutionary significance of crossing over for natural selection."""
    rng = random.Random(seed)
    svg = build_chromosome_structure_overview_svg(seed)

    return {
        "subskill_id": "11_crossing_over_genetic_variation_significance",
        "title": "Evolutionary Significance of Crossing Over in Driving Genetic Diversity",
        "question_text": (
            "Crossing over generates novel combinations of maternal and paternal alleles on recombinant chromatids. "
            "Explain how crossing over disrupts parental genetic linkage groups, and evaluate why this intra-chromosomal recombination "
            "is essential for natural selection and species survival in changing environments."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Linkage Disruption", "Recombinant Alleles", "Phenotypic Diversity", "Natural Selection"]
        },
        "marking_schema": [
            {"points": 1, "description": "Linkage disruption: Genes located on the same chromosome (syntenic linkage groups) that would otherwise be inherited together are decoupled by crossing over."},
            {"points": 1, "description": "Mosaic recombinant chromatids: Generates unique mosaic chromosomes with new combinations of maternal and paternal alleles not found in either parent."},
            {"points": 1, "description": "Evolutionary advantage: Produces diverse phenotypes in offspring, ensuring that some individuals possess adaptive alleles to survive environmental pressures (diseases, droughts, climate shifts)."}
        ],
        "hints": [
            {"tier": 1, "text": "If two genes are on the same chromosome, crossing over can separate them. Why is genetic diversity good for a population?"},
            {"tier": 2, "text": "It breaks genetic linkage and creates new allele combinations. High diversity gives populations resilience against diseases and changing climates."},
            {"tier": 3, "text": "Explain disruption of linked genes on the same chromosome and describe how phenotypic variation provides raw material for natural selection."}
        ],
        "correct_answer": (
            "Disruption of genetic linkage: Genes located on the same chromosome are physically linked and would normally be transmitted as an inseparable unit into gametes. "
            "Crossing over breaks this parental linkage, separating linked alleles and producing recombinant chromatids carrying novel mixtures of maternal and paternal genes. "
            "Evolutionary significance: This intra-chromosomal recombination produces immense phenotypic diversity among progeny. "
            "In a changing or pathogen-rich environment, genetically homogenous clonal populations are vulnerable to catastrophic wipeout. "
            "High genetic variation ensures that at least some individuals possess novel allele combinations conferring physiological resistance (e.g. drought tolerance, disease immunity), allowing natural selection to preserve the species."
        )
    }


def build_subskill_12(seed: int) -> Dict[str, Any]:
    """12_metaphase_i_equatorial_alignment: Bivalents aligning along equatorial plate in double row."""
    rng = random.Random(seed)
    svg = build_metaphase_i_vs_metaphase_ii_svg(seed)

    return {
        "subskill_id": "12_metaphase_i_equatorial_alignment",
        "title": "Metaphase I: Homologous Chromosome Double-Row Equatorial Alignment",
        "question_text": (
            "During Metaphase I, bivalents arrange themselves along the cell equator. "
            "Describe the orientation and attachment of homologous chromosome pairs along the equatorial plate in Metaphase I, "
            "and contrast the arrangement of spindle fiber connections in Metaphase I with those in mitotic metaphase."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Double Row Alignment", "Bivalent Equator", "Spindle Fibers", "Kinetochore Attachment"]
        },
        "marking_schema": [
            {"points": 1, "description": "Double row arrangement: Homologous pairs line up on either side of the equatorial plate in a double row, not a single file line."},
            {"points": 1, "description": "Spindle attachment: Kinetochores of one chromosome face one pole; kinetochores of its homologue face the opposite pole (amphitelic bivalent attachment)."},
            {"points": 1, "description": "Mitotic contrast: In mitotic metaphase, individual chromosomes line up in a single file row, and each centromere connects to fibers from BOTH opposite poles."}
        ],
        "hints": [
            {"tier": 1, "text": "Do homologous pairs line up in a single line or side-by-side in a double line?"},
            {"tier": 2, "text": "They line up in a double row (homologous pairs side-by-side). Each chromosome connects to only ONE pole, unlike mitosis."},
            {"tier": 3, "text": "Explain the double-row alignment of bivalents across the equator and contrast single-pole chromosome spindle attachment with mitotic bi-polar centromere capture."}
        ],
        "correct_answer": (
            "Double-row alignment: In Metaphase I, homologous chromosome pairs (bivalents) align along the equatorial plate in a double row, with one homologue lying on one side of the equator and the other lying on the opposite side. "
            "Spindle attachment dynamics: Each individual chromosome within a bivalent attaches to spindle microtubules emanating from only ONE pole (monopolar orientation for each homologue). "
            "In sharp contrast to mitotic metaphase—where individual chromosomes line up in a single file row and each centromere is attached to microtubules from BOTH opposing poles—Metaphase I spindle attachments pull whole chromosomes toward opposite poles during subsequent anaphase."
        )
    }


# ---------------------------------------------------------------------------
# Campbell Curated Plate Subskills 13–25 ('meiosis_crossing_over')
# ---------------------------------------------------------------------------

def build_subskill_13(seed: int) -> Dict[str, Any]:
    """13_curated_plate_homologous_pair: Identification of homologous chromosome pair (bivalent)."""
    spec = build_curated_crossing_over_plate_spec(seed, "homologous_pair")
    target_pin = spec["target_pin"]

    return {
        "subskill_id": "13_curated_plate_homologous_pair",
        "title": "Plate Identification: Homologous Chromosome Pair (Bivalent)",
        "question_text": (
            f"Identify the cellular structure indicated by pin {target_pin} in the curated cytological plate of Prophase I, "
            "and state two defining morphological and genetic criteria that qualify these two chromosomes as a homologous pair."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": f"Identifies pin {target_pin} as a homologous chromosome pair / bivalent / tetrad."},
            {"points": 1, "description": "Morphological criterion: Identical chromosome length, shape, and centromere location."},
            {"points": 1, "description": "Genetic criterion: Carrying the same sequence of gene loci along their arms (one maternal, one paternal)."}
        ],
        "hints": [
            {"tier": 1, "text": f"Locate pin {target_pin} pointing to the paired maternal and paternal chromosomes during synapsis."},
            {"tier": 2, "text": "This structure is a homologous chromosome pair or bivalent."},
            {"tier": 3, "text": f"Name pin {target_pin} as a homologous chromosome pair (bivalent) and cite identical length and matching gene loci."}
        ],
        "correct_answer": (
            f"Pin {target_pin} indicates a Homologous Chromosome Pair (Bivalent / Tetrad). "
            "Defining criteria: "
            "(1) Morphological: The two chromosomes share the exact same overall length, arm proportions, and centromere positioning. "
            "(2) Genetic: They carry the identical linear sequence of gene loci controlling the same hereditary characteristics, with one inherited from the mother and one from the father."
        )
    }


def build_subskill_14(seed: int) -> Dict[str, Any]:
    """14_curated_plate_sister_chromatids: Identification of sister chromatids."""
    spec = build_curated_crossing_over_plate_spec(seed, "sister_chromatids")
    target_pin = spec["target_pin"]

    return {
        "subskill_id": "14_curated_plate_sister_chromatids",
        "title": "Plate Identification: Replicated Sister Chromatids",
        "question_text": (
            f"Identify the structure indicated by pin {target_pin} on the chromosome arm, "
            "and explain the origin and genetic degree of similarity between these two chromatid strands."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": f"Identifies pin {target_pin} as sister chromatids (or a single sister chromatid)."},
            {"points": 1, "description": "Origin: Formed during the S-phase of Interphase via semi-conservative DNA replication."},
            {"points": 1, "description": "Degree of similarity: 100% genetically identical copies carrying identical nucleotide sequences and alleles."}
        ],
        "hints": [
            {"tier": 1, "text": f"Pin {target_pin} points to the two parallel strands of a single replicated chromosome."},
            {"tier": 2, "text": "These are sister chromatids, which are 100% identical copies."},
            {"tier": 3, "text": f"Name pin {target_pin} as sister chromatids, produced by S-phase DNA replication, with identical genetic sequences."}
        ],
        "correct_answer": (
            f"Pin {target_pin} indicates Sister Chromatids. "
            "Origin and similarity: Sister chromatids are produced during the S-phase of pre-meiotic Interphase when a single DNA molecule replicates semi-conservatively. "
            "Barring rare replication errors, they are 100% genetically identical to each other, possessing identical nucleotide sequences, gene loci, and alleles, tethered together by a shared centromere."
        )
    }


def build_subskill_15(seed: int) -> Dict[str, Any]:
    """15_curated_plate_non_sister_chromatids: Identification of non-sister chromatids."""
    spec = build_curated_crossing_over_plate_spec(seed, "non_sister_chromatids")
    target_pin = spec["target_pin"]

    return {
        "subskill_id": "15_curated_plate_non_sister_chromatids",
        "title": "Plate Identification: Non-Sister Chromatids Participating in Synapsis",
        "question_text": (
            f"Identify the chromosomal strands designated by pin {target_pin}, "
            "and explain why physical crossing over between these specific strands results in genetic recombination."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": f"Identifies pin {target_pin} as non-sister chromatids."},
            {"points": 1, "description": "Structural origin: One chromatid belongs to the maternal homologue and the other belongs to the paternal homologue within the bivalent."},
            {"points": 1, "description": "Recombination cause: Because they carry different maternal and paternal alleles at corresponding loci, crossing over creates novel recombinant gene combinations."}
        ],
        "hints": [
            {"tier": 1, "text": f"Pin {target_pin} points to chromatids belonging to two DIFFERENT homologous chromosomes."},
            {"tier": 2, "text": "These are non-sister chromatids. They belong to opposite homologues (one maternal, one paternal)."},
            {"tier": 3, "text": f"Name pin {target_pin} as non-sister chromatids, and explain that swapping between them exchanges different parental alleles."}
        ],
        "correct_answer": (
            f"Pin {target_pin} indicates Non-Sister Chromatids. "
            "Genetic recombination: One chromatid originates from the maternal chromosome and the other originates from the paternal chromosome. "
            "Because maternal and paternal lineages contain contrasting alleles for the same gene loci, physical breakage and reciprocal exchange between non-sister chromatids swaps alleles, producing novel mosaic allele combinations (recombinant chromatids) that did not exist in either parent."
        )
    }


def build_subskill_16(seed: int) -> Dict[str, Any]:
    """16_curated_plate_chiasma_location: Identification of the chiasma."""
    spec = build_curated_crossing_over_plate_spec(seed, "chiasma")
    target_pin = spec["target_pin"]

    return {
        "subskill_id": "16_curated_plate_chiasma_location",
        "title": "Plate Identification: Chiasma Point of Crossover Exchange",
        "question_text": (
            f"Identify the X-shaped cytological junction indicated by pin {target_pin} on the bivalent, "
            "and explain the biochemical event occurring at this specific anatomical intersection."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": f"Identifies pin {target_pin} as a chiasma (plural: chiasmata)."},
            {"points": 1, "description": "Biochemical event: Non-sister chromatids break at identical points and cross-exchange reciprocal segments of DNA (crossing over)."},
            {"points": 1, "description": "Timing: Formed during late Prophase I of meiosis, remaining visible into Diakinesis and Metaphase I."}
        ],
        "hints": [
            {"tier": 1, "text": f"Pin {target_pin} points to the X-shaped cross where chromatids overlap and swap DNA."},
            {"tier": 2, "text": "This X-shaped crossing point is called a chiasma."},
            {"tier": 3, "text": f"Name pin {target_pin} as a chiasma, where non-sister chromatids break and exchange reciprocal DNA segments during crossing over in Prophase I."}
        ],
        "correct_answer": (
            f"Pin {target_pin} indicates a Chiasma (plural: chiasmata). "
            "Biochemical event: The chiasma is the physical X-shaped point of contact where non-sister chromatids overlap and undergo crossing over. "
            "At this site, endonuclease enzymes introduce double-strand DNA breaks, and ligases cross-rejoin the broken fragments, resulting in the reciprocal swapping of maternal and paternal chromosomal segments."
        )
    }


def build_subskill_17(seed: int) -> Dict[str, Any]:
    """17_curated_plate_centromere: Identification of the centromere."""
    spec = build_curated_crossing_over_plate_spec(seed, "centromere")
    target_pin = spec["target_pin"]

    return {
        "subskill_id": "17_curated_plate_centromere",
        "title": "Plate Identification: Centromere and Kinetochore Region",
        "question_text": (
            f"Identify the constricted region indicated by pin {target_pin} on the chromosome, "
            "and describe its physiological behavior during Anaphase I versus Anaphase II of meiosis."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": f"Identifies pin {target_pin} as the centromere (or primary constriction / kinetochore)."},
            {"points": 1, "description": "Anaphase I behavior: The centromere does NOT split; it remains intact, holding the two sister chromatids together as whole chromosomes move to poles."},
            {"points": 1, "description": "Anaphase II behavior: The centromere splits/divides enzymatically, allowing sister chromatids to separate into individual daughter chromosomes."}
        ],
        "hints": [
            {"tier": 1, "text": f"Pin {target_pin} points to the central button/constriction holding chromatids together."},
            {"tier": 2, "text": "This is the centromere. Remember: it stays whole in Anaphase I, but splits in Anaphase II."},
            {"tier": 3, "text": f"Name pin {target_pin} as the centromere. It does not divide in Anaphase I, but splits in Anaphase II."}
        ],
        "correct_answer": (
            f"Pin {target_pin} indicates the Centromere (primary constriction). "
            "Physiological behavior across meiotic divisions: "
            "In Anaphase I, the centromere remains completely intact and does not divide. As a result, whole double-stranded chromosomes (each consisting of two sister chromatids) are pulled toward opposite poles. "
            "In Anaphase II, the centromere splits enzymatically, allowing the sister chromatids to disjoin and migrate to opposite poles as individual, single-stranded daughter chromosomes."
        )
    }


def build_subskill_18(seed: int) -> Dict[str, Any]:
    """18_curated_plate_recombinant_chromatids: Identification of recombinant chromatids."""
    spec = build_curated_crossing_over_plate_spec(seed, "recombinant_chromatids")
    target_pin = spec["target_pin"]

    return {
        "subskill_id": "18_curated_plate_recombinant_chromatids",
        "title": "Plate Identification: Recombinant Chromatids (Mosaic DNA)",
        "question_text": (
            f"Identify the type of chromatid indicated by pin {target_pin} post-crossover, "
            "and explain why its genetic makeup differs from both original parental chromosomes."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": f"Identifies pin {target_pin} as a recombinant chromatid (crossover chromatid)."},
            {"points": 1, "description": "Composition: Formed by the physical splicing of maternal and paternal DNA fragments during crossing over."},
            {"points": 1, "description": "Novel genetic identity: Carries a mosaic combination of maternal and paternal alleles that was not present on either ancestral parental chromosome."}
        ],
        "hints": [
            {"tier": 1, "text": f"Pin {target_pin} points to the chromatid with swapped segments of different colors."},
            {"tier": 2, "text": "This is a recombinant chromatid. It has a combination of maternal and paternal DNA."},
            {"tier": 3, "text": f"Name pin {target_pin} as a recombinant chromatid, carrying a new mosaic mix of maternal and paternal alleles resulting from crossing over."}
        ],
        "correct_answer": (
            f"Pin {target_pin} indicates a Recombinant Chromatid. "
            "Genetic difference: This chromatid participated directly in crossing over at a chiasma. "
            "As a result of reciprocal segment exchange, it is composed of a mosaic spliced sequence containing both maternal and paternal DNA segments. "
            "It carries a brand new allelic combination (e.g. maternal allele A coupled with paternal allele b) that did not exist on either original parental chromosome."
        )
    }


def build_subskill_19(seed: int) -> Dict[str, Any]:
    """19_curated_plate_non_recombinant_chromatids: Identification of non-recombinant chromatids."""
    spec = build_curated_crossing_over_plate_spec(seed, "non_recombinant_chromatids")
    target_pin = spec["target_pin"]

    return {
        "subskill_id": "19_curated_plate_non_recombinant_chromatids",
        "title": "Plate Identification: Non-Recombinant (Parental) Chromatids",
        "question_text": (
            f"Identify the chromatid indicated by pin {target_pin} that lies on the outer margin of the bivalent, "
            "and contrast its genetic sequence with that of the inner recombinant chromatids."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": f"Identifies pin {target_pin} as a non-recombinant chromatid (parental chromatid)."},
            {"points": 1, "description": "Lack of crossover: Did not participate in crossing over at the chiasma point."},
            {"points": 1, "description": "Genetic contrast: Retains the original, unmodified parental sequence and linkage of alleles identical to the pre-meiotic parental chromosome."}
        ],
        "hints": [
            {"tier": 1, "text": f"Pin {target_pin} points to the outside chromatid that didn't swap any segments."},
            {"tier": 2, "text": "This is a non-recombinant (parental) chromatid. It keeps its original untouched genes."},
            {"tier": 3, "text": f"Name pin {target_pin} as a non-recombinant (parental) chromatid that retains the original unmodified parental allele combination."}
        ],
        "correct_answer": (
            f"Pin {target_pin} indicates a Non-Recombinant Chromatid (Parental Chromatid). "
            "Genetic contrast: Positioned on the outer flank of the bivalent, this chromatid did not participate in DNA strand exchange at the chiasma. "
            "Consequently, it preserves the original, unaltered parental linkage of alleles, exactly matching the nucleotide sequence of the original maternal or paternal chromosome entering meiosis."
        )
    }


def build_subskill_20(seed: int) -> Dict[str, Any]:
    """20_curated_plate_synapsis_timing: Timing of Prophase I based on bivalent pairing."""
    spec = build_curated_crossing_over_plate_spec(seed, "homologous_pair")

    return {
        "subskill_id": "20_curated_plate_synapsis_timing",
        "title": "Plate Analysis: Cytological Timing of Synapsis and Recombination",
        "question_text": (
            "Examine the arrangement of homologous chromosomes shown in the curated cytological plate. "
            "State the exact meiotic stage depicted, and provide two distinct cytological observations from the plate that substantiate your identification."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": "Stage: Prophase I of Meiosis (specifically pachytene/diplotene substage)."},
            {"points": 1, "description": "Observation 1: Homologous chromosomes are paired lengthwise into bivalents (synapsis)."},
            {"points": 1, "description": "Observation 2: Non-sister chromatids overlap and cross at visible chiasmata, with reciprocal genetic segment swapping."}
        ],
        "hints": [
            {"tier": 1, "text": "In which stage of meiosis do chromosomes pair up into bivalents and cross over?"},
            {"tier": 2, "text": "This is Prophase I. Evidence: homologous pairing (synapsis) and chiasma crossover formation."},
            {"tier": 3, "text": "State Prophase I of Meiosis, citing synapsis of homologous pairs and visible chiasmata crossing over."}
        ],
        "correct_answer": (
            "Meiotic stage: Prophase I of Meiosis. "
            "Substantiating observations: "
            "(1) Homologous maternal and paternal chromosomes are aligned in intimate physical pairing (synapsis), forming distinct 4-chromatid bivalents (tetrads). "
            "(2) Non-sister chromatids are actively crossing over at visible X-shaped chiasmata, an event that occurs exclusively during Prophase I and never in any other meiotic or mitotic phase."
        )
    }


def build_subskill_21(seed: int) -> Dict[str, Any]:
    """21_curated_plate_allele_swapping_allelic_recombination: Tracing alleles A/a and B/b across crossing over."""
    spec = build_curated_crossing_over_plate_spec(seed, "chiasma")

    return {
        "subskill_id": "21_curated_plate_allele_swapping_allelic_recombination",
        "title": "Plate Genetics: Allelic Recombination Tracing Across a Chiasma",
        "question_text": (
            "A homologous bivalent enters Prophase I with maternal chromatids carrying linked alleles A and B, "
            "and paternal chromatids carrying linked alleles a and b. "
            "Following a single crossover event at the chiasma between gene locus A and gene locus B, "
            "deduce the complete genotype of the four chromatids that will segregate into four separate gametes."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": "Non-recombinant parental chromatid 1: AB."},
            {"points": 1, "description": "Recombinant chromatid 2: Ab."},
            {"points": 1, "description": "Recombinant chromatid 3: aB, and Non-recombinant parental chromatid 4: ab."}
        ],
        "hints": [
            {"tier": 1, "text": "Two outer chromatids do not cross over (they stay AB and ab). The two inner chromatids swap their B and b alleles."},
            {"tier": 2, "text": "Parental: AB and ab. Recombinant: Ab and aB."},
            {"tier": 3, "text": "State the 4 gamete genotypes: AB (parental), Ab (recombinant), aB (recombinant), and ab (parental)."}
        ],
        "correct_answer": (
            "Following crossing over between loci A and B: "
            "1. Non-recombinant parental chromatid 1: AB (unmodified maternal) "
            "2. Recombinant chromatid 2: Ab (maternal A linked with paternal b) "
            "3. Recombinant chromatid 3: aB (paternal a linked with maternal B) "
            "4. Non-recombinant parental chromatid 4: ab (unmodified paternal). "
            "This produces four distinct gametic genotypes in a 1:1:1:1 ratio."
        )
    }


def build_subskill_22(seed: int) -> Dict[str, Any]:
    """22_curated_plate_frequency_of_crossover: Gene distance and crossover frequency."""
    spec = build_curated_crossing_over_plate_spec(seed, "recombinant_chromatids")
    map_dist_cm = 12 + (seed % 10)

    return {
        "subskill_id": "22_curated_plate_frequency_of_crossover",
        "title": "Plate Recombination: Genetic Map Distance and Recombination Frequency",
        "question_text": (
            f"Two gene loci on a chromosome exhibit a recombination frequency of {map_dist_cm}%. "
            "Explain the mathematical relationship between the physical distance separating two gene loci on a chromosome "
            "and the likelihood of a chiasma forming between them during Prophase I, defining the unit of genetic map distance."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": "Direct proportional relationship: The greater the physical distance between two gene loci, the higher the probability of a chiasma forming between them."},
            {"points": 1, "description": "Genetic map unit: One centimorgan (cM) or map unit equals a 1% frequency of recombinant offspring resulting from crossing over."},
            {"points": 1, "description": f"Application: A {map_dist_cm}% recombination frequency corresponds to a genetic map distance of {map_dist_cm} centimorgans (cM)."}
        ],
        "hints": [
            {"tier": 1, "text": "Are genes that are far apart more likely to have a crossover between them than genes that are right next to each other?"},
            {"tier": 2, "text": "The further apart two genes are, the more room there is for a chiasma to form. 1% recombination = 1 centimorgan (cM)."},
            {"tier": 3, "text": f"State direct proportionality between distance and crossover probability, define centimorgan (1% = 1 cM), and state {map_dist_cm} cM."}
        ],
        "correct_answer": (
            "Proportional relationship: The probability of crossing over occurring between two linked genes is directly proportional to the physical distance separating them along the chromosome arm. "
            "Loci that are situated far apart provide a greater expanse of DNA where random endonuclease breaks and chiasmata can occur, whereas closely adjacent loci rarely recombine. "
            f"Map unit: Recombination frequency is measured in centimorgans (cM) or map units, where 1% recombination frequency equals 1 cM. "
            f"Therefore, a {map_dist_cm}% recombination frequency indicates that the two gene loci are located {map_dist_cm} cM apart on that chromosome."
        )
    }


def build_subskill_23(seed: int) -> Dict[str, Any]:
    """23_curated_plate_distinguishing_homologous_vs_sister: Comparative cytological contrast."""
    spec = build_curated_crossing_over_plate_spec(seed, "sister_chromatids")

    return {
        "subskill_id": "23_curated_plate_distinguishing_homologous_vs_sister",
        "title": "Plate Cytology: Contrasting Homologous Chromosomes vs Sister Chromatids",
        "question_text": (
            "Using the curated cytological plate, contrast 'homologous chromosomes' with 'sister chromatids' across three distinct parameters: "
            "cellular origin, genetic identity of alleles, and timing of separation during meiosis."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": "Origin: Homologues are biparental (one maternal, one paternal); sister chromatids are synthesized in S-phase from a single template DNA molecule."},
            {"points": 1, "description": "Genetic identity: Homologues carry the same gene loci but can carry different alleles; sister chromatids possess 100% identical alleles."},
            {"points": 1, "description": "Separation timing: Homologous chromosomes separate during Anaphase I; sister chromatids separate during Anaphase II."}
        ],
        "hints": [
            {"tier": 1, "text": "Compare where they came from (parents vs DNA replication), how identical they are, and when they pull apart (Anaphase I vs II)."},
            {"tier": 2, "text": "Homologues: 1 maternal + 1 paternal, different alleles possible, separate in Anaphase I. Sister chromatids: from S-phase, identical alleles, separate in Anaphase II."},
            {"tier": 3, "text": "Contrast biparental vs S-phase origin, shared loci with different alleles vs identical sequences, and Anaphase I vs Anaphase II segregation."}
        ],
        "correct_answer": (
            "1. Origin: Homologous chromosomes have a biparental origin (one inherited from the maternal gamete and one from the paternal gamete). Sister chromatids originate from the semi-conservative replication of a single chromosome during pre-meiotic S-phase. "
            "2. Genetic identity: Homologues carry the identical linear order of gene loci, but often contain different alleles for those genes. Sister chromatids possess identical nucleotide sequences and identical alleles at every locus. "
            "3. Timing of separation: Homologous chromosomes segregate during Anaphase I of Meiosis. Sister chromatids remain bound at the centromere through Meiosis I and only separate during Anaphase II."
        )
    }


def build_subskill_24(seed: int) -> Dict[str, Any]:
    """24_curated_plate_chiasmata_number_variation: Multiple chiasmata on long chromosomes."""
    spec = build_curated_crossing_over_plate_spec(seed, "chiasma")
    chiasma_count = 2 + (seed % 3)

    return {
        "subskill_id": "24_curated_plate_chiasmata_number_variation",
        "title": "Plate Dynamics: Multiple Chiasmata Formation on Extended Chromosomes",
        "question_text": (
            f"A long human autosome (such as chromosome 1) displays {chiasma_count} distinct chiasmata along its arms during Prophase I. "
            "Explain why longer chromosomes form a greater number of chiasmata than shorter chromosomes, "
            "and describe how multiple crossover events compound the degree of genetic variation produced in gametes."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": "Length correlation: Longer chromosomes contain greater physical base-pair lengths of DNA, providing more surface area for synapsis and endonuclease cleavage."},
            {"points": 1, "description": "Multiple crossovers: Multiple chiasmata allow double or triple cross-exchanges along different regions of the same chromatid arm."},
            {"points": 1, "description": "Compounded diversity: Produces complex mosaic chromatids with reshuffled linkages across multiple loci, exponentially increasing unique gametic genotypes."}
        ],
        "hints": [
            {"tier": 1, "text": "A long rope has more space to tie knots than a short piece of string."},
            {"tier": 2, "text": "Longer chromosomes have more DNA base pairs, allowing multiple chiasmata to form. Each extra crossover reshuffles more genes."},
            {"tier": 3, "text": "Explain physical DNA length providing more crossover opportunities and multiple chiasmata compounding allele recombination exponentially."}
        ],
        "correct_answer": (
            "Length correlation: Extended autosomes (e.g. chromosome 1, containing ~249 million base pairs) possess immense physical lengths of chromatin compared to small autosomes (e.g. chromosome 21, ~47 million base pairs). "
            "This extensive length provides a vastly larger spatial template for multiple synaptonemal complexes and endonuclease cleavage complexes to assemble, yielding multiple chiasmata per bivalent. "
            "Compounded genetic diversity: When multiple crossovers occur along a single bivalent, different non-sister chromatid strands can exchange DNA at different points. "
            "This creates intricate mosaic chromatids that reshuffle multiple linked gene loci simultaneously, multiplying the number of distinct gametic genotypes exponentially."
        )
    }


def build_subskill_25(seed: int) -> Dict[str, Any]:
    """25_curated_plate_recombination_gamete_outcome: 4 chromatids unravelling into 4 distinct gametes."""
    spec = build_curated_crossing_over_plate_spec(seed, "recombinant_chromatids")

    return {
        "subskill_id": "25_curated_plate_recombination_gamete_outcome",
        "title": "Plate Synthesis: Segregation of Bivalent Chromatids into Four Haploid Gametes",
        "question_text": (
            "Trace the developmental fate of the four individual chromatids forming the Prophase I bivalent shown in the plate. "
            "Explain how the two successive meiotic divisions parcel these four chromatids into four distinct haploid gametes, "
            "and state the proportion of recombinant versus parental gametes produced from a single crossover event."
        ),
        "diagram_spec": spec,
        "marking_schema": [
            {"points": 1, "description": "Meiosis I segregation: Homologous chromosomes separate into two daughter cells, each containing two chromatids."},
            {"points": 1, "description": "Meiosis II segregation: Centromeres split, separating sister chromatids into four separate haploid gamete nuclei."},
            {"points": 1, "description": "Gamete proportion: Produces 50% parental (non-recombinant) gametes and 50% recombinant gametes (2 parental : 2 recombinant)."}
        ],
        "hints": [
            {"tier": 1, "text": "Follow the 4 strands from the bivalent through the 2 divisions into 4 sperm or egg cells."},
            {"tier": 2, "text": "Meiosis I separates the 2 chromosomes. Meiosis II separates the chromatids into 4 gametes. Two are parental and two are recombinant (50:50)."},
            {"tier": 3, "text": "Trace Meiosis I homologue separation, Meiosis II chromatid separation, and state the 50% parental : 50% recombinant gametic outcome."}
        ],
        "correct_answer": (
            "Meiotic segregation sequence: "
            "1. In Anaphase I, the homologous chromosomes disjoin and move to opposite poles, distributing two chromatids into each of the two haploid intermediate daughter cells. "
            "2. In Anaphase II, centromeres divide and the sister chromatids separate into four distinct single-stranded chromosomes, each enclosed within its own haploid gamete nucleus during Telophase II cytokinesis. "
            "Gamete proportions: A single crossover event involves only two of the four chromatids (the inner non-sister chromatids). "
            "Consequently, the four resulting gametes consist of 2 non-recombinant parental gametes (50%) and 2 recombinant gametes (50%), yielding a 1:1 parental to recombinant ratio."
        )
    }

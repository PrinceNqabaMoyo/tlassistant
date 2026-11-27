"""Grade 12 Life Sciences: Meiosis - Subskills 26 to 50.

Grounding:
- curriculum_docs_auto/LifeSciences_Gr12/Term 1/03. Meiosis.md (62 KB)
- Meiosis I and II mechanics (Anaphase I, Telophase I, Interkinesis, Meiosis II stages)
- Quantitative ploidy and DNA mass tracking (2n -> n, 4C -> 2C -> 1C)
- Chromosomal non-disjunction in Anaphase I vs II and gamete ploidies
- Down syndrome (Trisomy 21), karyotype reading (autosomes vs gonosomes XX/XY)
- Mitosis vs Meiosis comprehensive comparison and gametogenesis (spermatogenesis vs oogenesis)
"""

from __future__ import annotations

import random
from typing import Any, Dict

from app.utils.life_sciences.ls12_meiosis_common import (
    build_anaphase_i_vs_anaphase_ii_svg,
    build_chromosome_structure_overview_svg,
    build_diploid_vs_haploid_schematic_svg,
    build_human_karyotype_down_syndrome_svg,
    build_metaphase_i_vs_metaphase_ii_svg,
    build_non_disjunction_meiosis_i_vs_ii_svg,
)


def build_subskill_26(seed: int) -> Dict[str, Any]:
    """26_anaphase_i_homologous_segregation: Separation of homologous pairs with intact centromeres."""
    rng = random.Random(seed)
    svg = build_anaphase_i_vs_anaphase_ii_svg(seed)

    return {
        "subskill_id": "26_anaphase_i_homologous_segregation",
        "title": "Anaphase I Mechanics: Homologous Chromosome Segregation",
        "question_text": (
            "During Anaphase I of meiosis, the meiotic spindle fibers shorten and contract. "
            "Describe the movement of chromosomes during Anaphase I, explain the status of the centromeres, "
            "and explain why the daughter nuclei formed at the end of Meiosis I are haploid (n) rather than diploid."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Homologous Segregation", "Intact Centromeres", "Double-Stranded", "Reduction to Haploid"]
        },
        "marking_schema": [
            {"points": 1, "description": "Chromosome movement: Spindle fibers pull whole homologous chromosomes of each bivalent to opposite poles of the cell."},
            {"points": 1, "description": "Centromere status: Centromeres DO NOT split; they remain intact holding the two sister chromatids together."},
            {"points": 1, "description": "Haploid explanation: Each pole receives only ONE chromosome from each homologous pair (23 chromosomes in humans), halving the ploidy from 2n to n."}
        ],
        "hints": [
            {"tier": 1, "text": "Do centromeres split in Anaphase I? What moves to each pole?"},
            {"tier": 2, "text": "Whole chromosomes (with 2 chromatids) move to poles because centromeres stay whole. Each pole gets only one chromosome from each pair."},
            {"tier": 3, "text": "State that whole double-stranded chromosomes segregate with centromeres intact, delivering one homologue per pair to each pole, reducing ploidy to n."}
        ],
        "correct_answer": (
            "Chromosome movement: Kinetochore spindle microtubules shorten, pulling whole homologous chromosomes of each bivalent apart toward opposite cellular poles. "
            "Centromere status: The centromeres do NOT split or divide; they remain completely intact, holding both sister chromatids together as double-stranded chromosomes throughout their migration. "
            "Haploid outcome: Because one member of each homologous pair moves to one pole and the other member moves to the opposite pole, each resulting daughter nucleus receives only one set of chromosomes (n = 23 in humans). "
            "Although each chromosome is double-stranded, the homologous pairs have been separated, rendering the intermediate cells genetically haploid."
        )
    }


def build_subskill_27(seed: int) -> Dict[str, Any]:
    """27_telophase_i_and_cytokinesis: Telophase I events and cytokinesis dividing into two haploid cells."""
    rng = random.Random(seed)
    svg = build_metaphase_i_vs_metaphase_ii_svg(seed)

    return {
        "subskill_id": "27_telophase_i_and_cytokinesis",
        "title": "Telophase I and Cytokinesis: Formation of Two Haploid Cells",
        "question_text": (
            "Telophase I concludes the first meiotic division. "
            "Outline the events of Telophase I regarding the spindle apparatus, nuclear envelope, and chromatin, "
            "and describe how cytokinesis divides the cytoplasm in animal cells versus plant cells."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Telophase I", "Cytokinesis", "Cleavage Furrow", "Cell Plate"]
        },
        "marking_schema": [
            {"points": 1, "description": "Telophase I events: Chromosomes decondense partially at poles, spindle fibers disintegrate, and nuclear envelopes and nucleoli reform around each haploid set."},
            {"points": 1, "description": "Animal cytokinesis: Microfilament actin ring constricts the plasma membrane inward, forming a cleavage furrow that pinches the cell into two."},
            {"points": 1, "description": "Plant cytokinesis: Golgi vesicles fuse along the equatorial plane to construct a rigid cellulose cell plate that matures into a new cell wall."}
        ],
        "hints": [
            {"tier": 1, "text": "What happens when nuclear envelopes reform? How does an animal cell pinch in half vs a plant building a wall?"},
            {"tier": 2, "text": "Nuclear membranes reform around haploid sets. Animal cells pinch via a cleavage furrow; plant cells build a cell plate."},
            {"tier": 3, "text": "Detail nuclear reformation and chromosome decondensation, and contrast animal cleavage furrow with plant cell plate synthesis."}
        ],
        "correct_answer": (
            "Telophase I events: A haploid set of double-stranded chromosomes arrives at each pole. The spindle fibers disassemble and break down, "
            "the chromatin threads uncoil partially, and new nuclear membranes and nucleoli assemble around each group of chromosomes, forming two haploid nuclei. "
            "Cytokinesis: "
            "- Animal cells: A contractile ring of actin and myosin microfilaments tightens beneath the plasma membrane, forming a cleavage furrow that deepens until the parent cell pinches into two distinct haploid daughter cells. "
            "- Plant cells: The rigid cell wall prevents furrowing; instead, membrane-bound Golgi vesicles align along the equatorial phragmoplast, fusing to form a cell plate that expands outward and synthesizes cellulose to form a new cell wall."
        )
    }


def build_subskill_28(seed: int) -> Dict[str, Any]:
    """28_interkinesis_absence_of_dna_replication: The resting phase between Meiosis I and II."""
    rng = random.Random(seed)
    svg = build_chromosome_structure_overview_svg(seed)

    return {
        "subskill_id": "28_interkinesis_absence_of_dna_replication",
        "title": "Interkinesis: The Interphase-like Period Without DNA Replication",
        "question_text": (
            "Between Telophase I and Prophase II, cells enter a brief transitional resting phase known as interkinesis. "
            "Explain the biochemical state of the cell during interkinesis, and explain why DNA replication (S-phase) "
            "must be completely bypassed prior to Meiosis II."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Interkinesis", "No S-Phase", "No DNA Replication", "Haploid Preservation"]
        },
        "marking_schema": [
            {"points": 1, "description": "Biochemical state: Brief transitional resting stage where proteins and centrosomes replicate, but nuclear chromatin does not undergo replication."},
            {"points": 1, "description": "Bypass reason: Chromosomes entering Meiosis II are already double-stranded (each consisting of two sister chromatids synthesized prior to Meiosis I)."},
            {"points": 1, "description": "Consequence if replicated: Replicating DNA again would double the chromosome mass, defeating the purpose of meiosis and producing diploid rather than haploid gametes."}
        ],
        "hints": [
            {"tier": 1, "text": "Are chromosomes already double-stranded entering Meiosis II? What would happen if you copied them again?"},
            {"tier": 2, "text": "Chromosomes are already replicated (2 chromatids). If DNA replicated again, gametes would end up diploid instead of haploid."},
            {"tier": 3, "text": "Explain that chromosomes are already composed of two chromatids, so an S-phase would double DNA content and prevent haploid gamete formation."}
        ],
        "correct_answer": (
            "Biochemical state: Interkinesis is an abbreviated resting or interphase-like stage between the two meiotic divisions. "
            "During this period, cell metabolism continues, centrosomes duplicate, and the nuclear envelope may temporarily dissolve, but there is no S-phase. "
            "Why replication is bypassed: Chromosomes exiting Meiosis I are already double-stranded, each containing two sister chromatids joined at a centromere. "
            "If DNA replication were to occur during interkinesis, each chromosome would duplicate into four chromatids, doubling the DNA mass. "
            "Bypassing replication ensures that when sister chromatids separate in Meiosis II, the resulting four gametes each receive a single-stranded haploid (n) complement of DNA."
        )
    }


def build_subskill_29(seed: int) -> Dict[str, Any]:
    """29_prophase_ii_spindle_orthogonal_orientation: Prophase II mechanics and orthogonal spindle orientation."""
    rng = random.Random(seed)
    svg = build_metaphase_i_vs_metaphase_ii_svg(seed)

    return {
        "subskill_id": "29_prophase_ii_spindle_orthogonal_orientation",
        "title": "Prophase II Dynamics: Orthogonal Spindle Orientation in Haploid Cells",
        "question_text": (
            "Prophase II initiates the second meiotic division in both haploid daughter cells simultaneously. "
            "Describe the cellular events of Prophase II regarding chromatin condensation, the nuclear envelope, "
            "and the spatial orientation of the newly assembled Meiosis II spindle apparatus relative to the original Meiosis I spindle."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Prophase II", "Haploid Cell", "Right Angles (90°)", "Spindle Formation"]
        },
        "marking_schema": [
            {"points": 1, "description": "Chromatin & envelope: Chromosomes condense, shorten, and thicken again; the nuclear envelope breaks down into vesicles and nucleoli disappear."},
            {"points": 1, "description": "Orthogonal orientation: The newly formed spindle apparatus in each cell establishes its axis at right angles (90° / orthogonal) to the axis of the Meiosis I spindle."},
            {"points": 1, "description": "Chromosome status: Each cell contains haploid (n) double-stranded chromosomes; no synapsis and zero crossing over occurs in Prophase II."}
        ],
        "hints": [
            {"tier": 1, "text": "At what angle does the new spindle form compared to the first division? Does crossing over happen in Prophase II?"},
            {"tier": 2, "text": "The spindle forms at right angles (90 degrees) to the Meiosis I spindle. Chromosomes condense, but there is NO crossing over."},
            {"tier": 3, "text": "Detail chromatin re-condensation, nuclear breakdown, orthogonal (90°) spindle orientation, and absence of synapsis or crossing over."}
        ],
        "correct_answer": (
            "Cellular events of Prophase II: "
            "1. Chromatin re-condensation: The double-stranded chromosomes in both haploid cells shorten, coil, and condense back into distinct, visible structures. "
            "2. Nuclear breakdown: The nuclear envelope disintegrates, nucleoli disperse, and the nucleoplasm merges with the cytoplasm. "
            "3. Orthogonal spindle axis: Centrosomes migrate to opposite poles, polymerizing new spindle microtubules whose axis of division is oriented at right angles (90° / orthogonally) to the spindle plane used in Meiosis I. "
            "4. Zero synapsis: Because homologous partners were already separated into different cells during Meiosis I, there are no homologous pairs present, so synapsis and crossing over cannot occur."
        )
    }


def build_subskill_30(seed: int) -> Dict[str, Any]:
    """30_metaphase_ii_single_file_alignment: Individual double-stranded chromosomes in single file row."""
    rng = random.Random(seed)
    svg = build_metaphase_i_vs_metaphase_ii_svg(seed)

    return {
        "subskill_id": "30_metaphase_ii_single_file_alignment",
        "title": "Metaphase II: Single-File Equatorial Chromosome Alignment",
        "question_text": (
            "During Metaphase II, chromosomes arrange themselves at the equator of each haploid cell. "
            "Describe the precise arrangement of chromosomes on the equatorial plate during Metaphase II, "
            "and explain how the random orientation of non-identical sister chromatids generates additional genetic variation."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Single File Row", "Equatorial Plate", "Random Orientation", "Sister Chromatids"]
        },
        "marking_schema": [
            {"points": 1, "description": "Single-file alignment: Individual double-stranded chromosomes line up in a single file row along the equatorial plate (one chromosome behind the other)."},
            {"points": 1, "description": "Bipolar kinetochore capture: Centromeres lie directly on the equator; kinetochores on opposite sides connect to spindle fibers from opposite poles."},
            {"points": 1, "description": "Variation source: Because crossing over made sister chromatids non-identical, their random orientation toward either pole determines which recombinant alleles segregate into which gamete."}
        ],
        "hints": [
            {"tier": 1, "text": "Are they in a double line or single line? Are sister chromatids still identical after crossing over?"},
            {"tier": 2, "text": "They line up in a single file row directly on the equator. Because crossing over made sister chromatids different, their random orientation adds variation."},
            {"tier": 3, "text": "Explain single-file alignment directly on the equator and describe how random orientation of recombinant sister chromatids creates new allele assortments."}
        ],
        "correct_answer": (
            "Arrangement: In Metaphase II, individual double-stranded chromosomes line up directly along the equatorial plate in a single file row, rather than in paired double rows. "
            "Spindle fiber attachment: The centromere of each chromosome is positioned directly on the equator line, with its two opposing kinetochores anchored to spindle fibers extending to opposite poles (bipolar amphitelic attachment). "
            "Source of variation: Prior crossing over in Prophase I transformed sister chromatids into non-identical mosaic structures. "
            "During Metaphase II, each chromosome rotates randomly, so that the recombinant chromatid can face either the north or south pole at random. "
            "This random orientation determines which daughter nucleus receives which recombinant allele combination, providing a second source of meiotic genetic variation."
        )
    }


def build_subskill_31(seed: int) -> Dict[str, Any]:
    """31_anaphase_ii_centromere_cleavage: Enzymatic centromere cleavage and chromatid separation."""
    rng = random.Random(seed)
    svg = build_anaphase_i_vs_anaphase_ii_svg(seed)

    return {
        "subskill_id": "31_anaphase_ii_centromere_cleavage",
        "title": "Anaphase II Mechanics: Centromere Cleavage and Sister Chromatid Disjunction",
        "question_text": (
            "Anaphase II is triggered by enzymatic cleavage at the centromeric region. "
            "Describe the enzymatic and physical events occurring at the centromere during Anaphase II, "
            "and explain how the separated sister chromatids are designated once they begin moving toward opposite poles."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Centromere Cleavage", "Sister Chromatid Separation", "Daughter Chromosomes", "Spindle Shortening"]
        },
        "marking_schema": [
            {"points": 1, "description": "Centromere cleavage: Separase enzymes degrade cohesin protein rings holding centromeres together, splitting each centromere into two."},
            {"points": 1, "description": "Disjunction: Sister chromatids separate and are pulled toward opposite poles by depolymerizing kinetochore spindle fibers, assuming a V-shape."},
            {"points": 1, "description": "Nomenclature shift: Once separated, each former sister chromatid is formally designated as an independent, single-stranded daughter chromosome."}
        ],
        "hints": [
            {"tier": 1, "text": "What enzyme cuts the centromere? What do you call a chromatid after it separates and has its own centromere?"},
            {"tier": 2, "text": "Centromeres split. The separated chromatids are now called daughter chromosomes and are pulled to opposite poles."},
            {"tier": 3, "text": "Explain cohesin cleavage splitting centromeres, spindle microtubule shortening, and state that separated chromatids become daughter chromosomes."}
        ],
        "correct_answer": (
            "Centromere cleavage: Anaphase II begins when the protease enzyme separase cleaves the remaining cohesin protein complexes holding the centromeric heterochromatin together, splitting the centromere into two distinct functional centromeres. "
            "Physical disjunction: Kinetochore microtubules depolymerize at their plus ends, pulling the separated chromatids centromere-first toward opposite cellular poles, causing their arms to trail behind in characteristic V-shaped configurations. "
            "Nomenclature shift: As soon as the sister chromatids disjoin and possess independent centromeres, they are no longer chromatids; they are officially designated as single-stranded daughter chromosomes."
        )
    }


def build_subskill_32(seed: int) -> Dict[str, Any]:
    """32_telophase_ii_and_four_gametes_formation: Telophase II and cytokinesis producing four unique haploid gametes."""
    rng = random.Random(seed)
    svg = build_diploid_vs_haploid_schematic_svg(seed)

    return {
        "subskill_id": "32_telophase_ii_and_four_gametes_formation",
        "title": "Telophase II and Cytokinesis: Generation of Four Recombinant Gametes",
        "question_text": (
            "Telophase II and cytokinesis mark the final resolution of meiosis. "
            "Summarize the cellular transformations that occur during Telophase II across the two dividing cells, "
            "and describe the ploidy, chromosome morphology, and genetic identity of the four resulting gamete cells."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Telophase II", "Four Haploid Cells", "Single-Stranded", "Genetically Unique"]
        },
        "marking_schema": [
            {"points": 1, "description": "Telophase II events: Daughter chromosomes arrive at poles, uncoil into diffuse chromatin, spindle disappears, and four nuclear envelopes and nucleoli assemble."},
            {"points": 1, "description": "Cytokinesis: Cytoplasm in both cells divides simultaneously via cleavage furrows / cell plates, yielding four distinct daughter cells."},
            {"points": 1, "description": "Cellular characteristics: All four cells are haploid (n = 23 in humans), contain single-stranded chromosomes, and are 100% genetically non-identical."}
        ],
        "hints": [
            {"tier": 1, "text": "How many cells are formed at the end of meiosis? Are they identical or different? Are they diploid or haploid?"},
            {"tier": 2, "text": "Four haploid (n) cells are produced. They have single-stranded chromosomes and are all genetically unique."},
            {"tier": 3, "text": "Detail nuclear reformation around four poles, cytokinesis yielding 4 cells, and state haploid ploidy with single-stranded, genetically diverse chromosomes."}
        ],
        "correct_answer": (
            "Telophase II events: The single-stranded daughter chromosomes arrive at the four respective poles. "
            "The spindle fibers completely disassemble, the chromosomes decondense and uncoil back into fine chromatin networks, and four new nuclear envelopes and nucleoli form around each haploid set. "
            "Cytokinesis: Simultaneous cytoplasmic division (cleavage furrowing in animal cells or cell plate synthesis in plant cells) partitions the two parent cells into four independent daughter cells. "
            "Gamete characteristics: "
            "(1) Ploidy: All four gametes are haploid (n = 23 chromosomes in humans). "
            "(2) Morphology: Chromosomes are single-stranded (unreplicated). "
            "(3) Genetic identity: All four gametes are genetically non-identical to one another and non-identical to the parent cell, due to crossing over in Prophase I and independent assortment in Metaphase I and II."
        )
    }


def build_subskill_33(seed: int) -> Dict[str, Any]:
    """33_comparison_metaphase_i_vs_metaphase_ii: Diagnostic comparison of Metaphase I vs Metaphase II."""
    rng = random.Random(seed)
    svg = build_metaphase_i_vs_metaphase_ii_svg(seed)

    return {
        "subskill_id": "33_comparison_metaphase_i_vs_metaphase_ii",
        "title": "Comparative Cytology: Metaphase I vs Metaphase II Diagnosis",
        "question_text": (
            "Differentiating between Metaphase I and Metaphase II is a frequent examination challenge. "
            "Construct a comparative analysis contrasting Metaphase I and Metaphase II across three visual parameters: "
            "chromosome arrangement at the equator (single vs double row), chromosome structure (bivalents vs individual chromosomes), "
            "and ploidy state of the cell."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Metaphase I", "Metaphase II", "Double Row vs Single Row", "Bivalents vs Individual"]
        },
        "marking_schema": [
            {"points": 1, "description": "Equatorial arrangement: Metaphase I displays homologous chromosomes lined up in a double row; Metaphase II displays chromosomes in a single file row."},
            {"points": 1, "description": "Chromosome structure: Metaphase I features bivalents / tetrads (pairs of double-stranded chromosomes); Metaphase II features individual double-stranded chromosomes."},
            {"points": 1, "description": "Ploidy state: Cell in Metaphase I is diploid (2n = 46); cells in Metaphase II are haploid (n = 23)."}
        ],
        "hints": [
            {"tier": 1, "text": "Look at the rows: double row = Metaphase I; single file = Metaphase II."},
            {"tier": 2, "text": "Metaphase I has pairs of chromosomes (bivalents in double row, diploid). Metaphase II has single chromosomes in a line (haploid)."},
            {"tier": 3, "text": "Contrast double-row bivalent arrangement (2n) in Metaphase I with single-row individual chromosome alignment (n) in Metaphase II."}
        ],
        "correct_answer": (
            "1. Equatorial arrangement: In Metaphase I, homologous chromosome pairs arrange themselves along the equator in a double row (one homologue on either side of the plate). In Metaphase II, individual chromosomes arrange themselves in a single file row directly on the equatorial line. "
            "2. Chromosome structure: Metaphase I features bivalents (four chromatids paired together, often with visible chiasmata). Metaphase II features solitary double-stranded chromosomes (each consisting of two non-identical sister chromatids). "
            "3. Cellular ploidy: A cell in Metaphase I is diploid (2n), containing all homologous pairs. A cell in Metaphase II is haploid (n), containing only half the original chromosome number."
        )
    }


def build_subskill_34(seed: int) -> Dict[str, Any]:
    """34_comparison_anaphase_i_vs_anaphase_ii: Diagnostic comparison of Anaphase I vs Anaphase II."""
    rng = random.Random(seed)
    svg = build_anaphase_i_vs_anaphase_ii_svg(seed)

    return {
        "subskill_id": "34_comparison_anaphase_i_vs_anaphase_ii",
        "title": "Comparative Cytology: Anaphase I vs Anaphase II Disjunction",
        "question_text": (
            "Examine the cytological differences between Anaphase I and Anaphase II. "
            "Contrast the exact chromosomal structures that disjoin and move toward opposite poles in Anaphase I versus Anaphase II, "
            "explaining the crucial difference in centromere behavior between these two stages."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Anaphase I Disjunction", "Anaphase II Disjunction", "Centromere Behavior", "Chromosomes vs Chromatids"]
        },
        "marking_schema": [
            {"points": 1, "description": "Anaphase I segregating structures: Whole double-stranded homologous chromosomes separate and move toward opposite poles."},
            {"points": 1, "description": "Anaphase II segregating structures: Sister chromatids separate and move toward opposite poles as single-stranded daughter chromosomes."},
            {"points": 1, "description": "Centromere behavior: Centromeres remain intact without splitting in Anaphase I, whereas centromeres split / divide enzymatically in Anaphase II."}
        ],
        "hints": [
            {"tier": 1, "text": "In Anaphase I, whole X-shaped chromosomes move. In Anaphase II, V-shaped single chromatids move."},
            {"tier": 2, "text": "Centromeres stay whole in Anaphase I, pulling homologous chromosomes apart. Centromeres split in Anaphase II, pulling sister chromatids apart."},
            {"tier": 3, "text": "Contrast whole double-stranded chromosome separation with intact centromeres (Anaphase I) against split centromeres separating sister chromatids (Anaphase II)."}
        ],
        "correct_answer": (
            "Segregating structures: "
            "- Anaphase I: Homologous chromosome pairs disjoin, and whole double-stranded chromosomes (each consisting of two sister chromatids) move toward opposite poles. "
            "- Anaphase II: Sister chromatids disjoin, and single-stranded daughter chromosomes move toward opposite poles. "
            "Centromere behavior: "
            "In Anaphase I, the centromere does NOT split; it remains undivided, keeping the sister chromatids bound together. "
            "In Anaphase II, the centromere divides enzymatically (cleavage of cohesin rings), freeing the sister chromatids to migrate independently as individual chromosomes."
        )
    }


def build_subskill_35(seed: int) -> Dict[str, Any]:
    """35_chromosome_number_vs_dna_mass_tracking: Quantitative tracking of chromosome number (2n/n) vs DNA mass (4C/2C/1C)."""
    rng = random.Random(seed)
    svg = build_diploid_vs_haploid_schematic_svg(seed)
    base_dna_pg = 6.0 + ((seed % 5) * 0.4)

    return {
        "subskill_id": "35_chromosome_number_vs_dna_mass_tracking",
        "title": "Quantitative Meiotic Accounting: Chromosome Count vs DNA Mass (C-Value)",
        "question_text": (
            f"A human primary spermatocyte in G1 phase has 46 chromosomes and {base_dna_pg:.1f} pg of nuclear DNA (2C). "
            "Construct an accounting table tracking the exact chromosome number (2n or n) and total DNA mass in picograms (pg) "
            "at four successive milestones: (1) Prophase I, (2) Telophase I (per nucleus), (3) Metaphase II (per cell), and (4) Telophase II (per gamete)."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "base_dna_pg": base_dna_pg,
            "labels": ["Chromosome Count", "DNA Mass (pg)", "C-Value Tracking", "Milestone Table"]
        },
        "marking_schema": [
            {"points": 1, "description": f"Prophase I: 46 chromosomes (2n), DNA mass doubles to {base_dna_pg * 2:.1f} pg (4C)."},
            {"points": 1, "description": f"Telophase I (per nucleus): 23 chromosomes (n), DNA mass is {base_dna_pg:.1f} pg (2C)."},
            {"points": 1, "description": f"Metaphase II (per cell): 23 chromosomes (n), {base_dna_pg:.1f} pg (2C); Telophase II (per gamete): 23 chromosomes (n), DNA mass is {base_dna_pg / 2:.1f} pg (1C)."}
        ],
        "hints": [
            {"tier": 1, "text": "Remember: chromosome count is determined by counting centromeres. DNA mass doubles in S-phase and halves at each division."},
            {"tier": 2, "text": f"G1=46 ch, {base_dna_pg} pg. S-phase doubles DNA to {base_dna_pg*2} pg (still 46 ch). Meiosis I halves both to 23 ch, {base_dna_pg} pg. Meiosis II halves DNA to {base_dna_pg/2} pg (23 ch)."},
            {"tier": 3, "text": f"State Prophase I (46 ch, {base_dna_pg*2:.1f} pg), Telophase I (23 ch, {base_dna_pg:.1f} pg), Metaphase II (23 ch, {base_dna_pg:.1f} pg), Telophase II (23 ch, {base_dna_pg/2:.1f} pg)."}
        ],
        "correct_answer": (
            f"Quantitative tracking from initial G1 value (46 chromosomes, {base_dna_pg:.1f} pg DNA = 2C): "
            f"1. Prophase I: 46 chromosomes (2n, because centromeres have not divided), but DNA mass has doubled in S-phase to {base_dna_pg * 2:.1f} pg (4C). "
            f"2. Telophase I (per nucleus): 23 chromosomes (n, homologues separated), DNA mass is halved to {base_dna_pg:.1f} pg (2C, double-stranded). "
            f"3. Metaphase II (per cell): 23 chromosomes (n), DNA mass remains {base_dna_pg:.1f} pg (2C). "
            f"4. Telophase II (per gamete): 23 chromosomes (n, single-stranded daughter chromosomes), DNA mass is halved again to {base_dna_pg / 2:.1f} pg (1C)."
        )
    }


def build_subskill_36(seed: int) -> Dict[str, Any]:
    """36_mathematical_permutations_independent_assortment: Independent assortment mathematical permutations (2^n)."""
    rng = random.Random(seed)
    n_val = 3 + (seed % 3)
    combos = 2 ** n_val

    return {
        "subskill_id": "36_mathematical_permutations_independent_assortment",
        "title": "Independent Assortment Combinatorics: The 2ⁿ Mathematical Rule",
        "question_text": (
            f"In an organism with a haploid chromosome number of n = {n_val} (2n = {n_val * 2}), homologous pairs orient randomly during Metaphase I. "
            f"Calculate the total number of possible unique gametic chromosome combinations produced solely by independent assortment (using 2ⁿ), "
            "and calculate the corresponding number of unique gametic combinations in humans (n = 23), excluding crossing over."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": build_metaphase_i_vs_metaphase_ii_svg(seed),
            "seed": seed,
            "n_val": n_val,
            "combos": combos,
            "labels": ["2ⁿ Rule", "Independent Assortment", "Human Combinations (8,388,608)", "Metaphase I Orientation"]
        },
        "marking_schema": [
            {"points": 1, "description": f"Calculates combinations for n = {n_val}: 2^{n_val} = {combos} unique gamete combinations."},
            {"points": 1, "description": "Applies formula to humans (n = 23): 2²³ = 8,388,608 (approx. 8.4 million) genetically unique gametes per individual."},
            {"points": 1, "description": "Fertilization compounding: Random fusion of two human gametes yields 2²³ × 2²³ = ~70 trillion (7 × 10¹³) possible diploid zygote combinations."}
        ],
        "hints": [
            {"tier": 1, "text": "Use the formula 2 raised to the power of n, where n is the haploid chromosome number."},
            {"tier": 2, "text": f"For n={n_val}, 2^{n_val} = {combos}. For humans, 2^23 = 8,388,608."},
            {"tier": 3, "text": f"State 2^{n_val} = {combos} combinations, and 2²³ = 8,388,608 in humans, explaining random maternal/paternal orientation on the Metaphase I plate."}
        ],
        "correct_answer": (
            f"Formula: The number of possible gamete chromosome combinations resulting from independent assortment is 2ⁿ, where n represents the haploid chromosome number. "
            f"For n = {n_val}: 2^{n_val} = {combos} genetically distinct gametic combinations. "
            "For humans (n = 23): 2²³ = 8,388,608 (approximately 8.4 million) unique chromosome combinations produced by a single human without considering crossing over. "
            "When random fertilization between an ovum and a sperm occurs, the potential zygotic combinations equal 2²³ × 2²³ = 70,368,744,177,664 (~70 trillion), ensuring that no two siblings (except identical twins) are ever genetically identical."
        )
    }


def build_subskill_37(seed: int) -> Dict[str, Any]:
    """37_non_disjunction_definition_anaphase_i_vs_ii: Definition of non-disjunction."""
    rng = random.Random(seed)
    svg = build_non_disjunction_meiosis_i_vs_ii_svg(seed)

    return {
        "subskill_id": "37_non_disjunction_definition_anaphase_i_vs_ii",
        "title": "Chromosomal Non-Disjunction: Definition and Cellular Mechanisms",
        "question_text": (
            "Non-disjunction is an error during meiotic cell division that produces aneuploid gametes. "
            "Define 'non-disjunction', identify the two specific meiotic stages during which it can occur, "
            "and explain the structural failure responsible for non-disjunction in each respective stage."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Non-Disjunction", "Anaphase I Failure", "Anaphase II Failure", "Aneuploidy"]
        },
        "marking_schema": [
            {"points": 1, "description": "Definition: The failure of homologous chromosome pairs or sister chromatids to separate cleanly during anaphase."},
            {"points": 1, "description": "Anaphase I failure: Homologous chromosomes fail to disjoin, so an entire bivalent moves into one daughter cell while the other receives zero."},
            {"points": 1, "description": "Anaphase II failure: Sister chromatids fail to separate (centromere failure or cohesin defect), so both chromatids move into one gamete."}
        ],
        "hints": [
            {"tier": 1, "text": "Non-disjunction means 'not coming apart'. It can happen in Anaphase I or Anaphase II."},
            {"tier": 2, "text": "In Anaphase I, homologous pairs fail to separate. In Anaphase II, sister chromatids fail to separate."},
            {"tier": 3, "text": "Define non-disjunction as failure to separate during anaphase, specify Anaphase I (homologue failure) and Anaphase II (chromatid failure)."}
        ],
        "correct_answer": (
            "Definition: Non-disjunction is the failure of homologous chromosomes or sister chromatids to separate normally during meiotic anaphase, resulting in gametes with abnormal numbers of chromosomes (aneuploidy). "
            "Meiotic stages and failure mechanisms: "
            "1. Anaphase I: Homologous chromosome pairs fail to disjoin. Both members of a homologous pair migrate together into one daughter cell, leaving the opposite daughter cell devoid of that chromosome. "
            "2. Anaphase II: Centromeres fail to divide or sister chromatids fail to disjoin. Both sister chromatids of a double-stranded chromosome travel together into a single gamete nucleus."
        )
    }


def build_subskill_38(seed: int) -> Dict[str, Any]:
    """38_non_disjunction_anaphase_i_gamete_outcomes: Gamete ploidies from Meiosis I non-disjunction (100% abnormal)."""
    rng = random.Random(seed)
    svg = build_non_disjunction_meiosis_i_vs_ii_svg(seed)

    return {
        "subskill_id": "38_non_disjunction_anaphase_i_gamete_outcomes",
        "title": "Non-Disjunction in Meiosis I: Gamete Ploidy Distribution (100% Aneuploid)",
        "question_text": (
            "A non-disjunction event involving chromosome 21 occurs during Anaphase I of meiosis. "
            "Trace the progression through Meiosis II to deduce the chromosomal constitution and ploidy of all four gametes produced, "
            "stating the exact percentage of abnormal gametes generated."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Meiosis I Non-Disjunction", "n + 1 Gametes", "n - 1 Gametes", "100% Abnormal"]
        },
        "marking_schema": [
            {"points": 1, "description": "Meiosis I outcome: One secondary intermediate cell receives an extra chromosome (24 chromosomes), while the other receives one fewer (22 chromosomes)."},
            {"points": 1, "description": "Meiosis II progression: Both cells divide normally, producing two gametes with n + 1 (24 chromosomes) and two gametes with n - 1 (22 chromosomes)."},
            {"points": 1, "description": "Percentage: 100% of the resulting gametes are abnormal / aneuploid (zero normal haploid gametes are produced)."}
        ],
        "hints": [
            {"tier": 1, "text": "If a pair fails to separate in the first division, can any of the 4 resulting gametes be normal?"},
            {"tier": 2, "text": "No! In Meiosis I non-disjunction, 100% of gametes are abnormal: two have n+1 and two have n-1."},
            {"tier": 3, "text": "State that 100% of gametes are aneuploid: 50% are n+1 (24 chromosomes) and 50% are n-1 (22 chromosomes)."}
        ],
        "correct_answer": (
            "Progression and gamete ploidy: "
            "1. When homologous chromosomes fail to disjoin in Anaphase I, one intermediate daughter cell receives both copies of the chromosome (n + 1 = 24), and the other intermediate cell receives neither copy (n - 1 = 22). "
            "2. During subsequent Meiosis II, sister chromatids separate normally in both cells. "
            "The cell with n + 1 produces two gametes, each possessing n + 1 = 24 chromosomes. "
            "The cell with n - 1 produces two gametes, each possessing n - 1 = 22 chromosomes. "
            "Conclusion: Exactly 100% of the gametes produced are abnormal / aneuploid (50% n + 1 and 50% n - 1); zero normal haploid gametes are formed."
        )
    }


def build_subskill_39(seed: int) -> Dict[str, Any]:
    """39_non_disjunction_anaphase_ii_gamete_outcomes: Gamete ploidies from Meiosis II non-disjunction (50% normal : 50% abnormal)."""
    rng = random.Random(seed)
    svg = build_non_disjunction_meiosis_i_vs_ii_svg(seed)

    return {
        "subskill_id": "39_non_disjunction_anaphase_ii_gamete_outcomes",
        "title": "Non-Disjunction in Meiosis II: Gamete Ploidy Distribution (50% Normal : 50% Aneuploid)",
        "question_text": (
            "Meiosis I proceeds normally, but non-disjunction of sister chromatids occurs in one of the daughter cells during Anaphase II. "
            "Trace the chromosomal distribution to determine the ploidy and chromosome counts of all four resulting gametes, "
            "and contrast this outcome with non-disjunction in Meiosis I."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Meiosis II Non-Disjunction", "50% Normal (n)", "25% n+1", "25% n-1"]
        },
        "marking_schema": [
            {"points": 1, "description": "Normal cell outcome: The cell undergoing normal Meiosis II produces two normal haploid gametes (n = 23 chromosomes each)."},
            {"points": 1, "description": "Abnormal cell outcome: The cell experiencing non-disjunction produces one gamete with n + 1 (24 chromosomes) and one gamete with n - 1 (22 chromosomes)."},
            {"points": 1, "description": "Summary ratio: Produces 50% normal haploid gametes and 50% abnormal aneuploid gametes (contrast: Meiosis I produces 100% abnormal gametes)."}
        ],
        "hints": [
            {"tier": 1, "text": "One daughter cell divides normally, making 2 normal gametes. The other cell messes up, making 1 n+1 and 1 n-1."},
            {"tier": 2, "text": "50% are normal (n=23). 25% are n+1 (24). 25% are n-1 (22)."},
            {"tier": 3, "text": "Detail the 2 normal n gametes (50%), 1 n+1 gamete (25%), and 1 n-1 gamete (25%), contrasting with 100% abnormal in Meiosis I."}
        ],
        "correct_answer": (
            "Progression and gamete ploidy: "
            "1. Meiosis I divides normally, creating two normal haploid intermediate cells (each n = 23 double-stranded chromosomes). "
            "2. In Meiosis II: "
            "- Cell 1 divides normally, yielding two perfectly normal haploid gametes (n = 23 chromosomes each). "
            "- Cell 2 suffers non-disjunction: sister chromatids fail to separate. One resulting gamete receives both chromatids (n + 1 = 24 chromosomes), while the other gamete receives neither (n - 1 = 22 chromosomes). "
            "Conclusion: The gamete distribution is 50% normal (two gametes with n = 23), 25% with n + 1 (24 chromosomes), and 25% with n - 1 (22 chromosomes). "
            "This contrasts sharply with Meiosis I non-disjunction, where 100% of gametes are abnormal."
        )
    }


def build_subskill_40(seed: int) -> Dict[str, Any]:
    """40_down_syndrome_trisomy_21_fertilization: Fertilization etiology of Down syndrome (n+1 ovum + n sperm)."""
    rng = random.Random(seed)
    svg = build_human_karyotype_down_syndrome_svg(seed)

    return {
        "subskill_id": "40_down_syndrome_trisomy_21_fertilization",
        "title": "Down Syndrome Etiology: Aneuploid Fertilization and Trisomy 21",
        "question_text": (
            "Down syndrome is the most common autosomal aneuploidy in humans. "
            "Explain the fertilization event that results in the conception of an infant with Down syndrome, "
            "specifying the chromosome numbers in the ovum, sperm, and resulting zygote, and state the formal cytogenetic term for this condition."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Trisomy 21", "Down Syndrome", "n+1 Ovum (24)", "n Sperm (23)", "Zygote (47)"]
        },
        "marking_schema": [
            {"points": 1, "description": "Abnormal gamete: An abnormal ovum (or sperm) produced by non-disjunction contains 24 chromosomes (n + 1), carrying two copies of chromosome 21."},
            {"points": 1, "description": "Fertilization: Fusion with a normal gamete containing 23 chromosomes (n, carrying one copy of chromosome 21) produces a zygote with 47 chromosomes."},
            {"points": 1, "description": "Cytogenetic terminology: Trisomy 21 (presence of three copies of chromosome 21 instead of a homologous pair)."}
        ],
        "hints": [
            {"tier": 1, "text": "An egg with 24 chromosomes (two copies of chromosome 21) is fertilized by a normal sperm with 23 chromosomes. What is the total?"},
            {"tier": 2, "text": "24 + 23 = 47 chromosomes in the zygote. The zygote has 3 copies of chromosome 21 (Trisomy 21)."},
            {"tier": 3, "text": "Explain n+1 gamete (24 ch) fusing with normal n gamete (23 ch) to form a 47-chromosome zygote with Trisomy 21."}
        ],
        "correct_answer": (
            "Fertilization event: "
            "1. Non-disjunction during oogenesis (or spermatogenesis) produces an abnormal aneuploid gamete—typically an ovum—carrying 24 chromosomes (n + 1), containing two copies of chromosome 21 instead of one. "
            "2. When this n + 1 gamete is fertilized by a normal haploid sperm carrying 23 chromosomes (n, with one copy of chromosome 21), syngamy fuses the nuclei (24 + 23 = 47). "
            "3. The resulting diploid zygote possesses 47 chromosomes, possessing three homologous copies of chromosome 21 instead of the normal pair. "
            "Formal terminology: Trisomy 21 (or 47, XX,+21 in females; 47, XY,+21 in males)."
        )
    }


def build_subskill_41(seed: int) -> Dict[str, Any]:
    """41_down_syndrome_phenotypic_characteristics: Clinical and phenotypic manifestations of Down syndrome."""
    rng = random.Random(seed)
    svg = build_human_karyotype_down_syndrome_svg(seed)

    return {
        "subskill_id": "41_down_syndrome_phenotypic_characteristics",
        "title": "Clinical Phenotype and Anatomical Characteristics of Down Syndrome",
        "question_text": (
            "Down syndrome produces a characteristic spectrum of physical and developmental traits. "
            "List four recognizable phenotypic and anatomical characteristics exhibited by individuals with Down syndrome, "
            "and identify two common internal physiological health complications associated with the condition."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Phenotypic Characteristics", "Simian Crease", "Epicanthic Folds", "Congenital Heart Defects"]
        },
        "marking_schema": [
            {"points": 1, "description": "Physical traits 1 & 2: Upward-slanting palpebral fissures (epicanthic eye folds) and a single transverse palmar crease (simian crease)."},
            {"points": 1, "description": "Physical traits 3 & 4: Flattened facial profile / nasal bridge, protruding tongue, short stature, and poor muscle tone (hypotonia)."},
            {"points": 1, "description": "Internal complications: Congenital heart defects (atrioventricular septal defects), hearing loss, increased leukemia risk, and varying degrees of cognitive impairment."}
        ],
        "hints": [
            {"tier": 1, "text": "Think of facial features, palm crease, and muscle tone. For internal organs, think about the heart."},
            {"tier": 2, "text": "Physical: epicanthic eye folds, single palmar crease, flat face profile, low muscle tone. Internal: congenital heart defects and cognitive delays."},
            {"tier": 3, "text": "List 4 physical traits (epicanthic folds, simian crease, flat facial profile, hypotonia) and 2 internal complications (congenital heart defects, intellectual disability)."}
        ],
        "correct_answer": (
            "External physical characteristics (any four): "
            "1. Epicanthic folds (prominent skin folds on the inner corners of upward-slanting eyes). "
            "2. A single deep transverse flexion crease across the palm of the hand (simian crease). "
            "3. Flattened facial profile with a small, flat nasal bridge. "
            "4. Generalized muscular hypotonia (poor muscle tone and loose joints). "
            "5. Short neck with excess skin at the nape, short broad hands, and a protruding tongue. "
            "Internal physiological health complications: "
            "1. Congenital heart defects (specifically atrioventricular septal defects affecting blood flow). "
            "2. Mild to moderate intellectual disability / developmental delay, chronic respiratory infections, and thyroid dysfunction."
        )
    }


def build_subskill_42(seed: int) -> Dict[str, Any]:
    """42_karyotype_analysis_autosomes_vs_gonosomes: Interpreting a human karyotype to identify Down syndrome and gender."""
    rng = random.Random(seed)
    svg = build_human_karyotype_down_syndrome_svg(seed)
    is_male = (seed % 2) == 0
    gender_str = "Male (XY)" if is_male else "Female (XX)"

    return {
        "subskill_id": "42_karyotype_analysis_autosomes_vs_gonosomes",
        "title": "Karyotype Analysis: Diagnostic Evaluation of Chromosome Abnormalities and Gender",
        "question_text": (
            "Analyze the G-banded human karyotype provided in the diagram. "
            "State the total number of chromosomes present, determine the biological chromosomal sex of the individual with justification, "
            "and identify the genetic disorder shown, citing the specific chromosomal evidence from the karyotype."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Karyotype Analysis", "Total: 47 Chromosomes", f"Sex: {gender_str}", "Trisomy 21 (Down Syndrome)"]
        },
        "marking_schema": [
            {"points": 1, "description": "Total chromosome count: 47 chromosomes (45 autosomes + 2 gonosomes)."},
            {"points": 1, "description": f"Biological sex: {gender_str} because pair 23 possesses {'one X and one shorter Y chromosome' if is_male else 'two X chromosomes of equal length'}."},
            {"points": 1, "description": "Disorder: Down syndrome (Trisomy 21), evidenced by three copies of chromosome 21 instead of a normal homologous pair."}
        ],
        "hints": [
            {"tier": 1, "text": "Count the chromosomes. Look at pair 21 (how many are there?) and pair 23 (are they XX or XY?)."},
            {"tier": 2, "text": f"Total is 47. Pair 21 has 3 chromosomes (Down syndrome). Pair 23 shows {gender_str}."},
            {"tier": 3, "text": f"State 47 chromosomes, diagnose Down syndrome from the 3 chromosomes at position 21, and determine sex as {gender_str} from pair 23."}
        ],
        "correct_answer": (
            "1. Total chromosome count: 47 chromosomes (arranged as 22 autosome sets plus 1 set of gonosomes, with an extra autosome). "
            f"2. Biological chromosomal sex: {gender_str}. Justification: At position 23 (gonosomes), there are {'one large X chromosome and one distinctly smaller Y chromosome (heteromorphic pair XY)' if is_male else 'two large homomorphic X chromosomes of equal size (XX)'}. "
            "3. Genetic disorder: Down syndrome (Trisomy 21). Justification: Position 21 displays three chromosomes (a triplet) rather than a normal homologous pair, resulting from maternal or paternal non-disjunction."
        )
    }


def build_subskill_43(seed: int) -> Dict[str, Any]:
    """43_maternal_age_correlation_amniocentesis: Maternal age risk correlation and prenatal amniocentesis."""
    rng = random.Random(seed)
    svg = build_human_karyotype_down_syndrome_svg(seed)
    age_yr = 40 + (seed % 5)

    return {
        "subskill_id": "43_maternal_age_correlation_amniocentesis",
        "title": "Maternal Age Correlation with Non-Disjunction and Prenatal Amniocentesis",
        "question_text": (
            f"Epidemiological data shows that the incidence of Down syndrome increases exponentially in mothers aged {age_yr} and older. "
            "Explain the biological reason why advanced maternal age correlates with a heightened risk of meiotic non-disjunction, "
            "and describe how prenatal amniocentesis enables early karyotypic diagnosis."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "age_yr": age_yr,
            "labels": ["Maternal Age Risk", "Dictyotene Arrest", "Cohesin Decay", "Amniocentesis Karyotype"]
        },
        "marking_schema": [
            {"points": 1, "description": "Biological cause: Primary oocytes are formed before birth and remain arrested in Prophase I (dictyotene) for decades; over time, cohesin proteins decay and spindle machinery degrades."},
            {"points": 1, "description": "Amniocentesis procedure: A needle guided by ultrasound extracts amniotic fluid containing fetal cells (amniocytes) shed into the amniotic sac."},
            {"points": 1, "description": "Diagnostic evaluation: Fetal cells are cultured, arrested at metaphase with colchicine, stained, and examined under a microscope to construct a definitive fetal karyotype."}
        ],
        "hints": [
            {"tier": 1, "text": "A woman's eggs are made before she is born and sit paused for 35–40 years. Amniocentesis tests cells floating in the womb water."},
            {"tier": 2, "text": "Eggs age in Prophase I arrest, weakening the proteins that hold and separate chromosomes. Amniocentesis samples fetal cells from amniotic fluid for karyotyping."},
            {"tier": 3, "text": "Explain decades-long Prophase I arrest causing spindle/cohesin degradation, and detail amniocentesis extracting fetal cells for metaphase karyotype analysis."}
        ],
        "correct_answer": (
            "Biological reason for maternal age correlation: "
            "All primary oocytes in a female are formed during embryonic development and enter meiotic arrest (dictyotene stage of Prophase I) before birth. "
            f"In a {age_yr}-year-old woman, the oocytes have remained suspended in Prophase I for over four decades. "
            "Over this prolonged dormancy, cohesin proteins that tether chromatids gradually decay, and the microtubule organizing machinery deteriorates. "
            "When ovulation triggers resumption of meiosis, chromosomes frequently fail to separate cleanly during anaphase, causing non-disjunction. "
            "Amniocentesis diagnosis: At 15–18 weeks gestation, an obstetrician uses ultrasound guidance to insert a fine needle through the abdominal wall into the amniotic cavity, withdrawing ~15–20 mL of amniotic fluid. "
            "Desquamated fetal cells (amniocytes) are cultured in vitro, stimulated to divide, arrested at metaphase with colchicine, and photographed to produce a fetal karyotype that definitively detects Trisomy 21."
        )
    }


def build_subskill_44(seed: int) -> Dict[str, Any]:
    """44_polyploidy_in_plants_and_agriculture: Polyploidy (3n, 4n, 6n) in plants, gigas effect, seedless fruit."""
    rng = random.Random(seed)
    svg = build_diploid_vs_haploid_schematic_svg(seed)
    ploidy_num = 3 if (seed % 2) == 0 else 4
    crop_name = "seedless bananas and watermelons (3n)" if ploidy_num == 3 else "commercial potatoes and strawberries (4n/8n)"

    return {
        "subskill_id": "44_polyploidy_in_plants_and_agriculture",
        "title": "Polyploidy Mechanisms in Plants and Agricultural Applications",
        "question_text": (
            f"Commercial agriculture widely exploits polyploid crops, such as {crop_name}. "
            "Define 'polyploidy' and explain the cellular failure that produces polyploid individuals, "
            "and describe two major agronomic advantages of polyploidy in commercial crop production."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "ploidy_num": ploidy_num,
            "labels": ["Polyploidy (3n/4n)", "Spindle Failure", "Gigas Effect", "Seedless Fruit"]
        },
        "marking_schema": [
            {"points": 1, "description": "Definition & cause: Condition where an organism possesses three or more complete sets of chromosomes (3n, 4n, 6n), caused by complete spindle failure or failure of cytokinesis."},
            {"points": 1, "description": "Gigas effect / yield: Polyploid cells contain larger nuclei and cell volumes, resulting in larger leaves, flowers, seeds, and larger fruit yields."},
            {"points": 1, "description": "Seedless fruit sterility: Triploid plants (3n) cannot pair chromosomes evenly in Meiosis I, causing meiotic failure and sterile, seedless fruits (e.g. bananas, seedless watermelon)."}
        ],
        "hints": [
            {"tier": 1, "text": "Polyploidy means having 3 or 4 full sets of chromosomes (3n, 4n). Why do farmers like bigger fruit and seedless bananas?"},
            {"tier": 2, "text": "Polyploidy is having 3 or more sets of chromosomes. It makes plants and fruits larger (gigas effect). Triploid (3n) plants cannot make seeds."},
            {"tier": 3, "text": "Define polyploidy (3n+) from cytokinesis/spindle failure, explain the gigas effect producing larger fruit/yields, and triploid sterility producing seedless crops."}
        ],
        "correct_answer": (
            "Definition and cellular cause: Polyploidy is the condition in which an organism possesses three or more complete sets of homologous chromosomes (e.g. triploid 3n, tetraploid 4n, hexaploid 6n). "
            "It is caused by the complete failure of the spindle apparatus during anaphase, or total failure of cytokinesis following karyokinesis, preventing chromosome segregation and producing unreduced diploid (2n) gametes. "
            "Agronomic advantages: "
            "1. Gigas effect and hybrid vigor: Polyploid plant cells are physically larger due to increased gene dosage and nuclear volume, resulting in robust plants with broader leaves, thicker stems, larger flowers, and substantially higher fruit and grain yields. "
            "2. Seedless fruit production: Triploid (3n) crops (such as commercial bananas and seedless watermelons) cannot pair homologous chromosomes evenly during Metaphase I of meiosis. This causes complete meiotic arrest, preventing viable seed formation and producing desirable seedless commercial fruit."
        )
    }


def build_subskill_45(seed: int) -> Dict[str, Any]:
    """45_comparative_table_mitosis_vs_meiosis: Comprehensive comparative matrix: Mitosis vs Meiosis."""
    rng = random.Random(seed)
    svg = build_metaphase_i_vs_metaphase_ii_svg(seed)

    return {
        "subskill_id": "45_comparative_table_mitosis_vs_meiosis",
        "title": "Comprehensive Synthesis: Mitosis vs Meiosis Comparative Matrix",
        "question_text": (
            "Mitosis and meiosis represent the two eukaryotic nuclear division pathways. "
            "Construct a comparative analysis contrasting Mitosis and Meiosis across four essential parameters: "
            "biological function, site of occurrence in the human body, number of successive nuclear divisions, "
            "and the ploidy and genetic identity of the resulting daughter cells."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Mitosis vs Meiosis", "Growth/Repair vs Gametes", "Somatic vs Gonads", "Clones vs Diversity"]
        },
        "marking_schema": [
            {"points": 1, "description": "Biological function: Mitosis serves growth, tissue repair, and asexual reproduction; Meiosis functions exclusively for sexual gametogenesis and maintaining chromosome constancy."},
            {"points": 1, "description": "Site of occurrence: Mitosis occurs in somatic body cells; Meiosis occurs exclusively in gonadal germline tissue (testes and ovaries)."},
            {"points": 1, "description": "Divisions & cells: Mitosis involves 1 division yielding 2 diploid (2n) identical clones; Meiosis involves 2 divisions yielding 4 haploid (n) genetically unique gametes."}
        ],
        "hints": [
            {"tier": 1, "text": "Compare why they happen (growth vs babies), where they happen (body vs gonads), and how many cells come out (2 identical vs 4 unique)."},
            {"tier": 2, "text": "Mitosis: body cells, growth/repair, 1 division, 2 identical diploid cells. Meiosis: gonads, gametes, 2 divisions, 4 unique haploid cells."},
            {"tier": 3, "text": "Detail growth/repair vs gametogenesis, somatic vs gonadal tissue, 1 division (2 identical 2n clones) vs 2 divisions (4 unique n gametes)."}
        ],
        "correct_answer": (
            "Comparative parameters: "
            "1. Biological function: Mitosis enables organismal growth, tissue regeneration, cellular replacement, and asexual cloning. Meiosis produces haploid gametes for sexual reproduction, halving the chromosome number and generating genetic variation. "
            "2. Site of occurrence: Mitosis occurs continuously across all somatic tissues throughout life. Meiosis occurs exclusively in reproductive germ cells within the gonads (testes in males and ovaries in females). "
            "3. Number of divisions: Mitosis consists of one single nuclear division preceded by one DNA replication. Meiosis consists of two successive nuclear divisions (Meiosis I and II) preceded by one single DNA replication. "
            "4. Daughter cells outcome: Mitosis produces two genetically identical diploid (2n) daughter cells. Meiosis produces four genetically unique, recombinant haploid (n) daughter cells."
        )
    }


def build_subskill_46(seed: int) -> Dict[str, Any]:
    """46_meiosis_role_in_gametogenesis_human: Spermatogenesis vs Oogenesis unequal cytokinesis."""
    rng = random.Random(seed)
    svg = build_diploid_vs_haploid_schematic_svg(seed)

    return {
        "subskill_id": "46_meiosis_role_in_gametogenesis_human",
        "title": "Gametogenesis Dynamics: Spermatogenesis vs Oogenesis Mechanics",
        "question_text": (
            "Gametogenesis utilizes meiosis to generate mature human gametes. "
            "Contrast spermatogenesis and oogenesis regarding the equality of cytoplasmic division (cytokinesis), "
            "the number of functional gametes produced per primary precursor cell, and the timing of meiotic completion across the lifespan."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Spermatogenesis", "Oogenesis", "Polar Bodies", "Unequal Cytokinesis"]
        },
        "marking_schema": [
            {"points": 1, "description": "Cytokinesis symmetry: Spermatogenesis features equal cytokinesis; oogenesis features highly unequal cytokinesis concentrating cytoplasm into one cell."},
            {"points": 1, "description": "Functional gamete yield: Spermatogenesis yields 4 viable motile spermatozoa; oogenesis yields 1 large nutrient-rich ovum and 3 non-functional polar bodies that degenerate."},
            {"points": 1, "description": "Lifespan timing: Spermatogenesis occurs continuously from puberty through old age; oogenesis begins before birth, arrests in Prophase I, and completes Meiosis II only upon sperm fertilization."}
        ],
        "hints": [
            {"tier": 1, "text": "One primary spermatocyte makes 4 sperm. Does an egg divide equally, or does one egg take all the yolk/cytoplasm?"},
            {"tier": 2, "text": "Sperm division is equal (4 sperm). Egg division is unequal (1 giant ovum + 3 tiny polar bodies). Meiosis II in eggs only finishes if fertilized."},
            {"tier": 3, "text": "Contrast equal cytokinesis (4 sperm) vs unequal cytokinesis (1 ovum + 3 polar bodies), continuous puberty production vs prenatal start completing only on fertilization."}
        ],
        "correct_answer": (
            "1. Cytokinesis symmetry and gamete yield: "
            "- Spermatogenesis: Cytokinesis is completely symmetrical and equal. A single primary spermatocyte undergoes Meiosis I and II to produce four equally sized, viable, motile spermatozoa. "
            "- Oogenesis: Cytokinesis is extremely asymmetrical. The primary oocyte directs nearly all cellular cytoplasm, organelles, and maternal mRNA into one daughter cell, producing only one large, nutrient-rich ovum and three tiny, non-functional polar bodies that rapidly degenerate. "
            "2. Timing and lifespan: "
            "- Spermatogenesis commences at puberty and continues uninterrupted throughout adult life, generating hundreds of millions of sperm daily. "
            "- Oogenesis initiates before birth (all oocytes enter Prophase I arrest in the female fetus). Beginning at puberty, one oocyte matures monthly, arresting at Metaphase II, and only completes Meiosis II if penetration by a fertilizing sperm occurs."
        )
    }


def build_subskill_47(seed: int) -> Dict[str, Any]:
    """47_sources_of_genetic_variation_summary: Triad of variation: crossing over, independent assortment, random fertilisation."""
    rng = random.Random(seed)
    svg = build_metaphase_i_vs_metaphase_ii_svg(seed)

    return {
        "subskill_id": "47_sources_of_genetic_variation_summary",
        "title": "The Triad of Genetic Variation in Sexual Reproduction",
        "question_text": (
            "Meiosis coupled with sexual reproduction guarantees that no two sexually produced individuals are genetically identical. "
            "Detail the three primary meiotic mechanisms that generate genetic variation, identifying the specific stage during which each occurs, "
            "and explain how random fertilization further amplifies this genetic diversity."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Crossing Over (Prophase I)", "Independent Assortment (Metaphase I)", "Random Alignment (Metaphase II)", "Random Fertilisation"]
        },
        "marking_schema": [
            {"points": 1, "description": "Mechanism 1: Crossing over during Prophase I swaps reciprocal DNA between non-sister chromatids, breaking linkage and creating recombinant chromatids."},
            {"points": 1, "description": "Mechanism 2: Independent assortment / random arrangement of maternal and paternal chromosomes along the equatorial plate during Metaphase I."},
            {"points": 1, "description": "Mechanism 3 & fertilization: Random orientation of sister chromatids in Metaphase II, compounded by random fusion of any sperm with any ovum (~70 trillion combinations)."}
        ],
        "hints": [
            {"tier": 1, "text": "Name the 3 meiotic events (crossing over, random arrangement in Metaphase I and II) plus random fertilization."},
            {"tier": 2, "text": "Crossing over (Prophase I), random arrangement of bivalents (Metaphase I), random orientation (Metaphase II), and random fertilization."},
            {"tier": 3, "text": "Detail crossing over in Prophase I, independent assortment in Metaphase I, Metaphase II chromatid assortment, and random fertilization combinatorics."}
        ],
        "correct_answer": (
            "The meiotic mechanisms driving genetic variation: "
            "1. Crossing over (Prophase I): Reciprocal exchange of genetic segments between non-sister chromatids at chiasmata breaks syntenic linkage, generating unique mosaic recombinant chromatids with novel allele assortments. "
            "2. Random arrangement / Independent assortment (Metaphase I): Homologous chromosome pairs align randomly on either side of the equatorial plate. The maternal or paternal orientation of one pair is completely independent of all other pairs, generating 2²³ (~8.4 million) unique gametic combinations in humans. "
            "3. Random arrangement of sister chromatids (Metaphase II): Recombinant sister chromatids align randomly along the equator before splitting in Anaphase II. "
            "Compounding by random fertilization: Any one of the ~8.4 million genetically unique sperm can randomly fertilize any one of the ~8.4 million genetically unique ova, producing over 70 trillion genetically unique diploid zygotic possibilities."
        )
    }


def build_subskill_48(seed: int) -> Dict[str, Any]:
    """48_abnormal_sex_chromosome_aneuploidies: Klinefelter (47, XXY) and Turner (45, XO) syndromes."""
    rng = random.Random(seed)
    svg = build_human_karyotype_down_syndrome_svg(seed)
    is_klinefelter = (seed % 2) == 0
    syndrome_name = "Klinefelter syndrome (47, XXY)" if is_klinefelter else "Turner syndrome (45, XO)"

    return {
        "subskill_id": "48_abnormal_sex_chromosome_aneuploidies",
        "title": f"Sex Chromosome Aneuploidies: {syndrome_name}",
        "question_text": (
            f"Non-disjunction of the sex chromosomes (pair 23) causes conditions such as {syndrome_name}. "
            "Contrast Klinefelter syndrome (47, XXY) and Turner syndrome (45, XO) in terms of total chromosome count, "
            "sex chromosome constitution, phenotypic sexual development, and fertility."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Klinefelter (47, XXY)", "Turner (45, XO)", "Gonosomal Aneuploidy", "Infertility"]
        },
        "marking_schema": [
            {"points": 1, "description": "Klinefelter syndrome: Total 47 chromosomes, gonosomal formula XXY (phenotypically male, tall stature, gynecomastia, sterile due to testicular hypoplasia)."},
            {"points": 1, "description": "Turner syndrome: Total 45 chromosomes, gonosomal formula XO / X monosomy (phenotypically female, short stature, webbed neck, sterile streak ovaries)."},
            {"points": 1, "description": "Etiological cause: Both conditions result from non-disjunction of pair 23 sex chromosomes during maternal or paternal gametogenesis."}
        ],
        "hints": [
            {"tier": 1, "text": "Klinefelter has an extra X (XXY, male, 47 chromosomes). Turner is missing an X (XO, female, 45 chromosomes). Both are sterile."},
            {"tier": 2, "text": "Klinefelter = 47, XXY (male). Turner = 45, XO (female). Both suffer from gonadal failure and infertility."},
            {"tier": 3, "text": "Detail Klinefelter (47, XXY, male, sterile) vs Turner (45, XO, female, sterile), both caused by sex chromosome non-disjunction."}
        ],
        "correct_answer": (
            "1. Klinefelter syndrome (47, XXY): "
            "- Chromosome count & formula: 47 chromosomes (44 autosomes + XXY). "
            "- Phenotype & fertility: Phenotypically male due to the presence of the SRY gene on the Y chromosome. "
            "However, the presence of the extra X chromosome leads to underdeveloped testes, low testosterone production, tall stature, gynecomastia (breast tissue enlargement), sparse facial hair, and complete azoospermic infertility. "
            "2. Turner syndrome (45, XO): "
            "- Chromosome count & formula: 45 chromosomes (44 autosomes + single X, complete monosomy of sex chromosomes). "
            "- Phenotype & fertility: Phenotypically female. Manifests as short stature, webbed neck, broad chest with widely spaced nipples, infantile genitalia, undeveloped secondary sexual characteristics, and primary amenorrhea with sterile fibrotic 'streak' ovaries."
        )
    }


def build_subskill_49(seed: int) -> Dict[str, Any]:
    """49_evolutionary_significance_natural_selection: Why meiotic diversity is vital for natural selection vs clonal failure."""
    rng = random.Random(seed)
    svg = build_diploid_vs_haploid_schematic_svg(seed)

    return {
        "subskill_id": "49_evolutionary_significance_natural_selection",
        "title": "Evolutionary Significance: Meiosis as the Engine of Natural Selection",
        "question_text": (
            "Asexual reproduction produces identical clones, whereas sexual reproduction produces genetic variation through meiosis. "
            "Explain why genetically identical clonal populations are highly vulnerable to extinction during novel pathogen outbreaks, "
            "and evaluate why meiotic genetic variation provides the indispensable foundation for Darwinian natural selection."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Clonal Vulnerability", "Meiotic Engine", "Natural Selection", "Adaptation"]
        },
        "marking_schema": [
            {"points": 1, "description": "Clonal extinction risk: Clones share identical genomes; if a novel virulent pathogen or environmental stress kills one individual, all individuals are equally susceptible, causing population collapse."},
            {"points": 1, "description": "Raw material for selection: Meiosis constantly generates novel phenotypic combinations of alleles through recombination and assortment."},
            {"points": 1, "description": "Evolutionary adaptation: Diverse populations guarantee that some individuals possess rare beneficial alleles to survive, reproduce, and pass advantageous traits to offspring."}
        ],
        "hints": [
            {"tier": 1, "text": "If everyone is an identical clone and a new virus hits, what happens? Why does diversity save a population?"},
            {"tier": 2, "text": "Clones all die from the same disease because they have the same immune genes. Meiosis creates different immune combinations so some survive."},
            {"tier": 3, "text": "Explain clonal uniformity vulnerability, meiotic creation of phenotypic diversity, and survival of resistant variants driving natural selection."}
        ],
        "correct_answer": (
            "Vulnerability of clonal populations: Organisms reproducing purely by asexual cloning produce offspring with identical genomes. "
            "If an emergent lethal pathogen, parasite, or abrupt climate shift strikes, every member of the population shares the exact same physiological and immunological vulnerabilities. "
            "Without genetic variation, there are zero resistant variants, resulting in complete population wipeout (extinction). "
            "Engine of natural selection: Meiosis constantly reshuffles the ancestral gene pool through crossing over and independent assortment, generating immense phenotypic diversity in every generation. "
            "When environmental pressures change, this wide variation ensures that a fraction of individuals will possess advantageous allele combinations that confer resistance or higher fitness. "
            "These resilient individuals survive, reproduce, and transmit their beneficial alleles to the next generation, driving Darwinian evolutionary adaptation."
        )
    }


def build_subskill_50(seed: int) -> Dict[str, Any]:
    """50_investigation_modelling_meiosis_plasticine: Modelling meiosis with multi-coloured plasticine / pipe-cleaners."""
    rng = random.Random(seed)
    svg = build_chromosome_structure_overview_svg(seed)

    return {
        "subskill_id": "50_investigation_modelling_meiosis_plasticine",
        "title": "Scientific Investigation: Physical Modelling of Synapsis and Crossing Over",
        "question_text": (
            "Life Sciences learners construct physical models of meiosis using red and blue plasticine strips and wool threads to represent chromosomes and spindle fibers. "
            "Outline the experimental steps learners must perform to accurately model Prophase I synapsis and crossing over, "
            "and describe how learners can verify that their model produced the expected four recombinant chromatid outcomes."
        ),
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "svg": svg,
            "seed": seed,
            "labels": ["Plasticine Model", "Red Maternal / Blue Paternal", "Physical Splicing", "Recombinant Verification"]
        },
        "marking_schema": [
            {"points": 1, "description": "Modelling synapsis: Learners roll two red plasticine strips (maternal chromatids) joined at a bead (centromere) and two blue strips (paternal), pairing them side-by-side as a bivalent."},
            {"points": 1, "description": "Modelling crossing over: Learners overlap one inner red and one inner blue strip at an X-shaped junction (chiasma), cut identical segments, and swap/rejoin them."},
            {"points": 1, "description": "Verification of outcome: Learners verify four distinct chromatids: one solid red (parental), one red with blue tip (recombinant), one blue with red tip (recombinant), and one solid blue (parental)."}
        ],
        "hints": [
            {"tier": 1, "text": "Use two colors (red maternal, blue paternal). Pair them up, cut an inner piece of each, swap the pieces, and look at the 4 results."},
            {"tier": 2, "text": "Red bivalent + blue bivalent. Inner non-sister strands overlap, cut, and swap tips. Result: 2 parental (solid) and 2 recombinant (two-toned)."},
            {"tier": 3, "text": "Describe pairing red and blue double-stranded chromosomes, cutting and swapping inner non-sister segments, and verifying 2 parental + 2 recombinant chromatids."}
        ],
        "correct_answer": (
            "Experimental procedure: "
            "1. Chromosome construction: Learners roll two red plasticine strands joined at a central bead to represent a replicated maternal chromosome, and two blue strands joined at a bead for the homologous paternal chromosome. "
            "2. Synapsis: The red and blue chromosomes are aligned side-by-side along their entire length to model the homologous bivalent (tetrad) held by the synaptonemal complex. "
            "3. Crossing over: Learners overlap one inner red strand with one inner blue strand, forming an X-shaped chiasma. Using a plastic scalpel, they excise equal segments from the tips of both overlapping strands and swap/fuse them to the opposite chromatid. "
            "Verification of results: "
            "Learners separate the four chromatids to confirm the classic meiotic recombination outcome: "
            "- Chromatid 1: Solid red (non-recombinant maternal parental). "
            "- Chromatid 2: Red with a blue segment (recombinant mosaic). "
            "- Chromatid 3: Blue with a red segment (recombinant mosaic). "
            "- Chromatid 4: Solid blue (non-recombinant paternal parental)."
        )
    }

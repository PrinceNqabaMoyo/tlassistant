"""Grade 11 Life Sciences: Biodiversity and Classification of Microorganisms (Archetypes 01-25)

Grounding:
  - curriculum_docs_auto/LifeSciences_Gr11/Term 1/01. Biodiversity and classification of microorganisms.md
  - CAPS Life Sciences Grade 11 Term 1: Biodiversity and classification of microorganisms
  - Diagram Policy: VECTOR_2D_OR_GRAPH with publication-grade, seed-varied inline vector SVGs.

Covers Archetypes 01 to 25:
  01: Five kingdoms of life overview and why viruses are excluded (acellularity) [Vector SVG]
  02: Bacteriophage anatomy: icosahedral capsid head, tail sheath, and baseplate fibres [Vector SVG]
  03: HIV virion ultrastructure: phospholipid bilayer envelope, gp120 spikes, RNA, reverse transcriptase [Vector SVG]
  04: Influenza virus architecture: Hemagglutinin (HA) & Neuraminidase (NA) spikes and antigenic drift [Vector SVG]
  05: Bacteriophage replication: lytic cycle phases from adsorption to host bacterial lysis [Vector SVG]
  06: Bacterial cellular morphology: cocci, bacilli, spirilla, and comma-shaped vibrio [Vector SVG]
  07: Bacterial ultrastructure: peptidoglycan wall, nucleoid loop, 70S ribosomes, slime capsule [Vector SVG]
  08: Bacterial circular plasmids and horizontal resistance gene transfer [Vector SVG]
  09: Bacterial motility: proton-driven flagellar rotary motor and helical filament [Vector SVG]
  10: Bacterial asexual reproduction: binary fission stages and exponential population growth [Vector SVG]
  11: Bacterial endospore formation: dipicolinic acid spore core for environmental dormancy [Vector SVG]
  12: Bacterial nutritional modes: photoautotrophic, chemoautotrophic, and saprotrophic heterotrophy [Vector SVG]
  13: Kingdom Protista diagnostic characteristics: unicellular eukaryotic diversity and lack of tissue differentiation [Vector SVG]
  14: Amoeba proteus anatomy: lobose pseudopodia, phagocytosis, and osmoregulatory contractile vacuole [Vector SVG]
  15: Paramecium caudatum anatomy: coordinated ciliary propulsion, oral groove, and nuclear dimorphism [Vector SVG]
  16: Euglena gracilis mixotrophy: flagellar locomotion, photoreceptive eyespot, and chloroplasts [Vector SVG]
  17: Marine phytoplankton (diatoms and dinoflagellates): primary productivity and global oxygen generation [Vector SVG]
  18: Marine macroalgae (Gelidium red seaweed) and industrial extraction of microbiological agar [Vector SVG]
  19: Kingdom Fungi structural hallmarks: chitinous cell walls, branching hyphae, and vegetative mycelium [Vector SVG]
  20: Rhizopus stolonifer (black bread mould): stolons, absorptive rhizoids, and spore-producing sporangia [Vector SVG]
  21: Saccharomyces cerevisiae (baker's yeast): unicellular fungal anatomy and asexual budding [Vector SVG]
  22: Fungal saprotrophic nutrition: secretion of hydrolytic exoenzymes and absorptive assimilation [Vector SVG]
  23: Ecological decomposers: saprophytic mineralisation of organic matter and nutrient recycling [Vector SVG]
  24: Nitrogen cycle microbiology: Rhizobium legume root nodules, free-living nitrifiers, and denitrifiers [Vector SVG]
  25: Symbiotic triad: mutualistic (+/+), commensal (+/0), and parasitic (+/-) ecological associations [Vector SVG]
"""

from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls11_microorganisms_common import (
    _build_five_kingdoms_and_virus_svg,
    _build_bacteriophage_svg,
    _build_hiv_structure_svg,
    _build_influenza_svg,
    _build_lytic_cycle_svg,
    _build_bacterial_morphology_svg,
    _build_bacterial_ultrastructure_svg,
    _build_plasmid_transfer_svg,
    _build_flagellum_svg,
    _build_binary_fission_svg,
    _build_endospore_svg,
    _build_bacterial_nutrition_svg,
    _build_protista_overview_svg,
    _build_amoeba_anatomy_svg,
    _build_paramecium_anatomy_svg,
    _build_euglena_anatomy_svg,
    _build_phytoplankton_svg,
    _build_gelidium_agar_svg,
    _build_fungi_hyphae_svg,
    _build_rhizopus_anatomy_svg,
    _build_yeast_budding_svg,
    _build_saprotrophic_digestion_svg,
    _build_decomposers_cycle_svg,
    _build_nitrogen_cycle_svg,
    _build_symbiotic_triad_svg,
)






# Archetype Builders (01 - 25)
# ---------------------------------------------------------------------------

def builder_01_five_kingdoms_and_virus_placement_acellularity(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_five_kingdoms_and_virus_svg(seed)
    prompt = (
        "In Whittaker's biological classification scheme, living organisms are grouped into five distinct kingdoms: "
        "Monera, Protista, Fungi, Plantae, and Animalia. However, biological taxonomists exclude viruses from any kingdom. "
        "What cytological rationale justifies the classification of viruses as non-cellular entities rather than living organisms?"
    )
    correct = (
        "Viruses are acellular biological entities that lack cytoplasm, cell membranes, and ribosomes, "
        "contain either DNA or RNA (never both), and cannot conduct autonomous metabolism or reproduction outside a living host cell."
    )
    distractors = [
        "Viruses possess prokaryotic peptidoglycan cell walls and replicate independently by binary fission in aquatic environments.",
        "Viruses are multicellular eukaryotes that perform saprotrophic extracellular digestion through chitinous hyphae.",
        "Viruses are autotrophic photosynthetic protists that generate energy via chloroplasts and thylakoid membranes.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_01",
        "archetype": "01_five_kingdoms_and_virus_placement_acellularity",
        "subskill": "01_five_kingdoms_and_virus_placement_acellularity",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["virus_kingdom_placement_error", "acellular_vs_cellular_confusion"],
        "hints": [
            "Consider whether a virus possesses organelles, cytoplasm, or both types of nucleic acids simultaneously.",
            "All five kingdoms represent cellular life; viruses exhibit characteristics between living and non-living states.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Review the diagnostic requirements for Whittaker's five kingdoms (cellular organization, metabolism, self-replication).\n"
            "Step 2: Note that viruses are acellular particles possessing only a nucleic acid core (DNA or RNA) enclosed in a protein capsid.\n"
            f"Step 3: Confirm the correct choice: {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify that viruses lack cellular organization.",
            "Step 2: Recognize their dependence on host metabolic machinery as obligate parasites.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_02_bacteriophage_structure_capsid_and_nucleic_core(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_bacteriophage_svg(seed)
    prompt = (
        "Bacteriophages are complex viruses that specifically infect bacterial host cells. "
        "Which pair correctly matches the functional role of the protein capsid and the tail fibres?"
    )
    correct = (
        "The protein capsid encloses and protects the viral genetic material (DNA), "
        "while the tail fibres recognise and bind to specific receptor sites on the bacterial cell wall."
    )
    distractors = [
        "The protein capsid produces ATP via aerobic respiration, while the tail fibres absorb glucose from the surrounding broth.",
        "The protein capsid conducts photosynthetic carbon fixation, while the tail fibres synthesise peptidoglycan.",
        "The protein capsid undergoes mitotic division, while the tail fibres pump water out of the virus.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_02",
        "archetype": "02_bacteriophage_structure_capsid_and_nucleic_core",
        "subskill": "02_bacteriophage_structure_capsid_and_nucleic_core",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["phage_organelle_fallacy", "capsid_function_misidentification"],
        "hints": [
            "The head capsule shields the viral genome, whereas the base extremities anchor to the host.",
            "Tail fibres act as molecular recognition keys docking onto bacterial surface proteins.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify the main structural elements of a T4 bacteriophage (icosahedral capsid head, tail sheath, baseplate, tail fibres).\n"
            "Step 2: Understand that the capsid encases the viral DNA, while tail fibres mediate attachment to the bacterium.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Relate capsid to genetic protection.",
            "Step 2: Relate tail fibres to bacterial host cell binding.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_03_hiv_virion_architecture_envelope_gp120_reverse_transcriptase(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_hiv_structure_svg(seed)
    prompt = (
        "Human Immunodeficiency Virus (HIV) is an enveloped retrovirus that attacks human immune cells. "
        "What is the specific catalytic role played by the enzyme reverse transcriptase during early infection?"
    )
    correct = (
        "Reverse transcriptase synthesises double-stranded viral DNA using the single-stranded viral RNA genome as a template, "
        "enabling subsequent integration into the host genome of CD4+ T-lymphocytes."
    )
    distractors = [
        "Reverse transcriptase hydrolyses the host cell membrane by digesting phospholipids into glycerol.",
        "Reverse transcriptase translates human mRNA directly into bacterial peptidoglycan.",
        "Reverse transcriptase neutralises human antibodies by oxidising hemoglobin in erythrocytes.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_03",
        "archetype": "03_hiv_virion_architecture_envelope_gp120_reverse_transcriptase",
        "subskill": "03_hiv_virion_architecture_envelope_gp120_reverse_transcriptase",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["retrovirus_enzyme_reversal_error", "hiv_host_cell_confusion"],
        "hints": [
            "Normal transcription proceeds from DNA to RNA; retroviruses reverse this flow.",
            "The enzyme converts viral RNA into complementary DNA (cDNA).",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Recognise HIV as a retrovirus with an RNA genome.\n"
            "Step 2: Recall that reverse transcriptase transcribes single-stranded RNA into double-stranded DNA.\n"
            f"Step 3: Conclude that {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify retroviral replication mechanism.",
            "Step 2: Note RNA-dependent DNA polymerase action.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_04_influenza_virus_structure_ha_na_spikes_antigenic_drift(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_influenza_svg(seed)
    prompt = (
        "Influenza viruses possess surface spikes known as Hemagglutinin (HA) and Neuraminidase (NA). "
        "Why must public health authorities design and administer updated influenza vaccines on an annual basis?"
    )
    correct = (
        "Frequent spontaneous mutations in the viral RNA genes produce minor structural changes in the HA and NA spikes "
        "(antigenic drift), preventing memory antibodies generated from previous vaccines from effectively neutralising new strains."
    )
    distractors = [
        "Influenza viruses transform into fungal mould spores whenever ambient winter temperatures drop below 10°C.",
        "The human body permanently loses all B-lymphocytes every 12 months, requiring new immune cells.",
        "Influenza vaccines are rapidly digested by stomach acid and must be re-injected as nutritional supplements.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_04",
        "archetype": "04_influenza_virus_structure_ha_na_spikes_antigenic_drift",
        "subskill": "04_influenza_virus_structure_ha_na_spikes_antigenic_drift",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["antigenic_drift_vs_antibiotic_resistance", "influenza_mutation_cause_confusion"],
        "hints": [
            "Focus on how RNA viruses mutate their surface glycoprotein spikes.",
            "Antigenic drift changes the 3D shape of viral antigens so older antibodies no longer bind tightly.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Understand that influenza has a segmented RNA genome prone to copying errors during replication.\n"
            "Step 2: These mutations cause antigenic drift of the surface antigens (HA and NA).\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Relate RNA replication mutations to antigenic drift.",
            "Step 2: Understand failure of pre-existing memory antibodies to recognise altered spikes.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_05_viral_replication_lytic_vs_lysogenic_cycle(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_lytic_cycle_svg(seed)
    prompt = (
        "During the lytic replication cycle of a bacteriophage, what critical physiological event marks the terminal lysis stage?"
    )
    correct = (
        "Phage-encoded lysozyme digests the peptidoglycan cell wall of the host bacterium from within, "
        "causing osmotic swelling, cell rupture, and the release of hundreds of newly formed infectious virions."
    )
    distractors = [
        "The host bacterium undergoes binary fission and divides into two healthy, uninfected daughter cells.",
        "The viral genome permanently incorporates into the host chromosome as a dormant, stable prophage.",
        "The virus absorbs nutrients from the bacterium and transforms into an autotrophic cyanobacterium.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_05",
        "archetype": "05_viral_replication_lytic_vs_lysogenic_cycle",
        "subskill": "05_viral_replication_lytic_vs_lysogenic_cycle",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["lytic_vs_lysogenic_confusion", "bacterial_lysis_mechanism_error"],
        "hints": [
            "Lytic refers to 'lysis' which means splitting or bursting open.",
            "Bacterial cell wall degradation leads to water influx and explosive release of mature phage.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Distinguish between lytic cycle (rapid host death and release) and lysogenic cycle (prophage dormancy).\n"
            "Step 2: Identify the action of phage lysozyme weakening the peptidoglycan wall to cause lysis.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify the final stage of the lytic cycle.",
            "Step 2: Understand enzymatic breakdown of the bacterial wall.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_06_bacterial_morphology_cocci_bacilli_spirilla_vibrio(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_bacterial_morphology_svg(seed)
    prompt = (
        "Bacteria exhibit distinct cellular shapes used in clinical microbiology for preliminary identification. "
        "Which set of terms accurately matches the four classical bacterial morphological categories?"
    )
    correct = (
        "Coccus (spherical), Bacillus (rod-shaped), Spirillum (spiral/helical), and Vibrio (comma-shaped)."
    )
    distractors = [
        "Amoeboid (lobed), Ciliate (hairy), Flagellate (whipped), and Sporozoan (spore-forming).",
        "Monocot (single-seeded), Dicot (two-seeded), Gymnosperm (naked-seeded), and Bryophyte (moss-like).",
        "Capsid (hexagonal), Envelope (membranous), Tail (tubular), and Frustule (siliceous).",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_06",
        "archetype": "06_bacterial_morphology_cocci_bacilli_spirilla_vibrio",
        "subskill": "06_bacterial_morphology_cocci_bacilli_spirilla_vibrio",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["bacterial_shape_terminology_error", "protist_vs_bacterial_morphology"],
        "hints": [
            "Spherical bacteria are cocci, rod bacteria are bacilli.",
            "Vibrio describes a curved comma, spirillum a rigid wave or corkscrew.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Review standard bacterial classifications under Kingdom Monera.\n"
            "Step 2: Connect the morphology terms: coccus = sphere, bacillus = rod, spirillum = spiral, vibrio = comma.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify spherical, rod, spiral, and comma shapes.",
            "Step 2: Match with Latin biological descriptors.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_07_bacterial_cell_ultrastructure_peptidoglycan_nucleoid_ribosome(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_bacterial_ultrastructure_svg(seed)
    prompt = (
        "In a typical bacillus bacterium, how is the genetic material organized relative to eukaryotic cells?"
    )
    correct = (
        "It consists of a single circular double-stranded DNA chromosome localized in an unenclosed cytoplasmic region "
        "called the nucleoid, lacking a nuclear membrane, nucleolus, and histone proteins."
    )
    distractors = [
        "It is organized into linear chromosomes surrounded by a double-membraned nuclear envelope with nuclear pores.",
        "It is located exclusively inside membrane-bound mitochondria and chloroplasts.",
        "It consists solely of fragmented single-stranded RNA molecules dissolved in a food vacuole.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_07",
        "archetype": "07_bacterial_cell_ultrastructure_peptidoglycan_nucleoid_ribosome",
        "subskill": "07_bacterial_cell_ultrastructure_peptidoglycan_nucleoid_ribosome",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["prokaryote_nucleus_fallacy", "bacterial_chromosome_structure_confusion"],
        "hints": [
            "Prokaryote translates to 'before nucleus' (pro = before, karyon = nut/kernel/nucleus).",
            "The DNA is an unshielded circular loop floating in the central cytoplasm.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify that bacteria are prokaryotes.\n"
            "Step 2: Recall that bacterial DNA forms a naked circular loop in the nucleoid without a nuclear envelope.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Contrast prokaryotic and eukaryotic nuclear arrangements.",
            "Step 2: Recognize nucleoid architecture.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_08_bacterial_plasmids_and_horizontal_gene_transfer(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_plasmid_transfer_svg(seed)
    prompt = (
        "In addition to their main chromosomal nucleoid, many bacteria contain small circular DNA rings known as plasmids. "
        "What is the medical importance of bacterial plasmids in clinical pharmacology?"
    )
    correct = (
        "Plasmids often carry antibiotic resistance genes that can replicate independently and be rapidly transferred "
        "between different bacteria via conjugation bridges, accelerating the spread of multi-drug resistant superbugs."
    )
    distractors = [
        "Plasmids produce human insulin naturally in wild soil to prevent diabetes in grazing herbivores.",
        "Plasmids digest viral capsids during pinocytosis to generate metabolic heat for endothermy.",
        "Plasmids replace the bacterial cell membrane when exposed to high hydrostatic pressure in oceans.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_08",
        "archetype": "08_bacterial_plasmids_and_horizontal_gene_transfer",
        "subskill": "08_bacterial_plasmids_and_horizontal_gene_transfer",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["plasmid_vs_nucleoid_confusion", "antibiotic_resistance_vector_error"],
        "hints": [
            "Plasmids are extrachromosomal circular DNA elements.",
            "They can be shared across bacterial cells through a conjugation sex pilus.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Define a plasmid as a self-replicating extrachromosomal DNA ring.\n"
            "Step 2: Connect plasmids with R-factors (resistance factors) and horizontal gene transfer via conjugation.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify plasmid structure and autonomy.",
            "Step 2: Explain role in disseminating drug resistance genes.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_09_bacterial_motility_flagellum_proton_gradient(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_flagellum_svg(seed)
    prompt = (
        "Many motile bacilli and spirilla swim through aqueous media using one or more flagella. "
        "What mechanism powers the mechanical movement of the bacterial flagellar motor?"
    )
    correct = (
        "A flow of hydrogen ions (protons) across the plasma membrane down an electrochemical gradient "
        "drives the rotation of the basal body rings like a miniature turbine, turning the helical filament."
    )
    distractors = [
        "ATP hydrolysis causes alternating contractions of actin and myosin muscle fibres inside the cell wall.",
        "Amoeboid cytoplasmic streaming creates pseudopodial waves that push the flagellar shaft forward.",
        "Direct absorption of atmospheric nitrogen gas generates pressurized bubbles that propel the organism.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_09",
        "archetype": "09_bacterial_motility_flagellum_proton_gradient",
        "subskill": "09_bacterial_motility_flagellum_proton_gradient",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["prokaryotic_vs_eukaryotic_flagellum_error", "bacterial_motor_energy_source"],
        "hints": [
            "Bacterial flagella rotate like boat propellers rather than whip back and forth like eukaryotic cilia.",
            "The basal motor is driven by proton motive force across the inner membrane.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Understand that bacterial flagella feature a basal motor anchored in the membrane and wall.\n"
            "Step 2: Recall that rotation is energized by proton influx down a concentration gradient.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify rotary nature of the flagellar basal body.",
            "Step 2: Connect proton motive force to rotation.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_10_bacterial_binary_fission_and_exponential_growth(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    n_hours = r.choice([2, 3, 4])
    gen_time_mins = 30
    divisions = (n_hours * 60) // gen_time_mins
    final_count = 1 * (2 ** divisions)
    prompt = (
        f"Under optimal environmental conditions (adequate warmth, moisture, and nutrients), a single bacterium "
        f"with a generation time of {gen_time_mins} minutes reproduces by binary fission. "
        f"Assuming unconstrained exponential reproduction, how many bacterial cells will be produced from that single cell after {n_hours} hours?"
    )
    correct = f"{final_count} bacterial cells (resulting from {divisions} consecutive rounds of binary fission, calculated as 2^{divisions})."
    distractors = [
        f"{divisions * 2} bacterial cells (calculated as {divisions} x 2 linear additions).",
        f"{n_hours * 10} bacterial cells (calculated by multiplying time by ten).",
        f"{final_count // 4} bacterial cells (because 75% of daughter cells undergo meiotic reduction).",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    svg = _build_binary_fission_svg(seed)
    return {
        "id": f"ls11_micro_{seed}_10",
        "archetype": "10_bacterial_binary_fission_and_exponential_growth",
        "subskill": "10_bacterial_binary_fission_and_exponential_growth",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "quantitative_calculation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["exponential_vs_linear_growth_confusion", "generation_time_calculation_error"],
        "hints": [
            f"Calculate the number of generation cycles: ({n_hours} x 60 min) / {gen_time_mins} min = {divisions} cycles.",
            f"Binary fission doubles the population every cycle: N = 2^{divisions}.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Determine total minutes: {n_hours} hours x 60 = {n_hours * 60} minutes.\n"
            f"Step 2: Determine number of generation cycles: {n_hours * 60} / {gen_time_mins} = {divisions} divisions.\n"
            f"Step 3: Calculate population size: N = 2^{divisions} = {final_count} cells.\n"
            f"Step 4: Select {correct}."
        ),
        "solution_steps": [
            f"Step 1: Compute {divisions} fission cycles.",
            f"Step 2: Evaluate 2^{divisions} = {final_count}.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_11_bacterial_endospore_formation_and_survival(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_endospore_svg(seed)
    prompt = (
        "Species belonging to the bacterial genera Bacillus and Clostridium can survive extreme ecological stress "
        "(such as boiling temperatures, extreme desiccation, and chemical disinfectants) by forming endospores. "
        "Which statement accurately describes the biological nature and function of an endospore?"
    )
    correct = (
        "An endospore is a highly dehydrated, multi-layered protective dormant structure containing the bacterial genome and "
        "dipicolinic acid, enabling survival across unfavourable conditions until suitable growth factors return."
    )
    distractors = [
        "An endospore is a reproductive gamete that undergoes sexual fertilisation with another bacterial spore.",
        "An endospore is a toxic crystal secreted outside the cell to dissolve host plant root hair cells.",
        "An endospore is a photosynthetic plastid that generates glucose using ultraviolet radiation.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_11",
        "archetype": "11_bacterial_endospore_formation_and_survival",
        "subskill": "11_bacterial_endospore_formation_and_survival",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["endospore_as_reproductive_spore_fallacy", "endospore_metabolism_confusion"],
        "hints": [
            "Endospores are survival structures, not a means of population multiplication (one cell yields one spore).",
            "They are dehydrated cores protected by thick peptidoglycan cortex and protein coats.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Understand that endospores are specialized resting structures for harsh conditions, not reproduction.\n"
            "Step 2: Recognize the role of dipicolinic acid and dehydration in conferring thermal and chemical resistance.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Define endospore as a protective dormant state.",
            "Step 2: Differentiate from fungal reproductive spores.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_12_bacterial_nutritional_modes_autotrophic_vs_heterotrophic(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_bacterial_nutrition_svg(seed)
    prompt = (
        "Bacteria display immense metabolic diversity, encompassing both autotrophic and heterotrophic nutritional pathways. "
        "Which example accurately pairs a bacterial group with its correct nutritional mechanism?"
    )
    correct = (
        "Chemoautotrophs (e.g. Nitrobacter): oxidise inorganic chemical compounds such as nitrites to synthesize organic nutrients from CO2."
    )
    distractors = [
        "Photoautotrophs (e.g. Escherichia coli): ingest solid multicellular insect prey by phagocytosis in human intestines.",
        "Saprotrophs (e.g. Cyanobacteria): absorb light using chlorophyll to convert atmospheric nitrogen into helium.",
        "Parasites (e.g. Rhizobium): destroy host leguminous root cells and kill the plant within 48 hours.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_12",
        "archetype": "12_bacterial_nutritional_modes_autotrophic_vs_heterotrophic",
        "subskill": "12_bacterial_nutritional_modes_autotrophic_vs_heterotrophic",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["chemoautotroph_vs_photoautotroph_confusion", "bacterial_trophic_misclassification"],
        "hints": [
            "Chemoautotrophs use chemical energy from inorganic minerals rather than light energy.",
            "Nitrifying bacteria such as Nitrosomonas and Nitrobacter are classical chemoautotrophs.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Review autotrophic categories: photoautotrophs (use light) vs chemoautotrophs (oxidise inorganic ions like ammonia/nitrite).\n"
            "Step 2: Evaluate options: Nitrobacter oxidises nitrite to nitrate for chemical energy.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Define chemoautotrophic nutrition.",
            "Step 2: Identify Nitrobacter as a soil chemoautotroph.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_13_protista_overview_unicellular_eukaryotes_and_polyphyly(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_protista_overview_svg(seed)
    prompt = (
        "Organisms assigned to Kingdom Protista are extraordinarily diverse and lack a single unified evolutionary origin. "
        "What diagnostic cytological characteristic is shared by all protists that distinguishes them from Kingdom Monera?"
    )
    correct = (
        "Protists are eukaryotic organisms possessing true membrane-bound nuclei and compartmentalized organelles, "
        "whereas Monerans are prokaryotic organisms lacking nuclear membranes."
    )
    distractors = [
        "Protists are acellular infectious nucleic acid filaments that lack capsids.",
        "Protists possess peptidoglycan cell walls identical to Gram-positive bacteria.",
        "Protists are all obligate anaerobic chemoautotrophs living inside volcanic thermal vents.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_13",
        "archetype": "13_protista_overview_unicellular_eukaryotes_and_polyphyly",
        "subskill": "13_protista_overview_unicellular_eukaryotes_and_polyphyly",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["protist_prokaryote_confusion", "eukaryotic_compartmentalization_error"],
        "hints": [
            "Protists belong to Domain Eukarya along with Fungi, Plantae, and Animalia.",
            "They possess a true nucleus surrounded by a double nuclear envelope.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Distinguish Kingdom Monera (prokaryotic) from Protista (eukaryotic).\n"
            "Step 2: Recall that eukaryotic cells feature a membrane-bound nucleus and organelles.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify eukaryotic status of Protista.",
            "Step 2: Contrast with prokaryotic Monera.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_14_amoeba_proteus_pseudopodia_phagocytosis_vacuoles(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_amoeba_anatomy_svg(seed)
    prompt = (
        "Amoeba proteus is a freshwater protozoan that continuously extends blunt cytoplasmic projections called pseudopodia. "
        "What critical physiological role is performed by its contractile vacuole?"
    )
    correct = (
        "Osmoregulation: it collects excess water entering the cytoplasm via osmosis from the hypotonic freshwater environment "
        "and expels it through the cell membrane, preventing osmotic cytolysis (cell bursting)."
    )
    distractors = [
        "Cellular respiration: it absorbs atmospheric nitrogen to generate ATP through photophosphorylation.",
        "Reproduction: it produces haploid flagellated spores that disperse across dry terrestrial soils.",
        "Protein synthesis: it translates nuclear mRNA into structural keratin filaments.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_14",
        "archetype": "14_amoeba_proteus_pseudopodia_phagocytosis_vacuoles",
        "subskill": "14_amoeba_proteus_pseudopodia_phagocytosis_vacuoles",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["contractile_vacuole_function_confusion", "hypotonic_osmosis_error"],
        "hints": [
            "Freshwater has a higher water potential than the amoeba's cytoplasm.",
            "Water constantly enters by osmosis; the contractile vacuole acts as a periodic bilge pump.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Analyze the osmotic challenge of living in hypotonic freshwater (continuous endosmosis).\n"
            "Step 2: Recognize that without a rigid cell wall, the contractile vacuole must actively pump out excess water.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Understand osmoregulation in naked freshwater protists.",
            "Step 2: Identify contractile vacuole pulsing mechanism.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_15_paramecium_caudatum_ciliary_propulsion_oral_groove(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_paramecium_anatomy_svg(seed)
    prompt = (
        "Paramecium caudatum possesses two distinct nuclei (nuclear dimorphism): a large macronucleus and a small micronucleus. "
        "Which statement accurately delineates the respective functional specialisations of these two nuclei?"
    )
    correct = (
        "The polyploid macronucleus regulates daily cellular metabolism, transcription, and protein synthesis, "
        "while the diploid micronucleus carries genetic material exchanged during sexual reproduction (conjugation)."
    )
    distractors = [
        "The macronucleus conducts photosynthesis in darkness, while the micronucleus secretes digestive exoenzymes into the water.",
        "The macronucleus pumps water out of the cell, while the micronucleus spins the flagellar rotary motor.",
        "The macronucleus forms the external pellicle, while the micronucleus stores starch granules.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_15",
        "archetype": "15_paramecium_caudatum_ciliary_propulsion_oral_groove",
        "subskill": "15_paramecium_caudatum_ciliary_propulsion_oral_groove",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["nuclear_dimorphism_confusion", "paramecium_conjugation_misunderstanding"],
        "hints": [
            "The macronucleus is vegetative (runs day-to-day cell housekeeping).",
            "The micronucleus is reproductive (involved in meiosis and genetic exchange during conjugation).",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Define nuclear dimorphism in ciliated protozoa like Paramecium.\n"
            "Step 2: Assign metabolic vegetative control to the macronucleus and hereditary transmission to the micronucleus.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify roles of macronucleus and micronucleus.",
            "Step 2: Confirm vegetative vs reproductive division of labor.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_16_euglena_gracilis_mixotrophy_pellicle_flagellum_eyespot(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_euglena_anatomy_svg(seed)
    prompt = (
        "Euglena gracilis is categorized ecologically and biologically as a mixotrophic protist. "
        "What nutritional adaptability does this classification signify?"
    )
    correct = (
        "In the presence of light, it performs autotrophic photosynthesis using chloroplasts; in the absence of light, "
        "it switches to heterotrophic nutrition by absorbing dissolved organic compounds through its cell surface."
    )
    distractors = [
        "It feeds exclusively on living mammalian blood cells during the day and turns into a bacterial spore at night.",
        "It undergoes chemosynthetic nitrogen fixation in aerobic waters and alcoholic fermentation in anaerobic mud.",
        "It relies permanently on endoparasitic tapeworms to synthesize carbohydrates.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_16",
        "archetype": "16_euglena_gracilis_mixotrophy_pellicle_flagellum_eyespot",
        "subskill": "16_euglena_gracilis_mixotrophy_pellicle_flagellum_eyespot",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["mixotrophy_definition_error", "euglena_plant_vs_animal_status"],
        "hints": [
            "Mixotrophy combines autotrophy (self-feeding) and heterotrophy (feeding on others).",
            "Euglena can survive in light via chloroplasts and in darkness by saprotrophic absorption.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Define mixotrophic nutrition (dual autotrophic/heterotrophic capacity).\n"
            "Step 2: Connect Euglena's chloroplasts (photosynthesis in light) and saprotrophic absorption in darkness.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify phototrophic and heterotrophic modes in Euglena.",
            "Step 2: Conclude environmental light-dependent switching.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_17_phytoplankton_diatoms_dinoflagellates_marine_primary_production(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_phytoplankton_svg(seed)
    prompt = (
        "Marine phytoplankton, comprising predominantly microscopic diatoms and dinoflagellates, "
        "float in the sunlit photic zone of oceans and freshwater lakes. "
        "What planetary ecological service is primarily attributed to phytoplankton communities?"
    )
    correct = (
        "They form the base of marine aquatic trophic pyramids as primary producers, "
        "fixing immense quantities of carbon dioxide and generating over 50% of the Earth's total atmospheric oxygen."
    )
    distractors = [
        "They act as pathogenic parasites that exterminate commercial marine fish stocks through obligate predation.",
        "They decompose oceanic tectonic plates into soluble calcium carbonate sand.",
        "They consume all dissolved oxygen in marine surface waters to create anaerobic dead zones.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_17",
        "archetype": "17_phytoplankton_diatoms_dinoflagellates_marine_primary_production",
        "subskill": "17_phytoplankton_diatoms_dinoflagellates_marine_primary_production",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["phytoplankton_ecological_significance_error", "marine_primary_producer_confusion"],
        "hints": [
            "Phyto- refers to plant-like photosynthetic organisms.",
            "Phytoplankton produce more planetary oxygen than all terrestrial rainforests combined.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify phytoplankton as photosynthetic protists in the epipelagic ocean zone.\n"
            "Step 2: Recognize their foundational role in aquatic food webs and global photosynthetic oxygen release.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Define phytoplankton as primary producers.",
            "Step 2: Recognize global oxygen and carbon cycle contribution.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_18_algae_seaweeds_agar_extraction_gelidium(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_gelidium_agar_svg(seed)
    prompt = (
        "Along the rocky intertidal coastline of South Africa, the red seaweed Gelidium pristoides is commercially harvested. "
        "What valuable microbiological substance is industrially extracted from this macroalga, and why is it preferred over gelatin?"
    )
    correct = (
        "Agar-agar: a sulfated galactan polysaccharide that forms a firm, transparent gel melting at 85°C and remaining solid at 37°C, "
        "which cannot be digested or degraded by the vast majority of cultured microorganisms."
    )
    distractors = [
        "Penicillin: a bactericidal antibiotic that sterilizes bacterial growth plates completely.",
        "Insulin: a polypeptide hormone that regulates blood glucose when smeared onto agar plates.",
        "Cellulose: a structural fibrous polymer that bacteria consume as their primary source of nitrogen.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_18",
        "archetype": "18_algae_seaweeds_agar_extraction_gelidium",
        "subskill": "18_algae_seaweeds_agar_extraction_gelidium",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["agar_source_misidentification", "gelatin_vs_agar_microbiology_error"],
        "hints": [
            "Gelidium is a Rhodophyte (red alga) known for producing a solidifying agent.",
            "Agar provides a solid physical matrix that stays firm at 37°C incubator temperatures.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify Gelidium as the source of agar-agar in South Africa.\n"
            "Step 2: Understand that agar resists microbial enzyme degradation and remains solid at 37°C.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Link Gelidium to agar extraction.",
            "Step 2: Identify thermal and biological stability in microbiology.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_19_fungi_structural_organization_hyphae_mycelium_chitin(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_fungi_hyphae_svg(seed)
    prompt = (
        "Organisms in Kingdom Fungi share unique biochemical and anatomical attributes. "
        "Which structural polymer constitutes the primary component of fungal cell walls, distinguishing fungi from plants?"
    )
    correct = (
        "Chitin, a tough, nitrogenous polysaccharide microfibril matrix that also forms the exoskeleton of arthropods."
    )
    distractors = [
        "Cellulose, a non-nitrogenous glucose polymer found in plant cell walls.",
        "Peptidoglycan, a cross-linked disaccharide peptide polymer exclusive to bacterial cell walls.",
        "Keratin, a fibrous structural protein found in mammalian hair and bird feathers.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_19",
        "archetype": "19_fungi_structural_organization_hyphae_mycelium_chitin",
        "subskill": "19_fungi_structural_organization_hyphae_mycelium_chitin",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["fungal_wall_cellulose_misconception", "peptidoglycan_vs_chitin_confusion"],
        "hints": [
            "Plants have cellulose; bacteria have peptidoglycan.",
            "Fungi possess the same structural carbohydrate found in insect exoskeletons: chitin.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Contrast cell wall biochemistry across kingdoms: Monera = peptidoglycan, Plantae = cellulose, Fungi = chitin.\n"
            "Step 2: Recall that chitin is a polymer of N-acetylglucosamine.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify fungal cell wall polymer.",
            "Step 2: Differentiate from cellulose and peptidoglycan.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_20_rhizopus_stolonifer_bread_mould_anatomy_sporangia(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_rhizopus_anatomy_svg(seed)
    prompt = (
        "When examining black bread mould (Rhizopus stolonifer), distinct specialized hyphae are observed. "
        "Which hyphal structure anchors the fungal mycelium into the bread and secretes digestive enzymes?"
    )
    correct = (
        "Rhizoids: root-like branched hyphae that penetrate the bread substrate, secrete digestive exoenzymes, "
        "and absorb the resulting dissolved sugars and amino acids."
    )
    distractors = [
        "Stolons: aerial horizontal hyphae that release airborne haploid spores into the wind.",
        "Sporangiophores: specialized photosynthetic stalks that synthesize sucrose from carbon dioxide.",
        "Capsids: proteinaceous geometric coats that inject viral DNA into the bread crumbs.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_20",
        "archetype": "20_rhizopus_stolonifer_bread_mould_anatomy_sporangia",
        "subskill": "20_rhizopus_stolonifer_bread_mould_anatomy_sporangia",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["rhizopus_hyphal_specialisation_error", "rhizoid_vs_stolon_confusion"],
        "hints": [
            "Rhizoids resemble miniature roots penetrating deep into the food source.",
            "Stolons creep along the surface; sporangiophores grow vertically to hold sporangia.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify the three hyphal types in Rhizopus (stolons, sporangiophores, rhizoids).\n"
            "Step 2: Recognize that rhizoids penetrate the substrate for extracellular digestion and nutrient absorption.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify rhizoid morphological location and function.",
            "Step 2: Confirm nutrient absorption and anchoring role.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_21_yeast_saccharomyces_cerevisiae_budding_and_unicellularity(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_yeast_budding_svg(seed)
    prompt = (
        "Baker's and brewer's yeast (Saccharomyces cerevisiae) is a unicellular ascomycete fungus. "
        "Under favourable, nutrient-rich environmental conditions, by which cellular process does yeast reproduce asexually?"
    )
    correct = (
        "Budding: an asymmetric asexual cell division where a small daughter protuberance forms on the parent cell wall, "
        "receives a mitotic nucleus, enlarges, and pinches off, leaving a permanent chitinous bud scar."
    )
    distractors = [
        "Binary fission: equal symmetrical splitting into two prokaryotic cells devoid of nuclei.",
        "Sporogenesis: formation of macroscopic seeds inside an enclosed ovary after insect pollination.",
        "Fragmentation: accidental mechanical shearing of filamentous multicellular roots.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_21",
        "archetype": "21_yeast_saccharomyces_cerevisiae_budding_and_unicellularity",
        "subskill": "21_yeast_saccharomyces_cerevisiae_budding_and_unicellularity",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["yeast_budding_vs_binary_fission", "yeast_prokaryote_misconception"],
        "hints": [
            "Yeast is an asymmetric eukaryotic divider.",
            "The outgrowth is called a bud which pinches off from the parent cell.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Understand that yeasts are unicellular fungi that undergo budding.\n"
            "Step 2: Note that budding is unequal cytokinesis leaving a visible bud scar on the parent cell.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify asexual budding in yeast.",
            "Step 2: Contrast with symmetric prokaryotic binary fission.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_22_fungal_saprotrophic_nutrition_extracellular_enzymes(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_saprotrophic_digestion_svg(seed)
    prompt = (
        "Fungi are obligate absorptive heterotrophs displaying saprotrophic nutrition. "
        "What sequence of events defines extracellular digestion in saprotrophic fungi?"
    )
    correct = (
        "Hyphae secrete hydrolytic digestive enzymes directly onto dead organic matter, "
        "converting insoluble polymers into soluble simple nutrients externally, which are then absorbed across the fungal cell wall."
    )
    distractors = [
        "Fungi ingest large organic solid particles whole via phagocytosis and digest them internally inside acidic food vacuoles.",
        "Fungi produce carbohydrates internally using chlorophyll and solar energy via the Calvin cycle.",
        "Fungi absorb nitrogen gas directly through spiracles and convert it to glycogen without enzymes.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_22",
        "archetype": "22_fungal_saprotrophic_nutrition_extracellular_enzymes",
        "subskill": "22_fungal_saprotrophic_nutrition_extracellular_enzymes",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["extracellular_vs_intracellular_digestion_error", "fungal_ingestion_fallacy"],
        "hints": [
            "Fungi do not have mouths or gut cavities; digestion happens outside the body.",
            "Enzymes are pumped out, and digested liquid nutrients are sucked back in.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Define saprotrophic nutrition in fungi.\n"
            "Step 2: Identify external enzyme secretion followed by absorptive transport of dissolved monomers.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Understand extracellular digestion mechanism.",
            "Step 2: Contrast with internal ingestion in animals.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_23_ecological_decomposers_carbon_and_nutrient_recycling(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_decomposers_cycle_svg(seed)
    prompt = (
        "Bacteria and fungi constitute the predominant biological decomposers in terrestrial and aquatic ecosystems. "
        "What catastrophic consequence would occur within an ecosystem if all microbial decomposers were suddenly eradicated?"
    )
    correct = (
        "Dead organic matter and metabolic wastes would accumulate without breaking down, and bioavailable mineral nutrients "
        "(such as nitrates and phosphates) would remain permanently sequestered, starving autotrophs and crashing primary productivity."
    )
    distractors = [
        "Atmospheric oxygen levels would instantaneously rise to 99%, causing uncontrolled global forest fires.",
        "All plants would mutate into carnivorous heterotrophs within three days.",
        "Terrestrial soil temperatures would plunge to absolute zero due to lack of microbial body heat.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_23",
        "archetype": "23_ecological_decomposers_carbon_and_nutrient_recycling",
        "subskill": "23_ecological_decomposers_carbon_and_nutrient_recycling",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["decomposer_ecological_role_misconception", "nutrient_recycling_importance"],
        "hints": [
            "Decomposers close the nutrient loop in biogeochemical cycles.",
            "Without decomposition, all essential minerals stay locked up in dead carcasses and fallen leaves.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Recognize decomposers as mineralisers in ecosystems.\n"
            "Step 2: Understand that nutrient recycling returns locked organic nitrogen and phosphorus back to soil autotrophs.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify mineralisation role of bacteria and fungi.",
            "Step 2: Deduce ecological collapse caused by nutrient lockup.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_24_nitrogen_cycle_rhizobium_root_nodules_and_nitrifiers(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_nitrogen_cycle_svg(seed)
    prompt = (
        "Although Earth's atmosphere consists of approximately 78% nitrogen gas (N2), higher plants cannot absorb N2 directly. "
        "In what chemical form do plants absorb nitrogen from the soil solution, and which microbial process produces it?"
    )
    correct = (
        "Nitrates (NO3-), produced when soil nitrifying bacteria (such as Nitrosomonas and Nitrobacter) oxidise ammonia into nitrites and nitrates."
    )
    distractors = [
        "Insoluble atmospheric N2 gas, absorbed directly through stomata by active transport.",
        "Toxic nitrites (NO2-), produced when denitrifiers convert urea directly into hydrogen cyanide.",
        "Pure elemental nitrogen crystals, precipitated by fungi in root xylem vessels.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_24",
        "archetype": "24_nitrogen_cycle_rhizobium_root_nodules_and_nitrifiers",
        "subskill": "24_nitrogen_cycle_rhizobium_root_nodules_and_nitrifiers",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["nitrogen_assimilation_form_confusion", "nitrification_bacterial_identity_error"],
        "hints": [
            "Plants cannot break the triple covalent bond of atmospheric N2.",
            "They absorb soluble nitrates (NO3-) formed by sequential nitrification.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify that plants require nitrogen for protein synthesis in the form of nitrates.\n"
            "Step 2: Review nitrification: Ammonia -> Nitrites (Nitrosomonas) -> Nitrates (Nitrobacter).\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify nitrate as the plant-usable form of nitrogen.",
            "Step 2: Recognize nitrifying bacteria as the producers of soil nitrates.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_25_symbiotic_triad_mutualism_commensalism_parasitism(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_symbiotic_triad_svg(seed)
    prompt = (
        "Symbiosis describes intimate, long-term biological interactions between two distinct species. "
        "Which classification accurately pairs the symbiotic relationship type with its net biological impact on both participants?"
    )
    correct = (
        "Mutualism (+/+ both benefit); Commensalism (+/0 one benefits, other unaffected); Parasitism (+/- parasite benefits, host harmed)."
    )
    distractors = [
        "Mutualism (+/- one dies); Commensalism (-/- both suffer severe harm); Parasitism (+/+ both organisms achieve optimal reproduction).",
        "Mutualism (0/0 neither gains anything); Commensalism (+/+ both benefit); Parasitism (+/0 one benefits, host neutral).",
        "Mutualism (+/- host harmed); Commensalism (+/+ both benefit); Parasitism (0/0 completely inactive relationship).",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_25",
        "archetype": "25_symbiotic_triad_mutualism_commensalism_parasitism",
        "subskill": "25_symbiotic_triad_mutualism_commensalism_parasitism",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["symbiosis_definition_confusion", "commensalism_vs_mutualism_error"],
        "hints": [
            "Mutual means both gain (+/+).",
            "Commensal means one gains and the other is indifferent (+/0).",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Review definition of the three symbiotic classes.\n"
            "Step 2: Mutualism is (+/+), commensalism is (+/0), and parasitism is (+/-).\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Match mutualism with (+/+).",
            "Step 2: Match commensalism with (+/0) and parasitism with (+/-).",
            f"Step 3: Select {correct}.",
        ],
    }


# ---------------------------------------------------------------------------
# Registry Export Map (01 - 25)
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Any] = {
    "01_five_kingdoms_and_virus_placement_acellularity": builder_01_five_kingdoms_and_virus_placement_acellularity,
    "02_bacteriophage_structure_capsid_and_nucleic_core": builder_02_bacteriophage_structure_capsid_and_nucleic_core,
    "03_hiv_virion_architecture_envelope_gp120_reverse_transcriptase": builder_03_hiv_virion_architecture_envelope_gp120_reverse_transcriptase,
    "04_influenza_virus_structure_ha_na_spikes_antigenic_drift": builder_04_influenza_virus_structure_ha_na_spikes_antigenic_drift,
    "05_viral_replication_lytic_vs_lysogenic_cycle": builder_05_viral_replication_lytic_vs_lysogenic_cycle,
    "06_bacterial_morphology_cocci_bacilli_spirilla_vibrio": builder_06_bacterial_morphology_cocci_bacilli_spirilla_vibrio,
    "07_bacterial_cell_ultrastructure_peptidoglycan_nucleoid_ribosome": builder_07_bacterial_cell_ultrastructure_peptidoglycan_nucleoid_ribosome,
    "08_bacterial_plasmids_and_horizontal_gene_transfer": builder_08_bacterial_plasmids_and_horizontal_gene_transfer,
    "09_bacterial_motility_flagellum_proton_gradient": builder_09_bacterial_motility_flagellum_proton_gradient,
    "10_bacterial_binary_fission_and_exponential_growth": builder_10_bacterial_binary_fission_and_exponential_growth,
    "11_bacterial_endospore_formation_and_survival": builder_11_bacterial_endospore_formation_and_survival,
    "12_bacterial_nutritional_modes_autotrophic_vs_heterotrophic": builder_12_bacterial_nutritional_modes_autotrophic_vs_heterotrophic,
    "13_protista_overview_unicellular_eukaryotes_and_polyphyly": builder_13_protista_overview_unicellular_eukaryotes_and_polyphyly,
    "14_amoeba_proteus_pseudopodia_phagocytosis_vacuoles": builder_14_amoeba_proteus_pseudopodia_phagocytosis_vacuoles,
    "15_paramecium_caudatum_ciliary_propulsion_oral_groove": builder_15_paramecium_caudatum_ciliary_propulsion_oral_groove,
    "16_euglena_gracilis_mixotrophy_pellicle_flagellum_eyespot": builder_16_euglena_gracilis_mixotrophy_pellicle_flagellum_eyespot,
    "17_phytoplankton_diatoms_dinoflagellates_marine_primary_production": builder_17_phytoplankton_diatoms_dinoflagellates_marine_primary_production,
    "18_algae_seaweeds_agar_extraction_gelidium": builder_18_algae_seaweeds_agar_extraction_gelidium,
    "19_fungi_structural_organization_hyphae_mycelium_chitin": builder_19_fungi_structural_organization_hyphae_mycelium_chitin,
    "20_rhizopus_stolonifer_bread_mould_anatomy_sporangia": builder_20_rhizopus_stolonifer_bread_mould_anatomy_sporangia,
    "21_yeast_saccharomyces_cerevisiae_budding_and_unicellularity": builder_21_yeast_saccharomyces_cerevisiae_budding_and_unicellularity,
    "22_fungal_saprotrophic_nutrition_extracellular_enzymes": builder_22_fungal_saprotrophic_nutrition_extracellular_enzymes,
    "23_ecological_decomposers_carbon_and_nutrient_recycling": builder_23_ecological_decomposers_carbon_and_nutrient_recycling,
    "24_nitrogen_cycle_rhizobium_root_nodules_and_nitrifiers": builder_24_nitrogen_cycle_rhizobium_root_nodules_and_nitrifiers,
    "25_symbiotic_triad_mutualism_commensalism_parasitism": builder_25_symbiotic_triad_mutualism_commensalism_parasitism,
}

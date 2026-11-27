"""Grade 11 Life Sciences: Biodiversity and Classification of Microorganisms (Archetypes 26-50)

Grounding:
  - curriculum_docs_auto/LifeSciences_Gr11/Term 1/01. Biodiversity and classification of microorganisms.md
  - CAPS Life Sciences Grade 11 Term 1: Biodiversity and classification of microorganisms
  - Diagram Policy: VECTOR_2D_OR_GRAPH with publication-grade, seed-varied inline vector SVGs.

Covers Archetypes 26 to 50:
  26: Lichen mutualism: composite anatomy of mycobiont and photobiont as ecological pioneer species [Vector SVG]
  27: Mycorrhizal fungal associations: subterranean root nutrient absorption and plant growth enhancement [Vector SVG]
  28: Mutualistic gut microbiome: E. coli vitamin K synthesis and ruminant rumen cellulose fermentation [Vector SVG]
  29: Traditional biotechnology: anaerobic alcoholic fermentation by yeast in brewing, winemaking, and baking [Vector SVG]
  30: Traditional biotechnology: lactic acid bacterial fermentation in cheese, yoghurt, and amasi (maas) [Vector SVG]
  31: Modern genetic engineering: recombinant DNA technology and human insulin production in E. coli [Vector SVG]
  32: Antibiotic history: Alexander Fleming's 1928 discovery of penicillin from Penicillium mould [Vector SVG]
  33: Pharmacological mechanisms of antibiotic action: bacterial cell walls, ribosomes, and membranes [Vector SVG]
  34: Natural selection and evolution of antibiotic resistance in bacterial populations (superbugs) [Vector SVG]
  35: Antiviral agents versus antibiotics: selective toxicity and biochemical limitations in virus control [Vector SVG]
  36: Plant immune defences: structural physical barriers, wounds, and systemic salicylic acid responses [Vector SVG]
  37: Animal non-specific external defences: stratified skin, gastric acid, lysozyme, and respiratory mucus [Vector SVG]
  38: Cellular non-specific internal defences: macrophage phagocytosis and phagolysosome enzymatic lysis [Vector SVG]
  39: Adaptive humoral immunity: Y-shaped antibody (immunoglobulin) structure and antigen binding [Vector SVG]
  40: B-lymphocyte activation: clonal selection, antibody-secreting plasma cells, and long-lived memory B-cells [Vector SVG]
  41: T-lymphocyte cell-mediated immunity: CD4+ helper T-cells and CD8+ cytotoxic killer T-cells [Vector SVG]
  42: Vaccine immunology: primary versus secondary booster antibody response kinetics graph [Vector SVG]
  43: Four-way classification of immunity: natural active, artificial active, natural passive, artificial passive [Vector SVG]
  44: Pathogenic viral pathology: HIV/AIDS transmission, destruction of CD4+ T-cells, and opportunistic infections [Vector SVG]
  45: Pathogenic bacterial disease: Mycobacterium tuberculosis pathology, aerosol transmission, and DOTS strategy [Vector SVG]
  46: Pathogenic bacterial disease: Vibrio cholerae enterotoxin, dehydration, and oral rehydration therapy [Vector SVG]
  47: Pathogenic protozoan disease: Plasmodium life cycle in female Anopheles mosquitoes and malaria vector management [Vector SVG]
  48: Pathogenic fungal diseases: Candida albicans thrush and Tinea pedis (athlete's foot) [Vector SVG]
  49: Scientific investigation: Kirby-Bauer antibiotic disc diffusion assay measuring clear zones of inhibition [Vector SVG]
  50: Scientific investigation: environmental growth factors on microbial colonies (temperature and moisture) [Vector SVG]
"""

from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.life_sciences.ls11_microorganisms_common import (
    _build_lichen_anatomy_svg,
    _build_mycorrhizae_svg,
    _build_gut_microbiome_svg,
    _build_alcoholic_fermentation_svg,
    _build_lactic_fermentation_svg,
    _build_insulin_recombinant_svg,
    _build_fleming_penicillin_svg,
    _build_antibiotic_mechanisms_svg,
    _build_antibiotic_resistance_svg,
    _build_antivirals_vs_antibiotics_svg,
    _build_plant_defences_svg,
    _build_animal_first_line_svg,
    _build_phagocytosis_svg,
    _build_antibody_structure_svg,
    _build_b_cell_clonal_selection_svg,
    _build_t_cell_subsets_svg,
    _build_vaccine_response_graph_svg,
    _build_immunity_types_grid_svg,
    _build_hiv_pathology_svg,
    _build_tb_pathology_svg,
    _build_cholera_pathology_svg,
    _build_malaria_lifecycle_svg,
    _build_fungal_diseases_svg,
    _build_kirby_bauer_svg,
    _build_agar_factors_svg,
)






# Archetype Builders (26 - 50)
# ---------------------------------------------------------------------------

def builder_26_lichens_fungal_algal_photobiont_mutualism_pioneer_species(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_lichen_anatomy_svg(seed)
    prompt = (
        "Lichens represent an exemplary mutualistic relationship between a fungal partner (mycobiont) "
        "and a photosynthetic partner (photobiont, either green algae or cyanobacteria). "
        "What specific physiological benefit does each partner provide to the other?"
    )
    correct = (
        "The fungus provides physical structure, water retention, and mineral absorption from rock substrates, "
        "while the photosynthetic alga manufactures organic carbohydrates via photosynthesis."
    )
    distractors = [
        "The fungus synthesises chlorophyll for both organisms, while the alga burrows root systems deep into rock granite.",
        "The fungus conducts nitrogen fixation in volcanic vents, while the alga secretes protective keratin shells.",
        "The fungus injects viral DNA into the alga, and the alga digests the fungus completely after five days.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_26",
        "archetype": "26_lichens_fungal_algal_photobiont_mutualism_pioneer_species",
        "subskill": "26_lichens_fungal_algal_photobiont_mutualism_pioneer_species",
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
        "misconception_tags": ["lichen_organism_confusion", "mycobiont_vs_photobiont_roles"],
        "hints": [
            "A lichen is not a single organism, but a composite dual symbiotic association.",
            "Heterotrophic fungus gives shelter and water; autotrophic alga gives food.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify lichen components (mycobiont = fungus, photobiont = alga/cyanobacteria).\n"
            "Step 2: Note the mutual exchange: fungal moisture/protection and algal photosynthetic glucose.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Define lichen mutualism.",
            "Step 2: Delineate reciprocal nutritional contributions.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_27_mycorrhizal_associations_endomycorrhizae_ectomycorrhizae(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_mycorrhizae_svg(seed)
    prompt = (
        "In terrestrial forestry and agriculture, seedlings inoculated with mycorrhizal fungi display dramatically "
        "accelerated shoot and root growth compared to non-inoculated controls of the identical age. "
        "What mechanism explains this marked developmental advantage?"
    )
    correct = (
        "Fungal hyphae penetrate and sheath the plant roots, dramatically expanding the effective absorption surface area "
        "for poorly mobile soil nutrients (especially phosphorus and water) in exchange for plant-derived sugars."
    )
    distractors = [
        "The mycorrhizal fungi photosynthesise extra glucose in underground darkness and pump it directly into the xylem.",
        "The mycorrhizal fungi destroy competing earthworms and burrow holes that drain all ground water.",
        "The mycorrhizal fungi mutate the plant's chloroplast genes to increase leaf surface area tenfold.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_27",
        "archetype": "27_mycorrhizal_associations_endomycorrhizae_ectomycorrhizae",
        "subskill": "27_mycorrhizal_associations_endomycorrhizae_ectomycorrhizae",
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
        "misconception_tags": ["mycorrhiza_pathogen_misconception", "phosphorus_absorption_mechanism"],
        "hints": [
            "Mycorrhiza means 'fungus root' (myco = fungus, rhiza = root).",
            "Hyphae act as extensions of the root system, reaching soil pores root hairs cannot access.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Understand that mycorrhizae are mutualistic root-fungus associations.\n"
            "Step 2: Recognize the surface area expansion for mineral nutrient uptake, particularly inorganic phosphate.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify surface area expansion of mycorrhizal hyphae.",
            "Step 2: Connect to phosphate and water uptake in plants.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_28_gut_microbiome_escherichia_coli_vitamin_k_ruminant_cellulase(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_gut_microbiome_svg(seed)
    prompt = (
        "Human intestines harbour vast populations of commensal and mutualistic bacteria such as Escherichia coli. "
        "What critical physiological metabolite is produced by E. coli in the large intestine that benefits human health?"
    )
    correct = (
        "Vitamin K, an essential coenzyme required by the human liver to synthesise prothrombin and active blood clotting factors."
    )
    distractors = [
        "Hydrochloric acid, which sterilises incoming food in the colon.",
        "Insulin, which breaks down dietary cellulose into glycogen.",
        "Adrenaline, which stimulates involuntary peristaltic contractions during exercise.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_28",
        "archetype": "28_gut_microbiome_escherichia_coli_vitamin_k_ruminant_cellulase",
        "subskill": "28_gut_microbiome_escherichia_coli_vitamin_k_ruminant_cellulase",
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
        "misconception_tags": ["all_ecoli_pathogenic_fallacy", "vitamin_k_synthesis_source"],
        "hints": [
            "Most intestinal E. coli strains are harmless mutualists, not pathogens.",
            "They synthesize an essential lipid-soluble vitamin involved in hemostasis and clotting.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Recognize that normal gut E. coli strains establish mutualism with humans.\n"
            "Step 2: Recall that bacterial synthesis provides a major source of Vitamin K for hepatic clotting factor production.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify beneficial role of intestinal bacteria.",
            "Step 2: Connect E. coli to Vitamin K and blood clotting.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_29_biotechnology_yeast_alcoholic_fermentation_bread_beer_wine(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_alcoholic_fermentation_svg(seed)
    prompt = (
        "During industrial breadmaking, baker's yeast (Saccharomyces cerevisiae) is kneaded into dough and incubated in a warm proofer. "
        "What chemical product of alcoholic fermentation causes the bread dough to rise?"
    )
    correct = (
        "Carbon dioxide (CO2) gas, which forms expanding pockets trapped within the gluten protein matrix of the dough."
    )
    distractors = [
        "Ethanol, which solidifies into microscopic crystals that increase the dough's weight.",
        "Oxygen gas, which is released as yeast cells undergo autotrophic photosynthesis.",
        "Lactic acid, which dissolves the flour particles to make the dough completely liquid.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_29",
        "archetype": "29_biotechnology_yeast_alcoholic_fermentation_bread_beer_wine",
        "subskill": "29_biotechnology_yeast_alcoholic_fermentation_bread_beer_wine",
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
        "misconception_tags": ["bread_rising_chemical_agent_error", "alcohol_retention_in_bread_myth"],
        "hints": [
            "Fermentation produces both alcohol (ethanol) and gas.",
            "Gas bubbles trapped in the gluten network expand when baked, creating spongy bread texture.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Write equation for alcoholic fermentation: Glucose -> 2 Ethanol + 2 CO2 + 2 ATP.\n"
            "Step 2: Identify CO2 as the expanding gaseous agent that causes leavening.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify chemical byproducts of yeast anaerobic respiration.",
            "Step 2: Relate CO2 gas generation to dough expansion.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_30_biotechnology_lactic_acid_fermentation_cheese_yoghurt_maas(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_lactic_fermentation_svg(seed)
    prompt = (
        "In South Africa, traditional sour milk known as amasi (maas) and commercial yoghurt are produced by bacterial fermentation. "
        "Which biochemical process causes fresh milk to curdle and thicken into maas?"
    )
    correct = (
        "Lactobacillus bacteria ferment milk lactose into lactic acid, lowering the pH below 4.5, "
        "which denatures and coagulates soluble casein proteins into a semi-solid curd."
    )
    distractors = [
        "Yeast cells ferment milk fats into carbon monoxide gas, freezing the liquid milk solid.",
        "Cyanobacteria convert milk water into cellulose fibres through chemosynthesis.",
        "Viruses inject protein capsids into milk, crystallising the calcium into bone tissue.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_30",
        "archetype": "30_biotechnology_lactic_acid_fermentation_cheese_yoghurt_maas",
        "subskill": "30_biotechnology_lactic_acid_fermentation_cheese_yoghurt_maas",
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
        "misconception_tags": ["dairy_fermentation_bacterial_action", "casein_coagulation_mechanism"],
        "hints": [
            "Lactic acid lowers milk pH, souring it.",
            "Acidic conditions cause milk proteins (casein) to precipitate out as curds.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify the fermenting organism (Lactobacillus bacteria).\n"
            "Step 2: Understand the conversion of lactose to lactic acid causing casein coagulation.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify lactic acid production by bacteria.",
            "Step 2: Relate pH drop to protein curdling in amasi/cheese.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_31_recombinant_dna_technology_human_insulin_production_in_ecoli(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_insulin_recombinant_svg(seed)
    prompt = (
        "Recombinant DNA technology allows scientists to produce synthetic human insulin for diabetes mellitus management using bacteria. "
        "Which sequence accurately outlines the major chronological steps of this biotechnology?"
    )
    correct = (
        "1. Extract human insulin gene; 2. Cut bacterial plasmid using restriction enzyme; "
        "3. Splice gene into plasmid using DNA ligase; 4. Transform recombinant plasmid into E. coli; 5. Culture bacteria in fermentation vats."
    )
    distractors = [
        "1. Infect human pancreas with rabies virus; 2. Boil pancreas to extract proteins; 3. Inject boiled virus into patients.",
        "1. Feed E. coli sugar until they develop diabetes; 2. Extract antibiotics from E. coli; 3. Treat patients with penicillin.",
        "1. Freeze human insulin crystals; 2. Heat to 1000°C; 3. Condense gas into bacterial cell wall capsules.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_31",
        "archetype": "31_recombinant_dna_technology_human_insulin_production_in_ecoli",
        "subskill": "31_recombinant_dna_technology_human_insulin_production_in_ecoli",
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
        "misconception_tags": ["genetic_engineering_sequence_error", "recombinant_plasmid_construction_confusion"],
        "hints": [
            "Restriction enzyme cuts DNA; DNA ligase pastes it together.",
            "The modified plasmid is reintroduced into the host bacterium to express the protein.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Review recombinant DNA protocol for humulin synthesis.\n"
            "Step 2: Sequence: isolation of gene -> restriction cut of plasmid -> ligation -> transformation -> fermentation expression.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify restriction enzyme cutting and DNA ligase splicing.",
            "Step 2: Confirm transformation into host E. coli for expression.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_32_antibiotic_discovery_alexander_fleming_penicillium_notatum(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_fleming_penicillin_svg(seed)
    prompt = (
        "In 1928, Scottish bacteriologist Alexander Fleming made a serendipitous discovery on a contaminated agar petri dish. "
        "What biological observation led Fleming to deduce the existence of penicillin?"
    )
    correct = (
        "A contaminating green mould colony (Penicillium notatum) was surrounded by a clear, circular zone where "
        "Staphylococcus bacterial colonies had lysed and completely failed to grow."
    )
    distractors = [
        "Staphylococcus bacteria had completely engulfed and digested the fungal colony via phagocytosis.",
        "The agar nutrient jelly had turned into solid gold under the influence of fungal radiation.",
        "Viruses were observed emerging from the fungal hyphae to consume the agar plate.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_32",
        "archetype": "32_antibiotic_discovery_alexander_fleming_penicillium_notatum",
        "subskill": "32_antibiotic_discovery_alexander_fleming_penicillium_notatum",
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
        "misconception_tags": ["fleming_discovery_details_error", "penicillin_biological_source_confusion"],
        "hints": [
            "Penicillin was produced by a mould fungus that contaminated a bacterial culture.",
            "Fleming noticed a clear 'halo' or zone of inhibition around the mould where bacteria could not grow.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Recall Fleming's classic 1928 experiment with Staphylococcus and Penicillium.\n"
            "Step 2: Understand the bactericidal zone of inhibition indicating secretion of an antibacterial substance.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify the clear halo around Penicillium mould.",
            "Step 2: Deduce secretion of antibiotic substance into agar.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_33_mechanisms_of_antibiotic_action_bacterial_targets(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_antibiotic_mechanisms_svg(seed)
    prompt = (
        "Antibiotics exhibit selective toxicity, destroying pathogenic bacteria while causing negligible harm to human host cells. "
        "Why do beta-lactam antibiotics (such as penicillin) specifically kill bacteria without destroying human cells?"
    )
    correct = (
        "Penicillin selectively inhibits enzymes that cross-link peptidoglycan in bacterial cell walls; "
        "human cells completely lack peptidoglycan and cell walls, making them immune to this mechanism."
    )
    distractors = [
        "Penicillin targets human 80S ribosomes but bacteria have 100S ribosomes that are immune.",
        "Penicillin dissolves human cell membranes while reinforcing bacterial slime capsules.",
        "Penicillin only activates inside chloroplasts, which are absent in animal body tissues.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_33",
        "archetype": "33_mechanisms_of_antibiotic_action_bacterial_targets",
        "subskill": "33_mechanisms_of_antibiotic_action_bacterial_targets",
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
        "misconception_tags": ["selective_toxicity_principle_error", "peptidoglycan_target_confusion"],
        "hints": [
            "Human animal cells have plasma membranes but no cell walls.",
            "Bacteria depend on peptidoglycan walls to resist osmotic pressure.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Define selective toxicity (harming pathogen without harming host).\n"
            "Step 2: Recognize peptidoglycan synthesis inhibition by penicillin and the absence of cell walls in human cells.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify bacterial target of beta-lactams.",
            "Step 2: Note absence of peptidoglycan in mammalian cells.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_34_evolution_of_antibiotic_resistance_selection_and_superbugs(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_antibiotic_resistance_svg(seed)
    prompt = (
        "Medical doctors strictly caution patients to complete their entire prescribed course of antibiotics, "
        "even after clinical symptoms disappear. How does premature cessation of antibiotics promote the emergence of resistant superbugs?"
    )
    correct = (
        "The initial antibiotic doses eliminate the most susceptible bacteria; stopping early allows the surviving, "
        "more resistant mutants to proliferate without competition, passing their resistance traits to the entire new population."
    )
    distractors = [
        "Stopping early causes human white blood cells to attack the patient's own liver and kidneys.",
        "Unconsumed antibiotic tablets in the medicine cabinet become radioactive and mutate airborne viruses.",
        "Bacteria become addicted to the antibiotic and commit apoptosis if it is withheld abruptly.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_34",
        "archetype": "34_evolution_of_antibiotic_resistance_selection_and_superbugs",
        "subskill": "34_evolution_of_antibiotic_resistance_selection_and_superbugs",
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
        "misconception_tags": ["antibiotic_resistance_selection_error", "individual_vs_population_resistance_fallacy"],
        "hints": [
            "The antibiotic acts as a selective agent.",
            "Stopping too soon spares the hardiest bacteria, leaving them to multiply into an untreatable population.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Frame antibiotic resistance through Darwinian natural selection.\n"
            "Step 2: Early cessation selectively leaves surviving resistant mutants to multiply.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify selective pressure of sub-therapeutic antibiotic exposure.",
            "Step 2: Understand proliferation of surviving resistant strains.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_35_antivirals_vs_antibiotics_selective_toxicity_limitations(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_antivirals_vs_antibiotics_svg(seed)
    prompt = (
        "A patient suffering from acute viral influenza demands a course of penicillin from their clinic doctor. "
        "Why is prescribing antibacterial antibiotics completely futile and clinically inappropriate for treating viral infections?"
    )
    correct = (
        "Viruses lack peptidoglycan cell walls, ribosomes, and autonomous metabolic pathways targeted by antibiotics; "
        "antibiotics have zero biochemical targets in virions and only disrupt beneficial commensal bacteria."
    )
    distractors = [
        "Viruses possess armored bone shells that reflect all antibiotic chemical compounds.",
        "Antibiotics only work when injected directly into the human spinal cord during full moons.",
        "Viruses convert penicillin into toxic cyanide within 30 seconds of oral ingestion.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_35",
        "archetype": "35_antivirals_vs_antibiotics_selective_toxicity_limitations",
        "subskill": "35_antivirals_vs_antibiotics_selective_toxicity_limitations",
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
        "misconception_tags": ["antibiotics_for_viral_infections_myth", "viral_vs_bacterial_drug_targets"],
        "hints": [
            "Antibiotics target bacterial features: cell walls, 70S ribosomes, bacterial enzymes.",
            "Viruses reproduce by commandeering the host's own cellular machinery.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Understand that viruses lack the structures targeted by antibiotics.\n"
            "Step 2: Recognize that antibiotics cannot treat viral conditions like influenza, colds, or HIV.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Note absence of bacterial targets in viruses.",
            "Step 2: Confirm ineffectiveness of antibiotics against viral illnesses.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_36_plant_immune_defences_cuticle_phytoalexins_salicylic_acid(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_plant_defences_svg(seed)
    prompt = (
        "When a local leaf on a tomato plant is attacked by a bacterial pathogen, the unaffected distant leaves "
        "rapidly increase their production of antimicrobial phytoalexins. "
        "Which signaling hormone coordinates this systemic acquired resistance throughout the plant?"
    )
    correct = (
        "Salicylic acid, which is synthesized at the infected wound site and transported through the phloem to prime defences in distant uninfected tissues."
    )
    distractors = [
        "Insulin, which transports human glucose to the plant roots.",
        "Thyroxine, which accelerates the heartbeat of plant vascular cambium cells.",
        "Penicillin, which is absorbed directly from atmospheric rain clouds.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_36",
        "archetype": "36_plant_immune_defences_cuticle_phytoalexins_salicylic_acid",
        "subskill": "36_plant_immune_defences_cuticle_phytoalexins_salicylic_acid",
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
        "misconception_tags": ["plant_immune_hormone_confusion", "systemic_acquired_resistance_error"],
        "hints": [
            "Plants lack mobile white blood cells; they rely on chemical messengers.",
            "Salicylic acid (related to aspirin) travels through the phloem as a systemic danger signal.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify plant chemical defence mechanisms.\n"
            "Step 2: Recognize salicylic acid as the phloem-mobile hormone triggering systemic acquired resistance.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify systemic acquired resistance in plants.",
            "Step 2: Match with salicylic acid and phytoalexin induction.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_37_animal_first_line_defences_skin_lysozyme_mucociliary_escalator(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_animal_first_line_svg(seed)
    prompt = (
        "Human physiology utilizes multiple non-specific physical and chemical barriers to prevent pathogens from penetrating tissues. "
        "Which pairing correctly matches a body secretion with its antimicrobial defense mechanism?"
    )
    correct = (
        "Tears and saliva containing lysozyme enzymes: chemically hydrolyses bonds in the peptidoglycan cell walls of Gram-positive bacteria."
    )
    distractors = [
        "Stomach gastric juice (pH 2): supplies glucose and optimal warmth to accelerate bacterial multiplication.",
        "Respiratory mucus: neutralises viral DNA by converting it into human blood plasma.",
        "Sebaceous skin oils: dissolve the human epidermis to allow white blood cells to exit the body.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_37",
        "archetype": "37_animal_first_line_defences_skin_lysozyme_mucociliary_escalator",
        "subskill": "37_animal_first_line_defences_skin_lysozyme_mucociliary_escalator",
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
        "misconception_tags": ["first_line_chemical_barrier_confusion", "lysozyme_mechanism_misidentification"],
        "hints": [
            "First line barriers are external and non-specific.",
            "Lysozyme in tears, saliva, and sweat digests bacterial peptidoglycan walls.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Review non-specific primary barriers (skin, acid, enzymes, mucus).\n"
            "Step 2: Confirm that lysozyme in tears and saliva breaks down bacterial cell walls.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify components of the first line of defence.",
            "Step 2: Match lysozyme with bacterial cell wall destruction.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_38_phagocytosis_macrophages_pseudopodia_phagolysosome_lysis(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_phagocytosis_svg(seed)
    prompt = (
        "When micro-organisms penetrate through the skin barrier, phagocytic white blood cells (macrophages and neutrophils) respond. "
        "What cellular sequence occurs during the internal destruction of an engulfed bacterium inside a macrophage?"
    )
    correct = (
        "The macrophage engulfs the bacterium via pseudopodia into a phagosome vacuole, which fuses with an enzyme-filled lysosome "
        "to form a phagolysosome, where digestive proteases and lysozymes destroy the pathogen."
    )
    distractors = [
        "The macrophage converts the bacterium into a chloroplast to photosynthesise extra energy for the lymph nodes.",
        "The macrophage undergoes binary fission inside the bacterium and bursts the bacterial cell from within.",
        "The macrophage injects insulin into the bacterium, causing it to fall asleep permanently.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_38",
        "archetype": "38_phagocytosis_macrophages_pseudopodia_phagolysosome_lysis",
        "subskill": "38_phagocytosis_macrophages_pseudopodia_phagolysosome_lysis",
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
        "misconception_tags": ["phagocytosis_stages_confusion", "lysosome_fusion_role_error"],
        "hints": [
            "Phagocytosis involves cell eating (phago = eat, cyto = cell).",
            "Lysosomes deliver hydrolytic enzymes into the phagosome vesicle.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Understand phagocytosis as non-specific secondary cellular immunity.\n"
            "Step 2: Trace sequence: engulfment -> phagosome -> lysosome fusion -> phagolysosome -> hydrolytic lysis.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify phagosome formation.",
            "Step 2: Explain lysosome fusion and enzymatic digestion.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_39_antigen_antibody_interaction_y_shaped_immunoglobulin_binding(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_antibody_structure_svg(seed)
    prompt = (
        "Antibodies (immunoglobulins) are specialized Y-shaped blood proteins produced by B-lymphocytes. "
        "Which structural region of an antibody confers extreme binding specificity for a singular unique antigen?"
    )
    correct = (
        "The variable hypervariable antigen-binding fragments (Fab arms) located at the tips of the Y-fork, "
        "whose complementary 3D amino acid conformation locks onto specific pathogen surface epitopes."
    )
    distractors = [
        "The constant crystalline stem (Fc region), which has identical amino acids in all living vertebrates.",
        "The peptidoglycan lipid core, which dissolves during boiling.",
        "The flagellar motor ring, which rotates to propel the antibody through plasma.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_39",
        "archetype": "39_antigen_antibody_interaction_y_shaped_immunoglobulin_binding",
        "subskill": "39_antigen_antibody_interaction_y_shaped_immunoglobulin_binding",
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
        "misconception_tags": ["variable_vs_constant_antibody_region", "epitope_binding_specificity_error"],
        "hints": [
            "The variable region changes from antibody to antibody to match different germs.",
            "Variable Fab arms form the complementary shape matching the antigen.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Review antibody anatomy: 2 heavy chains, 2 light chains forming a Y-shape.\n"
            "Step 2: Recognize that the tips of the Y-arms are variable regions specific to foreign epitopes.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify the variable region (Fab) as the antigen-binding site.",
            "Step 2: Relate 3D complementary shape to lock-and-key specificity.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_40_b_lymphocyte_clonal_selection_plasma_cells_and_memory_cells(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_b_cell_clonal_selection_svg(seed)
    prompt = (
        "During an active immune response, antigen presentation stimulates naive B-lymphocytes to proliferate and differentiate. "
        "What two specialized cell populations arise from this clonal expansion, and what are their respective functions?"
    )
    correct = (
        "Plasma cells (which immediately synthesize and secrete thousands of soluble antibodies per second to neutralise the active infection) "
        "and Memory B-cells (which persist in lymph nodes for decades to provide rapid immunity upon re-exposure)."
    )
    distractors = [
        "Erythrocytes (which carry oxygen) and Platelets (which trigger blood clotting in veins).",
        "Cyanobacteria (which photosynthesise) and Bacilli (which secrete peptidoglycan into human arteries).",
        "Phagosomes (which engulf food) and Lysosomes (which produce insulin hormones).",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_40",
        "archetype": "40_b_lymphocyte_clonal_selection_plasma_cells_and_memory_cells",
        "subskill": "40_b_lymphocyte_clonal_selection_plasma_cells_and_memory_cells",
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
        "misconception_tags": ["plasma_vs_memory_cell_confusion", "b_lymphocyte_differentiation_error"],
        "hints": [
            "One cell type is a temporary antibody factory; the other is a long-term scout.",
            "Plasma cells mass-produce antibodies; memory cells provide lasting immunity.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Understand clonal selection theory of B-lymphocytes.\n"
            "Step 2: Differentiate short-lived plasma cells (effector antibody secretion) from long-lived memory B-cells.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify plasma cells as antibody secretors.",
            "Step 2: Identify memory B-cells as long-term immunological memory.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_41_t_lymphocyte_immunity_cd4_helper_cells_and_cd8_killer_cells(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_t_cell_subsets_svg(seed)
    prompt = (
        "T-lymphocytes mature in the thymus and direct cell-mediated adaptive immunity. "
        "Which statement accurately distinguishes between CD4+ helper T-cells and CD8+ cytotoxic (killer) T-cells?"
    )
    correct = (
        "CD4+ helper T-cells orchestrate the overall immune response by releasing activating cytokines to stimulate B-cells and macrophages, "
        "whereas CD8+ cytotoxic T-cells physically destroy body cells infected with viruses or intracellular parasites by releasing perforins."
    )
    distractors = [
        "CD4+ cells synthesize structural hemoglobin in bone marrow, while CD8+ cells filter urea in kidney nephrons.",
        "CD4+ cells are prokaryotic decomposers, while CD8+ cells are autotrophic photosynthetic flagellates.",
        "CD4+ cells produce blood platelets, while CD8+ cells secrete acidic gastric juice into the duodenum.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_41",
        "archetype": "41_t_lymphocyte_immunity_cd4_helper_cells_and_cd8_killer_cells",
        "subskill": "41_t_lymphocyte_immunity_cd4_helper_cells_and_cd8_killer_cells",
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
        "misconception_tags": ["helper_vs_cytotoxic_t_cell_error", "cell_mediated_immunity_mechanism"],
        "hints": [
            "Helper T-cells (CD4) act as commanders sending cytokine signals.",
            "Killer T-cells (CD8) are soldiers directly lysing infected cells.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Review T-cell subsets: CD4+ (Helper) and CD8+ (Cytotoxic).\n"
            "Step 2: Assign cytokine signaling to CD4+ and targeted cellular lysis to CD8+.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify cytokine coordinating role of CD4+ cells.",
            "Step 2: Identify perforin cytotoxic role of CD8+ cells.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_42_vaccination_primary_vs_secondary_immune_response_graph(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_vaccine_response_graph_svg(seed)
    prompt = (
        "When an individual receives a vaccination followed by a booster dose several weeks later, blood antibody titers follow distinct curves. "
        "How does the secondary immune response compare to the primary immune response?"
    )
    correct = (
        "The secondary response exhibits a significantly shorter lag phase, produces a vastly higher concentration of antibodies, "
        "and maintains protective antibody levels in circulation for a much longer duration due to memory B-cells."
    )
    distractors = [
        "The secondary response is much slower, produces zero antibodies, and permanently destroys all immune memory.",
        "The secondary response only produces red blood cells and causes permanent hypothermia.",
        "The secondary response produces identical low antibody concentrations and vanishes within 24 hours.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_42",
        "archetype": "42_vaccination_primary_vs_secondary_immune_response_graph",
        "subskill": "42_vaccination_primary_vs_secondary_immune_response_graph",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "data_interpretation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["primary_vs_secondary_kinetics_error", "booster_shot_purpose_confusion"],
        "hints": [
            "Memory cells are already primed and ready to react immediately upon booster injection.",
            "The secondary curve rises steeper, reaches higher, and lasts longer.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Read antibody concentration curves: primary has a delay (lag) and modest peak.\n"
            "Step 2: Secondary response has rapid exponential surge to a high plateau due to clonal memory.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Compare lag times and peak titers.",
            "Step 2: Relate heightened secondary response to memory B-cell activation.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_43_active_vs_passive_immunity_natural_and_artificial(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_immunity_types_grid_svg(seed)
    prompt = (
        "Immunity acquired by an animal is categorised into four distinct quadrants based on the source of antibodies. "
        "Which clinical scenario constitutes an example of artificial passive immunity?"
    )
    correct = (
        "Injecting an individual bitten by a venomous snake with antivenom serum containing pre-formed antibodies harvested from horses."
    )
    distractors = [
        "Inhaling aerosol droplets containing live measles virus and developing long-term immunity.",
        "A newborn infant absorbing maternal antibodies across the placenta and through mother's colostrum milk.",
        "Receiving an injection of weakened measles virus to stimulate the patient's own B-cells to synthesize memory cells.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_43",
        "archetype": "43_active_vs_passive_immunity_natural_and_artificial",
        "subskill": "43_active_vs_passive_immunity_natural_and_artificial",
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
        "misconception_tags": ["active_vs_passive_immunity_confusion", "artificial_passive_antivenom_example"],
        "hints": [
            "Passive means the body did not make the antibodies itself.",
            "Artificial means it is administered via medical injection (e.g. antivenom or rabies antitoxin).",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Classify immunity types: active (body makes own Ab + memory) vs passive (receives pre-formed Ab).\n"
            "Step 2: Antivenom serum injection gives immediate pre-made donor antibodies = artificial passive immunity.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Differentiate active from passive.",
            "Step 2: Identify antivenom injection as artificial passive.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_44_pathogenic_viral_disease_hiv_aids_transmission_and_cd4_destruction(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_hiv_pathology_svg(seed)
    prompt = (
        "Acquired Immune Deficiency Syndrome (AIDS) represents the advanced clinical stage of Human Immunodeficiency Virus (HIV) pathology. "
        "What physiological biomarker threshold formally defines the clinical transition from asymptomatic HIV infection to AIDS?"
    )
    correct = (
        "The concentration of helper CD4+ T-lymphocytes falls below 200 cells per cubic millimetre of blood, "
        "severely compromising cell-mediated adaptive immunity and permitting opportunistic pathogens to cause systemic illness."
    )
    distractors = [
        "The complete absence of red blood cells in the systemic aorta, causing instant hypothermia.",
        "A sudden tenfold surge in blood platelets, causing instantaneous thrombosis in pulmonary veins.",
        "The transformation of bone marrow osteocytes into bacterial endospores.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_44",
        "archetype": "44_pathogenic_viral_disease_hiv_aids_transmission_and_cd4_destruction",
        "subskill": "44_pathogenic_viral_disease_hiv_aids_transmission_and_cd4_destruction",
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
        "misconception_tags": ["aids_definition_threshold_error", "cd4_cell_count_significance"],
        "hints": [
            "HIV preferentially infects and destroys CD4+ helper T-cells.",
            "When CD4+ levels drop below 200 cells/mm³, clinical AIDS is diagnosed.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Understand HIV pathology leading to helper T-cell decline.\n"
            "Step 2: Note the clinical AIDS threshold of <200 CD4+ cells/mm³ predisposing to opportunistic infections.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify CD4+ T-lymphocyte depletion.",
            "Step 2: Recognize <200 cells/mm³ as diagnostic threshold for AIDS.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_45_pathogenic_bacterial_disease_tuberculosis_and_dots_program(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_tb_pathology_svg(seed)
    prompt = (
        "Tuberculosis (TB), caused by Mycobacterium tuberculosis, is a major infectious cause of mortality in South Africa. "
        "What is the operational structure and public health objective of the DOTS program?"
    )
    correct = (
        "Directly Observed Treatment Short-Course (DOTS): a trained healthcare observer or community supporter watches the patient swallow "
        "every daily dose of antibiotics for the complete 6-month regimen, ensuring compliance and preventing Multi-Drug Resistant TB (MDR-TB)."
    )
    distractors = [
        "A program that sprays DDT insecticide directly onto human food to destroy TB viruses.",
        "A surgical protocol where infected lungs are permanently removed and replaced with mechanical air filters.",
        "A diagnostic ultrasound test performed exclusively on dairy cows to detect bovine leukaemia.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_45",
        "archetype": "45_pathogenic_bacterial_disease_tuberculosis_and_dots_program",
        "subskill": "45_pathogenic_bacterial_disease_tuberculosis_and_dots_program",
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
        "misconception_tags": ["dots_program_definition_error", "mdr_tb_prevention_confusion"],
        "hints": [
            "DOTS stands for Directly Observed Treatment Short-course.",
            "A health worker directly observes the patient taking their medication to ensure the course is finished.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Define DOTS (Directly Observed Treatment Short-Course) in public health.\n"
            "Step 2: Understand that supervised antibiotic adherence halts the development and spread of MDR-TB.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Define DOTS operational strategy.",
            "Step 2: Relate to drug adherence and MDR-TB prevention.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_46_pathogenic_bacterial_disease_cholera_vibrio_and_oral_rehydration(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_cholera_pathology_svg(seed)
    prompt = (
        "Cholera, caused by the comma-shaped bacterium Vibrio cholerae, is contracted via water contaminated by human sewage. "
        "What is the physiological cause of rapid mortality in untreated cholera, and how does Oral Rehydration Therapy (ORT) save lives?"
    )
    correct = (
        "Death occurs due to hypovolemic shock caused by massive fluid loss from watery diarrhoea; "
        "ORT provides a precise balance of clean water, sodium chloride, and glucose that utilizes intestinal co-transporters to reabsorb water."
    )
    distractors = [
        "Death occurs because bacteria eat the patient's brain within two hours; ORT freezes the brain to prevent necrosis.",
        "Death occurs from high blood glucose; ORT injects high doses of insulin to eliminate all sugars.",
        "Death occurs from internal bleeding in the lungs; ORT coagulates red blood cells in the pulmonary artery.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_46",
        "archetype": "46_pathogenic_bacterial_disease_cholera_vibrio_and_oral_rehydration",
        "subskill": "46_pathogenic_bacterial_disease_cholera_vibrio_and_oral_rehydration",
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
        "misconception_tags": ["cholera_pathophysiology_error", "ort_composition_and_mechanism"],
        "hints": [
            "Cholera causes massive secretory diarrhoea leading to rapid fatal dehydration.",
            "ORT (water, salt, sugar) restores fluid balance via intestinal sodium-glucose co-transport.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify Vibrio cholerae as water-borne enterotoxin producer causing profuse diarrhoea.\n"
            "Step 2: Understand dehydration risk and the rehydrating role of ORT (water + salt + sugar).\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify dehydration as primary cause of death.",
            "Step 2: Explain physiological rehydration via ORT solution.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_47_pathogenic_protist_disease_malaria_plasmodium_and_vector_control(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_malaria_lifecycle_svg(seed)
    prompt = (
        "Malaria is a life-threatening tropical disease caused by the protozoan Plasmodium and transmitted by mosquitoes. "
        "Which statement accurately identifies the biological vector and an effective method of vector control?"
    )
    correct = (
        "Vector: the female Anopheles mosquito; Control: sleeping under insecticide-treated bed nets and draining standing water where larvae breed."
    )
    distractors = [
        "Vector: the male housefly; Control: boiling drinking water before consumption.",
        "Vector: the domestic cat flea; Control: vaccinating dogs against rabies.",
        "Vector: freshwater river snails; Control: applying fungal antibiotics to agriculture crops.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_47",
        "archetype": "47_pathogenic_protist_disease_malaria_plasmodium_and_vector_control",
        "subskill": "47_pathogenic_protist_disease_malaria_plasmodium_and_vector_control",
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
        "misconception_tags": ["malaria_vector_identification_error", "vector_vs_causative_organism_confusion"],
        "hints": [
            "Plasmodium is the protozoan parasite; the mosquito is the carrier (vector).",
            "Only female Anopheles mosquitoes bite to obtain blood meals for egg development.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Distinguish causative agent (Plasmodium, a protist) from vector (female Anopheles mosquito).\n"
            "Step 2: Identify physical vector control strategies (bed nets, eliminating standing breeding water).\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify female Anopheles mosquito as vector.",
            "Step 2: Select corresponding vector reduction interventions.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_48_pathogenic_fungal_diseases_candida_thrush_and_athletes_foot(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_fungal_diseases_svg(seed)
    prompt = (
        "Athlete's foot (tinea pedis) and oral thrush (candidiasis) are widespread human infections caused by Kingdom Fungi. "
        "What physiological characteristic enables these fungi to establish persistent skin or mucosal infections?"
    )
    correct = (
        "They thrive in warm, dark, moist environments (such as between toes or inside mucosal folds) "
        "and secrete keratinases or proteases to digest host structural proteins for nutrition."
    )
    distractors = [
        "They conduct photosynthesis inside human red blood cells to deprive the host of glucose.",
        "They inject viral capsids into bone marrow cells to trigger bacterial transformation.",
        "They form endospores that survive boiling hydrochloric acid inside the stomach.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_48",
        "archetype": "48_pathogenic_fungal_diseases_candida_thrush_and_athletes_foot",
        "subskill": "48_pathogenic_fungal_diseases_candida_thrush_and_athletes_foot",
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
        "misconception_tags": ["fungal_pathology_mechanism_error", "dermatophyte_nutrition_confusion"],
        "hints": [
            "Fungi require moisture and warmth.",
            "Skin dermatophytes feed on keratin protein found in epidermal stratum corneum.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Review characteristics of pathogenic fungi (Candida and Tinea pedis).\n"
            "Step 2: Note requirement for warm, moist habitats and their enzymatic digestion of keratin/proteins.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify environmental growth requirements of pathogenic fungi.",
            "Step 2: Connect fungal digestion of host keratin to skin lesions.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_49_investigation_kirby_bauer_antibiotic_disc_diffusion_assay(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_kirby_bauer_svg(seed)
    prompt = (
        "In a Kirby-Bauer antibiotic disc diffusion assay, paper filter discs impregnated with different antibiotics "
        "are placed on an agar plate inoculated with a confluent bacterial lawn. "
        "What measurement directly indicates the degree of antimicrobial efficacy of a tested antibiotic?"
    )
    correct = (
        "The diameter (in millimetres) of the circular clear zone of inhibition surrounding the paper disc, "
        "where a larger clear diameter indicates greater bacterial sensitivity and drug efficacy."
    )
    distractors = [
        "The thickness of the paper disc measured with a micrometer screw gauge.",
        "The temperature rise of the inoculated agar plate measured in degrees Fahrenheit.",
        "The total volume of agar nutrient broth evaporated into the incubator.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_49",
        "archetype": "49_investigation_kirby_bauer_antibiotic_disc_diffusion_assay",
        "subskill": "49_investigation_kirby_bauer_antibiotic_disc_diffusion_assay",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "data_interpretation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["zone_of_inhibition_interpretation_error", "kirby_bauer_measurement_confusion"],
        "hints": [
            "Where bacteria cannot grow, the agar remains clear.",
            "Measure across the clear circle through the centre of the disc in millimetres.",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Understand the principles of the Kirby-Bauer disc diffusion assay.\n"
            "Step 2: Recognize that diameter of the clear zone of inhibition is proportional to antibiotic potency and bacterial sensitivity.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify zone of inhibition as the dependent variable.",
            "Step 2: Relate larger clear diameter to higher drug effectiveness.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_50_investigation_environmental_factors_agar_growth_temperature_moisture(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_agar_factors_svg(seed)
    prompt = (
        "A Grade 11 Life Sciences learner investigated the effect of temperature on the growth of bread mould (Rhizopus). "
        "Identical slices of white bread were sprinkled with equal volumes of water and placed in four containers at: "
        "4°C (fridge), 15°C (cupboard), 25°C (room), and 35°C (windowsill). "
        "Which option correctly identifies the independent variable, the dependent variable, and one essential controlled variable?"
    )
    correct = (
        "Independent variable: Temperature (°C); Dependent variable: Percentage mould cover after one week; "
        "Controlled variable: Volume of water sprinkled on each slice (30 ml)."
    )
    distractors = [
        "Independent variable: Type of bread; Dependent variable: Temperature of the fridge; Controlled variable: Percentage cover.",
        "Independent variable: Percentage mould cover; Dependent variable: Volume of water; Controlled variable: Refrigerator brand.",
        "Independent variable: Number of slices; Dependent variable: Humidity in the classroom; Controlled variable: Time of sunset.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls11_micro_{seed}_50",
        "archetype": "50_investigation_environmental_factors_agar_growth_temperature_moisture",
        "subskill": "50_investigation_environmental_factors_agar_growth_temperature_moisture",
        "topic": "Biodiversity and classification of microorganisms",
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": "scientific_investigation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed, "diagram_role": "context"},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["variable_identification_error", "controlled_vs_independent_variable_confusion"],
        "hints": [
            "Independent = what the investigator deliberately changes (temperature).",
            "Dependent = what is measured as a result (mould growth/percentage cover).",
            "Compare acellular viral structure, prokaryotic bacterial traits, protist locomotion, and fungal nutrition to eliminate mismatches.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify the investigator-manipulated factor: temperature (independent variable).\n"
            "Step 2: Identify the measured outcome: percentage mould cover (dependent variable).\n"
            "Step 3: Identify constant factors kept identical across all setups: bread type/size and water volume (controlled variables).\n"
            f"Step 4: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Classify temperature as independent variable.",
            "Step 2: Classify mould coverage as dependent variable.",
            f"Step 3: Select {correct}.",
        ],
    }


# ---------------------------------------------------------------------------
# Registry Export Map (26 - 50)
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Any] = {
    "26_lichens_fungal_algal_photobiont_mutualism_pioneer_species": builder_26_lichens_fungal_algal_photobiont_mutualism_pioneer_species,
    "27_mycorrhizal_associations_endomycorrhizae_ectomycorrhizae": builder_27_mycorrhizal_associations_endomycorrhizae_ectomycorrhizae,
    "28_gut_microbiome_escherichia_coli_vitamin_k_ruminant_cellulase": builder_28_gut_microbiome_escherichia_coli_vitamin_k_ruminant_cellulase,
    "29_biotechnology_yeast_alcoholic_fermentation_bread_beer_wine": builder_29_biotechnology_yeast_alcoholic_fermentation_bread_beer_wine,
    "30_biotechnology_lactic_acid_fermentation_cheese_yoghurt_maas": builder_30_biotechnology_lactic_acid_fermentation_cheese_yoghurt_maas,
    "31_recombinant_dna_technology_human_insulin_production_in_ecoli": builder_31_recombinant_dna_technology_human_insulin_production_in_ecoli,
    "32_antibiotic_discovery_alexander_fleming_penicillium_notatum": builder_32_antibiotic_discovery_alexander_fleming_penicillium_notatum,
    "33_mechanisms_of_antibiotic_action_bacterial_targets": builder_33_mechanisms_of_antibiotic_action_bacterial_targets,
    "34_evolution_of_antibiotic_resistance_selection_and_superbugs": builder_34_evolution_of_antibiotic_resistance_selection_and_superbugs,
    "35_antivirals_vs_antibiotics_selective_toxicity_limitations": builder_35_antivirals_vs_antibiotics_selective_toxicity_limitations,
    "36_plant_immune_defences_cuticle_phytoalexins_salicylic_acid": builder_36_plant_immune_defences_cuticle_phytoalexins_salicylic_acid,
    "37_animal_first_line_defences_skin_lysozyme_mucociliary_escalator": builder_37_animal_first_line_defences_skin_lysozyme_mucociliary_escalator,
    "38_phagocytosis_macrophages_pseudopodia_phagolysosome_lysis": builder_38_phagocytosis_macrophages_pseudopodia_phagolysosome_lysis,
    "39_antigen_antibody_interaction_y_shaped_immunoglobulin_binding": builder_39_antigen_antibody_interaction_y_shaped_immunoglobulin_binding,
    "40_b_lymphocyte_clonal_selection_plasma_cells_and_memory_cells": builder_40_b_lymphocyte_clonal_selection_plasma_cells_and_memory_cells,
    "41_t_lymphocyte_immunity_cd4_helper_cells_and_cd8_killer_cells": builder_41_t_lymphocyte_immunity_cd4_helper_cells_and_cd8_killer_cells,
    "42_vaccination_primary_vs_secondary_immune_response_graph": builder_42_vaccination_primary_vs_secondary_immune_response_graph,
    "43_active_vs_passive_immunity_natural_and_artificial": builder_43_active_vs_passive_immunity_natural_and_artificial,
    "44_pathogenic_viral_disease_hiv_aids_transmission_and_cd4_destruction": builder_44_pathogenic_viral_disease_hiv_aids_transmission_and_cd4_destruction,
    "45_pathogenic_bacterial_disease_tuberculosis_and_dots_program": builder_45_pathogenic_bacterial_disease_tuberculosis_and_dots_program,
    "46_pathogenic_bacterial_disease_cholera_vibrio_and_oral_rehydration": builder_46_pathogenic_bacterial_disease_cholera_vibrio_and_oral_rehydration,
    "47_pathogenic_protist_disease_malaria_plasmodium_and_vector_control": builder_47_pathogenic_protist_disease_malaria_plasmodium_and_vector_control,
    "48_pathogenic_fungal_diseases_candida_thrush_and_athletes_foot": builder_48_pathogenic_fungal_diseases_candida_thrush_and_athletes_foot,
    "49_investigation_kirby_bauer_antibiotic_disc_diffusion_assay": builder_49_investigation_kirby_bauer_antibiotic_disc_diffusion_assay,
    "50_investigation_environmental_factors_agar_growth_temperature_moisture": builder_50_investigation_environmental_factors_agar_growth_temperature_moisture,
}

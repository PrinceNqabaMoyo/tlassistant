"""Grade 10 Life Sciences Term 1: Cell Division (Mitosis) Archetypes 26 to 50.

Fully aligned with South African National Curriculum Standards:
- Grounded in curriculum_docs_auto/LifeSciences_Gr10/Term 1/02. Cell division.md
- Subskills 26-32: Asexual Reproduction, Genetic Clones, Cancer Hallmarks
- Subskills 33-37: Carcinogens & Oncogenic Mechanisms (Chemical, Physical, Viral)
- Subskills 38-46: Conventional Oncology, Indigenous Medicine, Public Health Screening
- Subskills 47-50: Mitotic Index, Meristem Squash, Capstone Rider, Diagnostic Autopsy
- Zero LLM calls, 100% deterministic SymPy/Python logic.
"""

from __future__ import annotations

import json
import os
import random
from hashlib import sha256
from typing import Any, Dict, List, Optional, Tuple

ANCHORS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
    "data",
    "diagram_anchors",
)

with open(os.path.join(ANCHORS_DIR, "mitosis_stages.json"), "r", encoding="utf-8") as _f:
    MITOSIS_DATA = json.load(_f)


def _make_ref(seed: int, key: str, index: int) -> str:
    raw = f"{seed}_{key}_{index}_mitosis_ls10_pt2"
    return sha256(raw.encode("utf-8")).hexdigest()[:8]


def _build_mitosis_diagram_spec_2(seed: int, target_key: str, subskill: str) -> Tuple[Dict[str, Any], str, Dict[str, Any]]:
    """Builds a Campbell curated plate diagram_spec referencing mitosis_stages with isolated pins."""
    r = random.Random(seed)
    anchors = MITOSIS_DATA["anchors"]
    allowed_keys = list(anchors.keys())

    other_keys = [k for k in allowed_keys if k != target_key]
    r.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    r.shuffle(selected_keys)

    pin_letters = ["A", "B", "C", "D"]
    pins_payload = []
    target_pin = "A"

    for idx, k in enumerate(selected_keys):
        letter = pin_letters[idx]
        ref = _make_ref(seed, k, idx)
        pins_payload.append({
            "pin": letter,
            "anchor": anchors[k]["anchor"],
            "default_box": anchors[k]["default_box"],
            "side": anchors[k]["side"],
            "ref": ref,
        })
        if k == target_key:
            target_pin = letter

    landmarks = [
        {
            "id": p["ref"],
            "label": f"Structure {p['pin']}",
            "x": p["anchor"][0],
            "y": p["anchor"][1],
        }
        for p in pins_payload
    ]

    diag_payload = {
        "diagram_role": "identify",
        "image_type": "mitosis_stages",
        "master": "mitosis_stages",
        "view": "four_phase_somatic_division_grid",
        "viewBox": "0 0 600 480",
        "grade_mask": "g10",
        "pins": pins_payload,
        "landmarks": landmarks,
        "target_pin": target_pin,
        "target_key": target_key,
    }
    return diag_payload, target_pin, anchors[target_key]


# ============================================================================
# SUBSKILLS 26 TO 32: ASEXUAL REPRODUCTION, CLONES, CANCER BIOLOGY
# ============================================================================

def builder_26_biological_significance_asexual_reproduction(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    organism_examples = [
        ("Saccharomyces cerevisiae (Baker's yeast)", "asymmetric budding where a daughter cell emerges and separates by mitosis"),
        ("Hydra vulgaris (freshwater cnidarian)", "budding where an outgrowth of multicellular tissue develops by mitosis into a complete clone"),
        ("Solanum tuberosum (potato)", "vegetative propagation from stem tubers producing genetically identical sprouts"),
    ]
    org = organism_examples[seed % len(organism_examples)]
    prompt = (
        f"In unicellular or simple multicellular organisms such as **{org[0]}**, asexual reproduction occurs through {org[1]}. "
        f"Why does mitotic cell division ensure that the offspring are exact phenotypic and genotypic clones of the parent?"
    )
    correct = "Because mitosis replicates and partitions identical chromosomal DNA sets without genetic recombination or ploidy reduction"
    distractors = [
        "Because mitosis halving the chromosome number creates rapid mutations that look identical",
        "Because asexual reproduction uses gametic fusion to mask genetic differences",
        "Because spindle microtubules alter nucleotide sequences to match parental environmental stresses",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_26",
        "archetype": "26_biological_significance_asexual_reproduction",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "26_biological_significance_asexual_reproduction",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["asexual_mitosis_cloning_error", "vegetative_reproduction_genetics_error"],
        "hints": [
            f"Consider asexual reproduction in {org[0]}.",
            "Mitosis is an equational nuclear division preserving the identical genome of the parent.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify that {org[0]} reproduces asexually via mitosis.\nStep 2: Note that mitosis involves zero crossing-over and zero chromosome reduction.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Link asexual reproduction directly to mitosis.",
            "Step 2: Recognize genetic fidelity from identical DNA replication.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_27_genetic_identity_parent_to_daughter_cells(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    organ = r.choice(["liver hepatocyte", "skin fibroblast", "kidney tubule epithelial cell"])
    prompt = (
        f"When a human {organ} undergoes mitosis, why is it physiologically vital that both daughter cells receive "
        f"a genetic complement that is 100% identical to the original progenitor cell?"
    )
    correct = "To maintain precise differentiated cellular functions and tissue homeostasis without expression errors or metabolic failure"
    distractors = [
        "To allow the daughter cells to transform into gametes for fertilization",
        "To induce genetic mutations that promote tissue-wide evolution within the organ",
        "To prevent the daughter cells from synthesizing any proteins or enzymes",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_27",
        "archetype": "27_genetic_identity_parent_to_daughter_cells",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "27_genetic_identity_parent_to_daughter_cells",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["genetic_fidelity_error", "somatic_differentiation_confusion"],
        "hints": [
            f"A {organ} has specialized enzymatic and structural responsibilities.",
            "Any change in genetic code during somatic division would disrupt tissue coordination and cell survival.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Focus on somatic tissue fidelity in a {organ}.\nStep 2: Mitosis guarantees consistent transcription of essential cell-specific genes.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Recognize somatic tissue specialized functions.",
            "Step 2: State requirement of absolute genetic identity.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_28_cancer_uncontrolled_mitotic_proliferation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In oncology and cell biology, which statement provides the authoritative definition of **cancer** at the cellular level?"
    )
    correct = "A group of diseases characterized by uncontrolled, repetitive mitotic cell division leading to abnormal tissue masses (tumours)"
    distractors = [
        "A severe bacterial infection of lysosomes causing intracellular autolysis and necrosis",
        "An inherited metabolic defect causing cells to permanently fuse together during prophase",
        "A viral condition characterized by complete cessation of all somatic cell division",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_28",
        "archetype": "28_cancer_uncontrolled_mitotic_proliferation",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "28_cancer_uncontrolled_mitotic_proliferation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cancer_etiology_confusion", "uncontrolled_mitosis_definition_error"],
        "hints": [
            "Cancer is fundamentally a disease of unregulated cell division.",
            "Mutations disrupt cell cycle checkpoints, causing persistent and unchecked mitosis.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Recall the definition of cancer.\nStep 2: Identify uncontrolled mitosis and tumour formation as the defining hallmark.\nStep 3: Confirm correct definition.",
        "solution_steps": [
            "Step 1: State the cellular basis of oncogenesis.",
            "Step 2: Connect unregulated division to tumour mass generation.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_29_proto_oncogenes_and_tumor_suppressors(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    gene_context = r.choice([
        ("BRCA1 and p53", "tumour suppressor genes that normally halt the cell cycle to repair damaged DNA or induce apoptosis"),
        ("RAS and HER2", "proto-oncogenes that normally stimulate normal regulated cell growth when activated by growth factors"),
    ])
    prompt = (
        f"In molecular genetics of the cell cycle, genes such as **{gene_context[0]}** represent {gene_context[1]}. "
        f"How does a mutation in these regulatory genes lead to tumorigenesis?"
    )
    if "suppressor" in gene_context[1]:
        correct = "Loss-of-function mutation prevents cell cycle arrest, allowing damaged cells with DNA mutations to divide continuously"
        distractors = [
            "Gain-of-function mutation accelerates spindle fiber breakdown during prophase",
            "Mutation converts diploid somatic cells into haploid reproductive gametes",
            "Mutation causes the cell wall to become completely impermeable to glucose",
        ]
    else:
        correct = "Hyperactivation into oncogenes sends continuous, autonomous growth signals driving unchecked mitotic division"
        distractors = [
            "Inactivation completely halts all DNA replication during S phase permanently",
            "Mutation converts chromosomes into circular bacterial plasmids",
            "Mutation dissolves the nuclear envelope permanently in G0 phase",
        ]

    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_29",
        "archetype": "29_proto_oncogenes_and_tumor_suppressors",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "29_proto_oncogenes_and_tumor_suppressors",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["oncogene_tumor_suppressor_inversion", "brca1_function_misunderstanding"],
        "hints": [
            f"Consider the normal function of {gene_context[0]}.",
            "When checkpoint controls fail, cell proliferation continues unabated despite DNA damage.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify gene classification for {gene_context[0]}.\nStep 2: Describe how mutation disrupts cell cycle brakes or accelerators.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify whether the gene is a suppressor or proto-oncogene.",
            "Step 2: Trace the downstream consequence of mutation.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_30_benign_vs_malignant_tumor_capsule(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "What key histological and physiological difference distinguishes a **benign tumour** from a **malignant tumour**?"
    )
    correct = "Benign tumours are enclosed by a fibrous connective tissue capsule and do not invade adjacent tissues; malignant tumours lack capsules and invade surrounding tissues"
    distractors = [
        "Benign tumours spread aggressively through blood vessels; malignant tumours stay localized in one organ",
        "Benign tumours contain cells without nuclei; malignant tumours have normal diploid nuclei",
        "Benign tumours are always caused by radiation; malignant tumours are caused exclusively by bacteria",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_30",
        "archetype": "30_benign_vs_malignant_tumor_capsule",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "30_benign_vs_malignant_tumor_capsule",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["benign_malignant_inversion", "tumor_encapsulation_confusion"],
        "hints": [
            "Benign tumours remain confined within a distinct fibrous boundary.",
            "Malignant tumours are invasive, infiltrating healthy surrounding tissues and destroying normal organ architecture.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Differentiate benign (encapsulated, non-invasive) from malignant (non-encapsulated, invasive).\nStep 2: Contrast potential for metastatic spread.\nStep 3: Confirm correct statement.",
        "solution_steps": [
            "Step 1: Identify the role of the fibrous connective tissue capsule.",
            "Step 2: Contrast invasiveness of malignant vs benign cells.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_31_metastasis_pathways_vascular_and_lymphatic(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt_scenarios = [
        ("malignant melanoma on the skin spreading to the lungs", "blood vessels and lymphatic circulation"),
        ("colorectal adenocarcinoma invading regional mesenteric lymph nodes and liver", "lymphatic vessels and the hepatic portal venous system"),
    ]
    scen = prompt_scenarios[seed % len(prompt_scenarios)]
    prompt = (
        f"In a clinical case involving **{scen[0]}**, cancer cells break away from the primary tumour and travel "
        f"to establish secondary tumours in distant anatomical sites. What is this biological process called, and via which major pathways does it travel?"
    )
    correct = f"Metastasis, occurring via {scen[1]}"
    distractors = [
        "Differentiation, occurring via cytoplasmic streaming through gap junctions",
        "Meiotic segregation, occurring via nerve axons across synapses",
        "Encapsulation, occurring via collagen deposition around the epidermis",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_31",
        "archetype": "31_metastasis_pathways_vascular_and_lymphatic",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "31_metastasis_pathways_vascular_and_lymphatic",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["metastasis_definition_error", "lymphatic_vascular_transport_misunderstanding"],
        "hints": [
            "The spread of malignant cells from a primary focus to secondary sites is termed metastasis.",
            "The circulatory system (blood) and lymphatic system serve as highway conduits for disseminating tumour cells.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify the process of distant tumor colonization: metastasis.\nStep 2: Note transport via {scen[1]}.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Define metastasis.",
            "Step 2: Name vascular and lymphatic routes of secondary spread.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_32_angiogenesis_in_solid_tumors(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "As a solid malignant tumour expands beyond 1-2 mm in diameter, diffusion of oxygen and glucose becomes insufficient. "
        "What biological process do tumour cells stimulate by secreting chemical signalling factors, and what consequence does this have?"
    )
    correct = "Angiogenesis (growth of new capillary blood vessels into the tumour), which supplies nutrients and provides entry into systemic circulation"
    distractors = [
        "Apoptosis, which causes the cancer cells to undergo programmed suicide",
        "Cytokinesis inhibition, which turns all tumour cells into non-dividing red blood cells",
        "Phagocytosis, where white blood cells completely encase the tumour with a bony shell",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_32",
        "archetype": "32_angiogenesis_in_solid_tumors",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "32_angiogenesis_in_solid_tumors",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["angiogenesis_concept_error", "tumor_vascularization_confusion"],
        "hints": [
            "Tumours release angiogenic factors to stimulate the growth of new blood vessels.",
            "These new capillaries provide nutrients and oxygen while enabling cancer cells to enter the bloodstream for metastasis.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify the blood-vessel recruiting process: angiogenesis.\nStep 2: Recognize the dual role: metabolic nourishment and metastatic conduit.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: State the requirement of solid tumors for vascularization.",
            "Step 2: Define angiogenesis and its physiological impacts.",
            f"Step 3: Confirm {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 33 TO 37: CARCINOGENS & MECHANISMS (CHEMICAL, PHYSICAL, VIRAL)
# ============================================================================

def builder_33_carcinogen_classification_and_dna_damage(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "What is the definition of a **carcinogen**, and through what molecular mechanism does it induce transformation of normal somatic cells into cancerous cells?"
    )
    correct = "Any physical, chemical, or biological agent that damages cellular DNA, causing mutations in genes that regulate the mitotic cell cycle"
    distractors = [
        "A nutritional enzyme that completely eliminates mitotic spindle formation in eukaryotic cells",
        "A harmless atmospheric gas that causes temporary swelling of cytoplasm during telophase",
        "A beneficial hormone that speeds up cell replacement without affecting the genome",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_33",
        "archetype": "33_carcinogen_classification_and_dna_damage",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "33_carcinogen_classification_and_dna_damage",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["carcinogen_definition_error", "dna_mutation_mechanism_confusion"],
        "hints": [
            "A carcinogen is a cancer-causing agent.",
            "It acts as a mutagen, causing chemical alterations or breaks in DNA sequences governing cell cycle regulation.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Define carcinogen as a cancer-causing agent.\nStep 2: Trace mechanism through DNA mutation in cell-cycle regulatory genes.\nStep 3: Confirm correct statement.",
        "solution_steps": [
            "Step 1: Define the term carcinogen.",
            "Step 2: Connect DNA mutation to cell cycle checkpoint breakdown.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_34_tobacco_smoke_carcinogens_and_lung_cancer(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    carcinogen_toxin = r.choice(["tar and polycyclic aromatic hydrocarbons", "nitrosamines and benzene compounds", "carbon monoxide and heavy trace carcinogens"])
    prompt = (
        f"Cigarette smoke contains over 70 recognized chemical carcinogens, including **{carcinogen_toxin}**. "
        f"In chronic smokers, how do these inhaled chemical mutagens lead to the development of bronchogenic carcinoma (lung cancer)?"
    )
    correct = "They form covalent DNA adducts in bronchial epithelial cells, mutating critical tumour suppressor genes such as p53 and triggering unchecked mitosis"
    distractors = [
        "They turn bronchial cells into photosynthetic algae that produce toxic glucose in the alveoli",
        "They permanently freeze the diaphragm muscle so oxygen cannot reach the heart",
        "They cause red blood cells to divide rapidly by meiosis inside pulmonary capillaries",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_34",
        "archetype": "34_tobacco_smoke_carcinogens_and_lung_cancer",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "34_tobacco_smoke_carcinogens_and_lung_cancer",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["smoking_carcinogen_mechanism_error", "bronchial_epithelial_oncogenesis_misunderstanding"],
        "hints": [
            "Tobacco carcinogens enter respiratory airways and damage the DNA of the bronchial lining.",
            "Repeated mutagenic damage to tumour suppressor genes like p53 results in uncontrolled mitotic proliferation of lung tissue.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify tobacco smoke chemical carcinogens.\nStep 2: Recognize DNA mutation in bronchial epithelial cells leading to lung carcinoma.\nStep 3: Confirm correct answer.",
        "solution_steps": [
            "Step 1: Identify chemical carcinogens in cigarette smoke.",
            "Step 2: Connect DNA adducts to oncogenic mutation.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_35_ultraviolet_radiation_and_melanoma(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    uv_type = r.choice(["UV-B (shortwave ultraviolet)", "UV-A and UV-B solar radiation"])
    prompt = (
        f"Exposure to solar **{uv_type}** is the primary environmental risk factor for cutaneous malignant melanoma. "
        f"What physical damage does ultraviolet radiation inflict upon the DNA of skin epidermal melanocytes?"
    )
    correct = "It induces covalent bonding between adjacent thymine bases forming thymine dimers, causing replication distortions and oncogenic mutations"
    distractors = [
        "It breaks down all keratin proteins into liquid cytoplasm without affecting DNA",
        "It immediately destroys all centrioles, forcing melanocytes to divide without spindles",
        "It strips the phosphorus atoms from cell membrane lipids, causing cell lysis",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_35",
        "archetype": "35_ultraviolet_radiation_and_melanoma",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "35_ultraviolet_radiation_and_melanoma",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["uv_radiation_damage_mechanism_error", "thymine_dimer_concept_error"],
        "hints": [
            "UV light is a physical carcinogen that directly penetrates skin cells.",
            "UV radiation creates thymine (pyrimidine) dimers in the DNA helix, leading to replication errors.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify UV radiation as a physical mutagen.\nStep 2: State its classic molecular lesion: thymine dimers.\nStep 3: Confirm correct answer.",
        "solution_steps": [
            "Step 1: Recognize UV radiation impact on epidermal DNA.",
            "Step 2: State thymine dimer formation and resulting melanoma risk.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_36_viral_carcinogens_hpv_and_cervical_cancer(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Persistent infection with high-risk oncogenic strains of the **Human Papillomavirus (HPV)** is the primary cause "
        "of cervical carcinoma in women. How do viral oncoproteins produced by HPV disrupt normal cell division in the cervical epithelium?"
    )
    correct = "Viral oncoproteins inactivate host tumour suppressor proteins (such as p53 and pRb), stripping away cell cycle checkpoints and allowing unchecked mitosis"
    distractors = [
        "The virus prevents mitochondria from generating ATP, causing cells to divide out of starvation",
        "The virus forces cervical cells to synthesize thick cellulose cell walls that trap carcinogens",
        "The virus directly converts somatic cervical epithelial cells into bacterial colonies",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_36",
        "archetype": "36_viral_carcinogens_hpv_and_cervical_cancer",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "36_viral_carcinogens_hpv_and_cervical_cancer",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["hpv_carcinogenesis_mechanism_error", "viral_tumorigenesis_confusion"],
        "hints": [
            "HPV produces oncoproteins (such as E6 and E7) that target guardian proteins of the cell cycle.",
            "Inactivation of p53 and retinoblastoma protein allows damaged cells to divide uncontrollably.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify HPV as a biological viral carcinogen.\nStep 2: Note inactivation of host tumour suppressor proteins (p53 and pRb).\nStep 3: Confirm correct answer.",
        "solution_steps": [
            "Step 1: Link HPV infection to cervical carcinoma.",
            "Step 2: State viral inhibition of cell cycle checkpoint suppressors.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_37_viral_carcinogens_hepatitis_b_and_c(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    hep_type = r.choice(["Hepatitis B virus (HBV)", "Hepatitis C virus (HCV)"])
    prompt = (
        f"Chronic infection with **{hep_type}** significantly increases an individual's lifetime risk of developing "
        f"hepatocellular carcinoma (primary liver cancer). What is the pathophysiological mechanism linking this chronic viral infection to malignancy?"
    )
    correct = "Chronic viral inflammation causes ongoing hepatocyte necrosis followed by continuous compensatory mitotic regeneration, increasing the probability of oncogenic mutations"
    distractors = [
        "The virus replaces liver cells with skeletal muscle tissue that cannot filter blood",
        "The virus inhibits all bile production, causing liver cells to petrify into limestone",
        "The virus causes the liver to undergo meiotic gametogenesis instead of somatic maintenance",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_37",
        "archetype": "37_viral_carcinogens_hepatitis_b_and_c",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "37_viral_carcinogens_hepatitis_b_and_c",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["hepatitis_carcinogenesis_error", "compensatory_proliferation_misunderstanding"],
        "hints": [
            f"Chronic {hep_type} causes continuous liver inflammation and damage.",
            "Rapid compensatory mitotic cycles over decades accumulate unrepaired DNA replication errors, leading to cancer.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify {hep_type} as a biological agent targeting the liver.\nStep 2: Recognize chronic cell death driving repeated compensatory mitosis and mutation accumulation.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Relate chronic viral infection to persistent tissue damage.",
            "Step 2: Connect compensatory mitosis to mutation risk.",
            f"Step 3: Confirm {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 38 TO 46: CONVENTIONAL ONCOLOGY, INDIGENOUS MEDICINE, SCREENING
# ============================================================================

def builder_38_conventional_treatment_surgical_resection(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In conventional oncology, what is the role and limitation of **surgical resection (surgery)** "
        "when managing solid malignant tumours?"
    )
    correct = "It physically removes the primary tumour mass and clear surrounding tissue margins, but cannot eliminate microscopic metastasized cells in distant organs"
    distractors = [
        "It uses high-energy electromagnetic waves to disintegrate cancer cell DNA non-invasively",
        "It cures all metastasized cancers permanently through a single incision",
        "It acts solely as a diagnostic biopsy and cannot be used for therapeutic tumour debulking",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_38",
        "archetype": "38_conventional_treatment_surgical_resection",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "38_conventional_treatment_surgical_resection",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["surgical_oncology_limitations_error", "systemic_vs_local_treatment_confusion"],
        "hints": [
            "Surgery is a local treatment modality.",
            "It excises the visible primary tumor but is ineffective against circulating micrometastases.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify surgery as a localized intervention.\nStep 2: Note requirement for systemic therapy (chemo/radiation) when metastases occur.\nStep 3: Confirm correct statement.",
        "solution_steps": [
            "Step 1: State the primary objective of surgical tumor excision.",
            "Step 2: Identify the limitation regarding distant metastatic spread.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_39_conventional_treatment_ionizing_radiation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "How does targeted **radiation therapy (radiotherapy)** selectively eradicate malignant cells in a localized tumour site?"
    )
    correct = "High-energy ionizing radiation creates double-stranded DNA breaks in tumour cells, triggering apoptotic cell death when they attempt to divide"
    distractors = [
        "It freezes the tumour at absolute zero using liquid nitrogen beams",
        "It introduces harmless viral genes that turn cancer cells into benign fat cells",
        "It floods the tumour with glucose to induce osmotic bursting of cell membranes",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_39",
        "archetype": "39_conventional_treatment_ionizing_radiation",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "39_conventional_treatment_ionizing_radiation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["radiation_mechanism_misconception", "ionizing_radiation_dna_damage_error"],
        "hints": [
            "Radiation therapy delivers focused high-energy X-rays or gamma rays.",
            "The radiation shatters DNA strands; cancer cells lack functional repair pathways and undergo apoptosis.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Understand ionizing radiation action on DNA.\nStep 2: Severe DNA breaks prevent mitotic completion, inducing cell death.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: State the nature of radiotherapy (high-energy ionizing rays).",
            "Step 2: Identify DNA double-strand breaks as the lethal lesion.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_40_conventional_treatment_cytotoxic_chemotherapy(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In systemic oncology, what is the core pharmacological principle of **cytotoxic chemotherapy**, "
        "and why is it administered in cyclic intervals separated by recovery periods?"
    )
    correct = "Chemotherapy drugs disrupt DNA replication or spindle fiber assembly in rapidly dividing cells; cyclic rest periods allow healthy dividing tissues (such as bone marrow and gut lining) to recover"
    distractors = [
        "Chemotherapy drugs target only dormant cells in G0; rest periods allow cancer cells to grow larger so they are easier to spot",
        "Chemotherapy drugs permanently coat all blood vessels with metal; rest periods allow the patient to regain body weight",
        "Chemotherapy is an antibiotic targeting bacteria; cycles prevent bacterial resistance in the bloodstream",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_40",
        "archetype": "40_conventional_treatment_cytotoxic_chemotherapy",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "40_conventional_treatment_cytotoxic_chemotherapy",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["chemotherapy_cycle_misunderstanding", "cytotoxic_drug_mechanism_error"],
        "hints": [
            "Chemotherapy targets the cellular machinery of cell division (mitosis and DNA synthesis).",
            "Because healthy rapidly proliferating tissues are also harmed, breaks between treatment cycles are essential for tissue recovery.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify chemotherapy as targeting rapidly dividing cells.\nStep 2: Note the necessity of cyclic recovery breaks for healthy tissues.\nStep 3: Confirm correct answer.",
        "solution_steps": [
            "Step 1: Define cytotoxic chemotherapy action against dividing cells.",
            "Step 2: Explain why rest periods are necessary for host recovery.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_41_chemotherapy_side_effects_rapidly_dividing_cells(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    side_effect = r.choice([
        ("hair loss (alopecia)", "rapidly dividing matrix cells in the hair follicle bulbs"),
        ("nausea, vomiting, and mouth ulcers (mucositis)", "rapidly dividing epithelial cells lining the mouth, stomach, and intestines"),
        ("increased vulnerability to infections and anemia", "actively dividing hematopoietic stem cells in the bone marrow"),
    ])
    prompt = (
        f"A cancer patient undergoing chemotherapy develops **{side_effect[0]}**. "
        f"Based on the mitotic target of chemotherapy drugs, why is this specific healthy tissue adversely affected?"
    )
    correct = f"Because chemotherapy non-specifically targets all rapidly dividing cells, and {side_effect[1]} have naturally high mitotic turnover rates"
    distractors = [
        "Because chemotherapy drugs specifically target melanin pigments in the hair and mouth",
        "Because cancer cells intentionally migrate to these healthy organs to destroy them",
        "Because radiation burns travel through the bloodstream directly into hair follicles",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_41",
        "archetype": "41_chemotherapy_side_effects_rapidly_dividing_cells",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "41_chemotherapy_side_effects_rapidly_dividing_cells",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["chemo_side_effect_mechanism_error", "rapidly_dividing_cells_vulnerability"],
        "hints": [
            f"Consider {side_effect[0]}.",
            "Chemotherapy cannot distinguish between dividing cancer cells and normal rapidly proliferating body cells.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify that {side_effect[1]} undergo frequent mitosis.\nStep 2: Chemotherapy antimitotic agents disrupt these healthy stem cells, producing side effects.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify high mitotic turnover in the affected healthy tissue.",
            "Step 2: Explain off-target cytotoxic effects of antimitotic drugs.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_42_indigenous_medicine_sutherlandia_frutescens(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In South African traditional and complementary healthcare, the indigenous shrub **Sutherlandia frutescens** "
        "(commonly known as *Cancer bush* or *uNwele*) is widely used by cancer patients. What is its recognized supportive role in patient management?"
    )
    correct = "It acts as an immune-boosting tonic that improves appetite, counteracts muscle wasting (cachexia), and reduces anxiety alongside conventional oncology care"
    distractors = [
        "It performs surgical excision of deep internal tumours through the digestive tract",
        "It acts as a radioactive isotope that replaces radiation therapy machines",
        "It replaces all DNA in cancer cells with plant cellulose to prevent metastasis",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_42",
        "archetype": "42_indigenous_medicine_sutherlandia_frutescens",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "42_indigenous_medicine_sutherlandia_frutescens",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["sutherlandia_role_misconception", "indigenous_medicine_complementary_role_error"],
        "hints": [
            "Sutherlandia frutescens is used as a holistic tonic by the Khoi and San peoples.",
            "It assists patients by boosting general wellbeing, stimulating appetite, and mitigating weakness during treatment.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Recall the traditional South African medicinal plant Sutherlandia frutescens (Cancer bush).\nStep 2: Note its supportive role in appetite, anxiety reduction, and immune strengthening.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: Identify Sutherlandia frutescens (Cancer bush / uNwele).",
            "Step 2: Describe its complementary role in supportive oncology.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_43_indigenous_medicine_hypoxis_hemerocallidea(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Another prominent South African indigenous plant used in traditional complementary therapy is **Hypoxis hemerocallidea** "
        "(African potato). What bioactive phytochemical properties make this corm extract valuable as a complementary wellness tonic?"
    )
    correct = "It contains plant sterols, sterolins, and rooperol derivatives that exhibit antioxidant and immune-modulating properties"
    distractors = [
        "It contains synthetic platinum chemotherapy compounds that dissolve all tumors within 24 hours",
        "It halts all cell division in the human body permanently",
        "It functions as an artificial lung during radiation therapy",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_43",
        "archetype": "43_indigenous_medicine_hypoxis_hemerocallidea",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "43_indigenous_medicine_hypoxis_hemerocallidea",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["african_potato_properties_error", "phytochemical_antioxidant_confusion"],
        "hints": [
            "African potato (Hypoxis hemerocallidea) is rich in sterolins and rooperol.",
            "It provides antioxidant and immune support in traditional complementary care.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify Hypoxis hemerocallidea (African potato).\nStep 2: Recognize its antioxidant and immunomodulatory sterolin compounds.\nStep 3: Confirm correct answer.",
        "solution_steps": [
            "Step 1: State the traditional uses of African potato.",
            "Step 2: Identify sterols and rooperol as key bioactive components.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_44_cancer_myths_and_evidence_based_facts(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    myth_context = r.choice([
        ("Cancer is contagious and can be transmitted from person to person through casual contact", "False: Cancer is a non-communicable genetic disease of somatic cell mutation that cannot be transmitted socially"),
        ("Cancer is always a fatal death sentence with zero chance of recovery", "False: Many cancers have high 5-year survival and cure rates when detected early and treated promptly"),
        ("Only elderly individuals can develop cancer", "False: While incidence rises with age, malignant diseases such as leukaemia and neuroblastoma occur in children and young adults"),
    ])
    prompt = (
        f"Public health education addresses common misconceptions surrounding oncology. "
        f"Which statement correctly refutes the widespread myth that: *\"{myth_context[0]}\"*?"
    )
    correct = myth_context[1]
    distractors = [
        "True: Cancer is transmitted through airborne droplets like influenza",
        "True: All human cells automatically become cancerous upon reaching age 50",
        "True: Eating only citrus fruits guarantees 100% cure of all late-stage metastatic cancers",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_44",
        "archetype": "44_cancer_myths_and_evidence_based_facts",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "44_cancer_myths_and_evidence_based_facts",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cancer_contagion_myth", "oncology_fatalism_misconception"],
        "hints": [
            f"Evaluate the myth: {myth_context[0]}.",
            "Cancer arises from internal DNA mutations within an individual's cells and cannot be caught from another person.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Analyze the public health myth: {myth_context[0]}.\nStep 2: Apply evidence-based biological reality: {correct}.\nStep 3: Confirm correct selection.",
        "solution_steps": [
            "Step 1: Read the targeted myth.",
            "Step 2: Contrast myth against scientific oncological evidence.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_45_lifestyle_risk_reduction_strategies(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "According to the World Health Organization and South African National Cancer Framework, "
        "which combination of evidence-based lifestyle modifications offers the most effective primary prevention strategy to lower lifetime cancer risk?"
    )
    correct = "Avoiding tobacco in all forms, maintaining regular physical exercise and healthy body mass, limiting alcohol intake, and using sun protection (sunscreen and shade)"
    distractors = [
        "Drinking unboiled stream water, avoiding all dietary fiber, and sleeping fewer than 3 hours per night",
        "Exposing skin to peak midday solar UV radiation daily without sunscreen to harden the epidermis",
        "Replacing all dietary vegetables with processed cured meats and refined sugar syrups",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_45",
        "archetype": "45_lifestyle_risk_reduction_strategies",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "45_lifestyle_risk_reduction_strategies",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cancer_prevention_lifestyle_error", "carcinogen_avoidance_confusion"],
        "hints": [
            "Primary prevention focuses on minimizing exposure to known carcinogens (tobacco, UV, alcohol, obesity).",
            "A balanced diet rich in antioxidants combined with physical activity reduces cellular inflammation and oxidative DNA damage.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify primary cancer risk reduction factors.\nStep 2: Emphasize tobacco cessation, diet/exercise, UV protection, and reduced alcohol.\nStep 3: Confirm correct choice.",
        "solution_steps": [
            "Step 1: State lifestyle risk factors linked to oncogenesis.",
            "Step 2: Identify comprehensive primary prevention strategies.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_46_early_screening_mammograms_and_pap_smears(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    test_context = r.choice([
        ("Pap smear (cervical cytology screening)", "detecting precancerous cervical epithelial dysplasia before progression to invasive carcinoma"),
        ("screening mammography (low-dose breast X-ray)", "detecting microcalcifications and asymptomatic localized breast tumours before palpable lump formation"),
    ])
    prompt = (
        f"In public health secondary prevention, why is routine screening via **{test_context[0]}** critical "
        f"for dramatically improving long-term clinical prognosis and survival?"
    )
    correct = f"Because it enables {test_context[1]}, allowing curative intervention before malignant metastasis occurs"
    distractors = [
        "Because the test automatically injects cytotoxic drugs into all body organs simultaneously",
        "Because it completely eliminates the need for any surgical or medical follow-up",
        "Because it modifies the patient's germline DNA to prevent passing genes to offspring",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_46",
        "archetype": "46_early_screening_mammograms_and_pap_smears",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "46_early_screening_mammograms_and_pap_smears",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["screening_vs_treatment_confusion", "early_detection_survival_benefit_error"],
        "hints": [
            f"Consider {test_context[0]}.",
            "Early detection catches localized pre-malignant or early-stage lesions before they invade lymphatic or vascular channels.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Understand the objective of {test_context[0]}.\nStep 2: Note that localized early-stage tumors have substantially higher curative rates.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the purpose of screening tests.",
            "Step 2: Explain the clinical benefit of detecting localized non-metastatic lesions.",
            f"Step 3: Confirm {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 47 TO 50: MITOTIC INDEX, ROOT SQUASH, CAPSTONE, AUTOPSY
# ============================================================================

def builder_47_mitotic_index_tissue_proliferation_calculation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    total_cells = r.choice([200, 250, 400, 500])
    dividing_cells = r.choice([16, 24, 30, 40, 50])
    # calculate Mitotic Index (MI)
    mi_val = round((dividing_cells / total_cells) * 100, 1)
    mi_str = str(mi_val).replace(".", "{,}")

    distractor_1 = round(((dividing_cells + 10) / total_cells) * 100, 1)
    distractor_2 = round((dividing_cells / (total_cells + 100)) * 100, 1)
    distractor_3 = round((total_cells / dividing_cells), 1)

    prompt = (
        f"A microscopic biopsy of a suspected tumor tissue section is analyzed under a high-power objective. "
        f"A total of **{total_cells} cells** are counted in the field of view, among which **{dividing_cells} cells** "
        f"are visibly undergoing active mitosis (prophase, metaphase, anaphase, or telophase). "
        f"Calculate the **Mitotic Index (MI)** of this tissue sample using the formula: "
        f"$$\\text{{Mitotic Index (MI)}} = \\left( \\frac{{\\text{{Number of cells in mitosis}}}}{{\\text{{Total number of cells observed}}}} \\right) \\times 100\\%$$"
    )
    correct = f"MI = {mi_str}\\%"
    distractors = [
        f"MI = {str(distractor_1).replace('.', '{,}')}\\%",
        f"MI = {str(distractor_2).replace('.', '{,}')}\\%",
        f"MI = {str(distractor_3).replace('.', '{,}')}\\%",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_47",
        "archetype": "47_mitotic_index_tissue_proliferation_calculation",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "47_mitotic_index_tissue_proliferation_calculation",
        "modality": "mathematics",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["mitotic_index_formula_inversion", "percentage_conversion_error"],
        "hints": [
            "Use the standard formula: MI = (cells in mitosis / total cells) × 100.",
            f"Substitute the given numbers: MI = ({dividing_cells} / {total_cells}) × 100.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 3,
        "worked_solution": (
            f"Step 1: State formula: $$\\text{{MI}} = \\left( \\frac{{\\text{{cells in mitosis}}}}{{\\text{{total cells}}}} \\right) \\times 100$$\n"
            f"Step 2: Substitute values: $$\\text{{MI}} = \\left( \\frac{{{dividing_cells}}}{{{total_cells}}} \\right) \\times 100$$\n"
            f"Step 3: Calculate: $$\\text{{MI}} = {mi_str}\\%$$."
        ),
        "solution_steps": [
            "Step 1: Write down the mitotic index formula.",
            f"Step 2: Insert {dividing_cells} dividing cells and {total_cells} total cells.",
            f"Step 3: Calculate {correct}.",
        ],
    }


def builder_48_microscopy_slide_preparation_root_tip_squash(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    stain_type = r.choice([
        ("acetocarmine / aceto-orcein", "binds to negatively charged DNA chromatin, staining condensed chromosomes dark red-purple"),
        ("Feulgen reagent (Schiff reagent)", "specifically stains DNA purine bases pink-magenta through acid hydrolysis"),
    ])
    prompt = (
        f"In a practical laboratory investigation to view mitotic stages in **onion (*Allium cepa*) root tips**, "
        f"learners treat the apical meristem with 1M hydrochloric acid (warm water bath) and stain with **{stain_type[0]}**. "
        f"What is the specific purpose of the acid maceration step, and why is this stain utilized?"
    )
    correct = f"Hydrochloric acid dissolves the pectin-rich middle lamella to separate cells into a monolayer, while {stain_type[0]} {stain_type[1]}"
    distractors = [
        "Hydrochloric acid dissolves all chromosomes so that only centrioles can be observed",
        "The acid bleaches the roots white so they can be photographed under ultraviolet lamps",
        "The stain makes the cell wall impermeable to light so the cytoplasm turns completely black",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_48",
        "archetype": "48_microscopy_slide_preparation_root_tip_squash",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "48_microscopy_slide_preparation_root_tip_squash",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["root_squash_maceration_error", "chromatin_staining_mechanism_confusion"],
        "hints": [
            "Acid maceration breaks down the pectin middle lamella, allowing tissue cells to spread out flat under the coverslip.",
            f"Stains like {stain_type[0]} selectively bind to nucleic acids, highlighting condensed chromosomes.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Recognize that HCl maceration softens cell-to-cell adhesion (pectin middle lamella).\nStep 2: Recognize chromosome-specific DNA staining ({stain_type[1]}).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State function of acid treatment (tissue softening and single cell layer).",
            "Step 2: State function of chromatic stain (differential DNA visibility).",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_49_capstone_mitosis_synthesis_rider(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec_2(seed, "metaphase", "49_capstone_mitosis_synthesis_rider")
    prompt = (
        f"A laboratory researcher applies **colchicine** (a chemical agent that prevents tubulin polymerization into microtubules) "
        f"to an actively proliferating somatic cell culture. Based on the mitotic stages shown in the figure, at which phase indicated by **Pin {pin}** "
        f"will mitotic progression be arrested, and what will happen to the sister chromatids?"
    )
    correct = "Arrest occurs at Metaphase (Pin " + pin + ") because spindle fibers cannot form or pull; sister chromatids fail to segregate into anaphase"
    distractors = [
        "Arrest occurs at Telophase because the cleavage furrow cannot synthesize cellulose",
        "Cells proceed through division without any impediment and produce quadrupled daughter nuclei",
        "Arrest occurs during S phase of interphase because colchicine directly replaces thymine in DNA",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_49",
        "archetype": "49_capstone_mitosis_synthesis_rider",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "49_capstone_mitosis_synthesis_rider",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["colchicine_mitotic_arrest_error", "spindle_poison_mechanism_confusion"],
        "hints": [
            f"Colchicine poisons microtubule spindle assembly. Locate Metaphase at Pin {pin}.",
            "Without functional spindle fibers attached to kinetochores, cells cannot pass the spindle assembly checkpoint into anaphase.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 3,
        "worked_solution": f"Step 1: Locate Metaphase at Pin {pin}.\nStep 2: Colchicine prevents microtubule polymerization, arresting cells in metaphase.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify metaphase alignment at Pin {pin}.",
            "Step 2: Relate tubulin inhibition to spindle checkpoint arrest.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_50_diagnostic_autopsy_cell_division_misconceptions(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec_2(seed, "anaphase", "50_diagnostic_autopsy_cell_division_misconceptions")
    prompt = (
        f"In an exam debrief analyzing student errors regarding mitotic cell division, a common misconception is: "
        f"*\"During mitotic anaphase shown at Pin {pin}, homologous chromosome pairs separate to halve the chromosome number.\"* "
        f"What is the scientifically rigorous diagnostic correction that eliminates this cognitive error?"
    )
    correct = "Correction: In mitotic anaphase, centromeres cleave and identical sister chromatids separate into daughter chromosomes; homologous pair separation occurs only in Meiosis I"
    distractors = [
        "Correction: In mitotic anaphase, cells undergo crossing over to double their chromosome number from 2n to 4n",
        "Correction: Mitotic anaphase does not separate any chromosomes; chromosomes only move during cytokinesis",
        "Correction: Centromeres remain permanently fused, and chromosomes dissolve into the mitochondrial matrix",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_50",
        "archetype": "50_diagnostic_autopsy_cell_division_misconceptions",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "50_diagnostic_autopsy_cell_division_misconceptions",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["mitosis_vs_meiosis_anaphase_confusion", "homologous_vs_sister_chromatid_separation"],
        "hints": [
            f"Pin {pin} indicates Anaphase on the mitotic plate.",
            "In mitosis, sister chromatids separate at their centromeres, preserving diploid ploidy (2n → 2n). Homologues only separate in Meiosis I.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 3,
        "worked_solution": f"Step 1: Locate Anaphase at Pin {pin}.\nStep 2: Contrast mitotic chromatid separation against meiotic homologous separation.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Locate Anaphase at Pin {pin}.",
            "Step 2: Articulate the cognitive repair: centromere split of sister chromatids, not homologue disjunction.",
            f"Step 3: Confirm {correct}.",
        ],
    }


BUILDERS: Dict[str, Any] = {
    "26_biological_significance_asexual_reproduction": builder_26_biological_significance_asexual_reproduction,
    "27_genetic_identity_parent_to_daughter_cells": builder_27_genetic_identity_parent_to_daughter_cells,
    "28_cancer_uncontrolled_mitotic_proliferation": builder_28_cancer_uncontrolled_mitotic_proliferation,
    "29_proto_oncogenes_and_tumor_suppressors": builder_29_proto_oncogenes_and_tumor_suppressors,
    "30_benign_vs_malignant_tumor_capsule": builder_30_benign_vs_malignant_tumor_capsule,
    "31_metastasis_pathways_vascular_and_lymphatic": builder_31_metastasis_pathways_vascular_and_lymphatic,
    "32_angiogenesis_in_solid_tumors": builder_32_angiogenesis_in_solid_tumors,
    "33_carcinogen_classification_and_dna_damage": builder_33_carcinogen_classification_and_dna_damage,
    "34_tobacco_smoke_carcinogens_and_lung_cancer": builder_34_tobacco_smoke_carcinogens_and_lung_cancer,
    "35_ultraviolet_radiation_and_melanoma": builder_35_ultraviolet_radiation_and_melanoma,
    "36_viral_carcinogens_hpv_and_cervical_cancer": builder_36_viral_carcinogens_hpv_and_cervical_cancer,
    "37_viral_carcinogens_hepatitis_b_and_c": builder_37_viral_carcinogens_hepatitis_b_and_c,
    "38_conventional_treatment_surgical_resection": builder_38_conventional_treatment_surgical_resection,
    "39_conventional_treatment_ionizing_radiation": builder_39_conventional_treatment_ionizing_radiation,
    "40_conventional_treatment_cytotoxic_chemotherapy": builder_40_conventional_treatment_cytotoxic_chemotherapy,
    "41_chemotherapy_side_effects_rapidly_dividing_cells": builder_41_chemotherapy_side_effects_rapidly_dividing_cells,
    "42_indigenous_medicine_sutherlandia_frutescens": builder_42_indigenous_medicine_sutherlandia_frutescens,
    "43_indigenous_medicine_hypoxis_hemerocallidea": builder_43_indigenous_medicine_hypoxis_hemerocallidea,
    "44_cancer_myths_and_evidence_based_facts": builder_44_cancer_myths_and_evidence_based_facts,
    "45_lifestyle_risk_reduction_strategies": builder_45_lifestyle_risk_reduction_strategies,
    "46_early_screening_mammograms_and_pap_smears": builder_46_early_screening_mammograms_and_pap_smears,
    "47_mitotic_index_tissue_proliferation_calculation": builder_47_mitotic_index_tissue_proliferation_calculation,
    "48_microscopy_slide_preparation_root_tip_squash": builder_48_microscopy_slide_preparation_root_tip_squash,
    "49_capstone_mitosis_synthesis_rider": builder_49_capstone_mitosis_synthesis_rider,
    "50_diagnostic_autopsy_cell_division_misconceptions": builder_50_diagnostic_autopsy_cell_division_misconceptions,
}

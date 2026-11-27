"""Grade 10 Life Sciences Term 1: Cell Division (Mitosis) Archetypes 01 to 25.

Fully aligned with South African National Curriculum Standards:
- Grounded in curriculum_docs_auto/LifeSciences_Gr10/Term 1/02. Cell division.md
- Subskills 01-15: Campbell Curated Plates (mitosis_stages master plate + calibrated pins)
- Subskills 16-25: Cell Cycle, Interphase, Chromosomes, and Cytokinesis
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
    raw = f"{seed}_{key}_{index}_mitosis_ls10"
    return sha256(raw.encode("utf-8")).hexdigest()[:8]


def _build_mitosis_diagram_spec(seed: int, target_key: str, subskill: str) -> Tuple[Dict[str, Any], str, Dict[str, Any]]:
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
# SUBSKILLS 01 TO 15: CAMPBELL CURATED PLATES (mitosis_stages)
# ============================================================================

def builder_01_prophase_stage_identification(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "prophase", "01_prophase_stage_identification")
    prompt_variants = [
        f"Examine the 4-phase mitotic division diagram. Which mitotic phase is indicated by **Pin {pin}**, where chromatin condenses into distinct double-chromatid chromosomes and the nuclear envelope begins to disintegrate?",
        f"Study the somatic cell division plate. Identify the initial stage of mitosis designated by **Pin {pin}**, during which centrioles migrate toward opposite cell poles and spindle fibres polymerize.",
    ]
    prompt = prompt_variants[seed % len(prompt_variants)]
    correct = "Stage 1: Prophase"
    distractors = ["Stage 2: Metaphase", "Stage 3: Anaphase", "Stage 4: Telophase & Cytokinesis"]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_01",
        "archetype": "01_prophase_stage_identification",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "01_prophase_stage_identification",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["prophase_metaphase_confusion", "nuclear_envelope_timing_error"],
        "hints": [
            f"Observe Pin {pin} in the 4-phase sequence. Note that chromosomes are condensed but not yet aligned along the equator.",
            "During Prophase, the nuclear envelope breaks down and chromatin fibers condense into visible chromosomes.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Pin {pin} on the mitosis plate.\nStep 2: Note the condensing chromatin and disintegrating nuclear membrane characteristic of Prophase.\nStep 3: Confirm that Pin {pin} represents {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} on the mitosis plate.",
            "Step 2: Identify condensed double-stranded chromosomes before alignment.",
            f"Step 3: Conclude the stage is {correct}.",
        ],
    }


def builder_02_metaphase_equatorial_alignment(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "metaphase", "02_metaphase_equatorial_alignment")
    prompt_variants = [
        f"Observe the somatic division figure. Identify the mitotic stage marked by **Pin {pin}**, where all duplicated chromosomes line up in single file along the equatorial plate of the cell.",
        f"Study the mitotic stages plate. Which phase is designated by **Pin {pin}**, where centromeres are attached to contracting spindle microtubules directly at the cell equator?",
    ]
    prompt = prompt_variants[seed % len(prompt_variants)]
    correct = "Stage 2: Metaphase"
    distractors = ["Stage 1: Prophase", "Stage 3: Anaphase", "Stage 4: Telophase & Cytokinesis"]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_02",
        "archetype": "02_metaphase_equatorial_alignment",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "02_metaphase_equatorial_alignment",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["metaphase_equator_misidentification", "spindle_attachment_misunderstanding"],
        "hints": [
            f"Locate Pin {pin} on the plate. Notice the linear arrangement across the middle of the cell.",
            "Remember 'M' for Metaphase = Middle / Equator.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Pin {pin} on the mitosis diagram.\nStep 2: Recognize chromosomes aligned along the equatorial plate.\nStep 3: Conclude that Pin {pin} represents {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} on the mitosis plate.",
            "Step 2: Identify chromosomes organized along the equatorial axis.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_03_anaphase_chromatid_segregation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "anaphase", "03_anaphase_chromatid_segregation")
    prompt_variants = [
        f"In the provided mitosis plate, which stage is indicated by **Pin {pin}**, where centromeres have cleaved and sister chromatids migrate as daughter chromosomes toward opposite poles?",
        f"Examine Pin {pin} on the cell division diagram. Identify the stage characterized by the mechanical separation of chromatids moving poleward as V-shaped structures.",
    ]
    prompt = prompt_variants[seed % len(prompt_variants)]
    correct = "Stage 3: Anaphase"
    distractors = ["Stage 1: Prophase", "Stage 2: Metaphase", "Stage 4: Telophase & Cytokinesis"]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_03",
        "archetype": "03_anaphase_chromatid_segregation",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "03_anaphase_chromatid_segregation",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["anaphase_chromatid_separation_error", "anaphase_telophase_confusion"],
        "hints": [
            f"Pin {pin} indicates chromosomes pulled apart toward opposite poles.",
            "Remember 'A' for Anaphase = Apart / Away.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Pin {pin} on the plate.\nStep 2: Notice the splitting centromeres and poleward movement of daughter chromosomes.\nStep 3: Confirm that Pin {pin} indicates {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} on the plate.",
            "Step 2: Observe chromatids segregated away from the equator.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_04_telophase_nuclear_envelope_reformation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "telophase_cytokinesis", "04_telophase_nuclear_envelope_reformation")
    prompt_variants = [
        f"Refer to the mitotic stages plate. Which phase is indicated by **Pin {pin}**, where daughter chromosomes arrive at opposite poles, nuclear membranes re-form, and cytokinesis completes the formation of two identical daughter cells?",
        f"Study the mitotic diagram. Identify the final phase marked by **Pin {pin}**, in which chromosomes decondense back into chromatin and two separate daughter nuclei are established.",
    ]
    prompt = prompt_variants[seed % len(prompt_variants)]
    correct = "Stage 4: Telophase & Cytokinesis"
    distractors = ["Stage 1: Prophase", "Stage 2: Metaphase", "Stage 3: Anaphase"]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_04",
        "archetype": "04_telophase_nuclear_envelope_reformation",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "04_telophase_nuclear_envelope_reformation",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["telophase_definition_error", "cytokinesis_karyokinesis_fusion"],
        "hints": [
            f"Observe Pin {pin} showing two reforming nuclei and dividing cytoplasm.",
            "Telophase is the reverse of prophase: nuclear envelopes reform and chromosomes uncoil.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Pin {pin} on the plate.\nStep 2: Observe two distinct poles with newly enclosed daughter nuclei.\nStep 3: Conclude that Pin {pin} indicates {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} on the plate.",
            "Step 2: Observe reforming nuclear membranes and cytoplasmic division.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_05_centromere_kinetochore_pin_identification(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "centromere", "05_centromere_kinetochore_pin_identification")
    prompt_variants = [
        f"Study the mitotic diagram. Identify the specialized chromosomal structure indicated by **Pin {pin}** that holds sister chromatids together and serves as the attachment point for spindle microtubules.",
        f"On the provided mitotic plate, what structure is designated by **Pin {pin}**, which splits longitudinally during anaphase to allow sister chromatid disjunction?",
    ]
    prompt = prompt_variants[seed % len(prompt_variants)]
    correct = "Centromere (Kinetochore)"
    distractors = [
        "Centrosome / Centriole pair",
        "Spindle Fibers (Microtubules)",
        "Cleavage Furrow (Cytokinesis)",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_05",
        "archetype": "05_centromere_kinetochore_pin_identification",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "05_centromere_kinetochore_pin_identification",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["centromere_centrosome_confusion", "kinetochore_spindle_inversion"],
        "hints": [
            f"Pin {pin} points directly to the constricted region joining the two chromatids.",
            "The centromere holds sister chromatids together until anaphase begins.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Pin {pin} on the chromosome structure.\nStep 2: Identify the primary constriction holding chromatids.\nStep 3: Confirm that Pin {pin} points to the {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} on the chromosome.",
            "Step 2: Identify the constriction site linking chromatids.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_06_spindle_fiber_microtubule_apparatus(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "spindle_fibers", "06_spindle_fiber_microtubule_apparatus")
    prompt_variants = [
        f"Observe the mitotic plate. Identify the filamentous protein structures indicated by **Pin {pin}** that radiate between opposite poles and mechanically maneuver chromosomes during cell division.",
        f"Which cellular apparatus is indicated by **Pin {pin}**, composed of polymerized tubulin microtubules that contract to draw chromatids to opposite poles during anaphase?",
    ]
    prompt = prompt_variants[seed % len(prompt_variants)]
    correct = "Spindle Fibers (Microtubules)"
    distractors = [
        "Chromatin Fibers (DNA-histones)",
        "Nuclear Envelope Fragments",
        "Actin Microfilament Furrow",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_06",
        "archetype": "06_spindle_fiber_microtubule_apparatus",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "06_spindle_fiber_microtubule_apparatus",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["spindle_fiber_misidentification", "microtubule_vs_chromatin_error"],
        "hints": [
            f"Locate Pin {pin} connecting the poles to the centromeres.",
            "Spindle fibers polymerize to guide and pull chromosomes during mitosis.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Pin {pin} on the mitotic apparatus.\nStep 2: Note the fine fibers connecting poles and centromeres.\nStep 3: Confirm that Pin {pin} designates {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} spanning between poles.",
            "Step 2: Recognize mitotic spindle microtubules.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_07_cleavage_furrow_cytokinesis_identification(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "cleavage_furrow", "07_cleavage_furrow_cytokinesis_identification")
    prompt_variants = [
        f"In the provided cell division plate, identify the inward constriction of the plasma membrane marked by **Pin {pin}** that pinches the animal cell cytoplasm into two daughter cells during cytokinesis.",
        f"What structure or zone is indicated by **Pin {pin}**, formed by a contracting microfilament ring that executes cytoplasmic division in dividing animal cells?",
    ]
    prompt = prompt_variants[seed % len(prompt_variants)]
    correct = "Cleavage Furrow (Cytokinesis)"
    distractors = [
        "Cell Plate (Phragmoplast)",
        "Centromere Constriction",
        "Nuclear Envelope Invagination",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_07",
        "archetype": "07_cleavage_furrow_cytokinesis_identification",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "07_cleavage_furrow_cytokinesis_identification",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["cleavage_furrow_vs_cell_plate_error", "cytokinesis_invagination_confusion"],
        "hints": [
            f"Pin {pin} points to the groove pinching inward at the equator of the dividing cell.",
            "Animal cells divide their cytoplasm by pinching inward via a cleavage furrow.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Pin {pin} at the equatorial membrane indentation.\nStep 2: Recognize the contractile furrow pinching the animal cell.\nStep 3: Confirm that Pin {pin} marks the {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} on the dividing cell perimeter.",
            "Step 2: Identify the inward pinching of the plasma membrane.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_08_mitotic_stage_chronological_ordering(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "prophase", "08_mitotic_stage_chronological_ordering")
    prompt = (
        f"Study the mitotic stages figure. Starting from the initial phase marked by **Pin {pin}**, "
        f"what is the strictly correct chronological sequence of karyokinesis and cell division in eukaryotic somatic cells?"
    )
    correct = "Prophase → Metaphase → Anaphase → Telophase (followed by Cytokinesis)"
    distractors = [
        "Metaphase → Prophase → Telophase → Anaphase",
        "Prophase → Anaphase → Metaphase → Telophase",
        "Interphase → Anaphase → Metaphase → Prophase",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_08",
        "archetype": "08_mitotic_stage_chronological_ordering",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "08_mitotic_stage_chronological_ordering",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["mitosis_sequence_inversion", "ipmat_mnemonic_error"],
        "hints": [
            "Use the standard mnemonic IPMAT: Interphase, Prophase, Metaphase, Anaphase, Telophase.",
            f"Starting at Prophase (Pin {pin}), chromosomes condense, align at the middle, separate apart, and form two nuclei.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {pin} as Prophase.\nStep 2: Recall the mandatory order: Prophase (P) → Metaphase (M) → Anaphase (A) → Telophase (T).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Note that Pin {pin} indicates Prophase.",
            "Step 2: Apply the IPMAT rule: Prophase → Metaphase → Anaphase → Telophase.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_09_chromosome_count_ploidy_conservation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "metaphase", "09_chromosome_count_ploidy_conservation")
    n_diploid = r.choice([4, 6, 8, 46])
    prompt = (
        f"If a diploid somatic cell having {n_diploid} chromosomes undergoes mitosis as depicted in the plate "
        f"(with metaphase alignment shown at **Pin {pin}**), how many chromosomes will each daughter cell possess upon completion of telophase?"
    )
    correct = f"{n_diploid} chromosomes (diploid condition conserved, 2n = {n_diploid})"
    distractors = [
        f"{n_diploid // 2} chromosomes (halved to haploid condition, n = {n_diploid // 2})",
        f"{n_diploid * 2} chromosomes (doubled to tetraploid condition, 4n = {n_diploid * 2})",
        f"{n_diploid - 1} chromosomes (due to polar loss during anaphase)",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_09",
        "archetype": "09_chromosome_count_ploidy_conservation",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "09_chromosome_count_ploidy_conservation",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["mitosis_ploidy_reduction_confusion", "mitosis_vs_meiosis_chromosome_count"],
        "hints": [
            f"Observe Pin {pin}. Mitosis is an equational division where chromosome number is strictly conserved.",
            f"Parent cell with 2n = {n_diploid} produces two identical daughter cells, each with 2n = {n_diploid}.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Metaphase at Pin {pin}.\nStep 2: Recall that mitosis maintains ploidy (2n → 2n).\nStep 3: A cell with {n_diploid} chromosomes yields daughter cells each with {n_diploid} chromosomes.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} on the plate.",
            f"Step 2: Apply equational division principle: 2n = {n_diploid} remains constant.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_10_prophase_centriole_migration_vs_asters(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "prophase", "10_prophase_centriole_migration_vs_asters")
    prompt = (
        f"Observe the stage indicated by **Pin {pin}** on the mitosis figure. "
        f"What event occurs regarding centrioles during this prophase stage in dividing animal cells that does NOT occur in higher plant cells?"
    )
    correct = "Centrioles duplicate and migrate to opposite poles, forming radiating asters"
    distractors = [
        "Centrioles synthesize the cellulose cell plate across the equator",
        "Centrioles cleave the centromeres of chromatin fibers prematurely",
        "Centrioles disappear entirely and fuse with the nucleolus",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_10",
        "archetype": "10_prophase_centriole_migration_vs_asters",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "10_prophase_centriole_migration_vs_asters",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["centriole_plant_presence_error", "aster_formation_misunderstanding"],
        "hints": [
            f"Look at Pin {pin} showing prophase. Note the movement of centrosomes toward opposite poles.",
            "Animal cells have centrioles that organize aster rays; higher plant cells form spindle fibers without centrioles.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Prophase at Pin {pin}.\nStep 2: Recall that animal cells possess centrioles which migrate to opposite poles to form asters.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Locate Prophase at Pin {pin}.",
            "Step 2: Compare animal vs plant spindle organizers.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_11_metaphase_plate_vs_anaphase_transition(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "metaphase", "11_metaphase_plate_vs_anaphase_transition")
    prompt = (
        f"Study the metaphase configuration indicated by **Pin {pin}**. "
        f"What critical biochemical checkpoint event must occur before the cell can safely transition from this stage into anaphase?"
    )
    correct = "All kinetochores must be properly attached to spindle microtubules from opposite poles"
    distractors = [
        "The nuclear membrane must completely reform around all chromosomes",
        "The cell wall must synthesize a cellulose middle lamella",
        "Crossing over must exchange non-sister chromatid segments",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_11",
        "archetype": "11_metaphase_plate_vs_anaphase_transition",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "11_metaphase_plate_vs_anaphase_transition",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["spindle_checkpoint_error", "crossing_over_in_mitosis_error"],
        "hints": [
            f"Locate Metaphase at Pin {pin}. Consider the M-checkpoint (spindle assembly checkpoint).",
            "The spindle checkpoint ensures that tension exists on all centromeres before chromatids separate.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Metaphase at Pin {pin}.\nStep 2: The M-checkpoint verifies spindle attachment to avoid non-disjunction.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} at metaphase.",
            "Step 2: Recall spindle assembly checkpoint requirements.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_12_anaphase_daughter_chromosome_v_shape(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "anaphase", "12_anaphase_daughter_chromosome_v_shape")
    prompt = (
        f"During the anaphase stage marked by **Pin {pin}** on the mitosis figure, separated chromatids assume a characteristic "
        f"V-shape or inverted V-shape as they are pulled toward the poles. What causes this geometric configuration?"
    )
    correct = "The centromere leads toward the pole while the chromosome arms drag behind through the viscous cytoplasm"
    distractors = [
        "The telomeres are actively pulled first by specialized centriolar hooks",
        "The cleavage furrow exerts lateral pressure that bends the chromatid tips inward",
        "Nuclear pore complexes compress the chromosomes as they approach the pole",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_12",
        "archetype": "12_anaphase_daughter_chromosome_v_shape",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "12_anaphase_daughter_chromosome_v_shape",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["anaphase_v_shape_misconception", "centromere_lead_misunderstanding"],
        "hints": [
            f"Observe Pin {pin} showing V-shaped daughter chromosomes moving toward the poles.",
            "Microtubules attach to the kinetochore/centromere, pulling it ahead while the arms trail behind.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Anaphase at Pin {pin}.\nStep 2: Recognize that spindle fibers apply tension at the centromere, making it the apex of the V-shape.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} on the plate.",
            "Step 2: Understand hydrodynamic drag on trailing chromosome arms.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_13_telophase_cytokinesis_furrow_depth(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "cleavage_furrow", "13_telophase_cytokinesis_furrow_depth")
    prompt = (
        f"Observe the structure indicated by **Pin {pin}** on the somatic division plate. "
        f"Which cytoskeletal elements are responsible for creating and deepening this contractile furrow during cytokinesis?"
    )
    correct = "Actin microfilaments and myosin motor proteins contracting just under the plasma membrane"
    distractors = [
        "Tubulin microtubules polymerizing outward to rupture the cell cortex",
        "Intermediate keratin filaments dissolving the lipid bilayer at the equator",
        "Cellulose synthase complexes depositing rigid microfibrils inward",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_13",
        "archetype": "13_telophase_cytokinesis_furrow_depth",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "13_telophase_cytokinesis_furrow_depth",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["contractile_ring_biochemistry_error", "microfilament_microtubule_confusion"],
        "hints": [
            f"Pin {pin} indicates the cleavage furrow during cytokinesis.",
            "The furrow is driven by a contractile ring made of actin microfilaments and myosin motors.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Pin {pin} at the cleavage furrow.\nStep 2: Recall that animal cytokinesis relies on an actin-myosin contractile ring.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} at the furrow.",
            "Step 2: Identify actin and myosin contractile ring function.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_14_mitosis_four_stage_diagnostic_distinction(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "telophase_cytokinesis", "14_mitosis_four_stage_diagnostic_distinction")
    prompt = (
        f"In diagnostic cell biology, which pair of events uniquely distinguishes the terminal stage marked by **Pin {pin}** "
        f"from the preceding three stages of karyokinesis?"
    )
    correct = "Decondensation of chromosomes into diffuse chromatin and reformation of the nuclear envelopes"
    distractors = [
        "Alignment of homologous chromosomes in pairs and crossing over between non-sister chromatids",
        "Dissolution of the nuclear membrane and condensation of chromatin into visible threads",
        "Splitting of centromeres and rapid shortening of kinetochore microtubules",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_14",
        "archetype": "14_mitosis_four_stage_diagnostic_distinction",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "14_mitosis_four_stage_diagnostic_distinction",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["telophase_diagnostic_features_error", "prophase_telophase_reversal_confusion"],
        "hints": [
            f"Pin {pin} marks Telophase & Cytokinesis.",
            "Telophase specifically reverses prophase: chromosomes uncoil into chromatin and new nuclear membranes assemble.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Pin {pin} at Telophase.\nStep 2: Note the nuclear envelope reformation and uncoiling of daughter chromosomes into chromatin.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} representing telophase.",
            "Step 2: Identify nuclear membrane reformation and chromosome decondensation.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_15_chromatid_vs_chromosome_ratio_per_phase(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    diag, pin, target = _build_mitosis_diagram_spec(seed, "centromere", "15_chromatid_vs_chromosome_ratio_per_phase")
    prompt = (
        f"Study the centromere structure indicated by **Pin {pin}**. Before this centromere splits during anaphase, "
        f"what is the exact ratio of chromatids to centromeres in each individual replicated chromosome during metaphase?"
    )
    correct = "2 chromatids to 1 centromere (2:1 ratio)"
    distractors = [
        "1 chromatid to 1 centromere (1:1 ratio)",
        "4 chromatids to 1 centromere (4:1 ratio)",
        "2 chromatids to 2 centromeres (1:1 ratio)",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_15",
        "archetype": "15_chromatid_vs_chromosome_ratio_per_phase",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "15_chromatid_vs_chromosome_ratio_per_phase",
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag,
        "diagram_meta": diag,
        "misconception_tags": ["chromatid_chromosome_ratio_error", "centromere_counting_misconception"],
        "hints": [
            f"Pin {pin} points to the centromere. Each replicated metaphase chromosome has two sister chromatids.",
            "Two identical sister chromatids are held together by a single shared centromere until anaphase disjunction.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate Pin {pin} at the centromere.\nStep 2: Replicated chromosomes have two sister chromatids joined at one centromere.\nStep 3: Confirm ratio is {correct}.",
        "solution_steps": [
            f"Step 1: Locate Pin {pin} on the centromere.",
            "Step 2: Count 2 sister chromatids per centromere prior to anaphase.",
            f"Step 3: Confirm {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 16 TO 25: CELL CYCLE, INTERPHASE, CHROMOSOMES, CYTOKINESIS
# ============================================================================

def builder_16_cell_cycle_interphase_duration_proportions(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    percent_interphase = r.choice([90, 85, 92])
    percent_mitosis = 100 - percent_interphase
    prompt = (
        f"In a population of actively proliferating human somatic cells with an average cell cycle duration of 24 hours, "
        f"approximately what proportion of the total cycle time is occupied by **interphase** compared to the **mitotic phase (M-phase)**?"
    )
    correct = f"Interphase accounts for approximately {percent_interphase}% of the cycle, while mitosis and cytokinesis take ~{percent_mitosis}%"
    distractors = [
        f"Interphase takes ~{percent_mitosis}%, while mitosis requires ~{percent_interphase}% of the total cycle",
        "Interphase and mitosis are divided equally at 50% each",
        "Mitosis occupies 95% of the cycle, with interphase lasting only 5%",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_16",
        "archetype": "16_cell_cycle_interphase_duration_proportions",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "16_cell_cycle_interphase_duration_proportions",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["interphase_duration_underestimation", "mitosis_duration_overestimation"],
        "hints": [
            "Interphase is the longest stage of the cell cycle during which cell growth, protein synthesis, and DNA replication take place.",
            "Mitosis is relatively brief, taking approximately 1 to 2 hours of a 24-hour cycle (~10%).",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Recall the duration of cell cycle phases.\nStep 2: Interphase (G1, S, G2) takes ~90% of cycle time, while M-phase takes ~10%.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Understand that interphase represents the major metabolic preparatory period.",
            "Step 2: Account for ~90% in interphase vs ~10% in mitosis.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_17_s_phase_dna_replication_quantification(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    n_chromosomes = r.choice([46, 24, 12])
    prompt = (
        f"A diploid somatic cell enters the **S phase (synthesis phase)** of interphase with {n_chromosomes} unreplicated chromosomes "
        f"(each composed of one DNA double helix). At the conclusion of S phase, what is the exact number of chromosomes and sister chromatids present in the nucleus?"
    )
    correct = f"{n_chromosomes} chromosomes consisting of {n_chromosomes * 2} sister chromatids"
    distractors = [
        f"{n_chromosomes * 2} separate chromosomes consisting of {n_chromosomes * 2} chromatids",
        f"{n_chromosomes // 2} chromosomes consisting of {n_chromosomes} chromatids",
        f"{n_chromosomes} chromosomes consisting of {n_chromosomes} chromatids (no change in DNA content)",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_17",
        "archetype": "17_s_phase_dna_replication_quantification",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "17_s_phase_dna_replication_quantification",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["s_phase_chromosome_doubling_fallacy", "chromatid_vs_chromosome_count_error"],
        "hints": [
            "Chromosome count is determined by the number of functional centromeres.",
            "During S phase, DNA replicates so each chromosome now consists of two sister chromatids joined at one centromere.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Chromosome count is defined by centromeres: still {n_chromosomes}.\nStep 2: DNA replication doubles chromatid count: {n_chromosomes} × 2 = {n_chromosomes * 2} chromatids.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Distinguish chromosome number from chromatid number.",
            f"Step 2: Centromere count remains {n_chromosomes}; chromatids double to {n_chromosomes * 2}.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_18_g1_and_g2_growth_checkpoints(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt_variants = [
        "What key biological process occurs during the **G1 phase (First Gap)** of interphase that prepares a newly divided daughter cell for subsequent DNA replication?",
        "During the **G2 phase (Second Gap)** of interphase, what essential preparations are completed prior to entering prophase of mitosis?",
    ]
    variant = seed % len(prompt_variants)
    prompt = prompt_variants[variant]
    if variant == 0:
        correct = "Intensive protein synthesis, accumulation of ATP energy, and rapid cell growth to mature size"
        distractors = [
            "Duplication of all chromosomal DNA into sister chromatids",
            "Disintegration of the nuclear membrane and condensation of chromatin",
            "Separation of sister chromatids by spindle fibers",
        ]
        misconception_tags = ["g1_dna_synthesis_confusion", "g1_mitosis_event_error"]
        hints = [
            "G1 occurs immediately following cytokinesis before DNA replication.",
            "Cells synthesize structural proteins and enzymes to grow to normal functional size.",
            "Eliminate options describing S-phase DNA replication or M-phase nuclear division.",
        ]
    else:
        correct = "Replication of cytoplasmic organelles and synthesis of tubulin proteins for the mitotic spindle"
        distractors = [
            "Condensation of chromatin into heterochromatin and cytokinesis furrowing",
            "Halving of the diploid chromosome number from 2n to n",
            "Translation of hemoglobin to transport oxygen to chromosomes",
        ]
        misconception_tags = ["g2_organelle_replication_confusion", "g2_meiotic_reduction_error"]
        hints = [
            "G2 occurs after DNA has already been duplicated in S phase.",
            "The cell checks DNA integrity and replicates organelles (like mitochondria) while preparing spindle tubulin.",
            "Eliminate options describing meiotic reduction or mitotic cytokinesis.",
        ]

    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_18",
        "archetype": "18_g1_and_g2_growth_checkpoints",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "18_g1_and_g2_growth_checkpoints",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": misconception_tags,
        "hints": hints,
        "marks": 2,
        "worked_solution": f"Step 1: Identify the target interphase sub-stage.\nStep 2: Recall the specific physiological events of G1 vs G2.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify whether the question concerns G1 or G2.",
            "Step 2: State the metabolic and synthetic focus of that stage.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_19_g0_quiescent_non_dividing_state(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    cell_example = r.choice(["mature neurons in the central nervous system", "cardiac muscle cells (myocytes)", "specialized skeletal muscle fibers"])
    prompt = (
        f"Certain specialized eukaryotic cells, such as {cell_example}, exit the active cell cycle after differentiation "
        f"and enter a quiescent state where they perform metabolic functions but do not replicate or divide. What is this state termed?"
    )
    correct = "G0 phase (quiescent resting state outside the division cycle)"
    distractors = [
        "S phase (DNA replication arrest)",
        "M phase (mitotic dormancy)",
        "Apoptosis phase (programmed cell death)",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_19",
        "archetype": "19_g0_quiescent_non_dividing_state",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "19_g0_quiescent_non_dividing_state",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["g0_definition_misunderstanding", "g0_vs_apoptosis_confusion"],
        "hints": [
            "Cells that no longer divide exit from G1 into a non-dividing phase.",
            "This phase is designated as G zero (G0).",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify the non-dividing differentiated cell state.\nStep 2: Differentiated nerve and muscle cells enter G0.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Recognize cells exiting the division cycle.",
            "Step 2: Name the G0 resting state.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_20_chromosome_anatomy_sister_chromatids(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In a eukaryotic chromosome observed during early prophase, which description accurately defines "
        "the relationship between the two **sister chromatids** joined at the centromere?"
    )
    correct = "Two genetically identical strands containing identical nucleotide sequences produced by semiconservative DNA replication"
    distractors = [
        "One maternal chromosome and one paternal chromosome possessing different alleles for homologous genes",
        "Two protein filaments composed solely of actin microfilaments without genetic DNA material",
        "One active coding DNA strand and one non-coding ribonucleic acid (RNA) primer strand",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_20",
        "archetype": "20_chromosome_anatomy_sister_chromatids",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "20_chromosome_anatomy_sister_chromatids",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["sister_chromatid_vs_homologous_chromosome_confusion", "allele_origin_error"],
        "hints": [
            "Sister chromatids are exact carbon copies produced when DNA replicates during S phase.",
            "Do not confuse sister chromatids (identical copies) with homologous chromosomes (maternal and paternal homologues).",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Recall origin of sister chromatids from S-phase replication.\nStep 2: Sister chromatids have identical DNA sequences.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: Distinguish sister chromatids from homologous chromosomes.",
            "Step 2: Identify them as products of DNA replication.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_21_karyotype_diploid_somatic_human_cells(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    autosomes = 44
    gonosomes = 2
    total = autosomes + gonosomes
    prompt = (
        f"In normal human somatic cells, the diploid chromosome complement (2n = {total}) is partitioned into which "
        f"combination of autosomes and gonosomes (sex chromosomes)?"
    )
    correct = f"{autosomes} autosomes (22 homologous pairs) and {gonosomes} gonosomes (1 pair: XX in females, XY in males)"
    distractors = [
        f"{total} autosomes and 0 gonosomes (sex chromosomes exist only in gametes)",
        f"{total // 2} autosomes and {total // 2} gonosomes",
        "46 autosomes and 2 gonosomes, totaling 48 chromosomes in somatic cells",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_21",
        "archetype": "21_karyotype_diploid_somatic_human_cells",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "21_karyotype_diploid_somatic_human_cells",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["autosome_gonosome_breakdown_error", "human_chromosome_number_confusion"],
        "hints": [
            "Human cells have 46 chromosomes in total: 23 pairs.",
            "Pairs 1 through 22 are non-sex autosomes (44 chromosomes), and pair 23 are the sex gonosomes (2 chromosomes).",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Total chromosomes = {total}.\nStep 2: Autosomes = 22 pairs = {autosomes}; Gonosomes = 1 pair = {gonosomes}.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State human diploid ploidy 2n = 46.",
            f"Step 2: Subdivide into {autosomes} autosomes and {gonosomes} gonosomes.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_22_plant_vs_animal_mitosis_centrioles(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "How does the structural assembly of the mitotic spindle apparatus differ between dividing higher plant cells "
        "and dividing animal cells?"
    )
    correct = "Animal cells use centrioles and centrosomes to form an astral spindle, whereas higher plant cells form anastral spindles without centrioles"
    distractors = [
        "Plant cells organize spindles using large chloroplasts, while animal cells use lysosomes",
        "Animal cells lack microtubules and divide using actin filaments only",
        "Plant cells do not form spindle fibers; their chromosomes diffuse passively to opposite walls",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_22",
        "archetype": "22_plant_vs_animal_mitosis_centrioles",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "22_plant_vs_animal_mitosis_centrioles",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["plant_centriole_presence_myth", "spindle_organizer_difference_error"],
        "hints": [
            "Centrioles are present in animal cells but absent in higher plant cells.",
            "Higher plants synthesize spindle fibers directly from cytoplasmic organizing centers without centrioles (anastral).",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Compare plant vs animal cell ultrastructure.\nStep 2: Animal cells have centrioles/asters; higher plants lack centrioles and form anastral spindles.\nStep 3: Confirm correct statement.",
        "solution_steps": [
            "Step 1: Identify lack of centrioles in higher plants.",
            "Step 2: Recognize astral (animal) vs anastral (plant) spindles.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_23_plant_cytokinesis_cell_plate_phragmoplast(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Why can dividing plant cells NOT undergo cytokinesis by pinching inward with a cleavage furrow like animal cells, "
        "and what specialized mechanism do they use instead?"
    )
    correct = "Their rigid cellulose cell wall prevents invagination, so Golgi vesicles fuse along the phragmoplast to construct a cell plate from the center outward"
    distractors = [
        "Their high turgor pressure ruptures microfilaments, forcing them to dissolve the old cell wall entirely",
        "Plant cell membranes lack phospholipids, requiring chloroplasts to deposit starch granules along the equator",
        "Plant cells do not undergo cytokinesis; they remain permanently multinucleated after karyokinesis",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_23",
        "archetype": "23_plant_cytokinesis_cell_plate_phragmoplast",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "23_plant_cytokinesis_cell_plate_phragmoplast",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["plant_cleavage_furrow_misconception", "cell_plate_origin_confusion"],
        "hints": [
            "The rigid plant cell wall cannot bend or pinch inward.",
            "Pectin- and cellulose-bearing vesicles from the Golgi apparatus align along the equatorial plane to form a cell plate.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Recognize physical barrier of rigid cellulose cell wall.\nStep 2: Plant cells build a cell plate (phragmoplast) centrifugally (inside-out).\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: State why cleavage furrowing cannot occur in plants (rigid cell wall).",
            "Step 2: Describe Golgi vesicle fusion into the cell plate.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_24_animal_cytokinesis_cleavage_furrow(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In dividing animal cells, what is the directional progression and cellular mechanical motor "
        "that drives the formation of the **cleavage furrow** during cytokinesis?"
    )
    correct = "Centripetal (outside-in) pinching driven by the contraction of an actin-myosin microfilament ring located immediately beneath the plasma membrane"
    distractors = [
        "Centrifugal (inside-out) expansion driven by osmotic water intake from lysosomes",
        "Random rupture of the plasma membrane facilitated by calcium ion crystal deposition",
        "Longitudinal elongation driven by expanding spindle microtubules pushing the membrane outward",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_24",
        "archetype": "24_animal_cytokinesis_cleavage_furrow",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "24_animal_cytokinesis_cleavage_furrow",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["furrow_direction_confusion", "actin_myosin_role_error"],
        "hints": [
            "Animal cytokinesis proceeds from the outside inward (centripetal).",
            "A contractile ring composed of actin and myosin pinches the cell membrane inward like a drawstring purse.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify direction of furrowing: centripetal (periphery to center).\nStep 2: Identify contractile ring components: actin microfilaments and myosin.\nStep 3: Confirm correct statement.",
        "solution_steps": [
            "Step 1: State outside-in direction of animal cytokinesis.",
            "Step 2: Identify actin-myosin contractile mechanism.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_25_biological_significance_growth_and_repair(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    tissue_example = r.choice([
        ("skin epidermis", "stratum basale multiplying to replace sloughed off dead keratinocytes"),
        ("gut epithelium", "intestinal crypt stem cells dividing to renew the intestinal mucosal lining every 3-5 days"),
        ("bone marrow", "hematopoietic stem cells dividing by mitosis to produce millions of new erythrocytes daily"),
    ])
    prompt = (
        f"In human physiology, the constant replenishment of the **{tissue_example[0]}** through {tissue_example[1]} "
        f"exemplifies which vital biological role of mitotic cell division?"
    )
    correct = "Tissue renewal, growth, and replacement of dead or damaged somatic cells with genetically identical cells"
    distractors = [
        "Gametic reduction division to produce haploid reproductive cells",
        "Generation of extensive genetic variation through chromosomal crossing over",
        "Permanent cellular senescent arrest to prevent organismal growth",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_mitosis_{seed}_25",
        "archetype": "25_biological_significance_growth_and_repair",
        "topic": "Cell division",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "25_biological_significance_growth_and_repair",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["mitosis_role_misidentification", "growth_vs_meiosis_significance_error"],
        "hints": [
            "Mitosis is essential for growth from a single-celled zygote and for replacing worn-out somatic cells.",
            "The cells produced must be exact genetic copies to maintain normal organ function.",
            "Eliminate distractors that swap chromosome alignment, chromatid separation, or nuclear envelope behaviour across mitotic stages.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify the somatic tissue context ({tissue_example[0]}).\nStep 2: Recognize that mitosis provides identical diploid replacements.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Relate continuous somatic cell division to tissue renewal.",
            "Step 2: Conclude that mitosis ensures replacement and repair without genetic alteration.",
            f"Step 3: Confirm {correct}.",
        ],
    }


BUILDERS: Dict[str, Any] = {
    "01_prophase_stage_identification": builder_01_prophase_stage_identification,
    "02_metaphase_equatorial_alignment": builder_02_metaphase_equatorial_alignment,
    "03_anaphase_chromatid_segregation": builder_03_anaphase_chromatid_segregation,
    "04_telophase_nuclear_envelope_reformation": builder_04_telophase_nuclear_envelope_reformation,
    "05_centromere_kinetochore_pin_identification": builder_05_centromere_kinetochore_pin_identification,
    "06_spindle_fiber_microtubule_apparatus": builder_06_spindle_fiber_microtubule_apparatus,
    "07_cleavage_furrow_cytokinesis_identification": builder_07_cleavage_furrow_cytokinesis_identification,
    "08_mitotic_stage_chronological_ordering": builder_08_mitotic_stage_chronological_ordering,
    "09_chromosome_count_ploidy_conservation": builder_09_chromosome_count_ploidy_conservation,
    "10_prophase_centriole_migration_vs_asters": builder_10_prophase_centriole_migration_vs_asters,
    "11_metaphase_plate_vs_anaphase_transition": builder_11_metaphase_plate_vs_anaphase_transition,
    "12_anaphase_daughter_chromosome_v_shape": builder_12_anaphase_daughter_chromosome_v_shape,
    "13_telophase_cytokinesis_furrow_depth": builder_13_telophase_cytokinesis_furrow_depth,
    "14_mitosis_four_stage_diagnostic_distinction": builder_14_mitosis_four_stage_diagnostic_distinction,
    "15_chromatid_vs_chromosome_ratio_per_phase": builder_15_chromatid_vs_chromosome_ratio_per_phase,
    "16_cell_cycle_interphase_duration_proportions": builder_16_cell_cycle_interphase_duration_proportions,
    "17_s_phase_dna_replication_quantification": builder_17_s_phase_dna_replication_quantification,
    "18_g1_and_g2_growth_checkpoints": builder_18_g1_and_g2_growth_checkpoints,
    "19_g0_quiescent_non_dividing_state": builder_19_g0_quiescent_non_dividing_state,
    "20_chromosome_anatomy_sister_chromatids": builder_20_chromosome_anatomy_sister_chromatids,
    "21_karyotype_diploid_somatic_human_cells": builder_21_karyotype_diploid_somatic_human_cells,
    "22_plant_vs_animal_mitosis_centrioles": builder_22_plant_vs_animal_mitosis_centrioles,
    "23_plant_cytokinesis_cell_plate_phragmoplast": builder_23_plant_cytokinesis_cell_plate_phragmoplast,
    "24_animal_cytokinesis_cleavage_furrow": builder_24_animal_cytokinesis_cleavage_furrow,
    "25_biological_significance_growth_and_repair": builder_25_biological_significance_growth_and_repair,
}

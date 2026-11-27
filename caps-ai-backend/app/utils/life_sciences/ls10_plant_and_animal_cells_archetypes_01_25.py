"""Life Sciences Grade 10 Term 1: Cells the Basic Units of Life - Archetypes 01 to 25.

Grounding:
- curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. Cells the basic units of life.md
- South African National Curriculum Statement Standards for Grade 10 Life Sciences (Term 1)
- Campbell Curated Plates: animal_cell and plant_cell with diagram_anchors manifests.

Archetypes 01-25:
01_microscope_total_magnification
02_microscope_actual_size_from_magnification
03_microscope_scale_bar_calculation
04_microscope_field_of_view_conversion
05_microscope_resolving_power_light_vs_electron
06_microscope_components_and_focus_protocol
07_cell_theory_three_postulates
08_plant_cell_plate_organelle_identification
09_plant_cell_plate_organelle_functions
10_plant_cell_plate_cellulose_wall_and_plasmodesmata
11_plant_cell_plate_chloroplast_photosynthesis
12_plant_cell_plate_large_central_vacuole_tonoplast
13_plant_cell_plate_mitochondrion_cellular_respiration
14_plant_cell_plate_nucleus_chromatin_nucleolus
15_animal_cell_plate_organelle_identification
16_animal_cell_plate_organelle_functions
17_animal_cell_plate_centrosome_and_centrioles
18_animal_cell_plate_lysosomes_digestive_hydrolases
19_animal_cell_plate_plasma_membrane_boundary
20_animal_cell_plate_rough_vs_smooth_er
21_animal_cell_plate_golgi_apparatus_secretory_pathway
22_plant_vs_animal_plate_diagnostic_comparison
23_fluid_mosaic_membrane_bilayer_structure
24_fluid_mosaic_membrane_proteins_and_glycoproteins
25_membrane_fluidity_cholesterol_and_saturation
"""

from __future__ import annotations

import json
import os
import random
from hashlib import sha256
from typing import Any, Dict, List, Optional

ANCHORS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
    "data",
    "diagram_anchors",
)


def _ensure_distinct_mcq_options(opts, correct_ans):
    """Perturbs colliding numeric/formula distractors in-place so all 4 MCQ options are distinct."""
    if not isinstance(opts, list) or len(opts) < 2:
        return opts
    import re as _re
    seen = set()
    corr_s = str(correct_ans).strip() if correct_ans is not None else ""
    if corr_s:
        seen.add(corr_s.lower())
    out = []
    corr_kept = False
    for o in opts:
        s = str(o).strip()
        if s.lower() == corr_s.lower() and not corr_kept:
            corr_kept = True
            out.append(s)
            continue
        if s.lower() not in seen:
            seen.add(s.lower())
            out.append(s)
            continue
        # Perturb the first integer/decimal token in the colliding distractor
        cand = s
        for step in (1, -1, 2, -2, 3, 5, 10, 100, 1000, 5000, 10000):
            # Prefer matching larger Rand/decimal numbers cleanly
            m_rand = _re.search(r"R\s*(\d[\d\s]*\d|\d+)", s)
            if m_rand:
                raw_n = m_rand.group(1).replace(" ", "")
                val = int(raw_n)
                delta = step * (1000 if val >= 10000 else (100 if val >= 1000 else 10))
                new_val = max(0, val + delta)
                fmt_new = f"{new_val:,}".replace(",", " ")
                cand = s[:m_rand.start(1)] + fmt_new + s[m_rand.end(1):]
            else:
                m_num = _re.search(r"(-?\d+(?:[.,]|\{,\})\d+|-?\d+)", s)
                if m_num:
                    tok = m_num.group(1)
                    if "{,}" in tok or "," in tok:
                        sep = "{,}" if "{,}" in tok else ","
                        fval = float(tok.replace("{,}", ".").replace(",", "."))
                        nval = round(fval + step * 0.5, 2)
                        ntok = f"{nval:.2f}".rstrip("0").rstrip(".").replace(".", sep)
                        cand = s[:m_num.start(1)] + ntok + s[m_num.end(1):]
                    else:
                        ival = int(tok)
                        nval = ival + step
                        cand = s[:m_num.start(1)] + str(nval) + s[m_num.end(1):]
            if cand.lower() not in seen:
                break
        if cand.lower() in seen:
            # Flip sign or prefix qualifier if text-only
            cand = s.replace("Favourable", "Unadjusted").replace("Overdraft", "Adjusted") if ("Favourable" in s or "Overdraft" in s) else f"Adjusted {s}"
        seen.add(cand.lower())
        out.append(cand)
    return out


def _load_anchors(master_name: str) -> Dict[str, Any]:
    path = os.path.join(ANCHORS_DIR, f"{master_name}.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


PLANT_CELL_DATA = _load_anchors("plant_cell")
ANIMAL_CELL_DATA = _load_anchors("animal_cell")


def _make_ref(seed: int, key: str, index: int) -> str:
    raw = f"{seed}_{key}_{index}_salt_ls10_cell"
    return sha256(raw.encode("utf-8")).hexdigest()[:8]


def _build_plate_spec(
    master: str,
    target_key: str,
    selected_keys: List[str],
    seed: int,
    anchors_dict: Dict[str, Any],
    view: str = "textbook",
) -> tuple[Dict[str, Any], str]:
    pin_letters = ["A", "B", "C", "D"]
    pins_payload = []
    target_pin = "A"

    for idx, k in enumerate(selected_keys):
        letter = pin_letters[idx]
        ref = _make_ref(seed, k, idx)
        pins_payload.append({
            "pin": letter,
            "anchor": anchors_dict[k]["anchor"],
            "default_box": anchors_dict[k]["default_box"],
            "side": anchors_dict[k]["side"],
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

    diag_spec = {
        "diagram_role": "identify",
        "image_type": master,
        "master": master,
        "view": view,
        "viewBox": "0 0 600 480",
        "grade_mask": "g10",
        "pins": pins_payload,
        "landmarks": landmarks,
        "target_pin": target_pin,
        "target_key": target_key,
        "seed": seed,
    }
    return diag_spec, target_pin


# ============================================================================
# ARCHETYPES 01-07: MICROSCOPY & CELL THEORY
# ============================================================================

def build_subskill_01(seed: int) -> Dict[str, Any]:
    """01_microscope_total_magnification: Calculate total magnification."""
    rng = random.Random(seed)
    oculars = [5, 10, 15]
    objectives = [4, 10, 40, 100]
    oc = rng.choice(oculars)
    obj = rng.choice(objectives)
    total = oc * obj

    prompt = (
        f"A learner examines a prepared slide of an onion epidermal peel using a compound light microscope. "
        f"The ocular lens (eyepiece) has a magnification of ${oc}\\times$ and the objective lens is set to "
        f"${obj}\\times$. Calculate the overall magnification under these optical settings."
    )
    correct = f"${total}\\times$"
    distractors = [
        f"${oc + obj}\\times$",
        f"${total // 2 if total > 100 else total * 2}\\times$",
        f"${oc * 10}\\times$" if oc * 10 != total else f"${obj * 5}\\times$",
    ]
    options = [correct] + list(set(distractors))[:3]
    while len(options) < 4:
        options.append(f"${rng.randint(20, 1200)}\\times$")
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_01",
        "archetype": "01_microscope_total_magnification",
        "subskill": "01_microscope_total_magnification",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "mathematical_biology",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": None,
        "misconception_tags": ["magnification_addition_not_multiplication", "ocular_objective_confusion"],
        "hints": [
            "Total magnification is the product of the ocular lens power and the objective lens power.",
            f"Multiply the ocular lens magnification (${oc}\\times$) by the objective lens magnification (${obj}\\times$).",
            f"Total Magnification = ${oc} \\times {obj} = {total}\\times$.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Formula for total magnification is $M_{{\\text{{total}}}} = M_{{\\text{{ocular}}}} \\times M_{{\\text{{objective}}}}$.\n"
            f"Step 2: Substitute given values: $M_{{\\text{{total}}}} = {oc} \\times {obj} = {total}\\times$.\n"
            f"Step 3: State answer: {correct}."
        ),
        "canonical_solution": f"$M_{{\\text{{total}}}} = {oc} \\times {obj} = {total}\\times$.",
        "solution_steps": [
            f"Identify ocular magnification: {oc}x",
            f"Identify objective magnification: {obj}x",
            f"Compute product: {oc} * {obj} = {total}x",
        ],
    }


def build_subskill_02(seed: int) -> Dict[str, Any]:
    """02_microscope_actual_size_from_magnification: Actual size A = I / M."""
    rng = random.Random(seed)
    actual_um = rng.choice([25, 40, 50, 60, 75, 80])
    mag = rng.choice([400, 500, 1000])
    image_mm = (actual_um * mag) / 1000.0
    image_str = f"{str(image_mm).replace('.', '{,}')}\\text{{ mm}}"
    actual_str = f"{actual_um}\\text{{ \\mu m}}"

    prompt = (
        f"A cheek epithelial cell image measured on a micrograph has an apparent length of "
        f"${image_str}$. If the micrograph was captured under a magnification of ${mag}\\times$, "
        f"calculate the actual real-life length of the cell in micrometres ($\\mu\\text{{m}}$)."
    )
    correct = f"${actual_str}$"
    distractors = [
        f"${actual_um * 10}\\text{{ \\mu m}}$",
        f"${actual_um / 10:.1f}".replace('.', '{,}') + "\\text{ \\mu m}$",
        f"${actual_um * 2}\\text{{ \\mu m}}$",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_02",
        "archetype": "02_microscope_actual_size_from_magnification",
        "subskill": "02_microscope_actual_size_from_magnification",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "mathematical_biology",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": None,
        "misconception_tags": ["unit_conversion_mm_to_um_error", "magnification_formula_inversion"],
        "hints": [
            "Use the standard biological formula: Actual Size = Image Size / Magnification.",
            f"Convert image length from millimetres to micrometres: ${image_str} = {int(image_mm * 1000)}\\text{{ \\mu m}}$.",
            f"Divide by magnification: ${int(image_mm * 1000)} / {mag} = {actual_str}$.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Formula is $A = I / M$.\n"
            f"Step 2: Convert image size to micrometres: ${image_str} = {image_mm * 1000:.0f}\\text{{ \\mu m}}$.\n"
            f"Step 3: Calculate actual size: $A = {image_mm * 1000:.0f} / {mag} = {actual_str}$."
        ),
        "canonical_solution": f"$A = {image_mm * 1000:.0f}\\text{{ \\mu m}} / {mag} = {actual_str}$.",
        "solution_steps": [
            f"Convert {image_mm} mm to {image_mm * 1000:.0f} um",
            f"Divide image size by magnification {mag}",
            f"Result: {actual_str}",
        ],
    }


def build_subskill_03(seed: int) -> Dict[str, Any]:
    """03_microscope_scale_bar_calculation: Actual size from scale bar with inline SVG."""
    rng = random.Random(seed)
    scale_bar_val_um = rng.choice([10, 20, 25, 50])
    scale_bar_px = rng.choice([40, 50, 60])
    cell_px = scale_bar_px * rng.choice([2, 3, 4])
    actual_cell_um = int((cell_px / scale_bar_px) * scale_bar_val_um)

    svg = (
        f'<svg viewBox="0 0 400 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="400" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<ellipse cx="200" cy="110" rx="{cell_px // 2}" ry="45" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5"/>'
        f'<circle cx="200" cy="110" r="18" fill="#bae6fd" stroke="#0369a1" stroke-width="1.5"/>'
        f'<line x1="{200 - cell_px // 2}" y1="40" x2="{200 + cell_px // 2}" y2="40" stroke="#0f172a" stroke-width="2" stroke-dasharray="4,4"/>'
        f'<text x="200" y="32" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Cell Length ({cell_px} mm on print)</text>'
        f'<line x1="50" y1="200" x2="{50 + scale_bar_px}" y2="200" stroke="#000000" stroke-width="4"/>'
        f'<line x1="50" y1="193" x2="50" y2="207" stroke="#000000" stroke-width="2"/>'
        f'<line x1="{50 + scale_bar_px}" y1="193" x2="{50 + scale_bar_px}" y2="207" stroke="#000000" stroke-width="2"/>'
        f'<text x="{50 + scale_bar_px // 2}" y="190" font-size="12" font-weight="bold" fill="#000000" text-anchor="middle">{scale_bar_val_um} um ({scale_bar_px} mm)</text>'
        f'</svg>'
    )

    prompt = (
        f"A biological drawing of a cell features a scale bar representing ${scale_bar_val_um}\\text{{ \\mu m}}$. "
        f"On the printed page, the scale bar measures ${scale_bar_px}\\text{{ mm}}$ while the cell length measures "
        f"${cell_px}\\text{{ mm}}$. Determine the actual real-life length of the cell."
    )
    correct = f"${actual_cell_um}\\text{{ \\mu m}}$"
    distractors = [
        f"${actual_cell_um * 2}\\text{{ \\mu m}}$",
        f"${actual_cell_um // 2}\\text{{ \\mu m}}$",
        f"${actual_cell_um + scale_bar_val_um}\\text{{ \\mu m}}$",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_03",
        "archetype": "03_microscope_scale_bar_calculation",
        "subskill": "03_microscope_scale_bar_calculation",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": svg,
            "diagram_role": "context",
            "seed": seed,
            "cell_length_mm": cell_px,
            "scale_bar_mm": scale_bar_px,
            "scale_bar_val_um": scale_bar_val_um,
        },
        "misconception_tags": ["scale_bar_ratio_inversion", "direct_measurement_misapplication"],
        "hints": [
            "Use the scale bar proportion: Actual Size = (Measured Structure Length / Measured Scale Bar Length) * Scale Bar Value.",
            f"Ratio of structure to scale bar: ${cell_px} / {scale_bar_px} = {cell_px / scale_bar_px:.1f}$.",
            f"Multiply ratio by scale bar value: ${cell_px / scale_bar_px:.1f} \\times {scale_bar_val_um}\\text{{ \\mu m}} = {actual_cell_um}\\text{{ \\mu m}}$.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Formula is $\\text{{Actual size}} = \\frac{{\\text{{Measured structure length}}}}{{\\text{{Measured scale bar length}}}} \\times \\text{{Scale bar value}}$.\n"
            f"Step 2: $\\text{{Actual size}} = \\frac{{{cell_px}\\text{{ mm}}}}{{{scale_bar_px}\\text{{ mm}}}} \\times {scale_bar_val_um}\\text{{ \\mu m}}$.\n"
            f"Step 3: Compute actual size: {correct}."
        ),
        "canonical_solution": f"$\\text{{Actual size}} = ({cell_px} / {scale_bar_px}) \\times {scale_bar_val_um} = {correct}$.",
        "solution_steps": [
            f"Ratio = {cell_px} / {scale_bar_px} = {cell_px / scale_bar_px:.2f}",
            f"Actual size = ratio * {scale_bar_val_um} um",
            f"Result: {correct}",
        ],
    }


def build_subskill_04(seed: int) -> Dict[str, Any]:
    """04_microscope_field_of_view_conversion: FOV conversion between powers."""
    rng = random.Random(seed)
    low_mag = 40
    high_mag = rng.choice([100, 200, 400])
    ratio = high_mag // low_mag
    low_fov_mm = rng.choice([4.0, 4.5, 5.0])
    high_fov_mm = low_fov_mm / ratio
    high_fov_um = int(high_fov_mm * 1000)

    low_fov_str = str(low_fov_mm).replace('.', '{,}')

    prompt = (
        f"Under a low-power objective (${low_mag}\\times$), the circular field of view of a light microscope "
        f"measures ${low_fov_str}\\text{{ mm}}$ in diameter. When the user switches to the high-power objective "
        f"(${high_mag}\\times$), what is the diameter of the field of view in micrometres ($\\mu\\text{{m}}$)?"
    )
    correct = f"${high_fov_um}\\text{{ \\mu m}}$"
    distractors = [
        f"${high_fov_um * ratio}\\text{{ \\mu m}}$",
        f"${int(low_fov_mm * 1000)}\\text{{ \\mu m}}$",
        f"${high_fov_um // 2}\\text{{ \\mu m}}$",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_04",
        "archetype": "04_microscope_field_of_view_conversion",
        "subskill": "04_microscope_field_of_view_conversion",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "mathematical_biology",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": None,
        "misconception_tags": ["fov_magnification_direct_proportion_error", "field_of_view_inversion"],
        "hints": [
            "Field of view is inversely proportional to magnification: as magnification increases, field of view decreases.",
            f"Magnification factor increase: ${high_mag} / {low_mag} = {ratio}\\times$.",
            f"High power FOV = $\\frac{{{low_fov_str}\\text{{ mm}}}}{{{ratio}}} = {high_fov_mm:.3f}\\text{{ mm}} = {high_fov_um}\\text{{ \\mu m}}$.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Formula is $\\text{{FOV}}_{{\\text{{high}}}} = \\text{{FOV}}_{{\\text{{low}}}} \\times \\frac{{M_{{\\text{{low}}}}}}{{M_{{\\text{{high}}}}}}$.\n"
            f"Step 2: $\\text{{FOV}}_{{\\text{{high}}}} = {low_fov_str}\\text{{ mm}} \\times \\frac{{{low_mag}}}{{{high_mag}}} = {high_fov_mm:.3f}\\text{{ mm}}$.\n"
            f"Step 3: Convert to micrometres: ${high_fov_mm:.3f} \\times 1000 = {high_fov_um}\\text{{ \\mu m}}$."
        ),
        "canonical_solution": f"$\\text{{FOV}}_{{\\text{{high}}}} = ({low_mag} / {high_mag}) \\times {low_fov_str}\\text{{ mm}} = {high_fov_um}\\text{{ \\mu m}}$.",
        "solution_steps": [
            f"Find magnification ratio: {high_mag} / {low_mag} = {ratio}",
            f"Divide low FOV by ratio: {low_fov_mm} / {ratio} = {high_fov_mm} mm",
            f"Convert to um: {high_fov_um} um",
        ],
    }


def build_subskill_05(seed: int) -> Dict[str, Any]:
    """05_microscope_resolving_power_light_vs_electron: Light vs TEM vs SEM."""
    rng = random.Random(seed)
    scenarios = [
        (
            "Which microscope provides the highest resolving power (down to approximately $0{,}2\\text{ nm}$) "
            "allowing visualization of organelle ultrastructure such as mitochondrial cristae and ribosomes in cross-section?",
            "Transmission Electron Microscope (TEM)",
            [
                "Compound Light Microscope",
                "Scanning Electron Microscope (SEM)",
                "Dissecting Stereomicroscope",
            ],
            "TEM passes an electron beam through an ultra-thin resin specimen section.",
        ),
        (
            "Which optical or electron imaging device produces detailed 3D surface topography of whole intact micro-specimens?",
            "Scanning Electron Microscope (SEM)",
            [
                "Transmission Electron Microscope (TEM)",
                "Compound Light Microscope",
                "Phase Contrast Microscope",
            ],
            "SEM scans a focused electron beam across gold-coated specimen surfaces to detect secondary electrons.",
        ),
        (
            "Why is the resolving power of a transmission electron microscope superior to that of a compound light microscope?",
            "Electrons possess a much shorter wavelength than visible light photons",
            [
                "Electron microscopes utilize higher quality glass optical lenses",
                "Visible light has a much higher frequency than electron beams",
                "Electron microscopes operate using living specimens in atmospheric air",
            ],
            "Resolution is physically bounded by radiation wavelength: shorter electron wavelengths allow far greater resolution.",
        ),
    ]
    q_tuple = rng.choice(scenarios)
    prompt, correct, distractors, explanation = q_tuple
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_05",
        "archetype": "05_microscope_resolving_power_light_vs_electron",
        "subskill": "05_microscope_resolving_power_light_vs_electron",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": None,
        "misconception_tags": ["tem_sem_function_confusion", "resolution_vs_magnification_confusion"],
        "hints": [
            "Resolution is the ability to distinguish two separate adjacent points as distinct entities.",
            "Electron beams have wavelengths roughly 100,000 times shorter than visible light.",
            explanation,
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Evaluate microscope physics and resolution.\nStep 2: {explanation}\nStep 3: Correct choice is {correct}.",
        "canonical_solution": f"Selection: {correct}. Reason: {explanation}.",
        "solution_steps": [
            "Compare radiation wavelengths",
            "Differentiate 2D internal vs 3D surface imaging",
            f"Select {correct}",
        ],
    }


def build_subskill_06(seed: int) -> Dict[str, Any]:
    """06_microscope_components_and_focus_protocol: Parts and safe focusing protocol."""
    rng = random.Random(seed)
    protocols = [
        (
            "When focusing a specimen under high power ($40\\times$ or $100\\times$), which adjustment control "
            "must be used exclusively to prevent driving the objective lens into the glass slide?",
            "Fine adjustment knob only",
            [
                "Coarse adjustment knob only",
                "Iris diaphragm lever",
                "Substage condenser knob",
            ],
            "The coarse adjustment knob moves the stage rapidly over large distances and will crush slides under high power.",
        ),
        (
            "What is the primary function of the iris diaphragm situated beneath the stage of a light microscope?",
            "Regulating the amount and angle of light passing through the specimen",
            [
                "Magnifying the real inverted intermediate image",
                "Holding the slide firmly in place on the stage",
                "Raising and lowering the objective lenses smoothly",
            ],
            "The diaphragm controls aperture diameter, balancing contrast and resolution.",
        ),
        (
            "When beginning microscopic observation of a wet mount, what initial step must a learner always perform first?",
            "Rotate the revolving nosepiece to the lowest power objective lens and focus using the coarse knob",
            [
                "Immediately switch to the oil-immersion 100x objective lens",
                "Close the iris diaphragm completely to maximize brightness",
                "Use the fine adjustment knob to bring the stage all the way down",
            ],
            "Always start at lowest magnification for the widest field of view and safest working distance.",
        ),
    ]
    prompt, correct, distractors, exp = rng.choice(protocols)
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_06",
        "archetype": "06_microscope_components_and_focus_protocol",
        "subskill": "06_microscope_components_and_focus_protocol",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "practical_laboratory",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": None,
        "misconception_tags": ["coarse_focus_high_power_slide_damage", "diaphragm_function_error"],
        "hints": [
            "Consider slide safety and optical depth of field.",
            "High power objectives have very small focal working distances.",
            exp,
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify standard microscopy laboratory safety protocol.\nStep 2: {exp}\nStep 3: Confirm answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            "Recall microscope operation procedure",
            "Identify safety controls",
            f"Select: {correct}",
        ],
    }


def build_subskill_07(seed: int) -> Dict[str, Any]:
    """07_cell_theory_three_postulates: 3 tenets of cell theory & history."""
    rng = random.Random(seed)
    questions = [
        (
            "Which statement correctly summarizes the three classical tenets of Cell Theory formulated by "
            "Schleiden, Schwann, and Virchow?",
            "All living organisms consist of one or more cells; the cell is the basic unit of life; and all cells arise from pre-existing cells",
            [
                "All cells contain a membrane-bound nucleus; cells generate spontaneously from non-living matter; and cells cannot divide",
                "Cells arise spontaneously via abiogenesis; animal and plant cells possess identical walls; and cells are immortal",
                "All organisms are multicellular; cells are formed from inorganic crystals; and organelles function independently of cells",
            ],
            "Virchow contributed the Latin aphorism 'Omnis cellula e cellula' (all cells arise from pre-existing cells).",
        ),
        (
            "Which historical scientist first coined the term 'cell' in 1665 after observing dead cork tissue under a primitive compound microscope?",
            "Robert Hooke",
            [
                "Antonie van Leeuwenhoek",
                "Theodor Schwann",
                "Matthias Schleiden",
            ],
            "Robert Hooke likened the empty cork pores to the small rooms ('cellulae') inhabited by monks.",
        ),
        (
            "Why are biological viruses considered exceptions to the classical Cell Theory?",
            "Viruses are non-cellular (acellular) particles lacking cytoplasm and organelles, unable to reproduce outside a host cell",
            [
                "Viruses are prokaryotic cells with true peptidoglycan cell walls",
                "Viruses contain both DNA and RNA simultaneously inside chloroplasts",
                "Viruses divide independently by binary fission in aquatic environments",
            ],
            "Viruses lack autonomous cellular structure and metabolic machinery.",
        ),
    ]
    prompt, correct, distractors, exp = rng.choice(questions)
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_07",
        "archetype": "07_cell_theory_three_postulates",
        "subskill": "07_cell_theory_three_postulates",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": None,
        "misconception_tags": ["spontaneous_generation_misconception", "viral_cellularity_error"],
        "hints": [
            "Cell theory is the foundational unifying framework of biology.",
            "Recall the contributions of Hooke, Schleiden, Schwann, and Virchow.",
            exp,
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Review Cell Theory historical development.\nStep 2: {exp}\nStep 3: Correct choice is {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            "Recall 3 tenets of Cell Theory",
            "Identify historical milestones",
            f"Select: {correct}",
        ],
    }


# ============================================================================
# ARCHETYPES 08-14: CAMPBELL CURATED PLATES - PLANT CELL
# ============================================================================

def build_subskill_08(seed: int) -> Dict[str, Any]:
    """08_plant_cell_plate_organelle_identification: Identify organelle on plant plate."""
    rng = random.Random(seed)
    anchors = PLANT_CELL_DATA["anchors"]
    allowed = ["cell_wall", "chloroplast", "large_central_vacuole", "nucleus", "mitochondrion", "golgi_apparatus"]
    target_key = rng.choice(allowed)
    other_keys = [k for k in allowed if k != target_key]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("plant_cell", target_key, selected_keys, seed, anchors)
    target_name = anchors[target_key]["name"]

    prompt = (
        f"Examine the curated plant cell ultrastructure plate. "
        f"Identify the organelle or cellular boundary indicated by **Pin {target_pin}**."
    )
    correct = target_name
    distractor_names = [anchors[k]["name"] for k in other_keys[:3]]
    options = [correct] + distractor_names
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_08",
        "archetype": "08_plant_cell_plate_organelle_identification",
        "subskill": "08_plant_cell_plate_organelle_identification",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["plant_cell_wall_membrane_confusion", "vacuole_tonoplast_inversion"],
        "hints": [
            f"Observe the anatomical location and ultrastructure of Pin {target_pin}.",
            f"{anchors[target_key]['description'][:90]}...",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Locate Pin {target_pin} on the plant cell master plate.\n"
            f"Step 2: Recognize structural features: {anchors[target_key]['description']}\n"
            f"Step 3: Confirm that Pin {target_pin} is {correct}."
        ),
        "canonical_solution": f"Pin {target_pin} = {correct}.",
        "solution_steps": [
            f"Locate Pin {target_pin} on plate",
            f"Match morphology to {target_name}",
            f"Select: {correct}",
        ],
    }


def build_subskill_09(seed: int) -> Dict[str, Any]:
    """09_plant_cell_plate_organelle_functions: Function of organelle on plant plate."""
    rng = random.Random(seed)
    anchors = PLANT_CELL_DATA["anchors"]
    allowed = ["chloroplast", "large_central_vacuole", "mitochondrion", "cell_wall", "golgi_apparatus", "nucleus"]
    target_key = rng.choice(allowed)
    other_keys = [k for k in allowed if k != target_key]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("plant_cell", target_key, selected_keys, seed, anchors)
    target_desc = anchors[target_key]["description"]

    prompt = (
        f"Refer to the plant cell plate. What is the primary physiological function "
        f"of the organelle designated by **Pin {target_pin}**?"
    )
    correct = target_desc
    distractors = [anchors[k]["description"] for k in other_keys[:3]]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_09",
        "archetype": "09_plant_cell_plate_organelle_functions",
        "subskill": "09_plant_cell_plate_organelle_functions",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["organelle_function_mismatch", "turgor_pressure_vacuole_misconception"],
        "hints": [
            f"First identify Structure {target_pin} as the {anchors[target_key]['name']}.",
            "Recall its biochemical and metabolic role in plant cellular physiology.",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify organelle at Pin {target_pin} as {anchors[target_key]['name']}.\n"
            f"Step 2: Recall its physiological role in plant cells.\n"
            f"Step 3: Correct function is: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as {anchors[target_key]['name']}",
            f"State function: {correct}",
        ],
    }


def build_subskill_10(seed: int) -> Dict[str, Any]:
    """10_plant_cell_plate_cellulose_wall_and_plasmodesmata: Cell wall & plasmodesmata."""
    rng = random.Random(seed)
    anchors = PLANT_CELL_DATA["anchors"]
    target_key = "cell_wall"
    other_keys = ["plasma_membrane", "tonoplast", "chloroplast"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("plant_cell", target_key, selected_keys, seed, anchors)

    prompt = (
        f"Observe the plant cell plate where **Pin {target_pin}** denotes the outermost boundary. "
        f"Which statement accurately describes the chemical composition, permeability, and intercellular connections of this boundary?"
    )
    correct = "Composed of cellulose microfibrils, freely permeable to water and solutes, and penetrated by plasmodesmata for cytoplasmic communication"
    distractors = [
        "Composed of a phospholipid bilayer, selectively permeable to non-polar molecules, and lacking channels",
        "Composed of peptidoglycan, impermeable to all ions, and held together by tight junctions",
        "Composed of chitin polymers, impermeable to liquids, and functioning exclusively in active transport",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_10",
        "archetype": "10_plant_cell_plate_cellulose_wall_and_plasmodesmata",
        "subskill": "10_plant_cell_plate_cellulose_wall_and_plasmodesmata",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["cell_wall_selectively_permeable_error", "plasmodesmata_function_misunderstanding"],
        "hints": [
            f"Pin {target_pin} points to the rigid non-living plant cell wall.",
            "Unlike the plasma membrane, the cellulose cell wall is fully permeable to water and dissolved substances.",
            "Plasmodesmata are microscopic cytoplasmic bridges running through plant cell walls.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as the cellulose cell wall.\n"
            f"Step 2: Note that cellulose forms a non-living fibrous matrix that is fully permeable.\n"
            f"Step 3: Recognize that plasmodesmata traverse the wall connecting adjacent plant cells: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as Cell Wall",
            "Differentiate cellulose permeability from membrane selectivity",
            f"Select: {correct}",
        ],
    }


def build_subskill_11(seed: int) -> Dict[str, Any]:
    """11_plant_cell_plate_chloroplast_photosynthesis: Chloroplast ultrastructure on plate."""
    rng = random.Random(seed)
    anchors = PLANT_CELL_DATA["anchors"]
    target_key = "chloroplast"
    other_keys = ["mitochondrion", "large_central_vacuole", "nucleus"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("plant_cell", target_key, selected_keys, seed, anchors)

    prompt = (
        f"In the plant cell plate, **Pin {target_pin}** indicates a green double-membraned plastid. "
        f"Which internal compartments within this organelle host the light-dependent and light-independent stages of photosynthesis respectively?"
    )
    correct = "Thylakoid grana (light-dependent phase) and liquid stroma (light-independent Calvin cycle)"
    distractors = [
        "Inner cristae (light-dependent phase) and matrix fluid (light-independent phase)",
        "Outer membrane (light-dependent phase) and intermembrane space (light-independent phase)",
        "Central vacuole (light-dependent phase) and tonoplast membrane (light-independent phase)",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_11",
        "archetype": "11_plant_cell_plate_chloroplast_photosynthesis",
        "subskill": "11_plant_cell_plate_chloroplast_photosynthesis",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["chloroplast_cristae_confusion", "thylakoid_stroma_phase_inversion"],
        "hints": [
            f"Pin {target_pin} indicates the photosynthetic chloroplast.",
            "Chlorophyll is embedded in thylakoid membranes arranged into stacks called grana.",
            "The fluid surrounding the grana is the stroma.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as the chloroplast.\n"
            f"Step 2: Recall that light trapping occurs in thylakoid discs (grana).\n"
            f"Step 3: Recall that carbohydrate fixation occurs in the stroma: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as Chloroplast",
            "Assign thylakoids to light phase and stroma to dark phase",
            f"Select: {correct}",
        ],
    }


def build_subskill_12(seed: int) -> Dict[str, Any]:
    """12_plant_cell_plate_large_central_vacuole_tonoplast: Vacuole and tonoplast."""
    rng = random.Random(seed)
    anchors = PLANT_CELL_DATA["anchors"]
    target_key = "large_central_vacuole"
    other_keys = ["cell_wall", "chloroplast", "cytoplasm"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("plant_cell", target_key, selected_keys, seed, anchors)

    prompt = (
        f"Focus on the plant cell plate. The massive fluid-filled compartment labeled by **Pin {target_pin}** "
        f"is bounded by a specialized membrane. What is the name of this membrane and what mechanical role does it perform in plant support?"
    )
    correct = "Tonoplast; maintains cell sap osmotic pressure, exerting turgor against the cell wall to keep non-woody plant tissue erect"
    distractors = [
        "Plasmalemma; secretes cellulose microfibrils directly into the intercellular spaces",
        "Nuclear envelope; regulates chromosome condensation and spindle formation",
        "Mitochondrial crista; pumps protons to generate ATP during cellular respiration",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_12",
        "archetype": "12_plant_cell_plate_large_central_vacuole_tonoplast",
        "subskill": "12_plant_cell_plate_large_central_vacuole_tonoplast",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["tonoplast_definition_error", "turgor_pressure_plant_support_confusion"],
        "hints": [
            f"Pin {target_pin} indicates the large permanent central vacuole.",
            "The single semi-permeable membrane enclosing the plant central vacuole is the tonoplast.",
            "Turgor pressure from the vacuole pushes the cytoplasm outwards, supporting herbaceous stems.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as the large central vacuole.\n"
            f"Step 2: Note its bounding membrane is the tonoplast.\n"
            f"Step 3: Describe its mechanical role in creating internal turgor pressure: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as Central Vacuole",
            "Identify bounding membrane as Tonoplast",
            f"Select: {correct}",
        ],
    }


def build_subskill_13(seed: int) -> Dict[str, Any]:
    """13_plant_cell_plate_mitochondrion_cellular_respiration: Mitochondria in plants."""
    rng = random.Random(seed)
    anchors = PLANT_CELL_DATA["anchors"]
    target_key = "mitochondrion"
    other_keys = ["chloroplast", "golgi_apparatus", "nucleus"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("plant_cell", target_key, selected_keys, seed, anchors)

    prompt = (
        f"A learner argues that plant cells do not require the organelle marked by **Pin {target_pin}** "
        f"because plants possess chloroplasts. Why is this claim scientifically incorrect?"
    )
    correct = "Pin indicates the mitochondrion; plants require mitochondria for aerobic cellular respiration to generate ATP from glucose day and night"
    distractors = [
        "Pin indicates the Golgi apparatus; plants need it to synthesize primary cellulose microfibrils",
        "Pin indicates a lysosome; plants use it to digest water molecules into oxygen gas",
        "Pin indicates the nucleus; plants cannot replicate chloroplasts without nuclear mRNA translation in the vacuole",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_13",
        "archetype": "13_plant_cell_plate_mitochondrion_cellular_respiration",
        "subskill": "13_plant_cell_plate_mitochondrion_cellular_respiration",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["plants_only_photosynthesize_not_respire", "mitochondria_in_plants_myth"],
        "hints": [
            f"Identify the organelle at Pin {target_pin} with folded cristae.",
            "Chloroplasts synthesize glucose, but mitochondria break glucose down to yield ATP.",
            "Plant cells respire aerobically 24 hours a day.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as the mitochondrion.\n"
            f"Step 2: Correct the widespread misconception that plants do not have mitochondria.\n"
            f"Step 3: State role: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as Mitochondrion",
            "Explain need for cellular respiration in plant cells",
            f"Select: {correct}",
        ],
    }


def build_subskill_14(seed: int) -> Dict[str, Any]:
    """14_plant_cell_plate_nucleus_chromatin_nucleolus: Nucleus & nucleolus on plant plate."""
    rng = random.Random(seed)
    anchors = PLANT_CELL_DATA["anchors"]
    target_key = "nucleus"
    other_keys = ["large_central_vacuole", "endoplasmic_reticulum", "cell_wall"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("plant_cell", target_key, selected_keys, seed, anchors)

    prompt = (
        f"Referring to the plant cell plate, identify the primary genetic material housed within the large control "
        f"organelle marked by **Pin {target_pin}** and the sub-structure responsible for ribosome synthesis."
    )
    correct = "Linear chromosomal DNA packaged with histone proteins as chromatin, with ribosomal RNA transcribed inside the nucleolus"
    distractors = [
        "Circular naked plasmid DNA floating freely, with ribosomes synthesized along the cell wall",
        "Transfer RNA molecules only, with ribosomes produced inside the central vacuole sap",
        "Polypeptide chains, with ribosomes synthesized by photosynthetic enzymes in the stroma",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_14",
        "archetype": "14_plant_cell_plate_nucleus_chromatin_nucleolus",
        "subskill": "14_plant_cell_plate_nucleus_chromatin_nucleolus",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["nucleus_nucleolus_role_confusion", "chromatin_vs_plasmid_confusion"],
        "hints": [
            f"Pin {target_pin} denotes the cell nucleus.",
            "Eukaryotic DNA is linear and wrapped around histone proteins to form chromatin.",
            "The dense dark-staining region inside the nucleus is the nucleolus.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as the nucleus.\n"
            f"Step 2: Recall that eukaryotic genetic code resides in chromatin fibers.\n"
            f"Step 3: Recall that the nucleolus synthesizes ribosomal subunits: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as Nucleus",
            "Differentiate chromatin from nucleolus function",
            f"Select: {correct}",
        ],
    }


# ============================================================================
# ARCHETYPES 15-22: CAMPBELL CURATED PLATES - ANIMAL CELL
# ============================================================================

def build_subskill_15(seed: int) -> Dict[str, Any]:
    """15_animal_cell_plate_organelle_identification: Identify organelle on animal plate."""
    rng = random.Random(seed)
    anchors = ANIMAL_CELL_DATA["anchors"]
    allowed = ["centrosome_centrioles", "lysosome", "mitochondrion", "golgi_apparatus", "nucleus", "plasma_membrane"]
    target_key = rng.choice(allowed)
    other_keys = [k for k in allowed if k != target_key]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("animal_cell", target_key, selected_keys, seed, anchors)
    target_name = anchors[target_key]["name"]

    prompt = (
        f"Inspect the curated animal cell ultrastructure plate. "
        f"Identify the organelle indicated by **Pin {target_pin}**."
    )
    correct = target_name
    distractor_names = [anchors[k]["name"] for k in other_keys[:3]]
    options = [correct] + distractor_names
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_15",
        "archetype": "15_animal_cell_plate_organelle_identification",
        "subskill": "15_animal_cell_plate_organelle_identification",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["animal_organelle_identification_error", "centrosome_ribosome_confusion"],
        "hints": [
            f"Observe the shape and subcellular position of Pin {target_pin}.",
            f"{anchors[target_key]['description'][:90]}...",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Locate Pin {target_pin} on the animal cell master plate.\n"
            f"Step 2: Compare morphology: {anchors[target_key]['description']}\n"
            f"Step 3: Identify organelle as {correct}."
        ),
        "canonical_solution": f"Pin {target_pin} = {correct}.",
        "solution_steps": [
            f"Locate Pin {target_pin} on animal cell plate",
            f"Match to {target_name}",
            f"Select: {correct}",
        ],
    }


def build_subskill_16(seed: int) -> Dict[str, Any]:
    """16_animal_cell_plate_organelle_functions: Function of organelle on animal plate."""
    rng = random.Random(seed)
    anchors = ANIMAL_CELL_DATA["anchors"]
    allowed = ["lysosome", "centrosome_centrioles", "mitochondrion", "golgi_apparatus", "endoplasmic_reticulum"]
    target_key = rng.choice(allowed)
    other_keys = [k for k in allowed if k != target_key]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("animal_cell", target_key, selected_keys, seed, anchors)
    target_desc = anchors[target_key]["description"]

    prompt = (
        f"Study the animal cell plate. What is the physiological function of the organelle "
        f"designated by **Pin {target_pin}**?"
    )
    correct = target_desc
    distractors = [anchors[k]["description"] for k in other_keys[:3]]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_16",
        "archetype": "16_animal_cell_plate_organelle_functions",
        "subskill": "16_animal_cell_plate_organelle_functions",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["animal_organelle_function_confusion", "lysosome_peroxisome_overlap"],
        "hints": [
            f"Pin {target_pin} corresponds to {anchors[target_key]['name']}.",
            "Recall what this organelle synthesizes, transports, or breaks down.",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Structure {target_pin} as {anchors[target_key]['name']}.\n"
            f"Step 2: Review animal cell organelle physiology.\n"
            f"Step 3: Correct answer: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as {anchors[target_key]['name']}",
            f"Select function: {correct}",
        ],
    }


def build_subskill_17(seed: int) -> Dict[str, Any]:
    """17_animal_cell_plate_centrosome_and_centrioles: Centrosome on animal plate."""
    rng = random.Random(seed)
    anchors = ANIMAL_CELL_DATA["anchors"]
    target_key = "centrosome_centrioles"
    other_keys = ["lysosome", "mitochondrion", "plasma_membrane"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("animal_cell", target_key, selected_keys, seed, anchors)

    prompt = (
        f"In the animal cell plate, **Pin {target_pin}** identifies a specialized pair of cylindrical microtubule barrels. "
        f"What is this structure and during which cellular process does it play an essential organizing role?"
    )
    correct = "Centrosome with centrioles; organizes spindle fibers and coordinates chromosome separation during mitotic cell division"
    distractors = [
        "Basal body; synthesizes cellulose fibrils for cell wall formation",
        "Ribosome cluster; translates messenger RNA into secretory polypeptides",
        "Golgi apparatus; forms secretory vesicles that fuse with the lysosome",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_17",
        "archetype": "17_animal_cell_plate_centrosome_and_centrioles",
        "subskill": "17_animal_cell_plate_centrosome_and_centrioles",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["centrosome_plant_presence_myth", "centriole_structure_function_confusion"],
        "hints": [
            f"Pin {target_pin} shows two perpendicular cylinders near the nucleus.",
            "These are centrioles composed of 9 triplets of microtubules.",
            "Higher plants lack centrioles, making this an animal-specific feature.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as the centrosome with centrioles.\n"
            f"Step 2: Note that centrioles organize the mitotic spindle apparatus in animal cells.\n"
            f"Step 3: Correct choice is: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as Centrosome / Centrioles",
            "Relate to mitotic spindle formation",
            f"Select: {correct}",
        ],
    }


def build_subskill_18(seed: int) -> Dict[str, Any]:
    """18_animal_cell_plate_lysosomes_digestive_hydrolases: Lysosome on animal plate."""
    rng = random.Random(seed)
    anchors = ANIMAL_CELL_DATA["anchors"]
    target_key = "lysosome"
    other_keys = ["mitochondrion", "centrosome_centrioles", "golgi_apparatus"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("animal_cell", target_key, selected_keys, seed, anchors)

    prompt = (
        f"Observe **Pin {target_pin}** on the animal cell plate pointing to a dense membrane-bound sphere. "
        f"Which enzymes does this organelle contain, and what happens to the cell if numerous such organelles rupture simultaneously?"
    )
    correct = "Acid hydrolytic enzymes (proteases, nucleases, lipases); simultaneous rupture causes autolysis (programmed self-digestion of the cell)"
    distractors = [
        "Catalase and photosynthetic pigments; simultaneous rupture causes rapid ATP hyper-synthesis",
        "DNA polymerases and histones; simultaneous rupture forces the cell into instant mitotic prophase",
        "Glycolytic enzymes; simultaneous rupture creates a thick protective outer cellulose wall",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_18",
        "archetype": "18_animal_cell_plate_lysosomes_digestive_hydrolases",
        "subskill": "18_animal_cell_plate_lysosomes_digestive_hydrolases",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["lysosome_suicide_bag_mechanism_confusion", "hydrolytic_vs_catalase_error"],
        "hints": [
            f"Pin {target_pin} indicates a lysosome.",
            "Lysosomes are often termed 'suicide bags' of the cell due to their destructive digestive enzymes.",
            "Acid hydrolases function optimally at acidic pH around 5.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as the lysosome.\n"
            f"Step 2: Recall that lysosomes house acidic hydrolases for intracellular catabolism.\n"
            f"Step 3: Mass rupture leads to cellular autolysis: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as Lysosome",
            "Identify internal enzymes as acid hydrolases",
            f"Select: {correct}",
        ],
    }


def build_subskill_19(seed: int) -> Dict[str, Any]:
    """19_animal_cell_plate_plasma_membrane_boundary: Outer membrane boundary on animal plate."""
    rng = random.Random(seed)
    anchors = ANIMAL_CELL_DATA["anchors"]
    target_key = "plasma_membrane"
    other_keys = ["cytoplasm", "endoplasmic_reticulum", "mitochondrion"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("animal_cell", target_key, selected_keys, seed, anchors)

    prompt = (
        f"On the animal cell plate, **Pin {target_pin}** denotes the outer surface. How does the nature of this outer boundary "
        f"allow animal cells to perform specialized behaviors such as phagocytosis and amoeboid movement, unlike plant cells?"
    )
    correct = "The flexible lipid bilayer membrane lacks a rigid external cellulose wall, permitting cytoplasmic streaming and membrane invagination"
    distractors = [
        "The outer wall contains thick pectin layers that stretch when exposed to warm extracellular fluid",
        "The membrane is rigidly calcified, enabling mechanical lever action via centriole contraction",
        "The outer surface contains plasmodesmata channels that eject solid food particles into adjacent cells",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_19",
        "archetype": "19_animal_cell_plate_plasma_membrane_boundary",
        "subskill": "19_animal_cell_plate_plasma_membrane_boundary",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["animal_cells_have_cell_walls_myth", "phagocytosis_mechanism_confusion"],
        "hints": [
            f"Pin {target_pin} denotes the plasma membrane.",
            "Animal cells are bounded solely by the flexible plasma membrane without a cell wall.",
            "This flexibility enables endocytosis and dynamic changes in cell shape.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as the plasma membrane.\n"
            f"Step 2: Contrast animal boundary flexibility with the rigid plant cellulose wall.\n"
            f"Step 3: State explanation: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as Plasma Membrane",
            "Contrast with rigid plant cell wall",
            f"Select: {correct}",
        ],
    }


def build_subskill_20(seed: int) -> Dict[str, Any]:
    """20_animal_cell_plate_rough_vs_smooth_er: Endoplasmic reticulum on animal plate."""
    rng = random.Random(seed)
    anchors = ANIMAL_CELL_DATA["anchors"]
    target_key = "endoplasmic_reticulum"
    other_keys = ["golgi_apparatus", "mitochondrion", "nucleus"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("animal_cell", target_key, selected_keys, seed, anchors)

    prompt = (
        f"Examine the interconnected membranous cisternae indicated by **Pin {target_pin}** on the animal cell plate. "
        f"What distinguishes Rough Endoplasmic Reticulum from Smooth Endoplasmic Reticulum structurally and functionally?"
    )
    correct = "Rough ER is studded with 80S ribosomes for protein synthesis and export; Smooth ER lacks ribosomes and synthesizes lipids and steroid hormones"
    distractors = [
        "Rough ER contains chlorophyll for carbohydrate synthesis; Smooth ER contains cristae for ATP oxidative phosphorylation",
        "Rough ER stores cell sap turgor pressure; Smooth ER houses chromatin DNA for mitotic gene replication",
        "Rough ER buds into lysosomes filled with acid; Smooth ER forms the primary cellulose microfibrils of the wall",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_20",
        "archetype": "20_animal_cell_plate_rough_vs_smooth_er",
        "subskill": "20_animal_cell_plate_rough_vs_smooth_er",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["rough_smooth_er_role_inversion", "er_ribosome_association_confusion"],
        "hints": [
            f"Pin {target_pin} points to the endoplasmic reticulum continuous with the nuclear envelope.",
            "Rough ER has attached ribosomes giving it a pebbled or 'rough' appearance.",
            "Smooth ER is tubular and involved in lipid metabolism and drug detoxification.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as the endoplasmic reticulum.\n"
            f"Step 2: Differentiate rough ER (studded with ribosomes) from smooth ER (tubular, no ribosomes).\n"
            f"Step 3: Confirm functional dichotomy: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as Endoplasmic Reticulum",
            "Differentiate Rough ER and Smooth ER roles",
            f"Select: {correct}",
        ],
    }


def build_subskill_21(seed: int) -> Dict[str, Any]:
    """21_animal_cell_plate_golgi_apparatus_secretory_pathway: Golgi apparatus on animal plate."""
    rng = random.Random(seed)
    anchors = ANIMAL_CELL_DATA["anchors"]
    target_key = "golgi_apparatus"
    other_keys = ["endoplasmic_reticulum", "centrosome_centrioles", "mitochondrion"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec("animal_cell", target_key, selected_keys, seed, anchors)

    prompt = (
        f"On the animal cell plate, locate the stack of curved membranous saccules marked by **Pin {target_pin}**. "
        f"What is the sequence of events as newly synthesized proteins pass through this organelle?"
    )
    correct = "Proteins arrive in transport vesicles from the rough ER at the cis face, are modified and packaged within cisternae, and bud off in secretory vesicles at the trans face"
    distractors = [
        "Proteins are broken down into individual amino acids by acid hydrolases and discarded into the nucleoplasm",
        "Proteins undergo photolysis by absorbing radiant energy and are stored inside small temporary vacuoles",
        "Proteins are converted into circular mitochondrial DNA rings and transported directly through nuclear pores",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_21",
        "archetype": "21_animal_cell_plate_golgi_apparatus_secretory_pathway",
        "subskill": "21_animal_cell_plate_golgi_apparatus_secretory_pathway",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["golgi_er_sequence_inversion", "secretory_vesicle_pathway_error"],
        "hints": [
            f"Pin {target_pin} identifies the Golgi apparatus (dictyosome).",
            "The Golgi apparatus has a receiving (cis) face and a shipping (trans) face.",
            "It modifies proteins (e.g. adding carbohydrates to form glycoproteins) and packages them into vesicles.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as the Golgi apparatus.\n"
            f"Step 2: Follow the secretory trafficking pathway from ER to Golgi.\n"
            f"Step 3: State correct pathway: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} as Golgi Apparatus",
            "Trace cis-to-trans secretory flow",
            f"Select: {correct}",
        ],
    }


def build_subskill_22(seed: int) -> Dict[str, Any]:
    """22_plant_vs_animal_plate_diagnostic_comparison: Plate comparison."""
    rng = random.Random(seed)
    is_plant = rng.choice([True, False])
    master = "plant_cell" if is_plant else "animal_cell"
    anchors = PLANT_CELL_DATA["anchors"] if is_plant else ANIMAL_CELL_DATA["anchors"]
    target_key = "chloroplast" if is_plant else "centrosome_centrioles"
    other_keys = ["nucleus", "mitochondrion", "plasma_membrane"]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys
    rng.shuffle(selected_keys)

    diag_spec, target_pin = _build_plate_spec(master, target_key, selected_keys, seed, anchors)

    cell_type = "plant" if is_plant else "animal"
    prompt = (
        f"Study the {cell_type} cell plate. Which diagnostic organelle indicated by **Pin {target_pin}** "
        f"serves as definitive histological evidence that this cell is an {cell_type} cell rather than a "
        f"{'animal' if is_plant else 'plant'} cell?"
    )
    if is_plant:
        correct = "Chloroplast (Thylakoids & Stroma); present in autotrophic plant cells but strictly absent in animal cells"
        distractors = [
            "Mitochondrion; present only in plant cells for daylight carbohydrate metabolism",
            "Nucleus; present exclusively in plant cells while animal cells are prokaryotic",
            "Plasma membrane; synthesized only in plants to provide elasticity",
        ]
    else:
        correct = "Centrosome with Centrioles; organizes mitotic spindle poles in animal cells but absent in higher plant cells"
        distractors = [
            "Mitochondrion; animal cells have mitochondria while plant cells contain only chloroplasts",
            "Rough Endoplasmic Reticulum; only animal cells synthesize proteins for secretion",
            "Nucleolus; responsible for DNA transcription exclusively in animal kingdom tissues",
        ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_22",
        "archetype": "22_plant_vs_animal_plate_diagnostic_comparison",
        "subskill": "22_plant_vs_animal_plate_diagnostic_comparison",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": diag_spec,
        "misconception_tags": ["plant_animal_diagnostic_feature_confusion", "centriole_absence_in_plants_misconception"],
        "hints": [
            f"Pin {target_pin} indicates a kingdom-specific organelle.",
            f"Consider whether {anchors[target_key]['name']} is unique to {cell_type} cells.",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify Pin {target_pin} as {anchors[target_key]['name']}.\n"
            f"Step 2: Recall presence/absence in plant vs animal cells.\n"
            f"Step 3: Confirm diagnosis: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify Pin {target_pin} on {cell_type} cell plate",
            "Evaluate kingdom-diagnostic presence/absence",
            f"Select: {correct}",
        ],
    }


# ============================================================================
# ARCHETYPES 23-25: FLUID MOSAIC MODEL & MEMBRANE FLUIDITY (INLINE SVGS)
# ============================================================================

def build_subskill_23(seed: int) -> Dict[str, Any]:
    """23_fluid_mosaic_membrane_bilayer_structure: Phospholipid bilayer inline SVG."""
    rng = random.Random(seed)
    head_color = rng.choice(["#38bdf8", "#0284c7", "#2563eb"])
    tail_color = rng.choice(["#f59e0b", "#d97706", "#b45309"])

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="25" font-size="13" font-weight="bold" fill="#0f172a" text-anchor="middle">Fluid Mosaic Bilayer Schematic</text>'
        f'<text x="30" y="55" font-size="11" fill="#0369a1">Extracellular Aqueous Fluid</text>'
        f'<g transform="translate(40, 70)">'
    )
    for i in range(7):
        cx = i * 50 + 20
        svg += (
            f'<circle cx="{cx}" cy="15" r="12" fill="{head_color}" stroke="#0f172a" stroke-width="1.5"/>'
            f'<line x1="{cx - 4}" y1="27" x2="{cx - 4}" y2="55" stroke="{tail_color}" stroke-width="2"/>'
            f'<line x1="{cx + 4}" y1="27" x2="{cx + 6}" y2="55" stroke="{tail_color}" stroke-width="2"/>'
            f'<line x1="{cx - 4}" y1="65" x2="{cx - 6}" y2="93" stroke="{tail_color}" stroke-width="2"/>'
            f'<line x1="{cx + 4}" y1="65" x2="{cx + 4}" y2="93" stroke="{tail_color}" stroke-width="2"/>'
            f'<circle cx="{cx}" cy="105" r="12" fill="{head_color}" stroke="#0f172a" stroke-width="1.5"/>'
        )
    svg += (
        f'</g>'
        f'<text x="30" y="215" font-size="11" fill="#0369a1">Intracellular Cytosol</text>'
        f'<line x1="390" y1="85" x2="420" y2="85" stroke="#0f172a" stroke-width="1.5"/>'
        f'<text x="425" y="88" font-size="10" fill="#0f172a">Polar Head</text>'
        f'<line x1="390" y1="130" x2="420" y2="130" stroke="#0f172a" stroke-width="1.5"/>'
        f'<text x="425" y="133" font-size="10" fill="#0f172a">Non-polar Tails</text>'
        f'</svg>'
    )

    prompt = (
        f"According to the Fluid Mosaic Model of Singer and Nicolson, how are phospholipid molecules "
        f"spontaneously arranged in the plasma membrane relative to the intracellular cytosol and extracellular fluid?"
    )
    correct = "Hydrophilic polar phosphate heads face outward toward the aqueous solutions, while hydrophobic non-polar fatty acid tails face inward toward each other"
    distractors = [
        "Hydrophobic non-polar fatty acid tails face outward toward aqueous tissue fluids, while polar heads pack tightly in the interior",
        "Phospholipids form a rigid single monolayer with protein coats on both external sides preventing fluid movement",
        "Phosphate heads face alternately left and right forming solid crystalline columns with embedded glycogen granules",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_23",
        "archetype": "23_fluid_mosaic_membrane_bilayer_structure",
        "subskill": "23_fluid_mosaic_membrane_bilayer_structure",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": svg,
            "diagram_role": "context",
            "seed": seed,
            "membrane_type": "phospholipid_bilayer",
        },
        "misconception_tags": ["hydrophilic_hydrophobic_orientation_inversion", "monolayer_bilayer_confusion"],
        "hints": [
            "Water is a polar solvent present both inside the cytosol and in extracellular fluid.",
            "Phosphate heads are hydrophilic ('water-loving') and attracted to water.",
            "Fatty acid hydrocarbon chains are hydrophobic ('water-fearing') and face away from water.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Analyze phospholipid amphipathic structure (polar head and non-polar tails).\n"
            f"Step 2: Recognize thermodynamics of aqueous suspension: heads must face water.\n"
            f"Step 3: Correct arrangement: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Recall amphipathic nature of phospholipids",
            "Identify water-exposed heads and sequestered tails",
            f"Select: {correct}",
        ],
    }


def build_subskill_24(seed: int) -> Dict[str, Any]:
    """24_fluid_mosaic_membrane_proteins_and_glycoproteins: Membrane proteins inline SVG."""
    rng = random.Random(seed)
    protein_color = rng.choice(["#8b5cf6", "#6d28d9", "#4c1d95"])

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="13" font-weight="bold" fill="#0f172a" text-anchor="middle">Membrane Proteins & Glycoproteins</text>'
        f'<rect x="40" y="75" width="360" height="70" fill="#e2e8f0" stroke="#94a3b8" stroke-width="1.5" rx="4"/>'
        f'<rect x="110" y="55" width="45" height="110" fill="{protein_color}" stroke="#0f172a" stroke-width="1.5" rx="8"/>'
        f'<text x="132" y="115" font-size="10" font-weight="bold" fill="#ffffff" text-anchor="middle">Channel</text>'
        f'<rect x="230" y="60" width="50" height="100" fill="#ec4899" stroke="#0f172a" stroke-width="1.5" rx="8"/>'
        f'<text x="255" y="115" font-size="10" font-weight="bold" fill="#ffffff" text-anchor="middle">Carrier</text>'
        f'<path d="M 255 60 L 255 35 L 245 25 M 255 35 L 265 25" stroke="#16a34a" stroke-width="2.5" fill="none"/>'
        f'<circle cx="245" cy="22" r="4" fill="#86efac"/>'
        f'<circle cx="265" cy="22" r="4" fill="#86efac"/>'
        f'<text x="280" y="32" font-size="10" font-weight="bold" fill="#16a34a">Carbohydrate Antenna</text>'
        f'</svg>'
    )

    prompt = (
        f"Membrane proteins embedded in the phospholipid bilayer carry out distinct vital tasks. "
        f"What is the functional role of transmembrane channel proteins, and what is the role of carbohydrate antennae on glycoproteins?"
    )
    correct = "Channel proteins provide hydrophilic pores for the passive facilitated diffusion of ions; carbohydrate chains on glycoproteins act as cell-identity recognition markers"
    distractors = [
        "Channel proteins hydrolyze glucose directly to generate ATP; carbohydrate chains anchor the cell firmly to xylem vessels",
        "Channel proteins store genetic information; glycoproteins pump water actively out of the cell during turgor collapse",
        "Channel proteins synthesize cellulose fibrils; carbohydrate chains act as photosynthetic light-absorbing receptors",
    ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_24",
        "archetype": "24_fluid_mosaic_membrane_proteins_and_glycoproteins",
        "subskill": "24_fluid_mosaic_membrane_proteins_and_glycoproteins",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": svg,
            "diagram_role": "context",
            "seed": seed,
            "features": ["channel_protein", "glycoprotein"],
        },
        "misconception_tags": ["channel_vs_carrier_confusion", "glycoprotein_antigen_recognition_error"],
        "hints": [
            "Channel proteins span the entire membrane (intrinsic/transmembrane).",
            "Glycoproteins have oligosaccharide chains extending into the extracellular space.",
            "They serve as biological 'fingerprints' allowing the immune system to distinguish self from non-self.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify role of hydrophilic channel proteins (facilitated ion transport).\n"
            f"Step 2: Identify role of glycoprotein carbohydrate chains (cell-cell recognition).\n"
            f"Step 3: Correct answer: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify channel protein transport function",
            "Identify glycoprotein cell recognition function",
            f"Select: {correct}",
        ],
    }


def build_subskill_25(seed: int) -> Dict[str, Any]:
    """25_membrane_fluidity_cholesterol_and_saturation: Cholesterol & fluidity buffer."""
    rng = random.Random(seed)
    temp_scenario = rng.choice(["low", "high"])

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="25" font-size="13" font-weight="bold" fill="#0f172a" text-anchor="middle">Membrane Fluidity Regulation: Cholesterol</text>'
        f'<rect x="50" y="60" width="340" height="110" fill="#e0f2fe" stroke="#38bdf8" stroke-width="1.5" rx="6"/>'
        f'<polygon points="170,90 190,75 210,90 200,120 180,120" fill="#facc15" stroke="#ca8a04" stroke-width="1.5"/>'
        f'<text x="190" y="105" font-size="10" font-weight="bold" fill="#854d0e" text-anchor="middle">Chol</text>'
        f'<text x="220" y="195" font-size="11" font-weight="bold" fill="#0f172a" text-anchor="middle">Fluidity Buffer: Prevents Freezing at Low T &amp; Disruption at High T</text>'
        f'</svg>'
    )

    if temp_scenario == "low":
        prompt = (
            f"When ambient temperature drops significantly toward freezing conditions, how does cholesterol "
            f"intercalated within the plasma membrane prevent the cell membrane from becoming rigid and solidifying?"
        )
        correct = "Cholesterol disrupts the close regular packing of phospholipid hydrocarbon fatty acid tails, lowering the solidification temperature and preserving fluidity"
        distractors = [
            "Cholesterol hydrolyzes phospholipids into glycerol and launches exocytosis of cold water",
            "Cholesterol binds directly to ribosomal RNA to stimulate heat-shock protein synthesis",
            "Cholesterol converts all unsaturated double bonds into rigid single saturated bonds",
        ]
    else:
        prompt = (
            f"When ambient temperature rises substantially, how does cholesterol intercalated within the plasma "
            f"membrane prevent the phospholipid bilayer from becoming excessively fluid and structurally leaky?"
        )
        correct = "Cholesterol restricts excessive lateral movement of phospholipids, stabilizing the membrane and restraining permeability to small solutes"
        distractors = [
            "Cholesterol dissolves the fatty acid tails, causing the cell membrane to convert into a solid cell wall",
            "Cholesterol stimulates active transport of water into the nucleus to cool the chromatin",
            "Cholesterol triggers complete detachment of peripheral proteins into the cytosol",
        ]
    options = [correct] + distractors
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    rng.shuffle(options)
    return {
        "id": f"ls10_cells_{seed}_25",
        "archetype": "25_membrane_fluidity_cholesterol_and_saturation",
        "subskill": "25_membrane_fluidity_cholesterol_and_saturation",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": svg,
            "diagram_role": "context",
            "seed": seed,
            "scenario": temp_scenario,
        },
        "misconception_tags": ["cholesterol_membrane_role_misconception", "fluidity_temperature_response_error"],
        "hints": [
            "Cholesterol acts as a bidirectional 'temperature buffer' for membrane fluidity.",
            f"At {temp_scenario} temperatures, consider how cholesterol spaces out or restrains phospholipids.",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify cholesterol's role as a membrane fluidity buffer.\n"
            f"Step 2: Analyze effect at {temp_scenario} temperature.\n"
            f"Step 3: Correct mechanism: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Recall cholesterol function at {temp_scenario} temperature",
            "Select stabilizing mechanism",
            f"Select: {correct}",
        ],
    }


BUILDERS_01_25: Dict[str, Any] = {
    "01_microscope_total_magnification": build_subskill_01,
    "02_microscope_actual_size_from_magnification": build_subskill_02,
    "03_microscope_scale_bar_calculation": build_subskill_03,
    "04_microscope_field_of_view_conversion": build_subskill_04,
    "05_microscope_resolving_power_light_vs_electron": build_subskill_05,
    "06_microscope_components_and_focus_protocol": build_subskill_06,
    "07_cell_theory_three_postulates": build_subskill_07,
    "08_plant_cell_plate_organelle_identification": build_subskill_08,
    "09_plant_cell_plate_organelle_functions": build_subskill_09,
    "10_plant_cell_plate_cellulose_wall_and_plasmodesmata": build_subskill_10,
    "11_plant_cell_plate_chloroplast_photosynthesis": build_subskill_11,
    "12_plant_cell_plate_large_central_vacuole_tonoplast": build_subskill_12,
    "13_plant_cell_plate_mitochondrion_cellular_respiration": build_subskill_13,
    "14_plant_cell_plate_nucleus_chromatin_nucleolus": build_subskill_14,
    "15_animal_cell_plate_organelle_identification": build_subskill_15,
    "16_animal_cell_plate_organelle_functions": build_subskill_16,
    "17_animal_cell_plate_centrosome_and_centrioles": build_subskill_17,
    "18_animal_cell_plate_lysosomes_digestive_hydrolases": build_subskill_18,
    "19_animal_cell_plate_plasma_membrane_boundary": build_subskill_19,
    "20_animal_cell_plate_rough_vs_smooth_er": build_subskill_20,
    "21_animal_cell_plate_golgi_apparatus_secretory_pathway": build_subskill_21,
    "22_plant_vs_animal_plate_diagnostic_comparison": build_subskill_22,
    "23_fluid_mosaic_membrane_bilayer_structure": build_subskill_23,
    "24_fluid_mosaic_membrane_proteins_and_glycoproteins": build_subskill_24,
    "25_membrane_fluidity_cholesterol_and_saturation": build_subskill_25,
}

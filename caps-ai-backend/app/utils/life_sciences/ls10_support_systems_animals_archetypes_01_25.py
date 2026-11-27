"""Grade 10 Life Sciences: Support systems in animals (Archetypes 01-25)

Grounding:
  - curriculum_docs_auto/LifeSciences_Gr10/Term 2/05. support systems in animals.md
  - CAPS Life Sciences Grade 10 Term 2: Support systems in animals
  - Policy: CAMPBELL_CURATED_PLATE (master="human_skeleton") with isolated calibrated pins
    supplemented by publication-grade inline vector SVGs for tissue histology and macro-anatomy.

Covers:
  01: Skeletal types comparison (hydrostatic, exoskeleton, endoskeleton)
  02: Hydrostatic skeleton mechanics, pressure changes and locomotion
  03: Exoskeleton chitinous cuticle, muscle attachment and moulting constraints
  04: Endoskeleton vertebrate living tissue, bone vs cartilage and growth
  05: Terrestrial transition: loss of buoyancy and limb support struts
  06: Functions of human skeleton: comprehensive systemic overview
  07: Red bone marrow hemopoiesis and calcium/phosphate mineral reservoir
  08: Axial vs appendicular skeleton classification [Campbell Plate: human_skeleton]
  09: Cranial bones, protective vault and immovable fibrous sutures [Campbell Plate]
  10: Foramen magnum aperture and occipital condyles articulation [Campbell Plate]
  11: Facial bones, mandible mastication and human dental formula [Campbell Plate]
  12: Cervical vertebrae, atlas (C1) and axis (C2) rotational specialization [Campbell Plate]
  13: Thoracic, lumbar and sacral vertebrae curvature and weight bearing [Campbell Plate]
  14: Intervertebral fibrocartilage discs and axial shock absorption [Vector SVG]
  15: Thoracic cage: sternum, true, false and floating ribs [Campbell Plate]
  16: Pectoral girdle: clavicle strut and scapula mobility [Campbell Plate]
  17: Upper limb osteology: humerus, radius, ulna and hand [Campbell Plate]
  18: Pelvic girdle: ilium, ischium, pubis and acetabulum socket [Campbell Plate]
  19: Pelvic sexual dimorphism: female adaptations for parturition [Campbell Plate]
  20: Lower limb osteology: femur, patella, tibia and fibula [Campbell Plate]
  21: Foot osteology: tarsals, calcaneum heel bone and arches [Campbell Plate]
  22: Long bone macro-anatomy: epiphysis, diaphysis and periosteum [Vector SVG]
  23: Compact bone histology: Haversian systems, osteocytes and lamellae [Vector SVG]
  24: Cartilage histology: hyaline, elastic and fibrocartilage [Vector SVG]
  25: Dense connective tissues: tendons vs ligaments histological contrast [Vector SVG]
"""

from __future__ import annotations

import json
import math
import random
from pathlib import Path
from typing import Any, Dict, List, Tuple

SKELETON_DATA_PATH = (
    Path(__file__).resolve().parent.parent.parent
    / "data"
    / "diagram_anchors"
    / "human_skeleton.json"
)

try:
    with open(SKELETON_DATA_PATH, "r", encoding="utf-8") as f:
        SKELETON_DATA = json.load(f)
except Exception:
    SKELETON_DATA = {
        "master": "human_skeleton",
        "view": "anterior_anatomical_position",
        "viewBox": "0 0 600 480",
        "anchors": {},
    }


def _make_ref(seed: int, key: str, idx: int) -> str:
    return f"skel_{key}_{idx}_{seed % 997}"


def _build_skeleton_curated_diagram_spec(
    seed: int, target_key: str, subskill: str
) -> Tuple[Dict[str, Any], str, Dict[str, Any]]:
    """Builds a Campbell curated plate diagram_spec referencing human_skeleton with isolated pins."""
    r = random.Random(seed)
    anchors = SKELETON_DATA.get("anchors", {})
    allowed_keys = list(anchors.keys())
    if target_key not in anchors:
        target_key = "cranium"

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
        pins_payload.append(
            {
                "pin": letter,
                "anchor": anchors[k]["anchor"],
                "default_box": anchors[k]["default_box"],
                "side": anchors[k]["side"],
                "ref": ref,
            }
        )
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
        "image_type": "human_skeleton",
        "master": "human_skeleton",
        "view": "anterior_anatomical_position",
        "viewBox": "0 0 600 480",
        "grade_mask": "g10",
        "pins": pins_payload,
        "landmarks": landmarks,
        "target_pin": target_pin,
        "target_key": target_key,
        "seed": seed,
    }
    return diag_payload, target_pin, anchors.get(target_key, {})


def _build_intervertebral_disc_svg(seed: int) -> str:
    """Generates an inline vector SVG showing adjacent vertebrae and an intervertebral disc."""
    r = random.Random(seed)
    disc_compression = r.choice([26, 28, 30])
    return (
        f'<svg viewBox="0 0 380 260" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Vertebral Articulation: Fibrocartilage Disc [Variant {seed % 1000}]</text>'
        f'<rect x="110" y="45" width="160" height="50" rx="8" fill="#334155" stroke="#94A3B8" stroke-width="2"/>'
        f'<text x="190" y="75" fill="#F8FAFC" font-size="11" font-weight="bold" text-anchor="middle">Superior Vertebral Body</text>'
        f'<rect x="115" y="105" width="150" height="{disc_compression}" rx="12" fill="#0284C7" stroke="#38BDF8" stroke-width="2"/>'
        f'<ellipse cx="190" cy="{105 + disc_compression//2}" rx="45" ry="{disc_compression//3}" fill="#38BDF8" opacity="0.6"/>'
        f'<text x="190" y="{109 + disc_compression//2}" fill="#0F172A" font-size="9" font-weight="bold" text-anchor="middle">Nucleus Pulposus</text>'
        f'<rect x="110" y="{115 + disc_compression}" width="160" height="50" rx="8" fill="#334155" stroke="#94A3B8" stroke-width="2"/>'
        f'<text x="190" y="{145 + disc_compression}" fill="#F8FAFC" font-size="11" font-weight="bold" text-anchor="middle">Inferior Vertebral Body</text>'
        f'<path d="M 50 118 L 110 118" stroke="#F59E0B" stroke-width="1.5" marker-end="url(#arrow)"/>'
        f'<text x="45" y="114" fill="#F59E0B" font-size="10" text-anchor="end">Annulus Fibrosus</text>'
        f'<text x="190" y="240" fill="#94A3B8" font-size="10" text-anchor="middle">Shock-absorbing fibrocartilage dissipates compressive gravitational forces</text>'
        f'</svg>'
    )


def _build_long_bone_macro_svg(seed: int) -> str:
    """Generates an inline vector SVG of a longitudinal section through a long bone."""
    r = random.Random(seed)
    shaft_w = r.choice([38, 42, 46])
    return (
        f'<svg viewBox="0 0 380 270" width="100%" height="250" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Long Bone: Longitudinal Section [Specimen {seed % 1000}]</text>'
        f'<path d="M 140 40 C 130 50, 110 70, {190 - shaft_w} 90 L {190 - shaft_w} 180 C 110 200, 130 220, 140 230 L 240 230 C 250 220, 270 200, {190 + shaft_w} 180 L {190 + shaft_w} 90 C 270 70, 250 50, 240 40 Z" fill="#E2E8F0" stroke="#64748B" stroke-width="2"/>'
        f'<path d="M 140 40 C 130 50, 110 70, {190 - shaft_w} 90 L {190 + shaft_w} 90 C 270 70, 250 50, 240 40 Z" fill="#FDA4AF" opacity="0.75"/>'
        f'<text x="190" y="65" fill="#881337" font-size="10" font-weight="bold" text-anchor="middle">Spongy Bone (Red Marrow)</text>'
        f'<rect x="{190 - shaft_w + 8}" y="95" width="{2 * shaft_w - 16}" height="80" rx="6" fill="#FEF08A" stroke="#CA8A04" stroke-width="1.5"/>'
        f'<text x="190" y="140" fill="#854D0E" font-size="9" font-weight="bold" text-anchor="middle">Medullary Cavity (Yellow Marrow)</text>'
        f'<line x1="{190 + shaft_w}" y1="120" x2="310" y2="120" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="315" y="124" fill="#38BDF8" font-size="10">Periosteum</text>'
        f'<line x1="{190 - shaft_w}" y1="150" x2="70" y2="150" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="65" y="154" fill="#F59E0B" font-size="10" text-anchor="end">Compact Bone</text>'
        f'<text x="190" y="255" fill="#94A3B8" font-size="9" text-anchor="middle">Epiphyses at ends; Diaphysis forming cylindrical shaft</text>'
        f'</svg>'
    )


def _build_haversian_system_svg(seed: int) -> str:
    """Generates an inline vector SVG of an osteon / Haversian system."""
    r = random.Random(seed)
    rings = r.choice([3, 4])
    lamellae_svg = "".join(
        f'<circle cx="190" cy="130" r="{32 + i * 22}" fill="none" stroke="#64748B" stroke-width="1.5" stroke-dasharray="4,3"/>'
        for i in range(rings)
    )
    osteocytes_svg = []
    for i in range(rings):
        rad = 32 + i * 22
        count = 6 + i * 3
        for k in range(count):
            ang = (2 * math.pi / count) * k
            ox = 190 + rad * math.cos(ang)
            oy = 130 + rad * math.sin(ang)
            osteocytes_svg.append(
                f'<ellipse cx="{ox:.1f}" cy="{oy:.1f}" rx="3.5" ry="2" transform="rotate({math.degrees(ang):.1f} {ox:.1f} {oy:.1f})" fill="#0284C7"/>'
            )
    return (
        f'<svg viewBox="0 0 380 260" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Compact Bone Microstructure: Osteon [Pattern {seed % 1000}]</text>'
        f'{lamellae_svg}'
        f'{"".join(osteocytes_svg)}'
        f'<circle cx="190" cy="130" r="18" fill="#1E293B" stroke="#EF4444" stroke-width="2"/>'
        f'<circle cx="186" cy="127" r="4.5" fill="#EF4444"/>'
        f'<circle cx="194" cy="132" r="4.5" fill="#3B82F6"/>'
        f'<text x="190" y="165" fill="#F8FAFC" font-size="9" text-anchor="middle">Haversian Canal</text>'
        f'<line x1="190" y1="130" x2="310" y2="60" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="315" y="64" fill="#F59E0B" font-size="10">Neurovascular Bundle</text>'
        f'<line x1="250" y1="130" x2="310" y2="130" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="315" y="134" fill="#38BDF8" font-size="10">Concentric Lamellae</text>'
        f'<line x1="230" y1="170" x2="310" y2="200" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="315" y="204" fill="#10B981" font-size="10">Osteocytes in Lacunae</text>'
        f'<text x="190" y="245" fill="#94A3B8" font-size="9" text-anchor="middle">Canaliculi radiate outwards linking osteocytes for metabolic exchange</text>'
        f'</svg>'
    )


def _build_cartilage_types_svg(seed: int) -> str:
    """Generates an inline vector SVG comparing hyaline, fibrocartilage, and elastic cartilage."""
    r = random.Random(seed)
    density = r.choice(["dense", "dispersed"])
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Cartilage Classes: Histological Matrix Comparison</text>'
        f'<rect x="20" y="40" width="100" height="150" rx="8" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="70" y="60" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Hyaline</text>'
        f'<circle cx="50" cy="90" r="8" fill="#0284C7" opacity="0.6"/>'
        f'<circle cx="85" cy="115" r="8" fill="#0284C7" opacity="0.6"/>'
        f'<circle cx="60" cy="150" r="8" fill="#0284C7" opacity="0.6"/>'
        f'<text x="70" y="180" fill="#94A3B8" font-size="8" text-anchor="middle">Glassy Chondrin</text>'
        f'<rect x="140" y="40" width="100" height="150" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="190" y="60" fill="#F59E0B" font-size="10" font-weight="bold" text-anchor="middle">Fibrocartilage</text>'
        f'<line x1="145" y1="85" x2="235" y2="85" stroke="#F59E0B" stroke-width="2"/>'
        f'<line x1="145" y1="110" x2="235" y2="110" stroke="#F59E0B" stroke-width="2"/>'
        f'<line x1="145" y1="135" x2="235" y2="135" stroke="#F59E0B" stroke-width="2"/>'
        f'<circle cx="190" cy="97" r="7" fill="#F59E0B" opacity="0.7"/>'
        f'<text x="190" y="180" fill="#94A3B8" font-size="8" text-anchor="middle">Dense Collagen</text>'
        f'<rect x="260" y="40" width="100" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="310" y="60" fill="#10B981" font-size="10" font-weight="bold" text-anchor="middle">Elastic</text>'
        f'<path d="M 270 85 Q 290 75 310 90 T 350 85" stroke="#10B981" fill="none" stroke-width="1.5"/>'
        f'<path d="M 270 120 Q 290 135 310 115 T 350 125" stroke="#10B981" fill="none" stroke-width="1.5"/>'
        f'<circle cx="310" cy="145" r="7" fill="#10B981" opacity="0.7"/>'
        f'<text x="310" y="180" fill="#94A3B8" font-size="8" text-anchor="middle">Elastin Fibres</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Avascular living tissue: chondrocytes encapsulated within protective lacunae</text>'
        f'</svg>'
    )


def _build_tendon_ligament_svg(seed: int) -> str:
    """Generates an inline vector SVG contrasting tendons and ligaments."""
    r = random.Random(seed)
    angle = r.choice([0, 5, -5])
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Dense Connective Tissue: Tendon vs Ligament</text>'
        f'<rect x="30" y="45" width="145" height="145" rx="8" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="102" y="68" fill="#38BDF8" font-size="11" font-weight="bold" text-anchor="middle">Tendon (Muscle-to-Bone)</text>'
        f'<path d="M 50 85 L 155 85 M 50 100 L 155 100 M 50 115 L 155 115 M 50 130 L 155 130 M 50 145 L 155 145" stroke="#E2E8F0" stroke-width="2"/>'
        f'<text x="102" y="175" fill="#94A3B8" font-size="9" text-anchor="middle">Inelastic parallel collagen</text>'
        f'<rect x="205" y="45" width="145" height="145" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="277" y="68" fill="#F59E0B" font-size="11" font-weight="bold" text-anchor="middle">Ligament (Bone-to-Bone)</text>'
        f'<path d="M 225 85 Q 255 100 280 85 T 330 90 M 225 110 Q 255 95 280 115 T 330 110 M 225 135 Q 255 145 280 130 T 330 140" stroke="#FDE047" stroke-width="2" fill="none"/>'
        f'<text x="277" y="175" fill="#94A3B8" font-size="9" text-anchor="middle">Elastic yellow fibres + collagen</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Tendons transmit contractile pull; Ligaments stabilize joints against dislocation</text>'
        f'</svg>'
    )


def builder_01_skeletal_types_hydrostatic_exo_endo_comparison(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    organism_set = r.choice(
        [
            ("jellyfish and earthworms", "insects and crabs", "humans and fish"),
            (
                "sea anemones and flatworms",
                "grasshoppers and lobsters",
                "frogs and birds",
            ),
        ]
    )
    prompt = (
        "Animals have evolved three fundamental architectural systems of skeletal support. "
        f"Consider representative organisms possessing hydrostatic skeletons ({organism_set[0]}), "
        f"exoskeletons ({organism_set[1]}), and endoskeletons ({organism_set[2]}). "
        "Which statement accurately contrasts their structural matrices and growth mechanisms?"
    )
    correct = (
        "Hydrostatic skeletons rely on pressurized coelomic fluid resisting muscular contraction; "
        "exoskeletons consist of a non-living chitinous cuticle requiring periodic ecdysis (moulting) for growth; "
        "and endoskeletons consist of internal living cartilaginous or osseous tissue that enlarges continuously with the organism."
    )
    distractors = [
        (
            "Hydrostatic skeletons are composed of solid chitin plates; exoskeletons grow by continuous cell division without moulting; "
            "and endoskeletons consist entirely of non-living mineral deposits devoid of cells."
        ),
        (
            "All three skeletal varieties are made of non-living calcium carbonate secreted outside the body, "
            "differing only in whether they are segmented or continuous."
        ),
        (
            "Endoskeletons are restricted exclusively to terrestrial invertebrates; exoskeletons contain blood-forming bone marrow; "
            "and hydrostatic skeletons have rigid bones."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_01",
        "archetype": "01_skeletal_types_hydrostatic_exo_endo_comparison",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "01_skeletal_types_hydrostatic_exo_endo_comparison",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "exoskeleton_growth_misconception",
            "hydrostatic_skeletal_nature_confusion",
        ],
        "hints": [
            "Consider which skeleton is made of fluid, which is an external non-living casing, and which is an internal living frame.",
            "Recall why arthropods must moult (shed their external shell) to increase in size.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify that hydrostatic skeletons use incompressible fluid under muscular tension.\n"
            "Step 2: Recognize that exoskeletons are non-living chitinous cuticles that cannot expand and require ecdysis.\n"
            f"Step 3: Contrast with living vertebrate endoskeletons that grow continuously. Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Review definition of hydrostatic, exoskeleton, and endoskeleton.",
            "Step 2: Contrast composition and physiological growth mechanism.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_02_hydrostatic_skeleton_hydrodynamics_and_locomotion(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    organism = r.choice(["an earthworm", "a jellyfish", "a sea anemone"])
    prompt = (
        f"In soft-bodied organisms such as {organism}, locomotion and structural integrity depend upon a hydrostatic skeleton. "
        "What physical property of the enclosed coelomic fluid enables this support system to function, and what is its primary evolutionary limitation?"
    )
    correct = (
        "The coelomic fluid is virtually incompressible and maintains constant volume, providing an antagonistic resistance against which body wall muscles contract; "
        "however, it offers little protection against desiccation and cannot support large body mass out of water without collapsing under gravity."
    )
    distractors = [
        (
            "The fluid compresses into high-density gas during movement; its main limitation is that it makes the organism too heavy to swim."
        ),
        (
            "The fluid solidifies into temporary mineral crystals when stressed; its main limitation is that it dissolves surrounding muscles."
        ),
        (
            "The fluid functions purely as an electrical battery for muscle shocks; its main limitation is that it prevents digestion."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_02",
        "archetype": "02_hydrostatic_skeleton_hydrodynamics_and_locomotion",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "02_hydrostatic_skeleton_hydrodynamics_and_locomotion",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "fluid_compressibility_misconception",
            "hydrostatic_gravity_limitation_error",
        ],
        "hints": [
            "Liquids are fundamentally incompressible and maintain a fixed volume under physiological pressures.",
            "Without rigid skeletal props, gravity pulls unsupported soft tissue downwards on dry land.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Note that fluid incompressibility allows transmission of hydrostatic pressure across muscular compartments.\n"
            "Step 2: Recognize the lack of terrestrial rigid support against gravity and high vulnerability to desiccation.\n"
            f"Step 3: Conclude: {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify physical property of coelomic fluid.",
            "Step 2: Identify biomechanical limitation on land.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_03_exoskeleton_chitinous_protection_moulting_constraints(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    arthropod = r.choice(
        ["a locust", "a crab", "a scorpion", "a praying mantis"]
    )
    prompt = (
        f"Members of the Phylum Arthropoda (such as {arthropod}) possess a chitinous exoskeleton. "
        "Why does an exoskeleton restrict the maximum attainable adult body size in terrestrial arthropods?"
    )
    correct = (
        "As an animal scales in size, body volume (and mass) increases with the cube of length while skeletal surface area increases with the square; "
        "consequently, a giant terrestrial arthropod's exoskeleton would become disproportionately thick and heavy, immobilizing the animal, and the soft body would collapse during ecdysis."
    )
    distractors = [
        (
            "Exoskeletons contain toxic mineral chemicals that immediately poison and kill the arthropod if the animal grows taller than five centimetres."
        ),
        (
            "Terrestrial gravity permanently dissolves chitinous exoskeletons as soon as an adult insect reaches ten grams in total body mass."
        ),
        (
            "Large exoskeletons cause excess evaporation because chitin absorbs atmospheric water rather than repelling it."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_03",
        "archetype": "03_exoskeleton_chitinous_protection_moulting_constraints",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "03_exoskeleton_chitinous_protection_moulting_constraints",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "surface_area_volume_scaling_error",
            "ecdysis_vulnerability_misconception",
        ],
        "hints": [
            "Recall the surface-area-to-volume scaling ratio ($SA/V$ decreases as size increases).",
            "Consider the enormous weight of a thick tubular casing and vulnerability when shedding a giant shell.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Apply allometric scaling: mass scales with $L^3$, surface area with $L^2$.\n"
            "Step 2: Deduce that an exoskeleton supporting large mass must be excessively thick, rendering locomotion impossible.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Connect allometric scaling to skeletal mass.",
            "Step 2: Identify mechanical and ecdysis constraints.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_04_endoskeleton_vertebrate_growth_and_calcification(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    vertebrate = r.choice(["mammals", "birds", "reptiles", "amphibians"])
    prompt = (
        f"In vertebrates (including {vertebrate} and humans), an endoskeleton provides internal structural support. "
        "Which distinctive characteristic of vertebrate endoskeletal tissue provides a decisive advantage over an invertebrate exoskeleton?"
    )
    correct = (
        "The endoskeleton consists of living vascularized tissue containing osteoblasts and osteoclasts that continuously remodel and grow with the organism, "
        "eliminating the vulnerable, resource-intensive requirement of periodic moulting."
    )
    distractors = [
        (
            "The endoskeleton is completely external to the body and forms a hard waxy shield impervious to predators."
        ),
        (
            "The endoskeleton is non-living and requires no metabolic energy, blood vessels, or nutrients throughout life."
        ),
        (
            "Vertebrate endoskeletons are made entirely of pure silicon dioxide that cannot fracture or age."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_04",
        "archetype": "04_endoskeleton_vertebrate_growth_and_calcification",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "04_endoskeleton_vertebrate_growth_and_calcification",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "bone_as_nonliving_tissue_misconception",
            "endoskeleton_remodelling_error",
        ],
        "hints": [
            "Bone is a dynamic living tissue equipped with blood vessels, nerves, and specialized cells.",
            "Unlike an arthropod shell, an internal skeleton expands continuously from infancy to adulthood without shedding.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Recognize that bone is living connective tissue with osteocytes, osteoblasts, and osteoclasts.\n"
            "Step 2: Contrast continuous internal osseous remodeling with discrete arthropod ecdysis.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: State living nature of vertebrate endoskeleton.",
            "Step 2: Compare continuous remodeling against ecdysis.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_05_terrestrial_transition_buoyancy_loss_and_limb_support(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    organism = r.choice(
        ["early tetrapods", "terrestrial vertebrates", "land-dwelling mammals"]
    )
    prompt = (
        f"During the evolutionary transition from water to land, {organism} encountered profound biomechanical challenges. "
        "Because air is approximately 1 000 times less dense than water, organisms lost the supportive upward force of buoyancy. "
        "How did the skeletal framework adapt to support body mass clear of the ground in an energy-efficient manner?"
    )
    correct = (
        "Limb bones evolved to be positioned vertically directly beneath the body, acting as compressive struts or pillars so that rigid mineralized bones, rather than continuous muscle expenditure, sustain body weight."
    )
    distractors = [
        (
            "Organisms evolved gas-filled bladders inside their skulls to float effortlessly through air currents."
        ),
        (
            "Vertebral columns became completely flexible like rubber ropes, allowing animals to slide like slugs across rocks."
        ),
        (
            "Skeletal muscles replaced all bone minerals with water, increasing buoyancy on land."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_05",
        "archetype": "05_terrestrial_transition_buoyancy_loss_and_limb_support",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "05_terrestrial_transition_buoyancy_loss_and_limb_support",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "buoyancy_vs_gravity_biomechanics_error",
            "limb_strut_orientation_misunderstanding",
        ],
        "hints": [
            "Water provides buoyant upthrust; air provides virtually none.",
            "Bones aligned vertically beneath the torso function as weight-bearing columns.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify that loss of aquatic buoyancy requires resistance against downward gravitational force.\n"
            "Step 2: Recognize that legs oriented beneath the body act as mechanical struts transferring load to the ground.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Analyze buoyancy loss on land.",
            "Step 2: Explain limb repositioning as weight-bearing struts.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_06_functions_of_human_skeleton_systemic_overview(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The internal osseous framework in adult Homo sapiens carries out diverse biomechanical and metabolic activities. "
        "Which statement correctly classifies six major physiological responsibilities executed by this organ system?"
    )
    correct = (
        "Locomotion via muscular attachment sites; shielding vulnerable internal viscera (such as brain and cardiopulmonary organs); "
        "postural stabilization; calcium-phosphate electrolytic storage; acoustic conduction across ossicular chain; and blood cell hematopoiesis in cancellous tissue"
    )
    distractors = [
        "Metabolic bile synthesis; pulmonary air filtration; digestive cellulose fermentation; kidney urine filtration; lipid emulsification; and retinal phototransduction",
        "Insulin endocrine release; gastric hydrochloric acid secretion; epidermal keratin production; lymphatic node drainage; thyroid hormone release; and cutaneous sweating",
        "Exclusively muscular contraction; sensory vision; taste perception; peripheral thermogenesis; hepatic detoxification; and respiratory gas diffusion",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_06",
        "archetype": "06_functions_of_human_skeleton_systemic_overview",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "06_functions_of_human_skeleton_systemic_overview",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "skeleton_function_confusion",
            "auditory_ossicles_skeletal_role_omission",
        ],
        "hints": [
            "Remember the six key functions: support, protection, movement, mineral storage, hearing, and blood cell formation.",
            "Notice that auditory ossicles in the middle ear are miniature skeletal bones.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Enumerate the 6 standard curriculum functions of the human skeleton.\n"
            "Step 2: Verify structural pairings: cranium/ribs (protection), limbs (movement), vertebral column (support), matrix (minerals), middle ear ossicles (hearing), red marrow (hemopoiesis).\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Review six physiological functions of the human skeleton.",
            "Step 2: Match each function to its correct anatomical structure.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_07_hemopoiesis_and_calcium_phosphate_mineral_reservoir(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    ion = r.choice(["calcium ($Ca^{2+}$)", "phosphate ($PO_4^{3-}$)", "calcium and phosphate"])
    prompt = (
        f"Bone tissue acts as an active metabolic reservoir for {ion} ions and contains hemopoietic tissue. "
        "Which statement accurately contrasts the physiological roles of red bone marrow and yellow bone marrow?"
    )
    correct = (
        "Red bone marrow is located between the trabeculae of spongy bone in the epiphyses and flat bones, actively producing millions of erythrocytes and leukocytes per second; "
        "whereas yellow bone marrow resides in the medullary cavity of the diaphysis and consists predominantly of adipose (fat) storage cells."
    )
    distractors = [
        (
            "Red marrow stores fat droplets for body heat; yellow marrow produces oxygen molecules directly into blood vessels."
        ),
        (
            "Red marrow is non-functional fibrous scar tissue; yellow marrow contains only hydrochloric acid that dissolves waste minerals."
        ),
        (
            "Both marrows produce identical quantities of nerve cells and have no connection to blood formation or lipid storage."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_07",
        "archetype": "07_hemopoiesis_and_calcium_phosphate_mineral_reservoir",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "07_hemopoiesis_and_calcium_phosphate_mineral_reservoir",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "red_vs_yellow_marrow_confusion",
            "bone_mineral_turnover_misconception",
        ],
        "hints": [
            "Red relates to blood (erythrocyte generation in spongy bone trabeculae).",
            "Yellow relates to lipids (adipose fat energy reserves in the medullary shaft).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify that hemopoiesis (blood cell generation) occurs specifically in red bone marrow.\n"
            "Step 2: Identify that yellow marrow stores adipose lipids in the central diaphyseal canal.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Differentiate red and yellow bone marrow.",
            "Step 2: Link locations (epiphyseal trabeculae vs medullary shaft).",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_08_axial_vs_appendicular_skeleton_classification(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, "cervical_vertebrae", "08_axial_vs_appendicular_skeleton_classification"
    )
    prompt = (
        "In the accompanying human skeletal anatomical plate, callout pins indicate various skeletal divisions. "
        "The 206 bones of the adult skeleton are categorized into the **axial skeleton** (80 bones) and the **appendicular skeleton** (126 bones). "
        "Which classification accurately assigns the major human bones to these two primary divisions?"
    )
    correct = (
        "Axial skeleton: Skull (cranium, facial bones), vertebral column, sternum, and ribs (12 pairs); "
        "Appendicular skeleton: Pectoral girdle (clavicles, scapulae), upper limbs (humerus, radius, ulna, carpals, metacarpals, phalanges), "
        "pelvic girdle (hip bones), and lower limbs (femur, patella, tibia, fibula, tarsals, metatarsals, phalanges)."
    )
    distractors = [
        (
            "Axial skeleton: Arms, legs, and pelvic girdle; "
            "Appendicular skeleton: Skull, spinal cord, and brain."
        ),
        (
            "Axial skeleton: Only the clavicles and patellae; "
            "Appendicular skeleton: The cranium, ribs, sternum, vertebral column, and flat breastbone."
        ),
        (
            "Axial skeleton: The 206 adult bones; "
            "Appendicular skeleton: Non-living cartilage and ligaments found outside joints."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_08",
        "archetype": "08_axial_vs_appendicular_skeleton_classification",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "08_axial_vs_appendicular_skeleton_classification",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "axial_appendicular_classification_error",
            "girdle_membership_confusion",
        ],
        "hints": [
            "The axial skeleton forms the central longitudinal core (skull, spine, rib cage).",
            "The appendicular skeleton encompasses the appendages (limbs) and the girdles that attach them.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify that the axial skeleton includes 80 bones along the midline: skull, vertebral column, ribs, sternum.\n"
            "Step 2: Identify that the appendicular skeleton includes 126 bones of the pectoral/pelvic girdles and upper/lower limbs.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define axial division components.",
            "Step 2: Define appendicular division components.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_09_skull_cranial_bones_and_sutures_protection(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, "cranium", "09_skull_cranial_bones_and_sutures_protection"
    )
    prompt = (
        f"Refer to the biological specimen plate where marker **{pin_letter}** points to the upper neurocranium. "
        "Which statement accurately delineates the developmental morphology, joint classification, and physiological utility of this superior skull division?"
    )
    correct = (
        "An assemblage of 8 plate-like osseous elements united edge-to-edge by synarthrodial seam lines (sutures), "
        "constructing a protective dome safeguarding cerebral neural tissue from direct mechanical impact"
    )
    distractors = [
        "A collection of 32 spherical nodules joined by loose ball sockets facilitating brain orbital rotation",
        "A cartilaginous expandable cylinder that dilates rhythmically to ventilate intracranial sinuses",
        "Ten porous chambers enclosing digestive secretions that break down masticated food",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_09",
        "archetype": "09_skull_cranial_bones_and_sutures_protection",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "09_skull_cranial_bones_and_sutures_protection",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "cranial_bone_count_confusion",
            "suture_joint_immobility_misconception",
        ],
        "hints": [
            "Pin indicates the cranial vault encasing the cerebrum.",
            "Recall that cranial bones are flat and fused by serrated immovable fibrous sutures.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify callout pin {pin_letter} pointing to the cranium.\n"
            "Step 2: Recall that 8 flat cranial bones articulate via immovable sutures to protect the brain.\n"
            f"Step 3: Conclude: {correct}."
        ),
        "solution_steps": [
            "Step 1: Match callout pin to cranium.",
            "Step 2: State structural composition (8 flat bones, sutures).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_10_foramen_magnum_and_occipital_condyles_articulation(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, "cranium", "10_foramen_magnum_and_occipital_condyles_articulation"
    )
    prompt = (
        f"Refer to the skeletal plate where pin **{pin_letter}** identifies the cranium. "
        "At the inferior base of the occipital bone lies a large aperture, the **foramen magnum**, flanked by two smooth rounded projections called **occipital condyles**. "
        "What are the precise functional roles of these two basal cranial structures?"
    )
    correct = (
        "The foramen magnum allows passage of the brainstem/spinal cord, connecting the brain to the vertebral canal; "
        "the paired occipital condyles articulate with the superior facets of the first cervical vertebra (atlas, C1), enabling the nodding ('yes') movement of the head."
    )
    distractors = [
        (
            "The foramen magnum is an air vent for cooling the ears; the occipital condyles attach the clavicles directly to the skull."
        ),
        (
            "The foramen magnum allows swallowing of solid food; the occipital condyles produce tears during eye blinking."
        ),
        (
            "The foramen magnum houses the pituitary gland; the occipital condyles lock the lower jaw permanently into the sternum."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_10",
        "archetype": "10_foramen_magnum_and_occipital_condyles_articulation",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "10_foramen_magnum_and_occipital_condyles_articulation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "foramen_magnum_transmission_error",
            "occipital_condyle_atlas_articulation_confusion",
        ],
        "hints": [
            "Foramen magnum translates to 'large hole' through which the spinal cord emerges.",
            "Occipital condyles sit directly atop the atlas vertebra to allow forward-backward head tilting.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Relate foramen magnum to spinal cord transmission from medulla oblongata.\n"
            "Step 2: Relate occipital condyles to articulation with C1 atlas for nodding.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify purpose of foramen magnum.",
            "Step 2: Identify articulation of occipital condyles with atlas.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_11_facial_bones_mandible_mastication_and_dental_formula(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, "mandible", "11_facial_bones_mandible_mastication_and_dental_formula"
    )
    prompt = (
        f"In the skeletal diagram, callout pin **{pin_letter}** identifies the **mandible**. "
        "The adult human skull comprises 14 facial bones and bears teeth arranged in jaws. "
        "Which statement regarding the mandible and human adult dentition is biologically correct?"
    )
    correct = (
        "The mandible is the strongest and only movable bone of the skull, articulating at the temporomandibular joint for mastication; "
        "the human adult permanent dental formula is 2.1.2.3 / 2.1.2.3 (total 32 teeth: 2 incisors, 1 canine, 2 premolars, and 3 molars per quadrant)."
    )
    distractors = [
        (
            "The mandible is permanently fused to the cranium and cannot move; adult humans possess a total of 16 teeth with formula 4.0.0.0."
        ),
        (
            "The maxilla is the only movable skull bone; human teeth consist purely of cartilage that renews every month."
        ),
        (
            "The mandible contains 10 canines and no molars; it articulates directly with the clavicle to aid digestion."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_11",
        "archetype": "11_facial_bones_mandible_mastication_and_dental_formula",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "11_facial_bones_mandible_mastication_and_dental_formula",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "mandible_mobility_misconception",
            "human_dental_formula_calculation_error",
        ],
        "hints": [
            "Pin marks the lower jaw.",
            "Recall that only the lower jaw moves during talking and chewing.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Recognize pin {pin_letter} as the mandible.\n"
            "Step 2: Confirm it is the sole movable facial bone.\n"
            "Step 3: Calculate dental formula: (2+1+2+3) * 4 = 8 * 4 = 32 permanent teeth.\n"
            f"Step 4: Conclude {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify mandible on plate.",
            "Step 2: Explain mobility at TMJ.",
            "Step 3: Verify permanent dental formula.",
            f"Step 4: Select {correct}.",
        ],
    }


def builder_12_cervical_vertebrae_atlas_axis_head_rotation(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, "cervical_vertebrae", "12_cervical_vertebrae_atlas_axis_head_rotation"
    )
    prompt = (
        f"In the skeletal plate, callout pin **{pin_letter}** designates the **cervical vertebrae**. "
        "The human neck contains seven cervical vertebrae (C1–C7). "
        "How are the first two cervical vertebrae—the **atlas (C1)** and the **axis (C2)**—specialized to allow three-dimensional head mobility?"
    )
    correct = (
        "The atlas (C1) is a ring-shaped bone without a vertebral body that cradles the occipital condyles for nodding ('yes'); "
        "the axis (C2) features an upward peg projection (the odontoid process or dens) around which the atlas rotates, enabling side-to-side turning ('no')."
    )
    distractors = [
        (
            "The atlas is fused rigidly to the sternum; the axis is a ball-and-socket joint that swings the throat downwards."
        ),
        (
            "The atlas has 12 floating ribs attached; the axis holds the auditory ear ossicles."
        ),
        (
            "Both vertebrae are identical square blocks that forbid any head movement to safeguard the windpipe."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_12",
        "archetype": "12_cervical_vertebrae_atlas_axis_head_rotation",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "12_cervical_vertebrae_atlas_axis_head_rotation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "atlas_vs_axis_specialization_inversion",
            "cervical_count_misconception",
        ],
        "hints": [
            "Atlas holds the globe (skull) and nods up-down.",
            "Axis acts as an axle/pivot with its odontoid peg (dens) for rotational turning.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify cervical region at pin {pin_letter} (7 vertebrae).\n"
            "Step 2: Contrast C1 (atlas ring for nodding) with C2 (axis odontoid peg for rotation).\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify cervical region.",
            "Step 2: Distinguish atlas (nodding) and axis (rotation).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_13_thoracic_lumbar_sacral_vertebrae_curvature_shock_absorption(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, "lumbar_vertebrae", "13_thoracic_lumbar_sacral_vertebrae_curvature_shock_absorption"
    )
    prompt = (
        f"In the skeletal plate, callout pin **{pin_letter}** marks the **lumbar vertebrae** of the vertebral column. "
        "The human vertebral column exhibits a characteristic double S-shaped curvature. "
        "Why is this curvature, coupled with the progressive enlargement of vertebrae from cervical to lumbar, of critical biomechanical importance in humans?"
    )
    correct = (
        "The S-shaped curvature provides dynamic spring-like flexibility to absorb axial shock during upright bipedal walking, running, and jumping; "
        "while the progressively larger vertebral bodies (especially the lumbar vertebrae L1–L5) support the cumulative weight of the upper body."
    )
    distractors = [
        (
            "The S-shape is a congenital defect caused by poor posture; straight rod-like spines are biomechanically stronger."
        ),
        (
            "Lumbar vertebrae are the smallest in the spine so they can fit inside the heart chamber."
        ),
        (
            "The curvature exists purely to compress the spinal cord so nerves fire faster during digestion."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_13",
        "archetype": "13_thoracic_lumbar_sacral_vertebrae_curvature_shock_absorption",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "13_thoracic_lumbar_sacral_vertebrae_curvature_shock_absorption",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "spinal_curvature_biomechanical_role_error",
            "vertebral_size_gradient_misunderstanding",
        ],
        "hints": [
            "Pin indicates the massive lumbar vertebrae of the lower back.",
            "An S-shaped column behaves like a resilient spring, dissipating vertical impact forces.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify lumbar spine at pin {pin_letter}.\n"
            "Step 2: Relate large lumbar bodies to bearing cumulative gravitational load.\n"
            "Step 3: Relate S-curve to shock absorption and upright balance.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify lumbar region.",
            "Step 2: Explain role of S-shaped curvature and body size gradient.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_14_intervertebral_fibrocartilage_discs_structure_function(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_intervertebral_disc_svg(seed)
    prompt = (
        "Examine the accompanying anatomical diagram illustrating two adjacent vertebral bodies separated by an intervertebral disc. "
        "What is the histological composition of an intervertebral disc, and what happens when this disc undergoes biomechanical failure (herniation)?"
    )
    correct = (
        "Each disc consists of an outer tough fibrous ring (annulus fibrosus) composed of fibrocartilage surrounding a central gelatinous core (nucleus pulposus); "
        "disc herniation occurs when the nucleus pulposus ruptures through the annulus fibrosus, painfully impinging upon adjacent spinal nerves."
    )
    distractors = [
        (
            "Discs are made of liquid fat without collagen; failure causes the spine to bend backwards by 180 degrees permanently."
        ),
        (
            "Discs are hollow bone boxes filled with marrow; herniation causes them to dissolve into calcium saliva."
        ),
        (
            "Discs consist of pure elastic skin; failure causes the vertebral bodies to fuse into a single giant rib."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_14",
        "archetype": "14_intervertebral_fibrocartilage_discs_structure_function",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "14_intervertebral_fibrocartilage_discs_structure_function",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "intervertebral_disc_anatomy_error",
            "disc_herniation_etiology_confusion",
        ],
        "hints": [
            "Notice the outer fibrous ring (annulus fibrosus) and the soft central shock absorber (nucleus pulposus).",
            "When the ring tears under heavy axial loading, the core herniates and compresses passing spinal nerve roots.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify two key components of intervertebral disc: annulus fibrosus (fibrocartilage) and nucleus pulposus.\n"
            "Step 2: Deduce that herniation compresses spinal nerves traversing intervertebral foramina.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify disc histology (annulus fibrosus and nucleus pulposus).",
            "Step 2: Relate structural failure to spinal nerve compression.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_15_thoracic_cage_sternum_true_false_floating_ribs(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, "ribs", "15_thoracic_cage_sternum_true_false_floating_ribs"
    )
    rib_class = r.choice(
        [
            ("true ribs (pairs 1–7)", "connect directly to the sternum via individual costal cartilages"),
            ("false ribs (pairs 8–10)", "attach anteriorly via shared costal cartilage of rib 7"),
            ("floating ribs (pairs 11–12)", "have no anterior cartilaginous connection to the sternum"),
        ]
    )
    prompt = (
        f"In the skeletal plate, callout pin **{pin_letter}** identifies the **ribs** of the thoracic cage. "
        "The adult human rib cage consists of 12 pairs of ribs (24 ribs total) articulating posteriorly with the 12 thoracic vertebrae. "
        f"Which statement correctly classifies the **{rib_class[0]}**?"
    )
    correct = f"The {rib_class[0]} are distinguished because they {rib_class[1]}."
    distractors = [
        f"The {rib_class[0]} are distinguished because they articulate directly with the skull cranium.",
        f"The {rib_class[0]} are distinguished because they lack bone tissue and consist of pure lipid.",
        f"The {rib_class[0]} are distinguished because they connect only to the femur in the pelvic girdle.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_15",
        "archetype": "15_thoracic_cage_sternum_true_false_floating_ribs",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "15_thoracic_cage_sternum_true_false_floating_ribs",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "rib_classification_pairs_error",
            "floating_ribs_misunderstanding",
        ],
        "hints": [
            "True ribs = 1 to 7 (direct sternal costal connection).",
            "False ribs = 8 to 10 (indirect shared costal connection).",
            "Floating ribs = 11 and 12 (unattached anteriorly).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify rib cage indicated by pin {pin_letter}.\n"
            f"Step 2: Recall definition of {rib_class[0]}: they {rib_class[1]}.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Recognize rib classification.",
            "Step 2: Apply specific anterior attachment criterion.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_16_pectoral_girdle_clavicle_and_scapula_mobility(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    bone_target = r.choice(["clavicle", "scapula"])
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, bone_target, "16_pectoral_girdle_clavicle_and_scapula_mobility"
    )
    prompt = (
        f"In the skeletal plate, callout pin **{pin_letter}** marks the **{target_data.get('name', 'Pectoral Girdle Component')}**. "
        "The pectoral girdle is formed by the clavicles and scapulae. "
        "What is the functional design of the pectoral girdle in humans that distinguishes it sharply from the pelvic girdle?"
    )
    correct = (
        "The pectoral girdle is attached to the axial skeleton primarily by muscles and a single small sternoclavicular joint; "
        "this loose muscular suspension sacrifices bony stability to confer maximum freedom of movement and rotational mobility to the arms."
    )
    distractors = [
        (
            "The pectoral girdle is fused solidly into a rigid massive bone ring that prevents any arm movement to protect the lungs."
        ),
        (
            "The pectoral girdle bears the full body weight during standing and walking, possessing deep locked sockets."
        ),
        (
            "The pectoral girdle contains marrow that filters urine directly into the humeral canal."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_16",
        "archetype": "16_pectoral_girdle_clavicle_and_scapula_mobility",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "16_pectoral_girdle_clavicle_and_scapula_mobility",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "pectoral_vs_pelvic_girdle_contrast_error",
            "shoulder_mobility_biomechanics_confusion",
        ],
        "hints": [
            "The shoulder joint emphasizes multi-directional mobility over rigid weight bearing.",
            "Only the collarbone (clavicle) makes a bony contact with the axial skeleton (sternum).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify bone marked by pin {pin_letter} ({bone_target}).\n"
            "Step 2: Contrast shallow glenoid fossa and muscular suspension of pectoral girdle with massive fused pelvic girdle.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify pectoral girdle bone.",
            "Step 2: Explain mobility versus stability trade-off.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_17_upper_limb_bones_humerus_radius_ulna_hand(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    target_bone = r.choice(["humerus", "radius", "ulna"])
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, target_bone, "17_upper_limb_bones_humerus_radius_ulna_hand"
    )
    prompt = (
        f"In the skeletal diagram, callout pin **{pin_letter}** identifies the **{target_data.get('name', 'Forearm Bone')}**. "
        "Which anatomical relationship correctly identifies the bones of the human forearm and their alignment?"
    )
    correct = (
        "The **radius** lies on the lateral (thumb) side of the forearm, while the **ulna** lies on the medial (little finger) side; "
        "the head of the humerus articulates proximally with the glenoid cavity of the scapula, and distally with the radius and ulna at the elbow hinge."
    )
    distractors = [
        (
            "The radius lies on the medial (little finger) side; the ulna lies on the thumb side and forms the shoulder joint."
        ),
        (
            "The humerus is located in the calf of the leg, while the radius and ulna articulate with the ankle tarsals."
        ),
        (
            "The forearm consists of a single fused bone that connects directly to the ribs."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_17",
        "archetype": "17_upper_limb_bones_humerus_radius_ulna_hand",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "17_upper_limb_bones_humerus_radius_ulna_hand",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "radius_ulna_orientation_inversion",
            "upper_limb_articulation_error",
        ],
        "hints": [
            "Radius = Radiates with the thumb (lateral).",
            "Ulna = Under/inner line to the pinky finger (medial).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Check pin {pin_letter} pointing to upper limb ({target_bone}).\n"
            "Step 2: Verify orientation: radius is lateral (thumb side), ulna is medial (little finger side).\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Locate targeted upper limb bone.",
            "Step 2: Confirm lateral/medial positioning of radius and ulna.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_18_pelvic_girdle_ilium_ischium_pubis_acetabulum(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, "pelvic_girdle", "18_pelvic_girdle_ilium_ischium_pubis_acetabulum"
    )
    prompt = (
        f"In the skeletal diagram, callout pin **{pin_letter}** identifies the **pelvic girdle**. "
        "The pelvic girdle consists of two large hip bones (innominate bones) that join anteriorly at the pubic symphysis and articulate posteriorly with the sacrum. "
        "Which trio of embryologically distinct bones fuse to form each adult hip bone, and what crucial socket do they jointly create?"
    )
    correct = (
        "Each hip bone is formed by the fusion of the **ilium**, **ischium**, and **pubis**; "
        "all three contribute to the formation of the **acetabulum**, a deep cup-shaped socket that receives the spherical head of the femur to form the hip joint."
    )
    distractors = [
        (
            "Formed by the fusion of the clavicle, scapula, and sternum; creating the glenoid fossa for the humerus."
        ),
        (
            "Formed by the fusion of the femur, patella, and tibia; creating the knee joint cavity."
        ),
        (
            "Formed by the fusion of the atlas, axis, and sacrum; creating the foramen magnum."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_18",
        "archetype": "18_pelvic_girdle_ilium_ischium_pubis_acetabulum",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "18_pelvic_girdle_ilium_ischium_pubis_acetabulum",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "pelvic_bone_fusion_trio_error",
            "acetabulum_vs_glenoid_cavity_confusion",
        ],
        "hints": [
            "Think of the hip: upper blade (ilium), sitting bone (ischium), front joint (pubis).",
            "The deep hip socket receiving the thigh bone head is the acetabulum.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Pin {pin_letter} identifies pelvic girdle.\n"
            "Step 2: Recall that each os coxae fuses from ilium, ischium, and pubis.\n"
            "Step 3: Identify deep socket as acetabulum for femur head.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify pelvic girdle.",
            "Step 2: Name three fused bones (ilium, ischium, pubis).",
            "Step 3: Name resulting deep socket (acetabulum).",
            f"Step 4: Choose {correct}.",
        ],
    }


def builder_19_pelvic_dimorphism_male_vs_female_childbirth_adaptation(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, "pelvic_girdle", "19_pelvic_dimorphism_male_vs_female_childbirth_adaptation"
    )
    prompt = (
        f"In the skeletal diagram, callout pin **{pin_letter}** identifies the **pelvic girdle**. "
        "The human pelvis exhibits pronounced sexual dimorphism related to reproductive biology. "
        "Which anatomical differences characterize the adult female pelvis in contrast to the male pelvis, and what evolutionary advantage do they confer?"
    )
    correct = (
        "The female pelvis is wider, shallower, and lighter, possessing a broader pubic arch (greater than 90°) and a larger, more oval pelvic cavity; "
        "this adaptation facilitates gestation and the safe passage of the fetus's cranium during childbirth."
    )
    distractors = [
        (
            "The female pelvis is taller, heavier, and narrower with a sharp pubic arch under 50° to prevent walking."
        ),
        (
            "The male pelvis has a wide birth canal because males produce eggs during winter months."
        ),
        (
            "There are no anatomical differences between male and female pelvises in humans."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_19",
        "archetype": "19_pelvic_dimorphism_male_vs_female_childbirth_adaptation",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "19_pelvic_dimorphism_male_vs_female_childbirth_adaptation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "pelvic_sexual_dimorphism_inversion",
            "pubic_arch_angle_misconception",
        ],
        "hints": [
            "Female pelvic adaptations accommodate the enlarged infant skull during parturition.",
            "Look for: wider, shallower, broader pubic arch (>90 degrees), more spacious pelvic inlet.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify evolutionary requirement for human cephalopelvic birth.\n"
            "Step 2: Contrast female pelvis (wider, lighter, broader arch >90°) with male pelvis (heart-shaped inlet, narrow arch <90°).\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify functional requirement of parturition.",
            "Step 2: Contrast morphological dimorphism traits.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_20_lower_limb_bones_femur_patella_tibia_fibula(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    leg_bone = r.choice(["femur", "patella", "tibia", "fibula"])
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, leg_bone, "20_lower_limb_bones_femur_patella_tibia_fibula"
    )
    prompt = (
        f"On the skeletal plate, locator **{pin_letter}** highlights the **{target_data.get('name', 'Lower Extremity Segment')}**. "
        "Which summary accurately categorizes the functional specializations across these lower appendage bones?"
    )
    correct = (
        "The femoral column withstands high compressive forces; the patellar kneecap protects the anterior joint axis; "
        "the robust medial tibia sustains upright body weight during stance phase; while the delicate lateral fibular shaft serves as an origin site for extrinsic pedal muscles"
    )
    distractors = [
        "The fibula bears 95% of vertical torso load while the medial tibia remains flexible non-weight-bearing cartilage",
        "The patella is positioned inside the glenohumeral shoulder girdle",
        "The femoral rod is the shortest bone in the human body, smaller than middle ear ossicles",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_20",
        "archetype": "20_lower_limb_bones_femur_patella_tibia_fibula",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "20_lower_limb_bones_femur_patella_tibia_fibula",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "tibia_vs_fibula_weight_bearing_confusion",
            "patella_classification_error",
        ],
        "hints": [
            "Tibia = Tough/Thick shin bone bearing weight (medial).",
            "Fibula = Fine/Flank bone on the outer lateral side.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Check pin {pin_letter} pointing to {leg_bone}.\n"
            "Step 2: Confirm tibia is the primary weight-bearing lower leg bone, fibula is lateral for muscle anchor.\n"
            "Step 3: Confirm femur is longest/strongest and patella is sesamoid kneecap.\n"
            f"Step 4: Choose {correct}."
        ),
        "solution_steps": [
            "Step 1: Locate lower limb bone.",
            "Step 2: Compare tibia (weight-bearing) and fibula (non-weight-bearing).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_21_foot_skeleton_tarsals_calcaneum_metatarsals_arch(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    target_part = r.choice(["tarsals", "metatarsals", "phalanges_foot"])
    diag_spec, pin_letter, target_data = _build_skeleton_curated_diagram_spec(
        seed, target_part, "21_foot_skeleton_tarsals_calcaneum_metatarsals_arch"
    )
    prompt = (
        f"Refer to callout marker **{pin_letter}** marking the distal pedal region on the skeletal plate. "
        "How do the structural arrangement of tarsal elements and plantar arches contribute to upright bipedal kinetics?"
    )
    correct = (
        "The seven posterior tarsal units form a shock-dispersing vault; the talus receives tibial forces at the talocrural junction, "
        "while the posterior calcaneus provides a lever arm receiving the triceps surae tendon, collaborating with curved plantar vaults to store elastic energy during stride"
    )
    distractors = [
        "Fifty tarsal units form a rigid non-yielding flat plate without plantar elasticity",
        "The calcaneus resides in the wrist flexor sheath and anchors the biceps brachii tendon",
        "The pedal digits lack metatarsal supports altogether and articulate directly with the proximal femoral condyle head joint",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_21",
        "archetype": "21_foot_skeleton_tarsals_calcaneum_metatarsals_arch",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "21_foot_skeleton_tarsals_calcaneum_metatarsals_arch",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": diag_spec,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "talus_vs_calcaneum_function_confusion",
            "foot_arch_shock_absorption_error",
        ],
        "hints": [
            "Pin marks the distal foot bones.",
            "Talus connects to tibia (shin). Calcaneum forms the heel.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Check pin {pin_letter} pointing to foot bones ({target_part}).\n"
            "Step 2: Identify 7 tarsals: talus (ankle joint) and calcaneum (heel, Achilles insertion).\n"
            "Step 3: Relate foot arches to bipedal shock absorption.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify foot osteology.",
            "Step 2: Contrast talus and calcaneum functions.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_22_long_bone_macro_anatomy_epiphysis_diaphysis_periosteum(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_long_bone_macro_svg(seed)
    prompt = (
        "Examine the accompanying longitudinal section of a human long bone. "
        "Which anatomical statement accurately identifies the internal structures of the epiphysis, diaphysis, and periosteum?"
    )
    correct = (
        "The **epiphysis** (expanded bone end) consists internally of spongy (cancellous) bone with honeycomb trabeculae containing red bone marrow, capped by articular cartilage; "
        "the **diaphysis** (cylindrical shaft) consists of dense compact bone surrounding a medullary cavity filled with yellow fatty marrow, enveloped externally by a vascular, osteogenic **periosteum**."
    )
    distractors = [
        (
            "The epiphysis is a hollow central shaft filled with yellow fat; the diaphysis contains spongy trabecular bone with zero outer compact cortical bone."
        ),
        (
            "The periosteum is an internal digestive organ located inside the brain ventricles."
        ),
        (
            "Long bones have identical internal structure throughout with no distinction between shaft and ends."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_22",
        "archetype": "22_long_bone_macro_anatomy_epiphysis_diaphysis_periosteum",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "22_long_bone_macro_anatomy_epiphysis_diaphysis_periosteum",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "epiphysis_vs_diaphysis_inversion",
            "spongy_compact_bone_distribution_error",
        ],
        "hints": [
            "Epiphysis = expanded heads (spongy bone + red marrow).",
            "Diaphysis = shaft (compact bone + central yellow marrow cavity).",
            "Periosteum = dense fibrous vascular membrane covering the outer shaft.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Epiphysis = ends with spongy bone trabeculae and hemopoietic red marrow.\n"
            "Step 2: Diaphysis = cylindrical shaft with thick compact bone and yellow marrow canal.\n"
            "Step 3: Periosteum = outer osteogenic sheath for growth, repair, and tendon attachment.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify epiphysis and diaphysis on longitudinal diagram.",
            "Step 2: Match tissue types (spongy vs compact bone).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_23_bone_histology_haversian_systems_osteocytes_lamellae(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_haversian_system_svg(seed)
    prompt = (
        "Examine the microscopic cross-section diagram of compact bone tissue showing an osteon (Haversian system). "
        "What are the structural components of a Haversian system, and how do mature bone cells (osteocytes) receive metabolic nourishment?"
    )
    correct = (
        "A central **Haversian canal** carries a neurovascular bundle (blood capillaries, venule, nerve, lymph duct) surrounded by concentric mineralized **lamellae**; "
        "osteocytes reside inside fluid-filled **lacunae** and exchange gases and nutrients via microscopic cytoplasmic channels called **canaliculi**."
    )
    distractors = [
        (
            "Haversian canals are solid calcium rods with no blood vessels; osteocytes survive solely on oxygen absorbed through the skin."
        ),
        (
            "Osteocytes swim freely in gastric acid pools without any canaliculi or lacunar chambers."
        ),
        (
            "The concentric lamellae are muscle fibres that contract to squeeze red marrow into the kidneys."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_23",
        "archetype": "23_bone_histology_haversian_systems_osteocytes_lamellae",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "23_bone_histology_haversian_systems_osteocytes_lamellae",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "haversian_system_components_error",
            "osteocyte_canalicular_exchange_misconception",
        ],
        "hints": [
            "Central canal contains artery, vein, lymph duct, nerve.",
            "Canaliculi connect osteocytes in lacunae to the central blood supply.",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify osteon architecture: central Haversian canal transmitting vessels and nerves.\n"
            "Step 2: Recognize concentric lamellae layers with osteocytes sequestered in lacunae.\n"
            "Step 3: Trace nutrient diffusion along cytoplasmic extensions through canaliculi.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify Haversian canal contents.",
            "Step 2: Describe role of lamellae and lacunae.",
            "Step 3: State function of canaliculi in cellular nourishment.",
            f"Step 4: Select {correct}.",
        ],
    }


def builder_24_cartilage_histology_hyaline_elastic_fibrocartilage(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_cartilage_types_svg(seed)
    cartilage_class = r.choice(
        [
            ("Hyaline cartilage", "articular surfaces of joints, tracheal C-rings, larynx, costal cartilages", "glassy, bluish-white matrix with few visible fibres reducing friction"),
            ("Fibrocartilage", "intervertebral discs, pubic symphysis, knee menisci", "dense bundles of thick white collagen fibres engineered for high tensile strength and shock absorption"),
            ("Elastic cartilage", "external ear pinna and epiglottis", "dense network of branching yellow elastic fibres providing flexible structural recoil"),
        ]
    )
    prompt = (
        "Examine the histological comparison of the three primary types of mammalian cartilage. "
        f"Which statement correctly identifies the anatomical location and mechanical specialization of **{cartilage_class[0]}**?"
    )
    correct = (
        f"**{cartilage_class[0]}** is found in the {cartilage_class[1]}; its matrix is characterized by {cartilage_class[2]}."
    )
    distractors = [
        f"**{cartilage_class[0]}** is found exclusively in tooth enamel; its matrix is composed of pure hydrochloric acid crystals.",
        f"**{cartilage_class[0]}** is found only in the fingernails; it contains blood vessels that pump air into the skin.",
        f"**{cartilage_class[0]}** is non-living mineral dust that dissolves immediately upon exposure to body temperature.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_24",
        "archetype": "24_cartilage_histology_hyaline_elastic_fibrocartilage",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "24_cartilage_histology_hyaline_elastic_fibrocartilage",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "cartilage_classification_error",
            "avascular_cartilage_matrix_confusion",
        ],
        "hints": [
            "Hyaline = glassy, smooth (joint surfaces, trachea).",
            "Fibrocartilage = tough, collagen-rich (intervertebral discs).",
            "Elastic = flexible recoil (pinna of ear, epiglottis).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Match {cartilage_class[0]} to its anatomical site ({cartilage_class[1]}).\n"
            f"Step 2: Recall matrix characteristics: {cartilage_class[2]}.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify cartilage category.",
            "Step 2: Match to anatomical location and matrix composition.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_25_dense_connective_tissues_tendons_vs_ligaments(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_tendon_ligament_svg(seed)
    prompt = (
        "Examine the accompanying diagram contrasting tendons and ligaments. "
        "Which statement provides an accurate histological and functional comparison between tendons and ligaments?"
    )
    correct = (
        "**Tendons** attach muscle to bone, composed of tightly packed, inelastic parallel white collagen fibres engineered to efficiently transfer muscular contraction into skeletal movement; "
        "whereas **ligaments** connect bone to bone, composed of collagen intertwined with elastic yellow elastin fibres to allow joint flexibility while preventing joint dislocation."
    )
    distractors = [
        (
            "Tendons connect bone to bone and are highly elastic; ligaments connect skeletal muscle to bone and are completely rigid, brittle, and mineralised."
        ),
        (
            "Tendons are made of epithelial skin tissue that secrets sweat; ligaments are nerve bundles that transmit electric shocks."
        ),
        (
            "Both tendons and ligaments are non-living calcium wires that dissolve when muscles contract."
        ),
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_supp_anim_{seed}_25",
        "archetype": "25_dense_connective_tissues_tendons_vs_ligaments",
        "topic": "support systems in animals",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "25_dense_connective_tissues_tendons_vs_ligaments",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "tendon_vs_ligament_inversion",
            "collagen_vs_elastin_elasticity_confusion",
        ],
        "hints": [
            "Tendon = Muscle to bone (inelastic force transmission, white parallel collagen).",
            "Ligament = Bone to bone (joint stability, yellow elastic fibres for controlled give).",
            "Distinguish axial vs appendicular skeleton, bone vs cartilage, and antagonistic muscle pairs to eliminate incorrect choices.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Tendon attaches muscle to bone; parallel collagen converts contractile force into skeletal motion.\n"
            "Step 2: Ligament attaches bone to bone; collagen + elastin stabilizes joints against dislocation while permitting motion.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Contrast connection endpoints (muscle-bone vs bone-bone).",
            "Step 2: Contrast fibre composition (inelastic parallel collagen vs elastic elastin mix).",
            f"Step 3: Select {correct}.",
        ],
    }


BUILDERS_01_25: Dict[str, Any] = {
    "01_skeletal_types_hydrostatic_exo_endo_comparison": builder_01_skeletal_types_hydrostatic_exo_endo_comparison,
    "02_hydrostatic_skeleton_hydrodynamics_and_locomotion": builder_02_hydrostatic_skeleton_hydrodynamics_and_locomotion,
    "03_exoskeleton_chitinous_protection_moulting_constraints": builder_03_exoskeleton_chitinous_protection_moulting_constraints,
    "04_endoskeleton_vertebrate_growth_and_calcification": builder_04_endoskeleton_vertebrate_growth_and_calcification,
    "05_terrestrial_transition_buoyancy_loss_and_limb_support": builder_05_terrestrial_transition_buoyancy_loss_and_limb_support,
    "06_functions_of_human_skeleton_systemic_overview": builder_06_functions_of_human_skeleton_systemic_overview,
    "07_hemopoiesis_and_calcium_phosphate_mineral_reservoir": builder_07_hemopoiesis_and_calcium_phosphate_mineral_reservoir,
    "08_axial_vs_appendicular_skeleton_classification": builder_08_axial_vs_appendicular_skeleton_classification,
    "09_skull_cranial_bones_and_sutures_protection": builder_09_skull_cranial_bones_and_sutures_protection,
    "10_foramen_magnum_and_occipital_condyles_articulation": builder_10_foramen_magnum_and_occipital_condyles_articulation,
    "11_facial_bones_mandible_mastication_and_dental_formula": builder_11_facial_bones_mandible_mastication_and_dental_formula,
    "12_cervical_vertebrae_atlas_axis_head_rotation": builder_12_cervical_vertebrae_atlas_axis_head_rotation,
    "13_thoracic_lumbar_sacral_vertebrae_curvature_shock_absorption": builder_13_thoracic_lumbar_sacral_vertebrae_curvature_shock_absorption,
    "14_intervertebral_fibrocartilage_discs_structure_function": builder_14_intervertebral_fibrocartilage_discs_structure_function,
    "15_thoracic_cage_sternum_true_false_floating_ribs": builder_15_thoracic_cage_sternum_true_false_floating_ribs,
    "16_pectoral_girdle_clavicle_and_scapula_mobility": builder_16_pectoral_girdle_clavicle_and_scapula_mobility,
    "17_upper_limb_bones_humerus_radius_ulna_hand": builder_17_upper_limb_bones_humerus_radius_ulna_hand,
    "18_pelvic_girdle_ilium_ischium_pubis_acetabulum": builder_18_pelvic_girdle_ilium_ischium_pubis_acetabulum,
    "19_pelvic_dimorphism_male_vs_female_childbirth_adaptation": builder_19_pelvic_dimorphism_male_vs_female_childbirth_adaptation,
    "20_lower_limb_bones_femur_patella_tibia_fibula": builder_20_lower_limb_bones_femur_patella_tibia_fibula,
    "21_foot_skeleton_tarsals_calcaneum_metatarsals_arch": builder_21_foot_skeleton_tarsals_calcaneum_metatarsals_arch,
    "22_long_bone_macro_anatomy_epiphysis_diaphysis_periosteum": builder_22_long_bone_macro_anatomy_epiphysis_diaphysis_periosteum,
    "23_bone_histology_haversian_systems_osteocytes_lamellae": builder_23_bone_histology_haversian_systems_osteocytes_lamellae,
    "24_cartilage_histology_hyaline_elastic_fibrocartilage": builder_24_cartilage_histology_hyaline_elastic_fibrocartilage,
    "25_dense_connective_tissues_tendons_vs_ligaments": builder_25_dense_connective_tissues_tendons_vs_ligaments,
}

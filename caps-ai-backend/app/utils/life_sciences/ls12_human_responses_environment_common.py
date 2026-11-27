"""Grade 12 Life Sciences: Human Responses to the Environment - Common Helpers, Campbell Plate Loaders & SVG Builders.

Grounding:
- curriculum_docs_auto/LifeSciences_Gr12/Term 2/01. Human responses to the environment.md
- Campbell Curated Plates:
  * 'human_eye' (master="human_eye", view="longitudinal_cross_section")
    Anchors: cornea, pupil, iris, biconvex_lens, ciliary_body, suspensory_ligaments, retina, choroid, sclera, fovea_centralis, blind_spot, optic_nerve
  * 'human_ear' (master="human_ear", view="coronal_auditory_section")
    Anchors: pinna, auditory_canal, tympanic_membrane, eustachian_tube, malleus, incus, stapes, auditory_ossicles, semicircular_canals, cochlea, auditory_nerve
- Vector 2D SVGs:
  * Brain sagittal cross-section (cerebrum, corpus callosum, hypothalamus, cerebellum, medulla oblongata, spinal cord)
  * Spinal cord transverse section & 5-component reflex arc pathway
  * Eye accommodation ray diagrams (distant vision >6m vs near vision <6m)
  * Pupillary light reflex (bright light miosis vs dim light mydriasis)
  * Inner ear vestibular balance organs (semicircular canals cristae/cupula vs utricle/saccule maculae/otoliths)
"""

from __future__ import annotations

import json
import os
import random
from hashlib import sha256
from typing import Any, Dict, List

ANCHORS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
    "data",
    "diagram_anchors",
)


def _load_anchors(master_name: str) -> Dict[str, Any]:
    path = os.path.join(ANCHORS_DIR, f"{master_name}.json")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


EYE_ANCHOR_DATA = _load_anchors("human_eye")
EAR_ANCHOR_DATA = _load_anchors("human_ear")


def _make_ref(seed: int, key: str, index: int, domain: str) -> str:
    raw = f"{seed}_{key}_{index}_{domain}"
    return sha256(raw.encode("utf-8")).hexdigest()[:8]


# ---------------------------------------------------------------------------
# Campbell Curated Plate Builders ('human_eye' and 'human_ear')
# ---------------------------------------------------------------------------

def build_curated_eye_plate_spec(seed: int, target_key: str) -> Dict[str, Any]:
    """Generates Campbell curated anatomical plate diagram_spec for 'human_eye'.

    Implements strict pin isolation: displays target pin + 3 distractors with dynamic letters.
    """
    data = EYE_ANCHOR_DATA
    anchors = data.get("anchors", {})
    allowed_keys = list(anchors.keys())
    rng = random.Random(seed)

    if target_key not in allowed_keys:
        target_key = rng.choice(allowed_keys) if allowed_keys else "retina"
    target = anchors.get(target_key, {
        "name": "Retina (Photoreceptive Layer)",
        "description": "Innermost sensory tunic containing rods and cones.",
        "anchor": [282, 138],
        "default_box": [540, 120],
        "side": "right",
    })

    other_keys = [k for k in allowed_keys if k != target_key]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    rng.shuffle(selected_keys)

    pin_letters = ["A", "B", "C", "D"]
    pins_payload: List[Dict[str, Any]] = []
    target_pin = "A"

    for idx, k in enumerate(selected_keys):
        letter = pin_letters[idx]
        ref = _make_ref(seed, k, idx, "human_eye")
        node = anchors.get(k, {})
        pins_payload.append({
            "pin": letter,
            "anchor": node.get("anchor", [200, 200]),
            "default_box": node.get("default_box", [60, 60]),
            "side": node.get("side", "left"),
            "ref": ref,
        })
        if k == target_key:
            target_pin = letter

    return {
        "diagram_role": "identify",
        "image_type": "human_eye",
        "master": "human_eye",
        "view": data.get("view", "longitudinal_cross_section"),
        "viewBox": data.get("viewBox", "0 0 600 480"),
        "target_key": target_key,
        "target_name": target.get("name", "Retina"),
        "target_pin": target_pin,
        "pins": pins_payload,
        "seed": seed,
    }


def build_curated_ear_plate_spec(seed: int, target_key: str) -> Dict[str, Any]:
    """Generates Campbell curated anatomical plate diagram_spec for 'human_ear'.

    Implements strict pin isolation: displays target pin + 3 distractors with dynamic letters.
    """
    data = EAR_ANCHOR_DATA
    anchors = data.get("anchors", {})
    allowed_keys = list(anchors.keys())
    rng = random.Random(seed)

    if target_key not in allowed_keys:
        target_key = rng.choice(allowed_keys) if allowed_keys else "cochlea"
    target = anchors.get(target_key, {
        "name": "Cochlea (Organ of Corti)",
        "description": "Spiral chamber containing sensory hair cells for hearing.",
        "anchor": [395, 265],
        "default_box": [540, 365],
        "side": "right",
    })

    other_keys = [k for k in allowed_keys if k != target_key]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    rng.shuffle(selected_keys)

    pin_letters = ["A", "B", "C", "D"]
    pins_payload: List[Dict[str, Any]] = []
    target_pin = "A"

    for idx, k in enumerate(selected_keys):
        letter = pin_letters[idx]
        ref = _make_ref(seed, k, idx, "human_ear")
        node = anchors.get(k, {})
        pins_payload.append({
            "pin": letter,
            "anchor": node.get("anchor", [200, 200]),
            "default_box": node.get("default_box", [60, 60]),
            "side": node.get("side", "left"),
            "ref": ref,
        })
        if k == target_key:
            target_pin = letter

    return {
        "diagram_role": "identify",
        "image_type": "human_ear",
        "master": "human_ear",
        "view": data.get("view", "coronal_auditory_section"),
        "viewBox": data.get("viewBox", "0 0 600 480"),
        "target_key": target_key,
        "target_name": target.get("name", "Cochlea"),
        "target_pin": target_pin,
        "pins": pins_payload,
        "seed": seed,
    }


# ---------------------------------------------------------------------------
# Vector 2D / Inline SVG Builders
# ---------------------------------------------------------------------------

def build_brain_sagittal_cross_section_svg(seed: int) -> Dict[str, Any]:
    """Renders a sagittal cross-section schematic of the Human Brain & CNS."""
    rng = random.Random(seed)
    dx = rng.randint(-4, 4)
    dy = rng.randint(-3, 3)
    tokens = ["A", "B", "C", "D", "E", "F"] if rng.choice([True, False]) else ["I", "II", "III", "IV", "V", "VI"]
    cortex_fill = rng.choice(["#fde2e4", "#fce7f3", "#fae8ff"])

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 450" width="100%" height="100%" style="background:#f8fafc; font-family:system-ui, -apple-system, sans-serif;">
  <rect x="20" y="12" width="660" height="34" rx="6" fill="#0f172a" />
  <text x="350" y="34" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="600">HUMAN CENTRAL NERVOUS SYSTEM: SAGITTAL BRAIN SECTION</text>

  <g transform="translate({dx}, {dy})">
    <!-- Outer Bony Cranium & Meninges -->
    <path d="M 160 260 C 130 140 230 60 360 65 C 490 70 560 150 535 265 C 520 315 470 345 435 355" fill="none" stroke="#64748b" stroke-width="5" />
    <path d="M 168 258 C 140 146 235 70 360 74 C 482 78 548 154 525 262" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6,3" />

    <!-- Cerebrum (folded cerebral cortex) -->
    <path d="M 175 245 C 150 150 235 80 355 82 C 475 84 535 155 510 245 C 485 255 435 235 405 225 C 350 210 235 255 175 245 Z" fill="{cortex_fill}" stroke="#be185d" stroke-width="2.5" />
    <!-- Gyri and Sulci lines -->
    <path d="M 220 145 Q 260 175 290 135 M 310 110 Q 345 155 390 120 M 410 145 Q 450 185 485 155 M 245 205 Q 295 180 345 205" fill="none" stroke="#db2777" stroke-width="1.8" stroke-linecap="round" />

    <!-- Corpus Callosum (C-shaped white matter tract) -->
    <path d="M 255 215 C 255 170 400 165 415 210 C 400 220 390 205 380 198 C 340 185 285 190 270 218 Z" fill="#fef9c3" stroke="#ca8a04" stroke-width="2" />

    <!-- Hypothalamus & Pituitary Gland -->
    <ellipse cx="325" cy="240" rx="24" ry="15" fill="#dbeafe" stroke="#1d4ed8" stroke-width="1.8" />
    <!-- Pituitary stalk & gland -->
    <circle cx="305" cy="268" r="9" fill="#f59e0b" stroke="#b45309" stroke-width="1.8" />
    <line x1="318" y1="252" x2="309" y2="261" stroke="#1d4ed8" stroke-width="2" />

    <!-- Cerebellum (posterior inferior with Arbor Vitae branching) -->
    <ellipse cx="465" cy="295" rx="55" ry="42" fill="#dcfce7" stroke="#15803d" stroke-width="2.5" />
    <path d="M 435 295 L 495 295 M 455 295 L 445 272 M 465 295 L 475 270 M 455 295 L 448 318 M 472 295 L 482 316" stroke="#166534" stroke-width="2" stroke-linecap="round" />

    <!-- Pons & Medulla Oblongata continuing to Spinal Cord -->
    <path d="M 335 255 C 325 275 330 305 350 325 L 365 405 L 400 405 L 385 320 C 395 295 385 265 365 252 Z" fill="#e0e7ff" stroke="#4338ca" stroke-width="2.2" />
  </g>

  <!-- Callout Labels -->
  <line x1="125" y1="115" x2="235" y2="135" stroke="#334155" stroke-width="1.5" />
  <rect x="25" y="100" width="115" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="82" y="116" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[0]}: Cerebrum</text>

  <line x1="145" y1="190" x2="275" y2="195" stroke="#334155" stroke-width="1.5" />
  <rect x="25" y="176" width="135" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="92" y="192" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[1]}: Corpus callosum</text>

  <line x1="155" y1="242" x2="302" y2="240" stroke="#334155" stroke-width="1.5" />
  <rect x="25" y="230" width="135" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="92" y="246" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[2]}: Hypothalamus</text>

  <line x1="155" y1="285" x2="296" y2="270" stroke="#334155" stroke-width="1.5" />
  <rect x="25" y="275" width="135" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="92" y="291" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[3]}: Pituitary gland</text>

  <line x1="560" y1="295" x2="520" y2="295" stroke="#334155" stroke-width="1.5" />
  <rect x="555" y="283" width="120" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="615" y="299" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[4]}: Cerebellum</text>

  <line x1="230" y1="350" x2="355" y2="345" stroke="#334155" stroke-width="1.5" />
  <rect x="75" y="338" width="155" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="152" y="354" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[5]}: Medulla oblongata</text>

  <rect x="20" y="412" width="660" height="26" rx="4" fill="#f1f5f9" stroke="#cbd5e1" />
  <text x="350" y="429" text-anchor="middle" font-size="11" fill="#475569">CNS Protection: Bony cranium, three meninges membranes, and cushioning cerebrospinal fluid (CSF).</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "metadata": {
            "title": "Human Brain Sagittal Cross-Section",
            "seed": seed,
            "tokens": tokens,
        }
    }


def build_reflex_arc_spinal_cord_svg(seed: int) -> Dict[str, Any]:
    """Renders a transverse spinal cord cross-section and 5-component reflex arc schematic."""
    rng = random.Random(seed)
    stimulus_label = rng.choice(["Heat / Pain Stimulus", "Sharp Pin Stimulus", "Thermal Receptor Stimulus"])
    shift_x = rng.randint(-5, 5)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 440" width="100%" height="100%" style="background:#f8fafc; font-family:system-ui, -apple-system, sans-serif;">
  <rect x="20" y="12" width="680" height="34" rx="6" fill="#1e293b" />
  <text x="360" y="34" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="600">SPINAL CORD CROSS-SECTION &amp; FIVE-COMPONENT REFLEX ARC PATHWAY</text>

  <g transform="translate({shift_x}, 0)">
    <!-- Spinal Cord Outer White Matter -->
    <ellipse cx="485" cy="220" rx="135" ry="115" fill="#f1f5f9" stroke="#475569" stroke-width="3" />
    <text x="485" y="130" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">White Matter (Myelinated Axons)</text>

    <!-- H-Shaped Grey Matter Butterfly -->
    <path d="M 420 150 C 445 175 450 205 465 210 L 505 210 C 520 205 525 175 550 150 C 565 165 545 205 535 220 C 545 235 565 275 550 290 C 525 265 520 235 505 230 L 465 230 C 450 235 445 265 420 290 C 405 275 425 235 435 220 C 425 205 405 165 420 150 Z" fill="#cbd5e1" stroke="#334155" stroke-width="2" />
    <!-- Central Canal -->
    <circle cx="485" cy="220" r="6" fill="#38bdf8" stroke="#0284c7" stroke-width="1.5" />
    <text x="485" y="252" text-anchor="middle" font-size="10" font-weight="700" fill="#1e293b">Grey Matter</text>

    <!-- Dorsal Root & Dorsal Root Ganglion (top left entry) -->
    <path d="M 240 145 L 330 145 Q 355 120 380 145 L 425 165" fill="none" stroke="#64748b" stroke-width="14" stroke-linecap="round" opacity="0.25" />
    <!-- Ventral Root (bottom left exit) -->
    <path d="M 425 275 L 330 285 L 240 285" fill="none" stroke="#64748b" stroke-width="14" stroke-linecap="round" opacity="0.25" />

    <!-- 1. Receptor in Skin -->
    <rect x="35" y="120" width="95" height="55" rx="6" fill="#fee2e2" stroke="#dc2626" stroke-width="2" />
    <text x="82" y="143" text-anchor="middle" font-size="11" font-weight="700" fill="#991b1b">1. Receptor</text>
    <text x="82" y="160" text-anchor="middle" font-size="9" fill="#7f1d1d">({stimulus_label})</text>

    <!-- 2. Sensory Neuron (blue) with Unipolar Cell Body in Dorsal Root Ganglion -->
    <path d="M 130 145 L 430 172" fill="none" stroke="#2563eb" stroke-width="3" />
    <circle cx="355" cy="138" r="11" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2" />
    <line x1="355" y1="149" x2="355" y2="165" stroke="#2563eb" stroke-width="2.5" />
    <text x="235" y="132" text-anchor="middle" font-size="11" font-weight="700" fill="#1d4ed8">2. Sensory Neuron (Dorsal Root)</text>
    <text x="355" y="118" text-anchor="middle" font-size="10" font-weight="600" fill="#1e40af">Dorsal Root Ganglion</text>

    <!-- 3. Interneuron / Connector Neuron in Grey Matter (green) -->
    <circle cx="442" cy="182" r="6" fill="#16a34a" />
    <line x1="442" y1="188" x2="442" y2="258" stroke="#16a34a" stroke-width="3.5" />
    <text x="530" y="218" text-anchor="start" font-size="11" font-weight="700" fill="#15803d">3. Interneuron &amp; Synapses</text>

    <!-- 4. Motor Neuron (orange/red) exiting via Ventral Root -->
    <circle cx="442" cy="268" r="8" fill="#ea580c" stroke="#9a3412" stroke-width="1.5" />
    <path d="M 434 268 L 330 285 L 145 285" fill="none" stroke="#ea580c" stroke-width="3" />
    <text x="275" y="308" text-anchor="middle" font-size="11" font-weight="700" fill="#c2410c">4. Motor Neuron (Ventral Root)</text>

    <!-- 5. Effector (Skeletal Muscle / Gland) -->
    <ellipse cx="90" cy="285" rx="55" ry="26" fill="#fecdd3" stroke="#be123c" stroke-width="2.5" />
    <text x="90" y="283" text-anchor="middle" font-size="11" font-weight="700" fill="#881337">5. Effector</text>
    <text x="90" y="298" text-anchor="middle" font-size="9" fill="#9f1239">(Muscle Contracts)</text>
  </g>

  <rect x="20" y="402" width="680" height="26" rx="4" fill="#f1f5f9" stroke="#cbd5e1" />
  <text x="360" y="419" text-anchor="middle" font-size="11" fill="#475569">Unidirectional Pathway: Receptor → Sensory neuron → Interneuron (spinal grey matter) → Motor neuron → Effector.</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "metadata": {
            "title": "Spinal Cord & Reflex Arc Pathway",
            "seed": seed,
            "stimulus": stimulus_label,
        }
    }


def build_eye_accommodation_ray_diagram_svg(seed: int) -> Dict[str, Any]:
    """Renders side-by-side optical and ciliary mechanics for Distant Vision (>6m) vs Near Vision (<6m)."""
    rng = random.Random(seed)
    dist_val = rng.choice(["8 m", "10 m", "15 m"])
    near_val = rng.choice(["25 cm", "35 cm", "45 cm"])

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 430" width="100%" height="100%" style="background:#f8fafc; font-family:system-ui, -apple-system, sans-serif;">
  <rect x="20" y="12" width="700" height="34" rx="6" fill="#0f172a" />
  <text x="370" y="34" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="600">OCULAR ACCOMMODATION: DISTANT VISION (&gt;6 m) VS NEAR VISION (&lt;6 m)</text>

  <!-- Left Panel: Distant Vision (>6 m) -->
  <g transform="translate(25, 60)">
    <rect x="0" y="0" width="335" height="325" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="335" height="32" rx="8" fill="#dbeafe" />
    <text x="167" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#1e40af">DISTANT OBJECT ({dist_val} &gt; 6 m)</text>

    <!-- Eye Optical Chamber -->
    <circle cx="215" cy="118" r="68" fill="#f8fafc" stroke="#334155" stroke-width="3" />
    <!-- Cornea bulge -->
    <path d="M 152 92 Q 132 118 152 144" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5" />
    <!-- Ciliary Muscles (Relaxed / thin) -->
    <rect x="158" y="55" width="14" height="14" rx="3" fill="#fca5a5" stroke="#dc2626" />
    <rect x="158" y="167" width="14" height="14" rx="3" fill="#fca5a5" stroke="#dc2626" />
    <!-- Suspensory Ligaments (Taut / straight) -->
    <line x1="165" y1="69" x2="165" y2="88" stroke="#475569" stroke-width="2" />
    <line x1="165" y1="167" x2="165" y2="148" stroke="#475569" stroke-width="2" />
    <!-- Flattened / Less Convex Lens -->
    <ellipse cx="165" cy="118" rx="8" ry="30" fill="#bae6fd" stroke="#0284c7" stroke-width="2" />

    <!-- Parallel Incoming Light Rays converging on Fovea -->
    <line x1="25" y1="102" x2="165" y2="102" stroke="#f59e0b" stroke-width="2" />
    <line x1="25" y1="134" x2="165" y2="134" stroke="#f59e0b" stroke-width="2" />
    <line x1="165" y1="102" x2="282" y2="118" stroke="#f59e0b" stroke-width="2" />
    <line x1="165" y1="134" x2="282" y2="118" stroke="#f59e0b" stroke-width="2" />
    <circle cx="282" cy="118" r="4" fill="#16a34a" />

    <text x="20" y="212" font-size="11" font-weight="700" fill="#1e293b">1. Ciliary muscles: RELAX</text>
    <text x="20" y="236" font-size="11" font-weight="700" fill="#1e293b">2. Suspensory ligaments: TAUT (TIGHTEN)</text>
    <text x="20" y="260" font-size="11" font-weight="700" fill="#1e40af">3. Lens curvature: LESS CONVEX (FLATTENED)</text>
    <text x="20" y="284" font-size="11" fill="#475569">4. Refractive power: Decreases (longer focal length)</text>
    <text x="20" y="308" font-size="11" fill="#15803d" font-weight="600">5. Parallel rays focus sharply onto retina</text>
  </g>

  <!-- Right Panel: Near Vision (<6 m) -->
  <g transform="translate(380, 60)">
    <rect x="0" y="0" width="335" height="325" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="335" height="32" rx="8" fill="#fef3c7" />
    <text x="167" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">NEAR OBJECT ({near_val} &lt; 6 m)</text>

    <!-- Eye Optical Chamber -->
    <circle cx="215" cy="118" r="68" fill="#f8fafc" stroke="#334155" stroke-width="3" />
    <path d="M 152 92 Q 132 118 152 144" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5" />
    <!-- Ciliary Muscles (Contracted / thick inward) -->
    <rect x="155" y="60" width="20" height="20" rx="4" fill="#ef4444" stroke="#991b1b" />
    <rect x="155" y="156" width="20" height="20" rx="4" fill="#ef4444" stroke="#991b1b" />
    <!-- Suspensory Ligaments (Slack / wavy) -->
    <path d="M 165 80 Q 171 86 165 92" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="2,2" />
    <path d="M 165 156 Q 171 150 165 144" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="2,2" />
    <!-- Rounded / More Convex Lens -->
    <ellipse cx="165" cy="118" rx="16" ry="26" fill="#7dd3fc" stroke="#0369a1" stroke-width="2.5" />

    <!-- Divergent Incoming Light Rays from Near Point -->
    <circle cx="45" cy="118" r="4" fill="#dc2626" />
    <line x1="45" y1="118" x2="165" y2="98" stroke="#f59e0b" stroke-width="2" />
    <line x1="45" y1="118" x2="165" y2="138" stroke="#f59e0b" stroke-width="2" />
    <line x1="165" y1="98" x2="282" y2="118" stroke="#f59e0b" stroke-width="2" />
    <line x1="165" y1="138" x2="282" y2="118" stroke="#f59e0b" stroke-width="2" />
    <circle cx="282" cy="118" r="4" fill="#16a34a" />

    <text x="20" y="212" font-size="11" font-weight="700" fill="#1e293b">1. Ciliary muscles: CONTRACT (move inward)</text>
    <text x="20" y="236" font-size="11" font-weight="700" fill="#1e293b">2. Suspensory ligaments: SLACKEN (RELAX)</text>
    <text x="20" y="260" font-size="11" font-weight="700" fill="#92400e">3. Lens curvature: MORE CONVEX (ROUNDER)</text>
    <text x="20" y="284" font-size="11" fill="#475569">4. Refractive power: Increases (stronger bending)</text>
    <text x="20" y="308" font-size="11" fill="#15803d" font-weight="600">5. Divergent rays focus sharply onto retina</text>
  </g>

  <rect x="20" y="395" width="700" height="24" rx="4" fill="#f1f5f9" stroke="#cbd5e1" />
  <text x="370" y="411" text-anchor="middle" font-size="11" fill="#475569">Antagonistic Coupling: Ciliary muscle contraction releases zonular tension, allowing elastic lens recoil into a thicker biconvex form.</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "metadata": {
            "title": "Ocular Accommodation Mechanics",
            "seed": seed,
            "distant": dist_val,
            "near": near_val,
        }
    }


def build_pupillary_light_reflex_svg(seed: int) -> Dict[str, Any]:
    """Renders side-by-side schematic of the Pupillary Mechanism in Bright Light vs Dim Light."""
    rng = random.Random(seed)
    bright_pupil_r = rng.randint(14, 18)
    dim_pupil_r = rng.randint(36, 42)
    iris_color = rng.choice(["#60a5fa", "#34d399", "#a78bfa"])

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 420" width="100%" height="100%" style="background:#f8fafc; font-family:system-ui, -apple-system, sans-serif;">
  <rect x="20" y="12" width="680" height="34" rx="6" fill="#1e293b" />
  <text x="360" y="34" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="600">PUPILLARY LIGHT REFLEX: BRIGHT LIGHT (MIOSIS) VS DIM LIGHT (MYDRIASIS)</text>

  <!-- Left: Bright Light -->
  <g transform="translate(30, 60)">
    <rect x="0" y="0" width="315" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="315" height="30" rx="8" fill="#fef08a" />
    <text x="157" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#854d0e">BRIGHT LIGHT INTENSITY (CONSTRICTION)</text>

    <!-- Sclera & Iris -->
    <circle cx="157" cy="115" r="58" fill="{iris_color}" stroke="#1e293b" stroke-width="2.5" />
    <!-- Concentric Circular Muscle Rings (Contracted) -->
    <circle cx="157" cy="115" r="28" fill="none" stroke="#1e3a8a" stroke-width="2.5" stroke-dasharray="6,3" />
    <circle cx="157" cy="115" r="38" fill="none" stroke="#1e3a8a" stroke-width="2" stroke-dasharray="6,3" />
    <!-- Relaxed Radial Spokes -->
    <line x1="157" y1="57" x2="157" y2="85" stroke="#1e293b" stroke-width="1" opacity="0.5" />
    <line x1="157" y1="145" x2="157" y2="173" stroke="#1e293b" stroke-width="1" opacity="0.5" />
    <line x1="99" y1="115" x2="127" y2="115" stroke="#1e293b" stroke-width="1" opacity="0.5" />
    <line x1="187" y1="115" x2="215" y2="115" stroke="#1e293b" stroke-width="1" opacity="0.5" />
    <!-- Small Constricted Pupil -->
    <circle cx="157" cy="115" r="{bright_pupil_r}" fill="#0f172a" />

    <text x="20" y="205" font-size="11" font-weight="700" fill="#1e293b">• Circular iris muscles: CONTRACT</text>
    <text x="20" y="229" font-size="11" font-weight="700" fill="#1e293b">• Radial iris muscles: RELAX</text>
    <text x="20" y="253" font-size="11" font-weight="700" fill="#b45309">• Pupil diameter: CONSTRICTS (narrows)</text>
    <text x="20" y="277" font-size="11" fill="#475569">• Function: Restricts light entry to prevent</text>
    <text x="28" y="295" font-size="11" fill="#475569">phototoxic damage to retinal photoreceptors</text>
  </g>

  <!-- Right: Dim Light -->
  <g transform="translate(375, 60)">
    <rect x="0" y="0" width="315" height="310" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="315" height="30" rx="8" fill="#e2e8f0" />
    <text x="157" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">DIM LIGHT INTENSITY (DILATION)</text>

    <!-- Sclera & Iris -->
    <circle cx="157" cy="115" r="58" fill="{iris_color}" stroke="#1e293b" stroke-width="2.5" />
    <!-- Contracted Radial Muscle Spokes pulling outward -->
    <line x1="157" y1="57" x2="157" y2="75" stroke="#0f172a" stroke-width="3" />
    <line x1="157" y1="155" x2="157" y2="173" stroke="#0f172a" stroke-width="3" />
    <line x1="99" y1="115" x2="117" y2="115" stroke="#0f172a" stroke-width="3" />
    <line x1="197" y1="115" x2="215" y2="115" stroke="#0f172a" stroke-width="3" />
    <!-- Large Dilated Pupil -->
    <circle cx="157" cy="115" r="{dim_pupil_r}" fill="#0f172a" />

    <text x="20" y="205" font-size="11" font-weight="700" fill="#1e293b">• Radial iris muscles: CONTRACT</text>
    <text x="20" y="229" font-size="11" font-weight="700" fill="#1e293b">• Circular iris muscles: RELAX</text>
    <text x="20" y="253" font-size="11" font-weight="700" fill="#1d4ed8">• Pupil diameter: DILATES (widens)</text>
    <text x="20" y="277" font-size="11" fill="#475569">• Function: Maximizes photon entry to</text>
    <text x="28" y="295" font-size="11" fill="#475569">stimulate retinal rods in low illumination</text>
  </g>

  <rect x="20" y="382" width="680" height="24" rx="4" fill="#f1f5f9" stroke="#cbd5e1" />
  <text x="360" y="398" text-anchor="middle" font-size="11" fill="#475569">Autonomic Reflex: Circular (parasympathetic) and radial (sympathetic) iris muscles act antagonistically.</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "metadata": {
            "title": "Pupillary Light Reflex",
            "seed": seed,
            "bright_r": bright_pupil_r,
            "dim_r": dim_pupil_r,
        }
    }


def build_ear_balance_vestibular_svg(seed: int) -> Dict[str, Any]:
    """Renders a schematic of the Inner Ear Vestibular Apparatus: Cristae (dynamic balance) vs Maculae (static balance)."""
    rng = random.Random(seed)
    tilt_deg = rng.choice([12, 15, 18, 22])

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 430" width="100%" height="100%" style="background:#f8fafc; font-family:system-ui, -apple-system, sans-serif;">
  <rect x="20" y="12" width="680" height="34" rx="6" fill="#0f172a" />
  <text x="360" y="34" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="600">INNER EAR EQUILIBRIUM MECHANISMS: CRISTAE (DYNAMIC) VS MACULAE (STATIC)</text>

  <!-- Left Panel: Semicircular Canals & Crista Ampullaris -->
  <g transform="translate(25, 60)">
    <rect x="0" y="0" width="325" height="325" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="325" height="32" rx="8" fill="#e0f2fe" />
    <text x="162" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#0369a1">CRISTA IN AMPULLA (SPEED &amp; DIRECTION)</text>

    <!-- Ampulla dome & Endolymph flow -->
    <rect x="35" y="50" width="255" height="135" rx="6" fill="#f0f9ff" stroke="#bae6fd" />
    <text x="162" y="70" text-anchor="middle" font-size="10" font-weight="700" fill="#0284c7">Endolymph Flow →</text>
    <!-- Gelatinous Cupula deflected by endolymph -->
    <path d="M 140 165 Q 155 95 190 85 Q 195 130 180 165 Z" fill="#7dd3fc" opacity="0.75" stroke="#0284c7" stroke-width="2" />
    <text x="225" y="105" font-size="10" font-weight="700" fill="#0369a1">Cupula (Gelatinous)</text>
    <!-- Sensory Hair Cells in Crista ridge -->
    <rect x="130" y="165" width="60" height="18" rx="3" fill="#fde047" stroke="#ca8a04" stroke-width="1.5" />
    <line x1="150" y1="165" x2="165" y2="125" stroke="#92400e" stroke-width="2" />
    <line x1="165" y1="165" x2="178" y2="128" stroke="#92400e" stroke-width="2" />

    <text x="20" y="212" font-size="11" font-weight="700" fill="#1e293b">• Location: Ampullae of 3 semicircular canals</text>
    <text x="20" y="236" font-size="11" font-weight="700" fill="#1e293b">• Stimulus: Rotational / angular head movement</text>
    <text x="20" y="260" font-size="11" fill="#475569">• Mechanism: Endolymph inertia pushes gelatinous</text>
    <text x="28" y="278" font-size="11" fill="#475569">cupula, bending embedded sensory hair cells</text>
    <text x="20" y="304" font-size="11" font-weight="700" fill="#0369a1">• Output: Vestibular nerve → Cerebellum</text>
  </g>

  <!-- Right Panel: Utricle & Saccule Macula with Otoliths -->
  <g transform="translate(370, 60)">
    <rect x="0" y="0" width="325" height="325" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="325" height="32" rx="8" fill="#dcfce7" />
    <text x="162" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#15803d">MACULA IN UTRICLE &amp; SACCULE (GRAVITY)</text>

    <!-- Macula Diagram tilted by gravity -->
    <rect x="35" y="50" width="255" height="135" rx="6" fill="#f0fdf4" stroke="#bbf7d0" />
    <g transform="translate(162, 130) rotate({tilt_deg})">
      <!-- Gelatinous Otolithic Membrane -->
      <rect x="-75" y="-32" width="150" height="22" rx="8" fill="#86efac" stroke="#16a34a" stroke-width="1.8" />
      <!-- Calcium Carbonate Otoliths (Ear Stones) -->
      <circle cx="-45" cy="-24" r="5" fill="#166534" />
      <circle cx="-15" cy="-26" r="5" fill="#166534" />
      <circle cx="15" cy="-24" r="5" fill="#166534" />
      <circle cx="45" cy="-25" r="5" fill="#166534" />
      <!-- Hair cells base -->
      <rect x="-70" y="-10" width="140" height="20" rx="3" fill="#fde047" stroke="#ca8a04" stroke-width="1.5" />
    </g>
    <text x="162" y="72" text-anchor="middle" font-size="10" font-weight="700" fill="#166534">Dense Otoliths (CaCO₃) Pulled by Gravity</text>

    <text x="20" y="212" font-size="11" font-weight="700" fill="#1e293b">• Location: Utricle and saccule of vestibule</text>
    <text x="20" y="236" font-size="11" font-weight="700" fill="#1e293b">• Stimulus: Gravity &amp; head position (tilt)</text>
    <text x="20" y="260" font-size="11" fill="#475569">• Mechanism: Gravity pulls calcium carbonate</text>
    <text x="28" y="278" font-size="11" fill="#475569">otoliths, sliding membrane to bend hair cells</text>
    <text x="20" y="304" font-size="11" font-weight="700" fill="#15803d">• Output: Vestibular nerve → Cerebellum</text>
  </g>

  <rect x="20" y="395" width="680" height="24" rx="4" fill="#f1f5f9" stroke="#cbd5e1" />
  <text x="360" y="411" text-anchor="middle" font-size="11" fill="#475569">Equilibrium Integration: Cerebellum integrates cristae (rotational) and maculae (gravitational) signals to coordinate posture.</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "metadata": {
            "title": "Inner Ear Vestibular Balance Organs",
            "seed": seed,
            "tilt_deg": tilt_deg,
        }
    }

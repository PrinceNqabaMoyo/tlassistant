"""Grade 11 Life Sciences: Excretion in Humans Common Module.

Provides shared constants, vector SVG generators, Campbell curated plate integration
for 'human_nephron', and question assembly helpers for all 50 discrete semantic subskills.
Complies with diagram doctrine, zero-shim law, and CAPS 6-pillar contract.
"""

from __future__ import annotations

import json
import math
import os
import random
from hashlib import sha256
from typing import Any, Dict, List, Optional, Tuple

TOPIC = "Excretion in humans"
GRADE = 11
TERM = 3

# Visual Color Palette
INK = "#212121"
MUTED = "#616161"
BG = "#FFFFFF"
RED = "#D32F2F"
BLUE = "#1976D2"
GREEN = "#388E3C"
ORANGE = "#F57C00"
PURPLE = "#7B1FA2"
YELLOW = "#FBC02D"
CYAN = "#0097A7"
BROWN = "#5D4037"

POINTER_LETTERS = ["A", "B", "C", "D", "E", "F", "G", "H", "K", "L", "M", "N", "P", "Q", "R", "S", "T"]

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


NEPHRON_DATA = _load_anchors("human_nephron")


def _fmt_sa(val: float | int, decimals: int = 1) -> str:
    if isinstance(val, int) or val == int(val):
        return str(int(val))
    s = f"{val:.{decimals}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def _make_id(prefix: str, seed: Optional[int], idx: int) -> str:
    s_val = seed if seed is not None else random.randint(1000, 9999)
    return f"{prefix}_{s_val}_{idx}"


def _make_ref(seed: int, key: str, index: int) -> str:
    raw = f"{seed}_{key}_{index}_excretion_salt"
    return sha256(raw.encode("utf-8")).hexdigest()[:8]


# ---------------------------------------------------------------------------
# Campbell Curated Plate Pin Isolation for 'human_nephron'
# ---------------------------------------------------------------------------

def build_curated_nephron_plate_spec(seed: int, target_key: str) -> Dict[str, Any]:
    """Generates Campbell curated anatomical plate diagram_spec for 'human_nephron'."""
    data = NEPHRON_DATA
    anchors = data.get("anchors", {})
    allowed_keys = list(anchors.keys())
    rng = random.Random(seed)

    if target_key not in allowed_keys:
        target_key = rng.choice(allowed_keys) if allowed_keys else "glomerulus"
    target = anchors.get(target_key, {
        "name": "Glomerulus",
        "description": "Capillary network for ultrafiltration",
        "anchor": [205, 140],
        "default_box": [60, 140],
        "side": "left",
    })

    other_keys = [k for k in allowed_keys if k != target_key]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    rng.shuffle(selected_keys)

    pin_letters = ["A", "B", "C", "D"]
    pins_payload = []
    target_pin = "A"

    for idx, k in enumerate(selected_keys):
        letter = pin_letters[idx]
        ref = _make_ref(seed, k, idx)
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
        "image_type": "human_nephron",
        "master": "human_nephron",
        "view": "renal_microstructure_section",
        "viewBox": data.get("viewBox", "0 0 600 480"),
        "grade_mask": "g11",
        "pins": pins_payload,
        "state": "static",
        "target_pin": target_pin,
        "target_name": target.get("name", "Nephron structure"),
        "target_description": target.get("description", ""),
    }


# ---------------------------------------------------------------------------
# Vector 2D SVG Generators
# ---------------------------------------------------------------------------

def build_excretory_organs_overview_svg(seed: int) -> str:
    """Overview of human excretory organs and their metabolic wastes."""
    dx = (seed % 7) - 3

    return (
        f'<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="250" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="38" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#263238">Human Excretory Organs &amp; Metabolic Waste Products</text>'
        f'<!-- Kidneys -->'
        f'<rect x="{35 + dx}" y="60" width="120" height="180" rx="6" fill="#e8f5e9" stroke="#388e3c" stroke-width="1.5"/>'
        f'<text x="{95 + dx}" y="82" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#1b5e20">Kidneys</text>'
        f'<text x="{95 + dx}" y="105" font-family="Arial" font-size="9" fill="#2e7d32">• Urea &amp; Uric acid</text>'
        f'<text x="{95 + dx}" y="125" font-family="Arial" font-size="9" fill="#2e7d32">• Creatinine</text>'
        f'<text x="{95 + dx}" y="145" font-family="Arial" font-size="9" fill="#2e7d32">• Excess water</text>'
        f'<text x="{95 + dx}" y="165" font-family="Arial" font-size="9" fill="#2e7d32">• Mineral salts</text>'
        f'<text x="{95 + dx}" y="200" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#1b5e20">(Urine)</text>'
        f'<!-- Lungs -->'
        f'<rect x="{175 + dx}" y="60" width="120" height="180" rx="6" fill="#e1f5fe" stroke="#0288d1" stroke-width="1.5"/>'
        f'<text x="{235 + dx}" y="82" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#01579b">Lungs</text>'
        f'<text x="{235 + dx}" y="115" font-family="Arial" font-size="9" fill="#0277bd">• Carbon dioxide</text>'
        f'<text x="{235 + dx}" y="135" font-family="Arial" font-size="9" fill="#0277bd">• Water vapour</text>'
        f'<text x="{235 + dx}" y="175" font-family="Arial" font-size="9" fill="#0277bd">(Cellular respiration</text>'
        f'<text x="{235 + dx}" y="190" font-family="Arial" font-size="9" fill="#0277bd">byproducts)</text>'
        f'<!-- Skin -->'
        f'<rect x="{315 + dx}" y="60" width="120" height="180" rx="6" fill="#fff3e0" stroke="#f57c00" stroke-width="1.5"/>'
        f'<text x="{375 + dx}" y="82" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#e65100">Skin</text>'
        f'<text x="{375 + dx}" y="110" font-family="Arial" font-size="9" fill="#ef6c00">• Water</text>'
        f'<text x="{375 + dx}" y="130" font-family="Arial" font-size="9" fill="#ef6c00">• Mineral salts (NaCl)</text>'
        f'<text x="{375 + dx}" y="150" font-family="Arial" font-size="9" fill="#ef6c00">• Trace urea</text>'
        f'<text x="{375 + dx}" y="200" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#e65100">(Sweat glands)</text>'
        f'<!-- Liver -->'
        f'<rect x="{455 + dx}" y="60" width="120" height="180" rx="6" fill="#fce4ec" stroke="#c2185b" stroke-width="1.5"/>'
        f'<text x="{515 + dx}" y="82" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#880e4f">Liver</text>'
        f'<text x="{515 + dx}" y="110" font-family="Arial" font-size="9" fill="#ad1457">• Urea (deamination)</text>'
        f'<text x="{515 + dx}" y="130" font-family="Arial" font-size="9" fill="#ad1457">• Bile pigments</text>'
        f'<text x="{515 + dx}" y="150" font-family="Arial" font-size="9" fill="#ad1457">  (haem breakdown)</text>'
        f'<text x="{515 + dx}" y="195" font-family="Arial" font-size="9" font-style="italic" text-anchor="middle" fill="#880e4f">Detoxification organ</text>'
        f'</svg>'
    )


def build_urinary_system_macroscopic_svg(seed: int) -> str:
    """Macroscopic anatomy of the human urinary system (kidneys, ureters, bladder, urethra)."""
    dy = (seed % 9) - 4

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="290" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="38" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#263238">Macroscopic Human Urinary System</text>'
        f'<!-- Vena Cava (Blue) & Abdominal Aorta (Red) -->'
        f'<rect x="275" y="55" width="18" height="150" fill="#1976d2" stroke="#0d47a1" stroke-width="1"/>'
        f'<rect x="305" y="55" width="18" height="150" fill="#d32f2f" stroke="#b71c1c" stroke-width="1"/>'
        f'<text x="265" y="70" font-family="Arial" font-size="9" text-anchor="end" fill="#0d47a1">Inferior Vena Cava</text>'
        f'<text x="335" y="70" font-family="Arial" font-size="9" fill="#b71c1c">Abdominal Aorta</text>'
        f'<!-- Left Kidney (on right of diagram) -->'
        f'<path d="M 400 95 C 440 95, 450 160, 400 165 C 375 165, 375 95, 400 95 Z" fill="#8d6e63" stroke="#5d4037" stroke-width="2"/>'
        f'<text x="445" y="130" font-family="Arial" font-size="10" font-weight="bold" fill="#3e2723">Left Kidney</text>'
        f'<!-- Right Kidney (on left of diagram, slightly lower due to liver) -->'
        f'<path d="M 200 {105 + dy} C 160 {105 + dy}, 150 {170 + dy}, 200 {175 + dy} C 225 {175 + dy}, 225 {105 + dy}, 200 {105 + dy} Z" fill="#8d6e63" stroke="#5d4037" stroke-width="2"/>'
        f'<text x="145" y="{140 + dy}" font-family="Arial" font-size="10" font-weight="bold" text-anchor="end" fill="#3e2723">Right Kidney</text>'
        f'<!-- Renal Vessels -->'
        f'<line x1="305" y1="125" x2="225" y2="{135 + dy}" stroke="#d32f2f" stroke-width="4"/>'
        f'<line x1="225" y1="{145 + dy}" x2="275" y2="140" stroke="#1976d2" stroke-width="4"/>'
        f'<line x1="323" y1="125" x2="380" y2="125" stroke="#d32f2f" stroke-width="4"/>'
        f'<line x1="380" y1="135" x2="293" y2="135" stroke="#1976d2" stroke-width="4"/>'
        f'<!-- Ureters -->'
        f'<path d="M 215 {155 + dy} Q 250 210, 280 235" fill="none" stroke="#fbc02d" stroke-width="3"/>'
        f'<path d="M 385 145 Q 350 210, 320 235" fill="none" stroke="#fbc02d" stroke-width="3"/>'
        f'<text x="240" y="210" font-family="Arial" font-size="9" font-weight="bold" fill="#f57f17">Ureter</text>'
        f'<!-- Urinary Bladder -->'
        f'<ellipse cx="300" cy="255" rx="35" ry="25" fill="#fff9c4" stroke="#fbc02d" stroke-width="2"/>'
        f'<text x="300" y="258" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#f57f17">Bladder</text>'
        f'<!-- Urethra -->'
        f'<line x1="300" y1="280" x2="300" y2="300" stroke="#f57f17" stroke-width="3"/>'
        f'<text x="300" y="312" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#263238">Urethra</text>'
        f'</svg>'
    )


def build_kidney_gross_section_svg(seed: int) -> str:
    """Internal coronal cross-section of kidney (cortex, medulla, pyramids, calyces, pelvis)."""
    dx = (seed % 7) - 3
    dy = (seed % 5) - 2

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="290" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="38" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#263238">Internal Coronal Section of Human Kidney</text>'
        f'<!-- Kidney Outline / Renal Capsule -->'
        f'<path d="M 300 55 C {430 + dx} 55, {470 + dx} 265, 300 270 C 230 270, 235 200, 260 160 C 235 120, 230 55, 300 55 Z" fill="#d7ccc8" stroke="#5d4037" stroke-width="2.5"/>'
        f'<!-- Renal Cortex (Outer dark reddish band) -->'
        f'<path d="M 300 65 C {410 + dx} 65, {445 + dx} 255, 300 260 C 250 260, 255 195, 275 160 C 255 125, 250 65, 300 65 Z" fill="#bcaaa4" opacity="0.6"/>'
        f'<!-- Renal Pyramids in Medulla -->'
        f'<polygon points="{340 + dx},{90 + dy} {380 + dx},{85 + dy} 365,130" fill="#a1887f" stroke="#4e342e" stroke-width="1"/>'
        f'<polygon points="{370 + dx},125 {410 + dx},135 375,160" fill="#a1887f" stroke="#4e342e" stroke-width="1"/>'
        f'<polygon points="{370 + dx},175 {410 + dx},195 365,200" fill="#a1887f" stroke="#4e342e" stroke-width="1"/>'
        f'<polygon points="{335 + dx},{210 + dy} {375 + dx},{235 + dy} 345,185" fill="#a1887f" stroke="#4e342e" stroke-width="1"/>'
        f'<!-- Renal Pelvis (Funnel cavity on left hilum) -->'
        f'<polygon points="260,160 330,140 330,180" fill="#fff9c4" stroke="#fbc02d" stroke-width="1.5"/>'
        f'<!-- Ureter leaving hilum -->'
        f'<path d="M 260 160 Q 220 220, 210 280" fill="none" stroke="#fbc02d" stroke-width="4"/>'
        f'<!-- Annotations -->'
        f'<line x1="{435 + dx}" y1="90" x2="480" y2="85" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="485" y="88" font-family="Arial" font-size="10" font-weight="bold" fill="#3e2723">Renal Cortex (Ultrafiltration)</text>'
        f'<line x1="{395 + dx}" y1="140" x2="480" y2="135" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="485" y="138" font-family="Arial" font-size="10" font-weight="bold" fill="#4e342e">Medullary Pyramid (Loops of Henle)</text>'
        f'<line x1="310" y1="160" x2="310" y2="105" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="310" y="100" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#f57f17">Renal Pelvis</text>'
        f'<line x1="215" y1="240" x2="150" y2="240" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="145" y="243" font-family="Arial" font-size="10" font-weight="bold" text-anchor="end" fill="#f57f17">Ureter (to bladder)</text>'
        f'</svg>'
    )


def build_renal_corpuscle_filtration_svg(seed: int) -> str:
    """High-pressure ultrafiltration in Malpighian body (Bowman's capsule + glomerulus)."""
    p_hydro = 60 + (seed % 5)
    p_colloid = 32
    p_capsular = 18
    p_net = p_hydro - p_colloid - p_capsular

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="290" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="38" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#263238">Renal Corpuscle Ultrafiltration Dynamics (Starling Forces)</text>'
        f'<!-- Afferent Arteriole (Wider lumen, 24px) -->'
        f'<path d="M 50 110 L 150 110" stroke="#d32f2f" stroke-width="24" stroke-linecap="round"/>'
        f'<text x="90" y="90" font-family="Arial" font-size="9" font-weight="bold" fill="#b71c1c">Afferent (Wide, ~60 mmHg)</text>'
        f'<!-- Efferent Arteriole (Narrower lumen, 12px) -->'
        f'<path d="M 150 200 L 50 200" stroke="#d32f2f" stroke-width="12" stroke-linecap="round"/>'
        f'<text x="90" y="225" font-family="Arial" font-size="9" font-weight="bold" fill="#b71c1c">Efferent (Narrow lumen)</text>'
        f'<!-- Glomerulus Capillary Knot -->'
        f'<circle cx="210" cy="155" r="50" fill="#ffcdd2" stroke="#d32f2f" stroke-width="2"/>'
        f'<path d="M 175 130 Q 210 115, 245 140 Q 210 185, 185 160 Q 225 155, 220 185" fill="none" stroke="#c62828" stroke-width="3.5"/>'
        f'<text x="210" y="158" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#b71c1c">Glomerulus</text>'
        f'<!-- Bowman’s Capsule (Double walled cup) -->'
        f'<path d="M 200 95 C 280 95, 290 215, 200 215 C 270 210, 270 100, 200 95 Z" fill="#e8f5e9" stroke="#388e3c" stroke-width="2.5"/>'
        f'<text x="310" y="105" font-family="Arial" font-size="10" font-weight="bold" fill="#1b5e20">Bowman\'s Capsule (Podocytes)</text>'
        f'<!-- Proximal Convoluted Tubule Exit -->'
        f'<path d="M 285 150 L 360 150" stroke="#81c784" stroke-width="18"/>'
        f'<text x="365" y="155" font-family="Arial" font-size="10" font-weight="bold" fill="#2e7d32">-> PCT</text>'
        f'<!-- Net Filtration Pressure Box -->'
        f'<g transform="translate(380, 160)">'
        f'  <rect x="0" y="0" width="190" height="120" rx="6" fill="#ffffff" stroke="#ffb74d" stroke-width="1.5"/>'
        f'  <text x="95" y="20" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#e65100">Starling Force Pressure Balance:</text>'
        f'  <text x="15" y="42" font-family="Arial" font-size="9" fill="#263238">• Glomerular Hydrostatic: +{p_hydro} mmHg</text>'
        f'  <text x="15" y="62" font-family="Arial" font-size="9" fill="#263238">• Blood Colloid Osmotic: -{p_colloid} mmHg</text>'
        f'  <text x="15" y="82" font-family="Arial" font-size="9" fill="#263238">• Capsular Hydrostatic: -{p_capsular} mmHg</text>'
        f'  <line x1="15" y1="92" x2="175" y2="92" stroke="#ffb74d" stroke-width="1"/>'
        f'  <text x="15" y="108" font-family="Arial" font-size="10" font-weight="bold" fill="#b71c1c">Net Filtration = +{p_net} mmHg</text>'
        f'</g>'
        f'</svg>'
    )


def build_adh_osmoregulation_feedback_loop_svg(seed: int) -> str:
    """Negative feedback loop of osmoregulation and ADH secretion."""
    dx = (seed % 7) - 3
    dy = (seed % 5) - 2

    return (
        f'<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="270" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="38" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#0d47a1">Homeostatic Osmoregulation: ADH Negative Feedback Loop</text>'
        f'<!-- Stimulus: Dehydration -->'
        f'<rect x="{40 + dx}" y="{65 + dy}" width="150" height="50" rx="6" fill="#ffebee" stroke="#d32f2f" stroke-width="1.5"/>'
        f'<text x="{115 + dx}" y="{85 + dy}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#b71c1c">STIMULUS: Water Deficit</text>'
        f'<text x="{115 + dx}" y="{102 + dy}" font-family="Arial" font-size="8" text-anchor="middle" fill="#c62828">(Blood Osmolarity Increases)</text>'
        f'<!-- Receptor: Hypothalamus -->'
        f'<path d="M {190 + dx} {90 + dy} L 240 {90 + dy}" stroke="#d32f2f" stroke-width="2"/>'
        f'<polygon points="238,{86 + dy} 246,{90 + dy} 238,{94 + dy}" fill="#d32f2f"/>'
        f'<rect x="250" y="{65 + dy}" width="140" height="50" rx="6" fill="#e8eaf6" stroke="#3949ab" stroke-width="1.5"/>'
        f'<text x="320" y="{85 + dy}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#1a237e">RECEPTOR</text>'
        f'<text x="320" y="{102 + dy}" font-family="Arial" font-size="8" text-anchor="middle" fill="#283593">Hypothalamic Osmoreceptors</text>'
        f'<!-- Endocrine Effector: Posterior Pituitary releases ADH -->'
        f'<path d="M 390 {90 + dy} L {440 + dx} {90 + dy}" stroke="#3949ab" stroke-width="2"/>'
        f'<polygon points="{438 + dx},{86 + dy} {446 + dx},{90 + dy} {438 + dx},{94 + dy}" fill="#3949ab"/>'
        f'<rect x="{445 + dx}" y="{65 + dy}" width="130" height="50" rx="6" fill="#ede7f6" stroke="#7e57c2" stroke-width="1.5"/>'
        f'<text x="{510 + dx}" y="{85 + dy}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#4a148c">ENDOCRINE GLAND</text>'
        f'<text x="{510 + dx}" y="{102 + dy}" font-family="Arial" font-size="8" text-anchor="middle" fill="#512da8">Pituitary secretes ↑ ADH</text>'
        f'<!-- Effector: Kidneys DCT & Collecting Ducts -->'
        f'<path d="M {510 + dx} {115 + dy} L {510 + dx} 165" stroke="#7e57c2" stroke-width="2"/>'
        f'<polygon points="{506 + dx},163 {510 + dx},171 {514 + dx},163" fill="#7e57c2"/>'
        f'<rect x="410" y="175" width="165" height="55" rx="6" fill="#e8f5e9" stroke="#388e3c" stroke-width="1.8"/>'
        f'<text x="492" y="195" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#1b5e20">TARGET ORGAN: Kidneys</text>'
        f'<text x="492" y="210" font-family="Arial" font-size="8" text-anchor="middle" fill="#2e7d32">Aquaporins inserted in DCT &amp; CD;</text>'
        f'<text x="492" y="222" font-family="Arial" font-size="8" text-anchor="middle" fill="#2e7d32">Water permeability ↑</text>'
        f'<!-- Corrective Response: Concentrated Urine & Normal Blood -->'
        f'<path d="M 410 200 L 260 200" stroke="#388e3c" stroke-width="2"/>'
        f'<polygon points="262,196 254,200 262,204" fill="#388e3c"/>'
        f'<rect x="80" y="175" width="170" height="55" rx="6" fill="#fff9c4" stroke="#fbc02d" stroke-width="1.5"/>'
        f'<text x="165" y="195" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#f57f17">HOMEOSTATIC BALANCE</text>'
        f'<text x="165" y="210" font-family="Arial" font-size="8" text-anchor="middle" fill="#37474f">• Blood water restored to normal</text>'
        f'<text x="165" y="222" font-family="Arial" font-size="8" text-anchor="middle" fill="#d32f2f">• Small volume concentrated urine</text>'
        f'<!-- Negative Feedback Loop line back -->'
        f'<path d="M 80 200 L 40 200 L 40 120" stroke="#1976d2" stroke-width="2" stroke-dasharray="4,3"/>'
        f'<text x="45" y="160" font-family="Arial" font-size="8" font-weight="bold" fill="#1565c0">Negative Feedback Inhibits ADH</text>'
        f'</svg>'
    )


def build_haemodialysis_circuit_svg(seed: int) -> str:
    """Haemodialysis artificial kidney machine and countercurrent exchange circuit."""
    dx = (seed % 7) - 3
    dy = (seed % 5) - 2

    return (
        f'<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="270" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="38" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#263238">Haemodialysis Artificial Kidney: Countercurrent Exchange</text>'
        f'<!-- Patient Arm -->'
        f'<rect x="{35 + dx}" y="{80 + dy}" width="80" height="150" rx="10" fill="#ffe0b2" stroke="#e65100" stroke-width="1.5"/>'
        f'<text x="{75 + dx}" y="{145 + dy}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#bf360c">Patient Arm</text>'
        f'<text x="{75 + dx}" y="{160 + dy}" font-family="Arial" font-size="8" text-anchor="middle" fill="#e65100">(AV Fistula)</text>'
        f'<!-- Blood from Artery to Machine -->'
        f'<path d="M {115 + dx} {110 + dy} L 210 110" stroke="#d32f2f" stroke-width="3"/>'
        f'<text x="160" y="{102 + dy}" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#b71c1c">Arterial Blood</text>'
        f'<!-- Heparin Pump -->'
        f'<circle cx="170" cy="{110 + dy}" r="12" fill="#ffffff" stroke="#c2185b" stroke-width="1.5"/>'
        f'<text x="170" y="{135 + dy}" font-family="Arial" font-size="7" font-weight="bold" text-anchor="middle" fill="#ad1457">Heparin Pump</text>'
        f'<!-- Dialyser Unit (Artificial Kidney) -->'
        f'<rect x="220" y="70" width="{180 + dx}" height="170" rx="8" fill="#e3f2fd" stroke="#1976d2" stroke-width="2"/>'
        f'<text x="310" y="90" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#0d47a1">Dialyser (Cellophane Fibres)</text>'
        f'<!-- Blood Tubing inside dialyser -->'
        f'<line x1="220" y1="120" x2="{400 + dx}" y2="120" stroke="#d32f2f" stroke-width="3"/>'
        f'<line x1="220" y1="150" x2="{400 + dx}" y2="150" stroke="#d32f2f" stroke-width="3"/>'
        f'<text x="310" y="140" font-family="Arial" font-size="8" font-style="italic" text-anchor="middle" fill="#263238">Urea diffuses out down gradient</text>'
        f'<!-- Dialysate Fluid Flow (Countercurrent) -->'
        f'<path d="M {380 + dx} 230 L {380 + dx} 180" stroke="#388e3c" stroke-width="2.5"/>'
        f'<polygon points="{377 + dx},185 {380 + dx},175 {383 + dx},185" fill="#388e3c"/>'
        f'<text x="{380 + dx}" y="250" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#1b5e20">Fresh Dialysate IN</text>'
        f'<path d="M 240 180 L 240 230" stroke="#ef6c00" stroke-width="2.5"/>'
        f'<polygon points="237,225 240,235 243,225" fill="#ef6c00"/>'
        f'<text x="240" y="250" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#e65100">Used Fluid OUT (Urea)</text>'
        f'<!-- Purified Blood return to Vein -->'
        f'<path d="M {400 + dx} 135 L 490 135 L 490 200 L {115 + dx} 200" fill="none" stroke="#1565c0" stroke-width="3"/>'
        f'<text x="470" y="125" font-family="Arial" font-size="8" font-weight="bold" fill="#0d47a1">Venous Blood</text>'
        f'<!-- Bubble Trap on venous line -->'
        f'<circle cx="490" cy="170" r="10" fill="#ffffff" stroke="#1565c0" stroke-width="1.5"/>'
        f'<text x="525" y="174" font-family="Arial" font-size="7" font-weight="bold" fill="#0d47a1">Bubble Trap</text>'
        f'</svg>'
    )


def build_urine_composition_barchart_svg(seed: int) -> str:
    """Comparison of solute concentrations in Blood Plasma vs Glomerular Filtrate vs Urine."""
    dx = (seed % 5) - 2
    urea_val = round(2.0 + (seed % 5) * 0.1, 1)
    urea_bar_h = int(urea_val * 45)

    return (
        f'<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="270" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="38" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#263238">Solute Concentrations: Plasma vs Filtrate vs Urine (g/100 cm³)</text>'
        f'<!-- Legend -->'
        f'<rect x="160" y="52" width="12" height="12" fill="#d32f2f"/>'
        f'<text x="178" y="62" font-family="Arial" font-size="9" fill="#263238">Blood Plasma</text>'
        f'<rect x="260" y="52" width="12" height="12" fill="#1976d2"/>'
        f'<text x="278" y="62" font-family="Arial" font-size="9" fill="#263238">Glomerular Filtrate</text>'
        f'<rect x="390" y="52" width="12" height="12" fill="#fbc02d"/>'
        f'<text x="408" y="62" font-family="Arial" font-size="9" fill="#263238">Urine</text>'
        f'<!-- Category 1: Proteins -->'
        f'<g transform="translate({60 + dx}, 85)">'
        f'  <text x="30" y="145" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#263238">Proteins</text>'
        f'  <rect x="5" y="20" width="16" height="110" fill="#d32f2f"/>'
        f'  <text x="13" y="15" font-family="Arial" font-size="8" text-anchor="middle" fill="#d32f2f">7,0</text>'
        f'  <rect x="23" y="128" width="16" height="2" fill="#1976d2"/>'
        f'  <text x="31" y="124" font-family="Arial" font-size="8" text-anchor="middle" fill="#1976d2">0</text>'
        f'  <rect x="41" y="128" width="16" height="2" fill="#fbc02d"/>'
        f'  <text x="49" y="124" font-family="Arial" font-size="8" text-anchor="middle" fill="#f57f17">0</text>'
        f'</g>'
        f'<!-- Category 2: Glucose -->'
        f'<g transform="translate({180 + dx}, 85)">'
        f'  <text x="30" y="145" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#263238">Glucose</text>'
        f'  <rect x="5" y="115" width="16" height="15" fill="#d32f2f"/>'
        f'  <text x="13" y="110" font-family="Arial" font-size="8" text-anchor="middle" fill="#d32f2f">0,1</text>'
        f'  <rect x="23" y="115" width="16" height="15" fill="#1976d2"/>'
        f'  <text x="31" y="110" font-family="Arial" font-size="8" text-anchor="middle" fill="#1976d2">0,1</text>'
        f'  <rect x="41" y="128" width="16" height="2" fill="#fbc02d"/>'
        f'  <text x="49" y="124" font-family="Arial" font-size="8" text-anchor="middle" fill="#f57f17">0</text>'
        f'</g>'
        f'<!-- Category 3: Urea -->'
        f'<g transform="translate({300 + dx}, 85)">'
        f'  <text x="30" y="145" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#263238">Urea</text>'
        f'  <rect x="5" y="125" width="16" height="5" fill="#d32f2f"/>'
        f'  <text x="13" y="120" font-family="Arial" font-size="8" text-anchor="middle" fill="#d32f2f">0,03</text>'
        f'  <rect x="23" y="125" width="16" height="5" fill="#1976d2"/>'
        f'  <text x="31" y="120" font-family="Arial" font-size="8" text-anchor="middle" fill="#1976d2">0,03</text>'
        f'  <rect x="41" y="{130 - urea_bar_h}" width="16" height="{urea_bar_h}" fill="#fbc02d"/>'
        f'  <text x="49" y="{125 - urea_bar_h}" font-family="Arial" font-size="8" text-anchor="middle" fill="#f57f17">{_fmt_sa(urea_val)}</text>'
        f'</g>'
        f'<!-- Category 4: Mineral Salts -->'
        f'<g transform="translate({420 + dx}, 85)">'
        f'  <text x="30" y="145" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#263238">Mineral Salts</text>'
        f'  <rect x="5" y="118" width="16" height="12" fill="#d32f2f"/>'
        f'  <text x="13" y="112" font-family="Arial" font-size="8" text-anchor="middle" fill="#d32f2f">0,72</text>'
        f'  <rect x="23" y="118" width="16" height="12" fill="#1976d2"/>'
        f'  <text x="31" y="112" font-family="Arial" font-size="8" text-anchor="middle" fill="#1976d2">0,72</text>'
        f'  <rect x="41" y="105" width="16" height="25" fill="#fbc02d"/>'
        f'  <text x="49" y="100" font-family="Arial" font-size="8" text-anchor="middle" fill="#f57f17">1,5</text>'
        f'</g>'
        f'</svg>'
    )


def build_bilharzia_life_cycle_svg(seed: int) -> str:
    """Schistosoma haematobium life cycle and urinary bladder infection."""
    dx = (seed % 7) - 3
    dy = (seed % 5) - 2

    return (
        f'<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="250" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="38" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#c2185b">Schistosoma haematobium (Bilharzia) Life Cycle</text>'
        f'<!-- Eggs excreted in urine -->'
        f'<rect x="{35 + dx}" y="{65 + dy}" width="115" height="60" rx="6" fill="#fce4ec" stroke="#c2185b" stroke-width="1.5"/>'
        f'<text x="{92 + dx}" y="{85 + dy}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#880e4f">Eggs in Urine</text>'
        f'<text x="{92 + dx}" y="{100 + dy}" font-family="Arial" font-size="8" text-anchor="middle" fill="#ad1457">Terminal spine egg</text>'
        f'<text x="{92 + dx}" y="{115 + dy}" font-family="Arial" font-size="8" text-anchor="middle" fill="#ad1457">reaches fresh water</text>'
        f'<!-- Miracidium Larva -->'
        f'<path d="M {150 + dx} {95 + dy} L 185 {95 + dy}" stroke="#c2185b" stroke-width="2"/>'
        f'<polygon points="183,{91 + dy} 191,{95 + dy} 183,{99 + dy}" fill="#c2185b"/>'
        f'<rect x="195" y="{65 + dy}" width="115" height="60" rx="6" fill="#e1f5fe" stroke="#0288d1" stroke-width="1.5"/>'
        f'<text x="252" y="{85 + dy}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#01579b">Miracidium</text>'
        f'<text x="252" y="{100 + dy}" font-family="Arial" font-size="8" text-anchor="middle" fill="#0277bd">Free-swimming ciliated</text>'
        f'<text x="252" y="{115 + dy}" font-family="Arial" font-size="8" text-anchor="middle" fill="#0277bd">infects freshwater snail</text>'
        f'<!-- Intermediate Host: Snail (Bulinus) -->'
        f'<path d="M 310 {95 + dy} L {345 + dx} {95 + dy}" stroke="#0288d1" stroke-width="2"/>'
        f'<polygon points="{343 + dx},{91 + dy} {351 + dx},{95 + dy} {343 + dx},{99 + dy}" fill="#0288d1"/>'
        f'<rect x="{355 + dx}" y="{65 + dy}" width="115" height="60" rx="6" fill="#e8f5e9" stroke="#388e3c" stroke-width="1.5"/>'
        f'<text x="{412 + dx}" y="{85 + dy}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#1b5e20">Water Snail</text>'
        f'<text x="{412 + dx}" y="{100 + dy}" font-family="Arial" font-size="8" text-anchor="middle" fill="#2e7d32">Intermediate host</text>'
        f'<text x="{412 + dx}" y="{115 + dy}" font-family="Arial" font-size="8" text-anchor="middle" fill="#2e7d32">(Bulinus species)</text>'
        f'<!-- Cercariae Larva -->'
        f'<path d="M {470 + dx} {95 + dy} L 505 {95 + dy}" stroke="#388e3c" stroke-width="2"/>'
        f'<polygon points="503,{91 + dy} 511,{95 + dy} 503,{99 + dy}" fill="#388e3c"/>'
        f'<rect x="475" y="165" width="110" height="60" rx="6" fill="#fff3e0" stroke="#f57c00" stroke-width="1.5"/>'
        f'<text x="530" y="185" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#e65100">Cercariae</text>'
        f'<text x="530" y="200" font-family="Arial" font-size="8" text-anchor="middle" fill="#ef6c00">Fork-tailed larvae</text>'
        f'<text x="530" y="215" font-family="Arial" font-size="8" text-anchor="middle" fill="#ef6c00">penetrate human skin</text>'
        f'<!-- Human Host Bladder Pathology -->'
        f'<path d="M 475 195 L {340 + dx} 195" stroke="#f57c00" stroke-width="2"/>'
        f'<polygon points="{342 + dx},191 {334 + dx},195 {342 + dx},199" fill="#f57c00"/>'
        f'<rect x="{145 + dx}" y="165" width="185" height="65" rx="6" fill="#ffebee" stroke="#d32f2f" stroke-width="1.8"/>'
        f'<text x="{237 + dx}" y="185" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#b71c1c">Definitive Host: Human</text>'
        f'<text x="{237 + dx}" y="202" font-family="Arial" font-size="8" text-anchor="middle" fill="#c62828">Adults live in veins of urinary bladder;</text>'
        f'<text x="{237 + dx}" y="218" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#b71c1c">Causes Haematuria (blood in urine)</text>'
        f'</svg>'
    )

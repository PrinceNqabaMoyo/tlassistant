"""Grade 11 Life Sciences: Animal Nutrition Common Module.

Provides shared constants, vector SVG generators, curated plate integration,
and question assembly helpers for the 50 discrete semantic subskills.
Complies with diagram doctrine and CAPS 6-pillar contract.
"""
from __future__ import annotations

import json
import math
import os
import random
from hashlib import sha256
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

TOPIC = "Animal Nutrition"
GRADE = 11
TERM = 2

# Stylistic constants
INK = "#212121"
MUTED = "#616161"
BG = "#FFFFFF"
RED = "#D32F2F"
BLUE = "#1976D2"
GREEN = "#388E3C"
ORANGE = "#F57C00"
PURPLE = "#7B1FA2"
YELLOW = "#FBC02D"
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


DIGESTIVE_DATA = _load_anchors("digestive_system")
VILLUS_DATA = _load_anchors("intestinal_villus")


def _make_ref(seed: int, key: str, index: int) -> str:
    raw = f"{seed}_{key}_{index}_nutrition_salt"
    return sha256(raw.encode("utf-8")).hexdigest()[:8]


# --------------------------------------------------------------------------- SVG Utility Primitives
def svg_wrap(content: str, height: int = 280, width: int = 420) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" '
        f'width="100%" height="{height}" style="background:{BG};font-family:Arial,sans-serif;">'
        f"{content}</svg>"
    )


def rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = INK, sw: float = 1.4, rx: float = 0) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def circ(cx: float, cy: float, r: float, fill: str, stroke: str = INK, sw: float = 1.4) -> str:
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def ell(cx: float, cy: float, rx: float, ry: float, fill: str, stroke: str = INK, sw: float = 1.4) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def ln(x1: float, y1: float, x2: float, y2: float, stroke: str = INK, sw: float = 1.4, dash: str = "") -> str:
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d_attr}/>'


def pth(d: str, fill: str = "none", stroke: str = INK, sw: float = 1.4, dash: str = "") -> str:
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d_attr}/>'


def txt(x: float, y: float, text: str, size: int = 11, anchor: str = "middle", fill: str = INK, bold: bool = False, italic: bool = False) -> str:
    b_attr = ' font-weight="bold"' if bold else ""
    i_attr = ' font-style="italic"' if italic else ""
    safe = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{b_attr}{i_attr}>{safe}</text>'


def ptr(ax: float, ay: float, lx: float, ly: float, letter: str) -> str:
    arr = f'<polygon points="{ax},{ay} {ax - 5},{ay - 3} {ax - 5},{ay + 3}" fill="{RED}"/>'
    line = ln(lx, ly, ax, ay, RED, 1.4)
    circ_bg = circ(lx, ly, 10, "#FFFFFF", RED, 1.5)
    t = txt(lx, ly + 3.5, letter, 11, bold=True, fill=RED)
    return line + arr + circ_bg + t


def pointers(anchors: Dict[str, Tuple[float, float, str]], letters: Dict[str, str]) -> str:
    out: List[str] = []
    for k, (ax, ay, side) in anchors.items():
        if k in letters:
            lx = ax + 36 if side == "R" else ax - 36
            ly = ay - 14
            out.append(ptr(ax, ay, lx, ly, letters[k]))
    return "".join(out)


# --------------------------------------------------------------------------- Question Assembly Helpers
def pick(seed: int, seq: Sequence[Any]) -> Any:
    return seq[seed % len(seq)]


def pick_letters(r: random.Random, keys: Sequence[str]) -> Dict[str, str]:
    return dict(zip(keys, r.sample(POINTER_LETTERS, len(keys))))


def T(stem: str, correct: str, wrong: Sequence[str], why: str, hint: str, svg: Optional[str] = None,
      alt: str = "Animal nutrition biological diagram") -> Dict[str, Any]:
    return {"stem": stem, "correct": correct, "wrong": list(wrong), "why": why, "hint": hint, "svg": svg, "alt": alt}


def num_wrong(correct: float, cands: Sequence[float], fmt: Callable[[float], str]) -> List[str]:
    out: List[str] = []
    for c in cands:
        if c > 0 and abs(c - correct) > 1e-9 and fmt(c) not in out and fmt(c) != fmt(correct):
            out.append(fmt(c))
    return out


def finish(seed: int, num: int, slug: str, item: Dict[str, Any], modality: str, tags: List[str],
           marks: int = 2) -> Dict[str, Any]:
    r = random.Random(seed * 8191 + num * 982451)
    correct = str(item["correct"])
    wrong: List[str] = []
    for w in item["wrong"]:
        w = str(w)
        if w != correct and w not in wrong:
            wrong.append(w)
    if len(wrong) > 3:
        wrong = r.sample(wrong, 3)
    options = [correct] + wrong
    r.shuffle(options)
    stem = item["stem"]
    why = item["why"]
    qid = f"{num:02d}_{slug}"
    q: Dict[str, Any] = {
        "id": f"ls11_nutrition_{seed}_{num:02d}",
        "archetype": qid,
        "subskill": qid,
        "mode": f"elementary_{slug}",
        "topic": TOPIC,
        "subject": "Life Sciences",
        "grade": GRADE,
        "term": TERM,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": modality,
        "question_type": "mcq",
        "prompt": stem,
        "question_text": stem,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": list(tags),
        "hints": [
            "Review the human digestive tract, dentition, and enzyme mechanisms.",
            item["hint"] if len(str(item.get("hint", "")).strip()) >= 15 else f"Apply the physiological rule: {str(item.get('hint', '')).strip()}",
            "Eliminate options that confuse mechanical digestion, enzyme specificity, or absorption pathways.",
        ],
        "marks": marks,
        "marking_schema": {
            "total_marks": marks,
            "teacher_editable": True,
            "criteria": [{"description": f"Selects: {correct}", "marks": marks}],
        },
        "worked_solution": (
            "Step 1: Identify the physiological, histological, or dietary principle.\n"
            f"Step 2: {why}\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify the relevant digestive anatomy or physiological stage.",
            f"Step 2: {why}",
            f"Step 3: Select: {correct}.",
        ],
    }
    if item.get("svg"):
        q["diagram_spec"] = {
            "kind": "inline_svg",
            "svg": item["svg"],
            "diagram_role": "context",
            "alt_text": item.get("alt", "Animal nutrition diagram"),
        }
    return q


def label_item(seed: int, r: random.Random, parts: Sequence[Tuple[str, str, str]],
               svg_fn: Callable[..., str], svg_kw: Optional[Dict[str, Any]] = None,
               alt: str = "Labelled animal nutrition diagram with pointers", extra_names: Sequence[str] = (),
               noun: str = "structure") -> Dict[str, Any]:
    import inspect
    keys = [p[0] for p in parts]
    letters = pick_letters(r, keys)
    kw = dict(svg_kw or {})
    sig = inspect.signature(svg_fn)
    params = list(sig.parameters.keys())
    if params and params[0] == "kind" and "kind" in kw:
        k_val = kw.pop("kind")
        svg = svg_fn(k_val, letters, r, **kw)
    else:
        svg = svg_fn(letters, r, **kw)
    idx = seed % len(parts)
    key, name, func = parts[idx]
    if (seed // len(parts) + seed) % 2 == 0:
        stem = f"Identify the {noun} indicated by pointer **{letters[key]}**."
        wrong = [p[1] for p in parts if p[0] != key] + list(extra_names)
        correct = name
        why = f"Pointer {letters[key]} marks the {name}, which {func}."
        hint = f"Focus on which {noun} {func}."
    else:
        stem = f"Which pointer indicates the {noun} that {func}?"
        correct = f"Pointer {letters[key]}"
        wrong = [f"Pointer {letters[p[0]]}" for p in parts if p[0] != key]
        why = f"The {name} {func}, so it is indicated by pointer {letters[key]}."
        hint = f"Match the biological function '{func}' to the correct pointer."
    return T(stem, correct, wrong, why, hint, svg, alt)


# --------------------------------------------------------------------------- Curated Plate Builders
def build_curated_plate_question(seed: int, master: str, data: Dict[str, Any],
                                 target_key: str, r: random.Random) -> Dict[str, Any]:
    """Generates a Campbell curated anatomical plate question with dynamic pin isolation."""
    anchors = data.get("anchors", {})
    allowed_keys = list(anchors.keys())
    if target_key not in allowed_keys:
        target_key = r.choice(allowed_keys)
    target = anchors[target_key]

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

    correct_ans = f"{target['name']} — {target['description']}"
    distractor_names = [f"{anchors[k]['name']} — {anchors[k]['description']}" for k in other_keys[:3]]
    options = [correct_ans] + distractor_names
    r.shuffle(options)

    if master == "digestive_system":
        stem = f"Identify the organ designated by **Pin {target_pin}** and state its digestive or homeostatic role."
    else:
        stem = f"Identify the histological component labelled by **Pin {target_pin}** and state its nutrient absorption role."

    hints = [
        f"Pin {target_pin} is located on the {target['side']} side of the plate.",
        f"Function clue: {target['description']}",
        "Match the pin's anatomical position and digestive function on the plate to the labelled options.",
    ]
    why = f"Pin {target_pin} indicates the {target['name']}. {target['description']}"

    q: Dict[str, Any] = {
        "stem": stem,
        "correct": correct_ans,
        "wrong": distractor_names,
        "why": why,
        "hint": hints[1],
        "diagram_spec": {
            "diagram_role": "identify",
            "image_type": master,
            "master": master,
            "view": "anatomical_plate",
            "viewBox": data.get("viewBox", "0 0 600 480"),
            "grade_mask": "g11",
            "pins": pins_payload,
            "state": "static",
        },
    }
    return q


# --------------------------------------------------------------------------- 1. Dentition Comparison SVG
def dentition_svg(kind: str, letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG showing mammalian skull and dentition adaptations:
    'herbivore' (incisors, diastema, ridged grinding molars)
    'carnivore' (dagger canine, carnassial shearing pair, incisors)
    'omnivore' (human jaw with incisors, canine, premolars, molars)
    """
    j = r.randint(-2, 2)
    o: List[str] = []
    if kind == "herbivore":
        # Herbivore skull profile (sheep/cow)
        o.append(txt(210, 24, "Herbivore Dentition (e.g. Sheep / Cow)", 12, bold=True))
        # Skull outline
        o.append(pth("M50 160 Q80 80 180 80 Q240 80 320 120 Q350 150 350 180 Q320 220 220 210 Q140 210 50 180 Z", "#F5F5F5", INK, 1.8))
        # Dental pad (horny pad) on upper jaw
        o.append(rect(60, 160, 30, 8, "#8D6E63", INK, 1.5, rx=3))
        # Lower incisors biting against pad
        o.append(pth("M65 178 L65 168 L70 168 L70 178 Z", "#FFF9C4", INK, 1.2))
        o.append(pth("M72 178 L72 168 L77 168 L77 178 Z", "#FFF9C4", INK, 1.2))
        o.append(pth("M79 178 L79 168 L84 168 L84 178 Z", "#FFF9C4", INK, 1.2))
        # Diastema (wide toothless gap)
        o.append(ln(95, 175, 175, 175, "#D32F2F", 1.8, dash="4,3"))
        o.append(txt(135, 168, "Diastema gap", 9, fill="#D32F2F", italic=True))
        # Ridged cheek molars with enamel ridges
        for mx in range(185, 270, 20):
            o.append(rect(mx, 160, 16, 22 + j, "#FFF59D", INK, 1.4, rx=2))
            o.append(ln(mx + 4, 162, mx + 4, 180, INK, 1.2))
            o.append(ln(mx + 10, 162, mx + 10, 180, INK, 1.2))
        anchors = {
            "pad": (75, 164, "L"),
            "incisor": (72, 178, "L"),
            "diastema": (135, 175, "R"),
            "molar": (225, 170, "R"),
        }
    elif kind == "carnivore":
        # Carnivore skull profile (dog/cat)
        o.append(txt(210, 24, "Carnivore Dentition (e.g. Canid / Felid)", 12, bold=True))
        o.append(pth("M50 150 Q100 70 200 70 Q280 70 340 130 Q360 170 330 200 Q220 210 50 170 Z", "#FAFAFA", INK, 1.8))
        # Pointed incisors
        for ix in range(60, 78, 6):
            o.append(pth(f"M{ix} 150 L{ix+2} 158 L{ix+4} 150 Z", "#FFF9C4", INK, 1.2))
        # Large piercing canine
        o.append(pth("M85 145 L90 175 L96 145 Z", "#FFF59D", INK, 1.8))
        o.append(pth("M88 175 L93 148 L97 175 Z", "#FFF59D", INK, 1.8))
        # Carnassial shearing teeth (modified premolar/molar)
        o.append(pth("M180 150 L195 172 L210 150 L225 170 L235 150 Z", "#FFE082", INK, 1.8))
        o.append(txt(205, 188, "Carnassial shearing blade", 9, fill="#D32F2F", italic=True))
        anchors = {
            "incisor": (68, 154, "L"),
            "canine": (92, 165, "L"),
            "carnassial": (205, 160, "R"),
            "jaw": (300, 160, "R"),
        }
    else:
        # Human dental formula 2.1.2.3 (half of upper jaw)
        o.append(txt(210, 24, "Human Half-Jaw Dental Formula (2.1.2.3)", 12, bold=True))
        o.append(rect(40, 100, 340, 80, "#ECEFF1", INK, 1.8, rx=6))
        teeth = [
            ("I1", 60, "Incisor 1"), ("I2", 90, "Incisor 2"),
            ("C", 130, "Canine"),
            ("PM1", 175, "Premolar 1"), ("PM2", 215, "Premolar 2"),
            ("M1", 265, "Molar 1"), ("M2", 305, "Molar 2"), ("M3", 345, "Molar 3 (Wisdom)"),
        ]
        for t_code, tx, t_name in teeth:
            w = 18 if t_code.startswith("I") or t_code == "C" else (24 if "PM" in t_code else 28)
            o.append(rect(tx - w / 2, 120, w, 40, "#FFFDE7", INK, 1.4, rx=3))
            o.append(txt(tx, 144, t_code, 10, bold=True))
        o.append(txt(75, 175, "2 Incisors", 9, fill=BLUE))
        o.append(txt(130, 175, "1 Canine", 9, fill=RED))
        o.append(txt(195, 175, "2 Premolars", 9, fill=ORANGE))
        o.append(txt(305, 175, "3 Molars", 9, fill=PURPLE))
        anchors = {
            "incisor": (75, 135, "L"),
            "canine": (130, 135, "L"),
            "premolar": (195, 135, "R"),
            "molar": (305, 135, "R"),
        }

    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 240)


# --------------------------------------------------------------------------- 2. Tooth Anatomy SVG
def tooth_anatomy_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG showing longitudinal cross-section of a human molar tooth."""
    j = r.randint(-2, 2)
    cx, cy = 210, 140
    o: List[str] = [txt(210, 22, "Human Molar Tooth Cross-Section", 12, bold=True)]

    # Crown & Root outer shape
    o.append(pth(f"M{cx-55} {cy+80} L{cx-50} {cy-10} Q{cx-55} {cy-70} {cx-25} {cy-65} Q{cx} {cy-50} {cx+25} {cy-65} Q{cx+55} {cy-70} {cx+50} {cy-10} L{cx+55} {cy+80} Q{cx+35} {cy+85} {cx+25} {cy+20} Q{cx} {cy+35} {cx-25} {cy+20} Q{cx-35} {cy+85} {cx-55} {cy+80} Z", "#FFF9C4", INK, 2))

    # Enamel cap (outermost layer on crown)
    o.append(pth(f"M{cx-50} {cy-10} Q{cx-55} {cy-70} {cx-25} {cy-65} Q{cx} {cy-50} {cx+25} {cy-65} Q{cx+55} {cy-70} {cx+50} {cy-10} Q{cx+35} {cy-25} {cx} {cy-25} Q{cx-35} {cy-25} {cx-50} {cy-10} Z", "#E0F7FA", INK, 1.5))

    # Dentine layer
    o.append(pth(f"M{cx-38} {cy-5} Q{cx-40} {cy-45} {cx-18} {cy-42} Q{cx} {cy-35} {cx+18} {cy-42} Q{cx+40} {cy-45} {cx+38} {cy-5} L{cx+38} {cy+60} L{cx+22} {cy+15} L{cx-22} {cy+15} L{cx-38} {cy+60} Z", "#FFF59D", INK, 1.2))

    # Pulp cavity containing blood vessels & nerves
    o.append(pth(f"M{cx-18} {cy-5} Q{cx} {cy-20} {cx+18} {cy-5} L{cx+12} {cy+45} L{cx+8} {cy+75} L{cx+3} {cy+75} L{cx+6} {cy+40} L{cx-6} {cy+40} L{cx-3} {cy+75} L{cx-8} {cy+75} L{cx-12} {cy+45} Z", "#FFCDD2", RED, 1.4))

    # Gum tissue (gingiva)
    o.append(pth(f"M70 {cy+10} Q{cx-50} {cy-5} {cx-50} {cy+15} L{cx-50} {cy+60} L70 {cy+60} Z", "#F8BBD0", "#C2185B", 1.4))
    o.append(pth(f"M350 {cy+10} Q{cx+50} {cy-5} {cx+50} {cy+15} L{cx+50} {cy+60} L350 {cy+60} Z", "#F8BBD0", "#C2185B", 1.4))

    # Cementum & periodontal ligament
    o.append(pth(f"M{cx-52} {cy+15} L{cx-56} {cy+80}", "#8D6E63", 2, dash="3,2"))
    o.append(pth(f"M{cx+52} {cy+15} L{cx+56} {cy+80}", "#8D6E63", 2, dash="3,2"))

    anchors = {
        "enamel": (cx + 35, cy - 45, "R"),
        "dentine": (cx - 28, cy - 15, "L"),
        "pulp": (cx, cy + 10, "R"),
        "gum": (cx - 70, cy + 30, "L"),
        "root": (cx + 42, cy + 70, "R"),
        "cementum": (cx - 52, cy + 60, "L"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 260)


# --------------------------------------------------------------------------- 3. Oesophageal Peristalsis SVG
def peristalsis_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG showing involuntary wave-like muscular contraction (peristalsis) moving bolus."""
    cx, cy = 210, 130
    o: List[str] = [txt(210, 22, "Oesophageal Peristalsis (Smooth Muscle Wave)", 12, bold=True)]

    # Oesophagus tube walls with constricted section above bolus and dilated section at bolus
    # Upper constricted (circular muscle contracted)
    o.append(pth(f"M80 80 L{cx-60} 80 Q{cx-10} 100 {cx+20} 70 L340 70", "none", "#D32F2F", 3))
    o.append(pth(f"M80 180 L{cx-60} 180 Q{cx-10} 160 {cx+20} 190 L340 190", "none", "#D32F2F", 3))

    # Food bolus inside lumen
    o.append(ell(cx + 35, cy, 32, 24, "#FFE082", "#FFA000", 2))
    o.append(txt(cx + 35, cy + 4, "Food Bolus", 9, bold=True))

    # Direction of peristalsis arrow
    o.append(pth(f"M{cx-80} {cy} L{cx-30} {cy}", "none", BLUE, 2.5))
    o.append(f'<polygon points="{cx-30},{cy} {cx-38},{cy-5} {cx-38},{cy+5}" fill="{BLUE}"/>')
    o.append(txt(cx - 55, cy - 8, "Peristaltic wave direction", 9, fill=BLUE, italic=True))

    # Contraction force arrows squeezing behind bolus
    o.append(f'<polygon points="{cx-15},{cy-25} {cx-18},{cy-35} {cx-12},{cy-35}" fill="{RED}"/>')
    o.append(f'<polygon points="{cx-15},{cy+25} {cx-18},{cy+35} {cx-12},{cy+35}" fill="{RED}"/>')
    o.append(txt(cx - 20, cy - 42, "Circular muscle contracts", 9, fill=RED, bold=True))
    o.append(txt(cx + 70, cy + 45, "Longitudinal muscle relaxes / lumen widens", 9, fill=GREEN, bold=True))

    anchors = {
        "bolus": (cx + 35, cy - 20, "R"),
        "contract": (cx - 15, 95, "L"),
        "relax": (cx + 60, 185, "R"),
        "wall": (110, 80, "L"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 240)


# --------------------------------------------------------------------------- 4. Enzyme pH Optimum Curves SVG
def enzyme_ph_curves_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG showing rate of reaction vs pH for Pepsin (pH 2), Salivary Amylase (pH 7), Trypsin (pH 8)."""
    x0, y0 = 60, 210
    x_max, y_max = 380, 40
    o: List[str] = [txt(210, 22, "Digestive Enzyme Activity as a Function of pH", 12, bold=True)]

    # Axes
    o.append(ln(x0, y0, x_max, y0, INK, 1.8))
    o.append(ln(x0, y0, x0, y_max, INK, 1.8))
    o.append(txt(x0 - 10, y_max + 10, "Rate of Reaction", 10, "end", bold=True))
    o.append(txt((x0 + x_max) / 2, y0 + 28, "pH Value", 11, bold=True))

    # pH ticks 1 to 11
    dx = (x_max - x0 - 30) / 10
    for p in range(1, 11):
        xp = x0 + p * dx
        o.append(ln(xp, y0, xp, y0 + 5, INK, 1.2))
        o.append(txt(xp, y0 + 16, str(p), 9))

    # Curve 1: Pepsin (peak at pH 2)
    xp1 = x0 + 2 * dx
    p1 = f"M{x0} {y0} Q{xp1 - 20} {y0 - 20} {xp1} 60 Q{xp1 + 20} {y0 - 20} {x0 + 4 * dx} {y0}"
    o.append(pth(p1, "none", RED, 2.4))
    o.append(txt(xp1, 50, "Pepsin (Stomach)", 9, fill=RED, bold=True))

    # Curve 2: Salivary Amylase (peak at pH 6.8 - 7.0)
    xp2 = x0 + 7 * dx
    p2 = f"M{x0 + 4.5 * dx} {y0} Q{xp2 - 25} {y0 - 30} {xp2} 65 Q{xp2 + 25} {y0 - 30} {x0 + 9.5 * dx} {y0}"
    o.append(pth(p2, "none", GREEN, 2.4))
    o.append(txt(xp2, 55, "Salivary Amylase (Mouth)", 9, fill=GREEN, bold=True))

    # Curve 3: Trypsin (peak at pH 8.0 - 8.5)
    xp3 = x0 + 8.2 * dx
    p3 = f"M{x0 + 5.8 * dx} {y0} Q{xp3 - 22} {y0 - 25} {xp3} 70 Q{xp3 + 22} {y0 - 25} {x0 + 10.5 * dx} {y0}"
    o.append(pth(p3, "none", BLUE, 2.4))
    o.append(txt(xp3 + 10, 85, "Trypsin (Duodenum)", 9, fill=BLUE, bold=True))

    anchors = {
        "pepsin": (xp1, 60, "L"),
        "amylase": (xp2, 65, "L"),
        "trypsin": (xp3, 70, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 250)


# --------------------------------------------------------------------------- 5. Enzyme Temperature Optimum Curve SVG
def enzyme_temp_curve_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG showing rate of reaction vs Temperature (°C), highlighting optimum (37°C) and denaturation."""
    x0, y0 = 60, 210
    x_max, y_max = 380, 40
    o: List[str] = [txt(210, 22, "Effect of Temperature on Digestive Enzyme Activity", 12, bold=True)]

    o.append(ln(x0, y0, x_max, y0, INK, 1.8))
    o.append(ln(x0, y0, x0, y_max, INK, 1.8))
    o.append(txt(x0 - 10, y_max + 10, "Enzyme Activity Rate", 10, "end", bold=True))
    o.append(txt((x0 + x_max) / 2, y0 + 28, "Temperature (°C)", 11, bold=True))

    # Ticks 0, 10, 20, 30, 40, 50, 60
    temps = [0, 10, 20, 30, 37, 40, 50, 60]
    dx = (x_max - x0 - 40) / 60
    for t_val in [0, 10, 20, 30, 40, 50, 60]:
        xp = x0 + t_val * dx
        o.append(ln(xp, y0, xp, y0 + 5, INK, 1.2))
        o.append(txt(xp, y0 + 16, str(t_val), 9))

    # Optimum point (37°C)
    x_opt = x0 + 37 * dx
    y_opt = 65

    # Bell curve: rising gradually then dropping precipitously above 45°C
    curve = f"M{x0} {y0} Q{x0 + 20 * dx} {y0 - 20} {x_opt - 10} {y_opt + 10} Q{x_opt} {y_opt} {x_opt} {y_opt} Q{x_opt + 6 * dx} {y_opt + 10} {x0 + 48 * dx} {y0 - 20} L{x0 + 55 * dx} {y0}"
    o.append(pth(curve, "none", PURPLE, 2.5))

    # Vertical dotted line at optimum
    o.append(ln(x_opt, y0, x_opt, y_opt, PURPLE, 1.4, dash="4,3"))
    o.append(txt(x_opt, y_opt - 10, "Optimum (37 °C)", 9, fill=PURPLE, bold=True))

    # Denaturation callout
    x_denat = x0 + 48 * dx
    o.append(txt(x_denat + 20, 140, "Thermal Denaturation", 9, fill=RED, italic=True))

    anchors = {
        "optimum": (x_opt, y_opt, "L"),
        "denature": (x_denat, 160, "R"),
        "kinetic": (x0 + 20 * dx, 170, "L"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 250)


# --------------------------------------------------------------------------- 6. Blood Glucose Negative Feedback Loop SVG
def blood_glucose_loop_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG diagram representing the dual negative feedback loop of blood glucose control."""
    cx, cy = 210, 135
    o: List[str] = [txt(210, 20, "Homeostatic Control of Blood Glucose (Negative Feedback)", 12, bold=True)]

    # Central normal blood glucose box
    o.append(rect(cx - 70, cy - 18, 140, 36, "#E8F5E9", GREEN, 1.8, rx=4))
    o.append(txt(cx, cy + 4, "Normal Blood Glucose (3.5 - 5.5 mmol/L)", 8.5, bold=True, fill=GREEN))

    # Upper cycle: Hyperglycaemia (High glucose)
    o.append(rect(cx - 75, 42, 150, 28, "#FFF3E0", ORANGE, 1.4, rx=4))
    o.append(txt(cx, 58, "High Blood Glucose (after meal)", 9, bold=True, fill=ORANGE))
    # Arrow to beta cells
    o.append(ln(cx + 75, 56, 340, 56, ORANGE, 1.4))
    o.append(ln(340, 56, 340, 85, ORANGE, 1.4))
    o.append(rect(275, 85, 130, 26, "#E1F5FE", BLUE, 1.4, rx=3))
    o.append(txt(340, 101, "Pancreas: Beta Cells", 9, bold=True, fill=BLUE))
    # Arrow to Insulin
    o.append(ln(340, 111, 340, 130, BLUE, 1.4))
    o.append(txt(340, 144, "Secretes INSULIN", 9, bold=True, fill=BLUE))
    # Arrow returning to normal
    o.append(ln(340, 152, 340, 175, BLUE, 1.4))
    o.append(ln(340, 175, cx + 70, cy + 10, GREEN, 1.4))

    # Lower cycle: Hypoglycaemia (Low glucose)
    o.append(rect(cx - 75, 205, 150, 28, "#FFEBEE", RED, 1.4, rx=4))
    o.append(txt(cx, 221, "Low Blood Glucose (fasting/exercise)", 9, bold=True, fill=RED))
    # Arrow to alpha cells
    o.append(ln(cx - 75, 219, 75, 219, RED, 1.4))
    o.append(ln(75, 219, 75, 190, RED, 1.4))
    o.append(rect(15, 164, 130, 26, "#F3E5F5", PURPLE, 1.4, rx=3))
    o.append(txt(80, 180, "Pancreas: Alpha Cells", 9, bold=True, fill=PURPLE))
    # Arrow to Glucagon
    o.append(ln(80, 164, 80, 145, PURPLE, 1.4))
    o.append(txt(80, 138, "Secretes GLUCAGON", 9, bold=True, fill=PURPLE))
    # Arrow returning to normal
    o.append(ln(80, 126, 80, 105, PURPLE, 1.4))
    o.append(ln(80, 105, cx - 70, cy - 10, GREEN, 1.4))

    anchors = {
        "beta": (340, 98, "R"),
        "insulin": (340, 144, "R"),
        "alpha": (80, 177, "L"),
        "glucagon": (80, 138, "L"),
        "normal": (cx, cy - 18, "L"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 260)


# --------------------------------------------------------------------------- 7. Glucose Tolerance Test Curve SVG
def glucose_tolerance_svg(fasting_g: float, peak_g: float, is_diabetic: bool, r: random.Random) -> str:
    """Vector SVG showing blood glucose response (mmol/L) over 2.5 hours after 75g oral glucose load."""
    x0, y0 = 60, 210
    x_max, y_max = 380, 40
    o: List[str] = [txt(210, 22, "Oral Glucose Tolerance Test (OGTT) Curve", 12, bold=True)]

    # Axes
    o.append(ln(x0, y0, x_max, y0, INK, 1.8))
    o.append(ln(x0, y0, x0, y_max, INK, 1.8))
    o.append(txt(x0 - 10, y_max + 10, "Blood Glucose (mmol/L)", 9.5, "end", bold=True))
    o.append(txt((x0 + x_max) / 2, y0 + 26, "Time after Glucose Ingestion (Hours)", 10, bold=True))

    # Time ticks: 0, 0.5, 1.0, 1.5, 2.0, 2.5
    hours = [0, 0.5, 1.0, 1.5, 2.0, 2.5]
    dx = (x_max - x0 - 30) / 2.5
    for h in hours:
        xp = x0 + h * dx
        o.append(ln(xp, y0, xp, y0 + 5, INK, 1.2))
        o.append(txt(xp, y0 + 16, f"{h:.1f}", 9))

    # Glucose ticks: 0, 5, 10, 15 mmol/L
    dy = (y0 - y_max - 20) / 15
    for g in [0, 5, 7, 10, 11.1, 15]:
        yp = y0 - g * dy
        o.append(ln(x0 - 5, yp, x0, yp, INK, 1.2))
        o.append(txt(x0 - 8, yp + 4, f"{g:.1f}" if "." in str(g) else str(g), 8.5, "end"))

    # Diabetic threshold dashed line at 11.1 mmol/L
    y_thresh = y0 - 11.1 * dy
    o.append(ln(x0, y_thresh, x_max, y_thresh, RED, 1.2, dash="4,3"))
    o.append(txt(x_max - 40, y_thresh - 6, "Diabetic 2h threshold (11.1)", 8, fill=RED, italic=True))

    # Normal upper limit line at 7.8 mmol/L
    y_norm = y0 - 7.8 * dy
    o.append(ln(x0, y_norm, x_max, y_norm, GREEN, 1.2, dash="4,3"))
    o.append(txt(x_max - 40, y_norm - 6, "Normal 2h limit (7.8)", 8, fill=GREEN, italic=True))

    # Test curve
    y_fast = y0 - fasting_g * dy
    y_pk = y0 - peak_g * dy
    x_pk = x0 + 1.0 * dx

    if is_diabetic:
        y_2h = y0 - (peak_g - 1.5) * dy
        path = f"M{x0} {y_fast} Q{x_pk - 20} {y_pk} {x_pk} {y_pk} Q{x_pk + 30} {y_pk + 10} {x0 + 2.0*dx} {y_2h} L{x0 + 2.5*dx} {y_2h + 10}"
        col = RED
        lbl = "Patient Curve (Impaired / Diabetic)"
    else:
        y_2h = y0 - (fasting_g + 0.3) * dy
        path = f"M{x0} {y_fast} Q{x_pk - 25} {y_pk} {x_pk} {y_pk} Q{x_pk + 25} {y_pk + 50} {x0 + 2.0*dx} {y_2h} L{x0 + 2.5*dx} {y_fast}"
        col = BLUE
        lbl = "Patient Curve (Normal Homeostasis)"

    o.append(pth(path, "none", col, 2.5))
    o.append(circ(x0, y_fast, 4, col, INK, 1))
    o.append(circ(x_pk, y_pk, 4, col, INK, 1))
    o.append(circ(x0 + 2.0 * dx, y0 - (peak_g - 1.5 if is_diabetic else fasting_g + 0.3) * dy, 4, col, INK, 1))
    o.append(txt(210, 45, lbl, 10, fill=col, bold=True))

    return svg_wrap("".join(o), 250)


# --------------------------------------------------------------------------- 8. Nutritional Deficiencies Bar SVG
def malnutrition_bar_svg(names: Sequence[str], values: Sequence[float], ytitle: str, r: random.Random) -> str:
    """Vector SVG bar chart comparing nutritional parameters across cohorts."""
    x0, y0 = 60, 200
    x_max, y_max = 380, 40
    o: List[str] = [txt(210, 22, "Nutritional and Anthropometric Data", 12, bold=True)]

    o.append(ln(x0, y0, x_max, y0, INK, 1.8))
    o.append(ln(x0, y0, x0, y_max, INK, 1.8))
    o.append(txt(x0 - 10, y_max + 10, ytitle, 9.5, "end", bold=True))

    vmax = max(values) * 1.25 if values else 100
    n = len(names)
    w_bar = (x_max - x0 - 20) / n * 0.6
    colors = [RED, BLUE, GREEN, ORANGE, PURPLE]

    for idx, (name, val) in enumerate(zip(names, values)):
        xp = x0 + (idx + 0.5) * ((x_max - x0 - 20) / n) + 10
        h_bar = (val / vmax) * (y0 - y_max - 20)
        yp = y0 - h_bar
        col = colors[idx % len(colors)]
        o.append(rect(xp - w_bar / 2, yp, w_bar, h_bar, col, INK, 1.2, rx=2))
        o.append(txt(xp, yp - 6, f"{val:.1f}" if isinstance(val, float) else str(val), 9, bold=True))
        o.append(txt(xp, y0 + 15, name, 8.5, bold=True))

    return svg_wrap("".join(o), 240)

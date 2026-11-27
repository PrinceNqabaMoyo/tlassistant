"""Grade 11 Life Sciences: Gaseous Exchange Common Module.

Provides shared constants, vector SVG generators, Campbell curated plate integration,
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

TOPIC = "Gaseous exchange"
GRADE = 11
TERM = 3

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


ALVEOLUS_DATA = _load_anchors("alveolus_gas_exchange")


def _make_ref(seed: int, key: str, index: int) -> str:
    raw = f"{seed}_{key}_{index}_gas_exchange_salt"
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
      alt: str = "Gaseous exchange biological diagram") -> Dict[str, Any]:
    return {"stem": stem, "correct": correct, "wrong": list(wrong), "why": why, "hint": hint, "svg": svg, "alt": alt}


def num_wrong(correct: float, cands: Sequence[float], fmt: Callable[[float], str]) -> List[str]:
    out: List[str] = []
    for c in cands:
        if c > 0 and abs(c - correct) > 1e-9 and fmt(c) not in out and fmt(c) != fmt(correct):
            out.append(fmt(c))
    return out


def finish(seed: int, num: int, slug: str, item: Dict[str, Any], modality: str, tags: List[str],
           marks: int = 2) -> Dict[str, Any]:
    r = random.Random(seed * 7331 + num * 91939)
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
        "id": f"ls11_gas_{seed}_{num:02d}",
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
            "Review respiratory surface adaptations, ventilation mechanics, and gas transport.",
            item["hint"] if len(str(item.get("hint", "")).strip()) >= 15 else f"Apply the respiratory principle: {str(item.get('hint', '')).strip()}",
            "Eliminate options that reverse pressure gradients, muscle actions, or gas-exchange surfaces.",
        ],
        "marks": marks,
        "marking_schema": {
            "total_marks": marks,
            "teacher_editable": True,
            "criteria": [{"description": f"Selects: {correct}", "marks": marks}],
        },
        "worked_solution": (
            "Step 1: Identify the respiratory organ, ventilation stage, or physiological mechanism.\n"
            f"Step 2: {why}\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify the anatomical or physiological criteria.",
            f"Step 2: {why}",
            f"Step 3: Select: {correct}.",
        ],
    }
    if item.get("diagram_spec"):
        q["diagram_spec"] = item["diagram_spec"]
    elif item.get("svg"):
        q["diagram_spec"] = {
            "kind": "inline_svg",
            "svg": item["svg"],
            "diagram_role": "context",
            "alt_text": item.get("alt", "Gaseous exchange diagram"),
        }
    return q


def label_item(seed: int, r: random.Random, parts: Sequence[Tuple[str, str, str]],
               svg_fn: Callable[..., str], svg_kw: Optional[Dict[str, Any]] = None,
               alt: str = "Labelled gaseous exchange diagram with pointers", extra_names: Sequence[str] = (),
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
                                 target_key: str, r: random.Random,
                                 stem_template: Optional[str] = None) -> Dict[str, Any]:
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

    if stem_template:
        stem = stem_template.format(target_pin=target_pin)
    else:
        stem = f"Identify the pulmonary structure designated by **Pin {target_pin}** and state its function in alveolar gaseous exchange."

    hints = [
        f"Pin {target_pin} is located on the {target['side']} side of the alveolar-capillary barrier.",
        f"Function clue: {target['description']}",
        "Match the pin's position along the respiratory membrane to its gas-exchange role.",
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
            "view": "microscopic_alveolus_diffusion",
            "viewBox": data.get("viewBox", "0 0 600 480"),
            "grade_mask": "g11",
            "pins": pins_payload,
            "state": "static",
        },
    }
    return q


# --------------------------------------------------------------------------- 1. Countercurrent vs Concurrent Gill Flow SVG
def countercurrent_flow_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG diagram illustrating countercurrent exchange in fish gill lamellae vs concurrent flow."""
    o: List[str] = [txt(210, 22, "Fish Gill Countercurrent Gas Exchange Mechanism", 12, bold=True)]

    # Upper panel: Countercurrent Flow (Water & Blood in opposite directions)
    o.append(rect(40, 45, 340, 75, "#E3F2FD", BLUE, 1.4, rx=4))
    o.append(txt(50, 62, "Water Flow (100% -> 15% O2 saturation)", 9, "start", fill=BLUE, bold=True))
    o.append(ln(50, 72, 360, 72, BLUE, 2.5))
    o.append(f'<polygon points="360,72 352,68 352,76" fill="{BLUE}"/>')
    # Percentage gradient water
    for x, pct in [(60, "100%"), (135, "75%"), (210, "50%"), (285, "30%"), (340, "15%")]:
        o.append(txt(x, 83, pct, 8.5, fill=BLUE))

    # Blood flow in opposite direction (bottom of panel)
    o.append(txt(50, 105, "Blood Flow (85% <- 5% O2 saturation)", 9, "start", fill=RED, bold=True))
    o.append(ln(360, 95, 50, 95, RED, 2.5))
    o.append(f'<polygon points="50,95 58,91 58,99" fill="{RED}"/>')
    # Percentage gradient blood
    for x, pct in [(60, "85%"), (135, "60%"), (210, "35%"), (285, "15%"), (340, "5%")]:
        o.append(txt(x, 114, pct, 8.5, fill=RED))

    # Diffusion arrows between water and blood along entire length
    for x in [80, 150, 220, 290]:
        o.append(ln(x, 75, x, 92, GREEN, 1.6, dash="3,2"))
        o.append(f'<polygon points="{x},92 {x-3},86 {x+3},86" fill="{GREEN}"/>')
    o.append(txt(210, 132, "Concentration gradient maintained along entire length -> >80% O2 extracted", 8.5, fill=GREEN, bold=True))

    # Lower panel: Concurrent flow (Water and blood in same direction)
    o.append(rect(40, 145, 340, 75, "#FFEBEE", RED, 1.4, rx=4))
    o.append(txt(50, 160, "Concurrent Flow (Theoretical: Same Direction)", 9, "start", fill=MUTED, bold=True))
    o.append(ln(50, 172, 360, 172, BLUE, 2))
    o.append(f'<polygon points="360,172 352,168 352,176" fill="{BLUE}"/>')
    o.append(ln(50, 195, 360, 195, RED, 2))
    o.append(f'<polygon points="360,195 352,191 352,199" fill="{RED}"/>')
    o.append(txt(210, 212, "Equilibrium reached at 50% saturation -> net diffusion ceases", 8.5, fill=RED, bold=True))

    anchors = {
        "counter": (210, 85, "R"),
        "water": (355, 72, "R"),
        "blood": (55, 95, "L"),
        "concurrent": (210, 185, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 245)


# --------------------------------------------------------------------------- 2. Ventilation Mechanics (Inhalation vs Exhalation) SVG
def ventilation_mechanics_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG showing comparative thoracic states: Inhalation vs Exhalation."""
    o: List[str] = [txt(210, 20, "Human Ventilation Mechanics: Inhalation vs Exhalation", 12, bold=True)]

    # Left: Inhalation
    cx1 = 120
    o.append(txt(cx1, 42, "INHALATION (Active)", 11, bold=True, fill=BLUE))
    # Ribcage expanded upwards & outwards
    o.append(pth(f"M{cx1-60} 140 Q{cx1-70} 70 {cx1} 65 Q{cx1+70} 70 {cx1+60} 140 Q{cx1+40} 175 {cx1} 175 Q{cx1-40} 175 {cx1-60} 140 Z", "#E1F5FE", BLUE, 2))
    # Flattened diaphragm
    o.append(pth(f"M{cx1-55} 165 Q{cx1} 170 {cx1+55} 165", "none", "#D32F2F", 3.5))
    o.append(txt(cx1, 186, "Diaphragm FLATTENS", 8.5, bold=True, fill=RED))
    # Arrows outward on ribs
    o.append(pth(f"M{cx1-50} 105 L{cx1-68} 105", "none", BLUE, 2))
    o.append(f'<polygon points="{cx1-68},105 {cx1-60},101 {cx1-60},109" fill="{BLUE}"/>')
    o.append(pth(f"M{cx1+50} 105 L{cx1+68} 105", "none", BLUE, 2))
    o.append(f'<polygon points="{cx1+68},105 {cx1+60},101 {cx1+60},109" fill="{BLUE}"/>')
    # Pressure callout
    o.append(txt(cx1, 110, "Thorax Vol INCREASED", 8, bold=True))
    o.append(txt(cx1, 124, "Pressure DECREASED", 8, bold=True, fill=BLUE))
    o.append(txt(cx1, 138, "(Palv < Patm)", 8, italic=True))

    # Right: Exhalation
    cx2 = 300
    o.append(txt(cx2, 42, "EXHALATION (Passive at rest)", 11, bold=True, fill=MUTED))
    # Ribcage relaxed downwards & inwards
    o.append(pth(f"M{cx2-45} 140 Q{cx2-55} 80 {cx2} 75 Q{cx2+55} 80 {cx2+45} 140 Q{cx2+30} 165 {cx2} 165 Q{cx2-30} 165 {cx2-45} 140 Z", "#FAFAFA", INK, 1.8))
    # Domed diaphragm
    o.append(pth(f"M{cx2-45} 160 Q{cx2} 130 {cx2+45} 160", "none", "#D32F2F", 3.5))
    o.append(txt(cx2, 186, "Diaphragm DOMES UP", 8.5, bold=True, fill=RED))
    # Arrows inward on ribs
    o.append(pth(f"M{cx2-60} 105 L{cx2-48} 105", "none", INK, 2))
    o.append(f'<polygon points="{cx2-48},105 {cx2-54},101 {cx2-54},109" fill="{INK}"/>')
    o.append(pth(f"M{cx2+60} 105 L{cx2+48} 105", "none", INK, 2))
    o.append(f'<polygon points="{cx2+48},105 {cx2+54},101 {cx2+54},109" fill="{INK}"/>')
    # Pressure callout
    o.append(txt(cx2, 105, "Thorax Vol DECREASED", 8, bold=True))
    o.append(txt(cx2, 118, "Pressure INCREASED", 8, bold=True, fill=RED))
    o.append(txt(cx2, 130, "(Palv > Patm)", 8, italic=True))

    anchors = {
        "flatten": (cx1, 168, "R"),
        "dome": (cx2, 140, "R"),
        "in_rib": (cx1 - 65, 105, "L"),
        "ex_rib": (cx2 + 55, 105, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 240)


# --------------------------------------------------------------------------- 3. Bell Jar Breathing Model SVG
def bell_jar_model_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG representing the bell jar and rubber sheet breathing model."""
    cx, cy = 210, 130
    o: List[str] = [txt(210, 20, "Bell Jar and Rubber Sheet Breathing Model", 12, bold=True)]

    # Glass bell jar body
    o.append(pth(f"M{cx-80} 200 L{cx-80} 80 Q{cx-80} 45 {cx-25} 45 L{cx-25} 35 L{cx+25} 35 L{cx+25} 45 Q{cx+80} 45 {cx+80} 80 L{cx+80} 200", "#F5F5F5", INK, 2))

    # Glass Y-tube (trachea and primary bronchi)
    o.append(rect(cx - 6, 25, 12, 45, "#E0F7FA", BLUE, 1.5))
    o.append(pth(f"M{cx} 70 L{cx-35} 115", "none", BLUE, 3))
    o.append(pth(f"M{cx} 70 L{cx+35} 115", "none", BLUE, 3))

    # Rubber balloons (lungs) attached to Y-tube tips
    o.append(ell(cx - 38, 135, 24, 30, "#FFCDD2", RED, 1.5))
    o.append(ell(cx + 38, 135, 24, 30, "#FFCDD2", RED, 1.5))

    # Rubber sheet at bottom (diaphragm) pulled down
    o.append(pth(f"M{cx-80} 200 Q{cx} 225 {cx+80} 200", "none", "#D32F2F", 3.5))
    # Pull handle arrow
    o.append(pth(f"M{cx} 225 L{cx} 250", "none", INK, 2))
    o.append(f'<polygon points="{cx},250 {cx-4},242 {cx+4},242" fill="{INK}"/>')
    o.append(txt(cx, 264, "Rubber sheet pulled downwards", 9, bold=True, fill=INK))

    anchors = {
        "tube": (cx, 35, "L"),
        "balloon": (cx - 38, 135, "L"),
        "jar": (cx + 80, 120, "R"),
        "sheet": (cx, 220, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 280)


# --------------------------------------------------------------------------- 4. Spirometer Volume Trace SVG
def spirometer_trace_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG line graph showing lung volume spirogram (TV, IRV, ERV, VC, RV)."""
    x0, y0 = 60, 220
    x_max, y_max = 380, 35
    o: List[str] = [txt(210, 20, "Spirometer Lung Volume and Capacity Trace (Spirogram)", 12, bold=True)]

    # Axes
    o.append(ln(x0, y0, x_max, y0, INK, 1.8))
    o.append(ln(x0, y0, x0, y_max, INK, 1.8))
    o.append(txt(x0 - 8, y_max + 10, "Lung Volume (mL)", 9.5, "end", bold=True))
    o.append(txt((x0 + x_max) / 2, y0 + 26, "Time (s)", 10, bold=True))

    # Y-axis ticks for volumes: 0, 1200 (RV), 2400 (ERV bottom), 2900 (TV peak), 5800 (IRV peak)
    dy = (y0 - y_max - 20) / 6000
    y_rv = y0 - 1200 * dy
    y_erv = y0 - 2400 * dy
    y_tv = y0 - 2900 * dy
    y_irv = y0 - 5800 * dy

    for v, lbl in [(1200, "1200 (RV)"), (2400, "2400"), (2900, "2900"), (5800, "5800 (TLC)")]:
        yp = y0 - v * dy
        o.append(ln(x0 - 4, yp, x0, yp, INK, 1.2))
        o.append(txt(x0 - 6, yp + 4, lbl, 8, "end"))
        o.append(ln(x0, yp, x_max, yp, MUTED, 1, dash="4,3"))

    # Sine waves: 2 normal tidal breaths, then deep inspiration (IRV), then maximal expiration (ERV), then tidal
    trace = (
        f"M{x0} {y_erv} "
        f"Q{x0+20} {y_tv} {x0+40} {y_erv} Q{x0+60} {y_tv} {x0+80} {y_erv} "
        f"Q{x0+120} {y_irv} {x0+160} {y_irv} "
        f"L{x0+200} {y_rv} "
        f"Q{x0+240} {y_erv} {x0+260} {y_erv} "
        f"Q{x0+280} {y_tv} {x0+300} {y_erv}"
    )
    o.append(pth(trace, "none", BLUE, 2.4))

    # Bracket callouts for TV, VC, RV
    o.append(txt(x0 + 50, y_tv - 8, "Tidal Volume (TV ~500 mL)", 8.5, fill=BLUE, bold=True))
    o.append(txt(x0 + 150, y_irv - 8, "Maximal Inspiration (IRV)", 8.5, fill=PURPLE, bold=True))
    o.append(txt(x0 + 200, y_rv - 10, "Maximal Expiration (ERV)", 8.5, fill=ORANGE, bold=True))
    o.append(rect(x0, y_rv, x_max - x0, y0 - y_rv, "#FFF3E0", "none"))
    o.append(txt(x_max - 50, (y0 + y_rv) / 2 + 4, "Residual Vol (RV)", 8.5, fill=RED, bold=True))

    anchors = {
        "tv": (x0 + 60, y_tv, "L"),
        "irv": (x0 + 140, y_irv, "R"),
        "erv": (x0 + 200, y_rv, "L"),
        "rv": (x_max - 60, (y0 + y_rv) / 2, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 260)


# --------------------------------------------------------------------------- 5. Homeostasis of Breathing (Dual Loop) SVG
def breathing_homeostasis_loop_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG representing the homeostatic negative feedback loop regulating blood CO2 and pH."""
    cx, cy = 210, 135
    o: List[str] = [txt(210, 20, "Homeostatic Regulation of Breathing (Negative Feedback)", 12, bold=True)]

    # Central normal pCO2 box
    o.append(rect(cx - 75, cy - 18, 150, 36, "#E8F5E9", GREEN, 1.8, rx=4))
    o.append(txt(cx, cy + 4, "Normal Blood pCO2 & pH (~7.40)", 9, bold=True, fill=GREEN))

    # Stimulus: elevated CO2 / acidosis
    o.append(rect(cx - 85, 42, 170, 28, "#FFEBEE", RED, 1.4, rx=4))
    o.append(txt(cx, 58, "Stimulus: Elevated pCO2 / Acidosis (H+)", 8.5, bold=True, fill=RED))
    # Arrow to receptors
    o.append(ln(cx + 85, 56, 350, 56, RED, 1.4))
    o.append(ln(350, 56, 350, 85, RED, 1.4))
    o.append(rect(280, 85, 135, 30, "#E1F5FE", BLUE, 1.4, rx=3))
    o.append(txt(347, 98, "Chemoreceptors in Medulla", 8, bold=True, fill=BLUE))
    o.append(txt(347, 108, "& Carotid / Aortic Bodies", 8, bold=True, fill=BLUE))

    # Arrow to effectors
    o.append(ln(347, 115, 347, 138, BLUE, 1.4))
    o.append(rect(275, 138, 140, 32, "#F3E5F5", PURPLE, 1.4, rx=3))
    o.append(txt(345, 150, "Impulses via Phrenic &", 8, bold=True, fill=PURPLE))
    o.append(txt(345, 162, "Intercostal Nerves", 8, bold=True, fill=PURPLE))

    # Effectors: Diaphragm & Intercostals
    o.append(ln(345, 170, 345, 195, PURPLE, 1.4))
    o.append(ln(345, 195, cx + 85, 195, PURPLE, 1.4))
    o.append(rect(cx - 85, 180, 170, 30, "#FFF3E0", ORANGE, 1.4, rx=4))
    o.append(txt(cx, 194, "Hyperventilation: Increased", 8.5, bold=True, fill=ORANGE))
    o.append(txt(cx, 204, "Breathing Rate & Depth", 8.5, bold=True, fill=ORANGE))

    # Return arrow to normal
    o.append(ln(cx - 85, 195, 45, 195, GREEN, 1.4))
    o.append(ln(45, 195, 45, cy, GREEN, 1.4))
    o.append(ln(45, cy, cx - 75, cy, GREEN, 1.4))
    o.append(f'<polygon points="{cx-75},{cy} {cx-82},{cy-4} {cx-82},{cy+4}" fill="{GREEN}"/>')
    o.append(txt(55, cy - 8, "CO2 blown off", 8, fill=GREEN, italic=True))

    anchors = {
        "stimulus": (cx, 42, "L"),
        "receptor": (347, 85, "R"),
        "nerve": (345, 140, "R"),
        "response": (cx, 195, "L"),
        "normal": (cx, cy - 18, "L"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 250)


# --------------------------------------------------------------------------- 6. Two-Flask Limewater CO2 Test SVG
def limewater_test_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG diagram illustrating the 2-flask limewater CO2 exhalation experiment."""
    o: List[str] = [txt(210, 20, "Investigation: Comparing CO2 in Inhaled vs Exhaled Air", 12, bold=True)]

    # Central mouthpiece T-tube
    cx = 210
    o.append(rect(cx - 20, 35, 40, 18, "#E0E0E0", INK, 1.5, rx=3))
    o.append(txt(cx, 47, "Mouthpiece", 8, bold=True))
    o.append(ln(cx - 15, 53, 110, 80, BLUE, 2))
    o.append(ln(cx + 15, 53, 310, 80, RED, 2))

    # Flask A (Inhaled Air)
    cx1 = 110
    o.append(pth(f"M{cx1-35} 200 L{cx1-35} 120 L{cx1-15} 90 L{cx1+15} 90 L{cx1+35} 120 L{cx1+35} 200 Z", "#E0F7FA", INK, 1.8))
    # Clear limewater in Flask A
    o.append(rect(cx1 - 32, 160, 64, 38, "#B2EBF2", "none"))
    o.append(txt(cx1, 215, "Flask A: Inhaled Air", 9, bold=True, fill=BLUE))
    o.append(txt(cx1, 180, "Remains Clear", 8.5, bold=True, fill=BLUE))

    # Flask B (Exhaled Air)
    cx2 = 310
    o.append(pth(f"M{cx2-35} 200 L{cx2-35} 120 L{cx2-15} 90 L{cx2+15} 90 L{cx2+35} 120 L{cx2+35} 200 Z", "#F5F5F5", INK, 1.8))
    # Milky limewater in Flask B (turbid precipitate)
    o.append(rect(cx2 - 32, 160, 64, 38, "#EEEEEE", "none"))
    for mx in range(cx2 - 25, cx2 + 25, 8):
        for my in range(165, 195, 8):
            o.append(circ(mx, my, 2, "#9E9E9E", "none"))
    o.append(txt(cx2, 215, "Flask B: Exhaled Air", 9, bold=True, fill=RED))
    o.append(txt(cx2, 180, "Turns Milky (CaCO3)", 8.5, bold=True, fill=RED))

    # Tubes entering flasks
    # In Flask A: short tube to mouth, long tube to atmosphere
    o.append(ln(cx1 - 8, 85, cx1 - 8, 175, BLUE, 2))  # dip tube
    o.append(ln(cx1 + 8, 85, cx1 + 8, 110, BLUE, 2))  # short tube

    # In Flask B: long tube from mouth, short tube to atmosphere
    o.append(ln(cx2 - 8, 85, cx2 - 8, 175, RED, 2))  # long tube bubbles exhaled air
    o.append(ln(cx2 + 8, 85, cx2 + 8, 110, RED, 2))  # short exhaust tube

    anchors = {
        "mouth": (cx, 35, "L"),
        "flask_a": (cx1, 140, "L"),
        "flask_b": (cx2, 140, "R"),
        "milky": (cx2, 175, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 245)

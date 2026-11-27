"""Grade 11 Life Sciences Term 1: Biodiversity of animals - shared helpers.

Grounding: curriculum_docs_auto/LifeSciences_Gr11/Term 1/03. Biodiversity of animals.md

Provides:
  * deterministic question assembly (`finish`, `T`, `pick`, `label_item`, `num_wrong`)
  * seed-varied static 2D vector SVG builders (clean exam line-art style on white background):
    - body symmetry planes (asymmetry, radial, bilateral)
    - germ layer cross-sections (diploblastic vs triploblastic)
    - coelom cross-sections (acoelomate, pseudocoelomate, coelomate)
    - gut openings (blind gut vs through-gut)
    - animal kingdom cladogram and phylogenetic trees
    - comparative phyla anatomy (sponge, cnidarian, planaria, earthworm, insect, chordate lancelet)
    - surface area to volume cube models and earthworm soil aeration burrow
Zero LLM calls; everything derives from `random.Random(seed)`.
"""

from __future__ import annotations

import math
import random
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

TOPIC = "Biodiversity of animals"
POINTER_LETTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ"

# Palette for publication exam diagrams
ECTO_COL = "#64B5F6"     # blue for ectoderm
MESO_COL = "#E57373"     # red/pink for mesoderm
ENDO_COL = "#FFF176"     # yellow for endoderm
GEL_COL = "#E0E0E0"      # grey for non-cellular mesoglea
GUT_COL = "#FFFFFF"      # white for gut lumen
COEL_COL = "#C8E6C9"     # pale green for coelomic cavity
INK = "#111827"
STROKE_DARK = "#374151"


# --------------------------------------------------------------------------- SVG Primitives
def svg_wrap(inner: str, h: int = 280) -> str:
    return (
        f'<svg viewBox="0 0 420 {h}" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" '
        f'style="background:#FFFFFF;border-radius:8px;max-width:520px">{inner}</svg>'
    )


def ell(cx, cy, rx, ry, fill, stroke=STROKE_DARK, sw=1.2, rot=0) -> str:
    t = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{t}/>'


def pth(d, fill="none", stroke=STROKE_DARK, sw=1.2) -> str:
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'


def ln(x1, y1, x2, y2, stroke=STROKE_DARK, sw=1.5) -> str:
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>'


def rct(x, y, w, h, fill, stroke=STROKE_DARK, sw=1.2, rx=0) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def circ(cx, cy, r, fill, stroke=STROKE_DARK, sw=1.2) -> str:
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def txt(x, y, s, size=10, anchor="middle", fill=INK, bold=False) -> str:
    w = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-family="Arial"{w}>{s}</text>'


def ptr(ax, ay, lx, ly, letter: str) -> str:
    return (
        ln(ax, ay, lx, ly, INK, 1.2)
        + circ(ax, ay, 2.5, INK, INK, 1)
        + circ(lx, ly, 10, "#FFFFFF", INK, 1.4)
        + txt(lx, ly + 4, letter, 12, bold=True)
    )


def pointers(anchors: Dict[str, Tuple[float, float, str]], letters: Dict[str, str]) -> str:
    out: List[str] = []
    for side, lx in (("L", 24), ("R", 396)):
        keys = sorted([k for k in letters if k in anchors and anchors[k][2] == side], key=lambda k: anchors[k][1])
        prev = -100.0
        for k in keys:
            ax, ay, _ = anchors[k]
            ly = max(ay, prev + 28, 20)
            prev = ly
            out.append(ptr(ax, ay, lx, ly, letters[k]))
    return "".join(out)


# --------------------------------------------------------------------------- Question Assembly Helpers
def pick(seed: int, seq: Sequence[Any]) -> Any:
    return seq[seed % len(seq)]


def T(stem: str, correct: str, wrong: Sequence[str], why: str, hint: str, svg: Optional[str] = None,
      alt: str = "Animal biodiversity sketch") -> Dict[str, Any]:
    return {"stem": stem, "correct": correct, "wrong": list(wrong), "why": why, "hint": hint, "svg": svg, "alt": alt}


def num_wrong(correct: float, cands: Sequence[float], fmt: Callable[[float], str]) -> List[str]:
    out: List[str] = []
    for c in cands:
        if c > 0 and abs(c - correct) > 1e-9 and fmt(c) not in out and fmt(c) != fmt(correct):
            out.append(fmt(c))
    return out


def finish(seed: int, num: int, slug: str, item: Dict[str, Any], modality: str, tags: List[str],
           marks: int = 2) -> Dict[str, Any]:
    r = random.Random(seed * 7919 + num * 104729)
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
        "id": f"ls11_animals_{seed}_{num:02d}",
        "archetype": qid,
        "subskill": qid,
        "mode": f"elementary_{slug}",
        "topic": TOPIC,
        "subject": "Life Sciences",
        "grade": 11,
        "term": 1,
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
            "Recall the body plan features (symmetry, germ layers, coelom, gut) for this group.",
            item["hint"] if len(str(item.get("hint", "")).strip()) >= 15 else f"Apply the body-plan principle: {str(item.get('hint', '')).strip()}",
            "Eliminate options that misclassify symmetry, germ layers, coelom type, or phylum traits.",
        ],
        "marks": marks,
        "marking_schema": {
            "total_marks": marks,
            "teacher_editable": True,
            "criteria": [{"description": f"Selects: {correct}", "marks": marks}],
        },
        "worked_solution": (
            "Step 1: Identify the body plan criteria and animal phylum involved.\n"
            f"Step 2: {why}\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify the anatomical or phylogenetic criteria.",
            f"Step 2: {why}",
            f"Step 3: Select: {correct}.",
        ],
    }
    if item.get("svg"):
        q["diagram_spec"] = {
            "kind": "inline_svg",
            "svg": item["svg"],
            "diagram_role": "context",
            "alt_text": item.get("alt", "Animal biology diagram"),
        }
    return q


def pick_letters(r: random.Random, keys: Sequence[str]) -> Dict[str, str]:
    return dict(zip(keys, r.sample(POINTER_LETTERS, len(keys))))


def label_item(seed: int, r: random.Random, parts: Sequence[Tuple[str, str, str]],
               svg_fn: Callable[..., str], svg_kw: Optional[Dict[str, Any]] = None,
               alt: str = "Labelled animal diagram with pointers", extra_names: Sequence[str] = (),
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


# --------------------------------------------------------------------------- 1. Cladogram of Animal Kingdom
def animal_cladogram_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Cladogram showing evolutionary milestones of Kingdom Animalia.
    letters keys can label milestones: 'tissues', 'symmetry', 'coelom', 'segmentation'
    or terminal phyla: 'porifera', 'cnidaria', 'platy', 'annelida', 'arthropoda', 'chordata'.
    """
    x0, x1 = 30, 320
    bx = [80 + r.randint(-3, 3), 135 + r.randint(-3, 3), 195 + r.randint(-3, 3), 255 + r.randint(-3, 3)]
    ys = {
        "porifera": 240,
        "cnidaria": 195,
        "platy": 150,
        "annelida": 110,
        "arthropoda": 75,
        "chordata": 40,
    }
    phyla_names = {
        "porifera": "Porifera",
        "cnidaria": "Cnidaria",
        "platy": "Platyhelminthes",
        "annelida": "Annelida",
        "arthropoda": "Arthropoda",
        "chordata": "Chordata",
    }
    o: List[str] = [ln(x0, 40, x1, 40, INK, 2.2)]
    # Main branches
    o.append(ln(bx[0], 40, bx[0], ys["porifera"], INK, 2))
    o.append(ln(bx[0], ys["porifera"], x1, ys["porifera"], INK, 2))
    o.append(ln(bx[1], 40, bx[1], ys["cnidaria"], INK, 2))
    o.append(ln(bx[1], ys["cnidaria"], x1, ys["cnidaria"], INK, 2))
    o.append(ln(bx[2], 40, bx[2], ys["platy"], INK, 2))
    o.append(ln(bx[2], ys["platy"], x1, ys["platy"], INK, 2))
    o.append(ln(bx[3], 40, bx[3], ys["annelida"], INK, 2))
    o.append(ln(bx[3], ys["annelida"], x1, ys["annelida"], INK, 2))
    # Arthropoda split near top
    o.append(ln(bx[3] + 35, 40, bx[3] + 35, ys["arthropoda"], INK, 2))
    o.append(ln(bx[3] + 35, ys["arthropoda"], x1, ys["arthropoda"], INK, 2))

    # Tips (terminal labels or pointer circles)
    for k, yy in ys.items():
        if k in letters:
            o.append(circ(x1 + 18, yy, 11, "#FFFFFF", INK, 1.4) + txt(x1 + 18, yy + 4, letters[k], 12, bold=True))
        else:
            o.append(txt(x1 + 6, yy + 4, phyla_names[k], 10, "start", bold=True))

    # Nodes / Milestones
    marks = {
        "tissues": (bx[0] + bx[1]) // 2,
        "symmetry": (bx[1] + bx[2]) // 2,
        "coelom": (bx[2] + bx[3]) // 2,
        "segmentation": bx[3] + 16,
    }
    for m_key, mx in marks.items():
        o.append(rct(mx - 2, 33, 4, 14, "#D32F2F", "#B71C1C", 1))
        if m_key in letters:
            o.append(ln(mx, 33, mx, 16, INK, 1) + circ(mx, 12, 10, "#FFFFFF", INK, 1.4) + txt(mx, 16, letters[m_key], 12, bold=True))

    o.append(txt(x0, 65, "Ancestral protist", 9, "start"))
    o.append(ln(x0, 210, x0, 255, "#D32F2F", 1.5) + txt(x0 + 6, 268, "Evolutionary Time", 9, "start"))
    return svg_wrap("".join(o), 285)


# --------------------------------------------------------------------------- 2. Body Symmetry Planes
def symmetry_planes_svg(kind: str, letters: Dict[str, str], r: random.Random) -> str:
    """Diagram showing symmetry types: 'radial' (e.g. sea anemone cross-section) or 'bilateral'."""
    j = r.randint(-4, 4)
    o: List[str] = []
    if kind == "radial":
        # Round body with central mouth and multiple cutting planes
        cx, cy, rad = 210, 140, 75 + j
        o.append(circ(cx, cy, rad, "#E1F5FE", "#0288D1", 2))
        for k in range(12):
            ang = k * math.pi / 6
            o.append(ell(round(cx + (rad + 15) * math.cos(ang), 1), round(cy + (rad + 15) * math.sin(ang), 1), 6, 12, "#81D4FA", "#0288D1", 1, round(math.degrees(ang) + 90, 1)))
        o.append(circ(cx, cy, 18, "#B3E5FC", "#0288D1", 1.5))
        o.append(txt(cx, cy + 4, "Mouth", 9))
        # Cutting planes (dashed lines passing through centre)
        for ang in (0, 45, 90, 135):
            rad_ext = rad + 35
            x1 = round(cx - rad_ext * math.cos(math.radians(ang)), 1)
            y1 = round(cy - rad_ext * math.sin(math.radians(ang)), 1)
            x2 = round(cx + rad_ext * math.cos(math.radians(ang)), 1)
            y2 = round(cy + rad_ext * math.sin(math.radians(ang)), 1)
            o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#D32F2F" stroke-width="1.4" stroke-dasharray="4,3"/>')
        o.append(txt(cx, 260, "Multiple planes cut through central axis to give mirror halves", 9))
        anchors = {"plane": (210 + rad + 36, 140, "R"), "mouth": (cx, cy - 20, "L")}
    else:
        # Bilateral organism (e.g. Planarian / insect body outline with single sagittal plane)
        cx, cy = 210, 140
        w, h = 60 + j, 110
        o.append(pth(f"M{cx} {cy - h} Q{cx + w} {cy - h/2} {cx + w * 0.7} {cy + h * 0.7} Q{cx} {cy + h} {cx - w * 0.7} {cy + h * 0.7} Q{cx - w} {cy - h/2} {cx} {cy - h} Z", "#FFF9C4", "#FBC02D", 2))
        # Eyespots at anterior
        o.append(circ(cx - 14, cy - h + 30, 4, INK, INK, 1) + circ(cx + 14, cy - h + 30, 4, INK, INK, 1))
        # Single longitudinal plane (sagittal plane)
        o.append(f'<line x1="{cx}" y1="15" x2="{cx}" y2="265" stroke="#D32F2F" stroke-width="2" stroke-dasharray="5,3"/>')
        o.append(txt(cx, 275, "Single longitudinal plane (left and right identical halves)", 9))
        anchors = {"plane": (cx, 30, "R"), "anterior": (cx - 20, cy - h + 20, "L"), "posterior": (cx + 20, cy + h - 15, "R")}

    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 285)


# --------------------------------------------------------------------------- 3. Germ Layers Cross-Section
def germ_layers_svg(kind: str, letters: Dict[str, str], r: random.Random) -> str:
    """Diagram showing transverse cross-section of embryonic tissue layers:
    'diploblast' (ectoderm, mesoglea, endoderm, gut lumen)
    'triploblast' (ectoderm, mesoderm, endoderm, gut lumen)
    """
    j = r.randint(-3, 3)
    cx, cy = 210, 140
    r_ecto = 90 + j
    r_mid = 62 + j
    r_endo = 36 + j
    r_gut = 18

    o: List[str] = []
    # Ectoderm (outer ring)
    o.append(circ(cx, cy, r_ecto, ECTO_COL, STROKE_DARK, 2))
    if kind == "diploblast":
        # Non-cellular mesoglea (middle ring)
        o.append(circ(cx, cy, r_mid, GEL_COL, STROKE_DARK, 1.4))
        # Endoderm (inner ring)
        o.append(circ(cx, cy, r_endo, ENDO_COL, STROKE_DARK, 1.8))
        o.append(circ(cx, cy, r_gut, GUT_COL, STROKE_DARK, 1.2))
        anchors = {
            "ectoderm": (cx + r_ecto - 14, cy, "R"),
            "mesoglea": (cx + r_mid - 12, cy - 20, "R"),
            "endoderm": (cx - r_endo + 8, cy, "L"),
            "gut": (cx, cy, "L"),
        }
    else:
        # Mesoderm (middle cellular layer)
        o.append(circ(cx, cy, r_mid, MESO_COL, STROKE_DARK, 1.8))
        # Endoderm (inner cellular layer)
        o.append(circ(cx, cy, r_endo, ENDO_COL, STROKE_DARK, 1.8))
        o.append(circ(cx, cy, r_gut, GUT_COL, STROKE_DARK, 1.2))
        anchors = {
            "ectoderm": (cx + r_ecto - 14, cy, "R"),
            "mesoderm": (cx + r_mid - 12, cy - 20, "R"),
            "endoderm": (cx - r_endo + 8, cy, "L"),
            "gut": (cx, cy, "L"),
        }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 280)


# --------------------------------------------------------------------------- 4. Coelom Cross-Section Types
def coelom_types_svg(kind: str, letters: Dict[str, str], r: random.Random) -> str:
    """Diagram of transverse cross-section through triploblastic body plans:
    - 'acoelomate' (solid mesoderm between gut and ectoderm, e.g. flatworm)
    - 'pseudocoelomate' (cavity between endoderm and mesoderm, e.g. roundworm)
    - 'coelomate' (cavity lined completely on all sides by mesoderm/peritoneum, e.g. annelid)
    """
    j = r.randint(-3, 3)
    cx, cy = 210, 140
    r_ecto = 92 + j
    r_gut = 20

    o: List[str] = [circ(cx, cy, r_ecto, ECTO_COL, STROKE_DARK, 2)]

    if kind == "acoelomate":
        # Mesoderm completely fills the space right up to endoderm
        o.append(circ(cx, cy, r_ecto - 14, MESO_COL, STROKE_DARK, 1.6))
        o.append(circ(cx, cy, 38, ENDO_COL, STROKE_DARK, 1.8))
        o.append(circ(cx, cy, r_gut, GUT_COL, STROKE_DARK, 1.2))
        anchors = {
            "ectoderm": (cx + r_ecto - 7, cy, "R"),
            "mesoderm": (cx + 50, cy + 30, "R"),
            "endoderm": (cx - 30, cy, "L"),
            "gut": (cx, cy, "L"),
        }
    elif kind == "pseudocoelomate":
        # Mesoderm lines outer wall; cavity lies directly against endoderm (not lined by mesoderm)
        o.append(circ(cx, cy, r_ecto - 14, MESO_COL, STROKE_DARK, 1.6))
        # Pseudocoel cavity
        o.append(circ(cx, cy, 65, COEL_COL, STROKE_DARK, 1.2))
        # Endoderm with no mesoderm covering
        o.append(circ(cx, cy, 32, ENDO_COL, STROKE_DARK, 1.8))
        o.append(circ(cx, cy, r_gut, GUT_COL, STROKE_DARK, 1.2))
        anchors = {
            "ectoderm": (cx + r_ecto - 7, cy, "R"),
            "mesoderm": (cx + 70, cy + 20, "R"),
            "pseudocoel": (cx + 46, cy - 25, "R"),
            "endoderm": (cx - 26, cy, "L"),
            "gut": (cx, cy, "L"),
        }
    else:
        # True coelom: mesoderm lines ectoderm (somatic mesoderm) AND surrounds endoderm (splanchnic mesoderm)
        o.append(circ(cx, cy, r_ecto - 14, MESO_COL, STROKE_DARK, 1.6))
        # Coelom cavity (two lateral compartments split by mesentery)
        o.append(circ(cx, cy, 72, COEL_COL, STROKE_DARK, 1.4))
        # Mesentery vertical strip of mesoderm
        o.append(rct(cx - 7, cy - 70, 14, 140, MESO_COL, STROKE_DARK, 1))
        # Mesoderm around gut
        o.append(circ(cx, cy, 38, MESO_COL, STROKE_DARK, 1.4))
        # Endoderm
        o.append(circ(cx, cy, 28, ENDO_COL, STROKE_DARK, 1.6))
        o.append(circ(cx, cy, r_gut, GUT_COL, STROKE_DARK, 1.2))
        anchors = {
            "ectoderm": (cx + r_ecto - 7, cy, "R"),
            "mesoderm": (cx + 72, cy + 20, "R"),
            "coelom": (cx + 52, cy - 35, "R"),
            "endoderm": (cx - 24, cy, "L"),
            "gut": (cx, cy, "L"),
            "mesentery": (cx, cy - 55, "L"),
        }

    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 280)


# --------------------------------------------------------------------------- 5. Gut Openings (Blind Gut vs Through-Gut)
def gut_openings_svg(kind: str, letters: Dict[str, str], r: random.Random) -> str:
    """Diagram comparing blind gut (1 opening) vs through-gut (2 openings)."""
    j = r.randint(-4, 4)
    o: List[str] = []
    if kind == "blind":
        # Sac-like body (Hydra / Planarian)
        o.append(pth("M160 50 Q120 120 160 220 Q210 240 260 220 Q300 120 260 50 Z", "#E0F2F1", "#00796B", 2))
        # Gastrovascular cavity with single opening
        o.append(pth("M185 50 Q160 120 185 190 Q210 205 235 190 Q260 120 235 50 Z", "#FFFFFF", "#00796B", 1.5))
        # Single mouth/anus opening marked
        o.append(ell(210, 50, 25, 8, "#FFCCBC", "#D84315", 1.8))
        anchors = {"opening": (210, 50, "R"), "cavity": (210, 140, "L"), "wall": (145, 160, "L")}
        o.append(txt(210, 260, "Single opening serves as both ingestion mouth and egestion anus", 9))
    else:
        # Cylindrical worm-like body with mouth at anterior and anus at posterior
        o.append(pth("M60 120 Q60 90 90 90 L330 90 Q360 90 360 120 L360 160 Q360 190 330 190 L90 190 Q60 190 60 160 Z", "#FFF3E0", "#E65100", 2))
        # Through-gut tube running horizontally
        o.append(rct(60, 125, 300, 30, "#FFFFFF", "#BF360C", 1.6, 6))
        # Specialised stomach enlargement in middle
        o.append(ell(210, 140, 38, 22, "#FFE0B2", "#BF360C", 1.4))
        # Directional flow arrows
        o.append(pth("M120 140 L150 140", "none", "#D32F2F", 2))
        o.append(pth("M260 140 L290 140", "none", "#D32F2F", 2))
        anchors = {"mouth": (60, 140, "L"), "anus": (360, 140, "R"), "stomach": (210, 140, "R"), "wall": (180, 92, "L")}
        o.append(txt(210, 240, "Two separate openings: one-way continuous flow with regional digestion", 9))

    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 275)


# --------------------------------------------------------------------------- 6. Earthworm Soil Burrow Diagram
def earthworm_burrow_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Diagram showing earthworm tunneling through soil horizons, aerating and depositing casts."""
    j = r.randint(-5, 5)
    o: List[str] = [
        # Soil surface and layers
        rct(20, 60, 380, 180, "#D7CCC8", "#5D4037", 1.5),
        # Grass / organic litter layer at surface
        rct(20, 48, 380, 14, "#A5D6A7", "#2E7D32", 1),
    ]
    for x in range(30, 390, 18):
        o.append(ln(x, 48, x + (x % 5) - 2, 35, "#2E7D32", 1.5))
    # Underground tunnel path
    o.append(pth(f"M100 60 Q140 130 200 120 Q260 110 {270 + j} 190 Q220 220 160 210", "none", "#3E2723", 18))
    o.append(pth(f"M100 60 Q140 130 200 120 Q260 110 {270 + j} 190 Q220 220 160 210", "none", "#FFF8E1", 14))
    # Earthworm inside tunnel
    o.append(pth(f"M180 125 Q230 115 {260 + j} 165", "none", "#E57373", 9))
    # Worm segments
    for i in range(7):
        wx = 195 + i * 8
        wy = 122 + (i * i) * 0.7
        o.append(circ(round(wx, 1), round(wy, 1), 2.5, "#D32F2F", "#B71C1C", 0.5))
    # Worm casts on surface
    o.append(ell(100, 52, 14, 7, "#4E342E", "#3E2723", 1))
    anchors = {
        "burrow": (220, 118, "L"),
        "earthworm": (245, 145, "R"),
        "casts": (100, 50, "L"),
        "surface": (320, 56, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 265)


# --------------------------------------------------------------------------- 7. Cube Surface Area to Volume Models
def cube_models_svg(s_a: int, s_b: int, r: random.Random) -> str:
    """Diagram showing two cube models of organisms with labeled side lengths."""
    # Cube A (smaller) on left, Cube B (larger) on right
    c1x, c1y = 90, 160
    c2x, c2y = 270, 190
    scale1 = s_a * 18
    scale2 = s_b * 18

    def draw_cube(x, y, s, col, label):
        pts_front = f"{x},{y} {x+s},{y} {x+s},{y-s} {x},{y-s}"
        pts_top = f"{x},{y-s} {x+s},{y-s} {x+s+s*0.5},{y-s-s*0.4} {x+s*0.5},{y-s-s*0.4}"
        pts_side = f"{x+s},{y} {x+s+s*0.5},{y-s*0.4} {x+s+s*0.5},{y-s-s*0.4} {x+s},{y-s}"
        return (
            f'<polygon points="{pts_front}" fill="{col}" stroke="{STROKE_DARK}" stroke-width="1.5"/>'
            f'<polygon points="{pts_top}" fill="{col}" opacity="0.85" stroke="{STROKE_DARK}" stroke-width="1.5"/>'
            f'<polygon points="{pts_side}" fill="{col}" opacity="0.7" stroke="{STROKE_DARK}" stroke-width="1.5"/>'
            f'<text x="{x + s/2}" y="{y + 20}" font-size="11" font-weight="bold" text-anchor="middle" fill="{INK}">{label} ({s_a if "A" in label else s_b} cm)</text>'
        )

    o: List[str] = [
        draw_cube(c1x, c1y, scale1, "#90CAF9", "Model A"),
        draw_cube(c2x, c2y, scale2, "#FFE082", "Model B"),
        txt(210, 30, "Organism Surface Area to Volume Comparison", 11, bold=True),
    ]
    return svg_wrap("".join(o), 250)


# --------------------------------------------------------------------------- 8. Bar Graph
def bar_svg(labels: Sequence[str], values: Sequence[float], r: random.Random, vmax: float, ytitle: str,
            xtitle: str = "", color: Optional[str] = None) -> str:
    col = color or r.choice(["#388E3C", "#1976D2", "#F57C00", "#7B1FA2"])
    px0, px1, py0, py1 = 62, 396, 28, 228
    o = [ln(px0, py0, px0, py1, INK, 1.6), ln(px0, py1, px1, py1, INK, 1.6)]
    steps = 5
    for i in range(steps + 1):
        y = py1 - (py1 - py0) * i / steps
        v = vmax * i / steps
        o.append(ln(px0 - 4, y, px0, y, INK, 1) + txt(px0 - 7, y + 3, f"{v:g}", 9, "end"))
        if i:
            o.append(ln(px0, y, px1, y, "#E5E7EB", 0.6))
    n = len(values)
    bw = (px1 - px0) / n
    for i, (lab, v) in enumerate(zip(labels, values)):
        h = (py1 - py0) * v / vmax
        x = px0 + i * bw + bw * 0.2
        o.append(rct(round(x, 1), round(py1 - h, 1), round(bw * 0.6, 1), round(h, 1), col, "#1F2937", 1))
        o.append(txt(round(x + bw * 0.3, 1), round(py1 - h - 4, 1), f"{v:g}", 9))
        o.append(txt(round(x + bw * 0.3, 1), py1 + 14, lab, 10, bold=True))
    o.append(f'<text x="16" y="{(py0 + py1) // 2}" font-size="10" text-anchor="middle" fill="{INK}" font-family="Arial" '
             f'transform="rotate(-90 16 {(py0 + py1) // 2})">{ytitle}</text>')
    if xtitle:
        o.append(txt((px0 + px1) // 2, 262, xtitle, 10))
    return svg_wrap("".join(o), 275)


# --------------------------------------------------------------------------- 9. Organism Anatomy SVGs
def sponge_anatomy_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Diagram of Porifera (sponge) body plan showing water flow, ostia, osculum, and spicules."""
    j = r.randint(-4, 4)
    o: List[str] = [
        # Vase-like sponge body
        pth(f"M150 240 Q130 140 {155 + j} 60 L{265 - j} 60 Q290 140 270 240 Z", "#FFF3E0", "#FF8F00", 2),
        # Central spongocoel cavity
        pth(f"M180 230 Q170 140 {185 + j} 60 L{235 - j} 60 Q250 140 240 230 Z", "#FFFFFF", "#FF8F00", 1.5),
        # Base attachment to rock
        rct(120, 240, 180, 25, "#78909C", "#37474F", 1.5, 4),
        # Water current arrows entering ostia and leaving osculum
        pth("M210 50 L210 20", "none", "#0288D1", 2.2),
        f'<polygon points="210,14 204,26 216,26" fill="#0288D1"/>',
    ]
    # Spicules (cross/star shapes in wall)
    for sx, sy in ((145, 120), (148, 170), (270, 110), (268, 160)):
        o.append(ln(sx - 5, sy, sx + 5, sy, "#B0BEC5", 1.4) + ln(sx, sy - 5, sx, sy + 5, "#B0BEC5", 1.4))
    # Water entry arrows
    o.append(ln(110, 140, 138, 140, "#0288D1", 1.6) + ln(310, 140, 282, 140, "#0288D1", 1.6))
    anchors = {
        "osculum": (210, 60, "R"),
        "ostia": (140, 140, "L"),
        "spongocoel": (210, 160, "L"),
        "spicules": (275, 135, "R"),
        "substrate": (210, 250, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 275)


def cnidaria_anatomy_svg(kind: str, letters: Dict[str, str], r: random.Random) -> str:
    """Diagram of Cnidaria body form: 'polyp' (Hydra) or 'medusa' (jellyfish)."""
    j = r.randint(-4, 4)
    o: List[str] = []
    if kind == "polyp":
        # Sessile cylindrical column attached at basal disc with oral tentacles
        o.append(rct(190, 110, 40 + j, 130, "#E8F5E9", "#2E7D32", 2, 4))
        o.append(rct(170, 235, 80, 15, "#A5D6A7", "#2E7D32", 1.5, 3))
        # Tentacles spreading upward
        for dx in (-45, -25, 0, 25, 45):
            o.append(pth(f"M{210 + dx // 2} 110 Q{210 + dx * 1.5} 60 {210 + dx * 2} 40", "none", "#66BB6A", 4))
        # Central mouth
        o.append(circ(210, 110, 6, "#C8E6C9", "#2E7D32", 1.4))
        anchors = {"tentacle": (210 - 65, 40, "L"), "mouth": (210, 110, "R"), "body": (220, 170, "R"), "base": (210, 240, "L")}
    else:
        # Free-swimming bell-shaped umbrella (medusa)
        o.append(pth(f"M120 120 Q210 {40 + j} 300 120 Q250 145 210 140 Q170 145 120 120 Z", "#E1F5FE", "#0288D1", 2))
        # Hanging tentacles
        for tx in (140, 175, 210, 245, 280):
            o.append(pth(f"M{tx} 135 Q{tx + r.randint(-8, 8)} 190 {tx + r.randint(-12, 12)} 240", "none", "#4FC3F7", 2.5))
        # Central manubrium mouth
        o.append(rct(195, 140, 30, 45, "#B3E5FC", "#0288D1", 1.5, 4))
        anchors = {"bell": (210, 75, "R"), "mouth": (210, 160, "L"), "tentacle": (280, 210, "R")}

    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 275)


def planaria_anatomy_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Diagram of free-living flatworm (Planaria, Phylum Platyhelminthes)."""
    j = r.randint(-4, 4)
    o: List[str] = [
        # Spade-shaped head with triangular auricles and tapering body
        pth(f"M210 40 L235 60 L225 75 Q{245 + j} 150 210 245 Q{175 - j} 150 195 75 L185 60 Z", "#D7CCC8", "#5D4037", 2),
        # Eyespots (photoreceptors)
        circ(204, 62, 3, INK, INK, 1) + circ(216, 62, 3, INK, INK, 1),
        # Auricles on sides of head
        circ(187, 60, 2, "#8D6E63", "#5D4037", 1) + circ(233, 60, 2, "#8D6E63", "#5D4037", 1),
        # Branched gastrovascular cavity (3 main trunks)
        pth("M210 90 L210 140 M210 140 L195 210 M210 140 L225 210", "none", "#8D6E63", 2),
        # Mid-ventral pharynx / mouth
        circ(210, 145, 6, "#FFCCBC", "#D84315", 1.5),
    ]
    anchors = {
        "eyespots": (216, 62, "R"),
        "auricle": (185, 60, "L"),
        "pharynx": (210, 145, "R"),
        "gut": (222, 190, "R"),
        "head": (210, 42, "L"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 275)


def tapeworm_anatomy_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Diagram of parasitic tapeworm (Phylum Platyhelminthes) showing scolex and proglottids."""
    j = r.randint(-3, 3)
    o: List[str] = [
        # Scolex (head) knob
        circ(210, 50, 18, "#FFF9C4", "#FBC02D", 2),
        # Rostellum with hooks
        pth("M202 36 L210 30 L218 36", "none", INK, 2),
        # Suckers (circular muscular cups)
        circ(202, 50, 4, "#F57F17", STROKE_DARK, 1) + circ(218, 50, 4, "#F57F17", STROKE_DARK, 1),
        # Narrow neck (zone of growth)
        rct(204, 68, 12, 20, "#FFF9C4", "#FBC02D", 1.4),
    ]
    # Chain of repeating proglottid segments enlarging posteriorly
    for i in range(7):
        w = 20 + i * 8 + (j if i % 2 else 0)
        h = 14 + i * 2
        y = 88 + i * 20
        o.append(rct(210 - w // 2, y, w, h, "#FFFDE7", "#FBC02D", 1.2, 2))
    anchors = {
        "hooks": (210, 32, "L"),
        "suckers": (202, 50, "L"),
        "scolex": (228, 50, "R"),
        "neck": (210, 78, "R"),
        "proglottid": (240, 180, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 275)


def earthworm_anatomy_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Diagram of earthworm (Phylum Annelida) external anatomy showing segments and clitellum."""
    j = r.randint(-4, 4)
    o: List[str] = [
        # Long cylindrical segmented body
        pth("M60 140 Q60 115 80 115 L340 115 Q360 115 360 140 Q360 165 340 165 L80 165 Q60 165 60 140 Z", "#FFCCBC", "#D84315", 2),
    ]
    # Metameric segment lines
    for x in range(85, 340, 10):
        o.append(ln(x, 116, x, 164, "#D84315", 1))
    # Clitellum (swollen reproductive saddle around segments 14-16)
    o.append(rct(150 + j, 112, 35, 56, "#FFAB91", "#BF360C", 2, 4))
    # Bristles (setae / chaetae) on ventral surface
    for x in range(90, 335, 18):
        o.append(ln(x, 165, x - 2, 172, INK, 1.4) + ln(x + 5, 165, x + 3, 172, INK, 1.4))
    anchors = {
        "mouth": (65, 140, "L"),
        "anus": (355, 140, "R"),
        "clitellum": (168 + j, 112, "L"),
        "segment": (240, 115, "R"),
        "setae": (280, 170, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 260)


def arthropod_anatomy_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Diagram of typical insect arthropod showing 3 tagmata, jointed legs, antennae, exoskeleton."""
    j = r.randint(-3, 3)
    o: List[str] = [
        # Head with compound eye and antennae
        ell(120, 140, 22, 20, "#FFE082", "#FF8F00", 2),
        circ(114, 134, 5, INK, INK, 1),
        pth("M108 126 Q90 100 80 90", "none", STROKE_DARK, 1.6),
        # Thorax with 3 segments
        ell(170 + j, 140, 28, 25, "#FFD54F", "#FF8F00", 2),
        # Abdomen with metameric segments
        pth(f"M198 140 Q{250 + j} 115 290 140 Q{250 + j} 165 198 140 Z", "#FFCA28", "#FF8F00", 2),
    ]
    # Abdominal segment lines
    for ax in range(215, 285, 14):
        o.append(ln(ax, 126, ax, 154, "#E65100", 1.2))
    # 3 pairs of jointed legs from thorax
    for lx in (155, 170, 185):
        o.append(pth(f"M{lx} 160 L{lx + 10} 195 L{lx + 25} 220", "none", "#5D4037", 2.2))
    anchors = {
        "head": (120, 120, "L"),
        "antenna": (80, 92, "L"),
        "thorax": (170, 115, "L"),
        "abdomen": (250, 125, "R"),
        "jointed_leg": (195, 215, "R"),
        "exoskeleton": (220, 155, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 265)


def chordate_hallmarks_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Diagram of idealized chordate (lancelet) showing the 4 diagnostic hallmarks."""
    j = r.randint(-4, 4)
    o: List[str] = [
        # Elongated fish-like body
        pth(f"M60 140 Q150 95 320 105 L370 140 L320 175 Q150 185 60 140 Z", "#E8EAF6", "#3F51B5", 2),
        # 1. Hollow dorsal nerve cord (blue)
        pth("M85 118 Q180 108 340 120", "none", "#1E88E5", 3),
        # 2. Notochord (green rod below nerve cord)
        pth("M80 128 Q180 118 350 132", "none", "#43A047", 4),
        # 3. Pharyngeal gill slits (slanted red slits anterior)
        ln(120, 138, 116, 158, "#E53935", 2.2),
        ln(132, 138, 128, 158, "#E53935", 2.2),
        ln(144, 138, 140, 158, "#E53935", 2.2),
        ln(156, 138, 152, 158, "#E53935", 2.2),
        # Gut tube below notochord ending at anus
        pth("M165 148 L290 152 L290 170", "none", "#FB8C00", 2),
        # 4. Post-anal tail (posterior to anus)
        pth("M290 170 Q330 175 370 140", "none", "#3F51B5", 2),
    ]
    anchors = {
        "nerve_cord": (210, 112, "L"),
        "notochord": (210, 126, "R"),
        "pharyngeal_slits": (130, 155, "L"),
        "post_anal_tail": (340, 155, "R"),
        "mouth": (62, 140, "L"),
        "anus": (290, 172, "L"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 265)


def thermoregulation_curves_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Graph comparing ambient temperature vs body temperature in ectotherms vs endotherms."""
    j = r.randint(-2, 2)
    endo_y = 110 + j
    o: List[str] = [
        # Grid lines
        ln(80, 70, 360, 70, "#E2E8F0", 1),
        ln(80, 120, 360, 120, "#E2E8F0", 1),
        ln(80, 170, 360, 170, "#E2E8F0", 1),
        # Axes
        ln(80, 50, 80, 220, INK, 1.8),
        ln(80, 220, 370, 220, INK, 1.8),
        # Axis Titles & Ticks
        txt(225, 245, "External Ambient Temperature (°C)", 10, "middle", INK, True),
        txt(25, 135, "Body Temp (°C)", 10, "middle", INK, True),
        txt(70, 220, "10", 9, "end", "#64748B"),
        txt(70, 140, "25", 9, "end", "#64748B"),
        txt(70, 70, "40", 9, "end", "#64748B"),
        txt(80, 233, "10", 9, "middle", "#64748B"),
        txt(220, 233, "25", 9, "middle", "#64748B"),
        txt(360, 233, "40", 9, "middle", "#64748B"),
        # Endotherm curve (horizontal line at ~37°C)
        ln(80, endo_y, 360, endo_y, "#1E88E5", 3),
        # Ectotherm curve (diagonal line)
        ln(80, 220, 360, 70, "#E53935", 3),
    ]
    anchors = {
        "endotherm_curve": (260, endo_y, "R"),
        "ectotherm_curve": (260, 120, "L"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 260)


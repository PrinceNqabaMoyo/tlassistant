"""Grade 11 Life Sciences Term 1: Biodiversity of plants - shared helpers.

Grounding: curriculum_docs_auto/LifeSciences_Gr11/Term 1/02. Biodiversity of plants.md

Provides
  * deterministic question assembly (`finish`, `T`, `pick`, `label_item`, `lifecycle_item`)
  * seed-varied static 2D vector SVG builders (white background exam style, opaque pointer
    letters only - the name of a structure never appears inside a figure that asks for it).
Zero LLM calls; everything derives from `random.Random(seed)`.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

TOPIC = "Biodiversity of plants"
POINTER_LETTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ"
GREEN, LGREEN, DGREEN = "#2E7D32", "#81C784", "#1B5E20"
BROWN, LBROWN = "#6D4C41", "#BCAAA4"
INK = "#111827"
PETALS = ["#F48FB1", "#CE93D8", "#FFCC80", "#90CAF9", "#FFF59D"]


# --------------------------------------------------------------------------- svg primitives
def svg_wrap(inner: str, h: int = 300) -> str:
    return (
        f'<svg viewBox="0 0 420 {h}" width="100%" xmlns="http://www.w3.org/2000/svg" role="img" '
        f'style="background:#FFFFFF;border-radius:8px;max-width:520px">{inner}</svg>'
    )


def ell(cx, cy, rx, ry, fill, stroke="#374151", sw=1.2, rot=0) -> str:
    t = f' transform="rotate({rot} {cx} {cy})"' if rot else ""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{t}/>'


def pth(d, fill="none", stroke="#374151", sw=1.2) -> str:
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>'


def ln(x1, y1, x2, y2, stroke="#374151", sw=1.5) -> str:
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round"/>'


def rct(x, y, w, h, fill, stroke="#374151", sw=1.2, rx=0) -> str:
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def txt(x, y, s, size=10, anchor="middle", fill=INK, bold=False) -> str:
    w = ' font-weight="bold"' if bold else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}" font-family="Arial"{w}>{s}</text>'


def circ(cx, cy, r, fill, stroke="#374151", sw=1.2) -> str:
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def ptr(ax, ay, lx, ly, letter) -> str:
    return (
        ln(ax, ay, lx, ly, INK, 1.2) + circ(ax, ay, 2.5, INK, INK, 1)
        + circ(lx, ly, 10, "#FFFFFF", INK, 1.4) + txt(lx, ly + 4, letter, 12, bold=True)
    )


def pointers(anchors: Dict[str, Tuple[float, float, str]], letters: Dict[str, str]) -> str:
    """anchors: key -> (x, y, side 'L'|'R'). Labels sit in the margins with >= 28px spacing."""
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


# --------------------------------------------------------------------------- question assembly
def pick(seed: int, seq: Sequence[Any]) -> Any:
    return seq[seed % len(seq)]


def T(stem: str, correct: str, wrong: Sequence[str], why: str, hint: str, svg: Optional[str] = None,
      alt: str = "Plant biology sketch") -> Dict[str, Any]:
    return {"stem": stem, "correct": correct, "wrong": list(wrong), "why": why, "hint": hint, "svg": svg, "alt": alt}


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
        "id": f"ls11_plants_{seed}_{num:02d}",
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
            "Recall the key feature of the plant group or structure named in the question.",
            item["hint"] if len(str(item.get("hint", "")).strip()) >= 15 else f"Apply the botanical concept: {str(item.get('hint', '')).strip()}",
            "Eliminate options that confuse unrelated plant divisions, tissues, or reproductive stages.",
        ],
        "marks": marks,
        "marking_schema": {
            "total_marks": marks,
            "teacher_editable": True,
            "criteria": [{"description": f"Selects: {correct}", "marks": marks}],
        },
        "worked_solution": (
            "Step 1: Identify exactly what the question asks.\n"
            f"Step 2: {why}\n"
            f"Step 3: Therefore the correct answer is: {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify exactly what the question asks.",
            f"Step 2: {why}",
            f"Step 3: Select: {correct}.",
        ],
    }
    if item.get("svg"):
        q["diagram_spec"] = {
            "kind": "inline_svg",
            "svg": item["svg"],
            "diagram_role": "context",
            "alt_text": item.get("alt", "Plant biology sketch"),
        }
    return q


def pick_letters(r: random.Random, keys: Sequence[str]) -> Dict[str, str]:
    return dict(zip(keys, r.sample(POINTER_LETTERS, len(keys))))


def label_item(seed: int, r: random.Random, parts: Sequence[Tuple[str, str, str]],
               svg_fn: Callable[..., str], svg_kw: Optional[Dict[str, Any]] = None,
               alt: str = "Labelled-by-pointer plant sketch", extra_names: Sequence[str] = (),
               noun: str = "structure") -> Dict[str, Any]:
    """parts: (key, name, function). Alternates 'name the pointer' and 'which pointer does X'."""
    keys = [p[0] for p in parts]
    letters = pick_letters(r, keys)
    svg = svg_fn(letters, r, **(svg_kw or {}))
    idx = seed % len(parts)
    key, name, func = parts[idx]
    if (seed // len(parts) + seed) % 2 == 0:
        stem = f"Identify the {noun} indicated by pointer **{letters[key]}**."
        wrong = [p[1] for p in parts if p[0] != key] + list(extra_names)
        correct = name
        why = f"Pointer {letters[key]} marks the {name}, which {func}."
        hint = f"Think about which part {func}."
    else:
        stem = f"Which pointer indicates the {noun} that {func}?"
        correct = f"Pointer {letters[key]}"
        wrong = [f"Pointer {letters[p[0]]}" for p in parts if p[0] != key]
        why = f"The {name} {func}, so it is the part marked by pointer {letters[key]}."
        hint = f"Match the function '{func}' to the correct plant part."
    return T(stem, correct, wrong, why, hint, svg, alt)


# --------------------------------------------------------------------------- flower
def flower_svg(letters: Dict[str, str], r: random.Random, kind: str = "insect") -> str:
    pc = r.choice(PETALS) if kind == "insect" else ("#E53935" if kind == "bird" else "#A5D6A7")
    j = r.randint(-6, 6)
    k = r.randint(-5, 5)
    o: List[str] = [rct(205, 232, 10, 66, LGREEN, GREEN), ell(210, 228, 26, 9, LBROWN, BROWN)]
    if kind == "insect":
        o.append(pth(f"M190 222 Q105 200 112 {105 + j} Q172 130 206 205 Z", pc))
        o.append(pth(f"M230 222 Q315 200 308 {105 - j} Q248 130 214 205 Z", pc))
        o.append(pth("M188 226 Q160 218 148 192 Q176 204 196 218 Z", LGREEN, GREEN))
        o.append(pth("M232 226 Q260 218 272 192 Q244 204 224 218 Z", LGREEN, GREEN))
        sty_top, ant_y, ant_dx = 120 + k, 150, 40
        stig = ell(210, sty_top - 4, 10, 6, "#FDD835", "#F9A825")
    elif kind == "bird":
        o.append(pth("M192 222 Q176 150 184 78 L199 78 Q197 150 206 215 Z", pc))
        o.append(pth("M228 222 Q244 150 236 78 L221 78 Q223 150 214 215 Z", pc))
        o.append(pth("M188 226 Q160 218 148 192 Q176 204 196 218 Z", LGREEN, GREEN))
        o.append(pth("M232 226 Q260 218 272 192 Q244 204 224 218 Z", LGREEN, GREEN))
        sty_top, ant_y, ant_dx = 52 + k, 66, 12
        stig = ell(210, sty_top - 4, 8, 5, "#FDD835", "#F9A825")
    else:
        sty_top, ant_y, ant_dx = 108 + k, 250, 100
        stig = "".join(ln(210, sty_top, 210 + 14 * dx, sty_top - 18, "#8D6E63", 1.4) for dx in (-1, -0.6, -0.2, 0.2, 0.6, 1))
    o.append(ell(210, 196, 17, 22, "#C5E1A5", GREEN))
    for ox, oy in ((204, 190), (216, 190), (210, 203)):
        o.append(circ(ox, oy, 4, "#FFFFFF", "#33691E", 1))
    o.append(rct(208, sty_top, 4, 176 - sty_top, "#C5E1A5", GREEN, 1))
    o.append(stig)
    fy = 214
    if kind == "wind":
        o.append(pth(f"M196 {fy} Q150 {fy + 20} {210 - ant_dx} {ant_y}", "none", "#8D6E63", 1.5))
        o.append(pth(f"M224 {fy} Q270 {fy + 20} {210 + ant_dx} {ant_y}", "none", "#8D6E63", 1.5))
        o.append(ell(210 - ant_dx - 4, ant_y + 2, 17, 8, "#FDD835", "#F9A825", rot=-20))
        o.append(ell(210 + ant_dx + 4, ant_y + 2, 17, 8, "#FDD835", "#F9A825", rot=20))
        anchors = {
            "anther": (210 + ant_dx + 6, ant_y + 3, "R"), "filament": (252, 236, "R"),
            "stigma": (222, sty_top - 12, "R"), "style": (210, (sty_top + 176) / 2, "L"),
            "ovary": (210, 205, "L"), "ovule": (204, 190, "L"),
            "receptacle": (190, 229, "L"), "pedicel": (210, 270, "R"),
        }
    else:
        o.append(ln(196, fy, 210 - ant_dx, ant_y + 8, "#8D6E63", 2))
        o.append(ln(224, fy, 210 + ant_dx, ant_y + 8, "#8D6E63", 2))
        o.append(ell(210 - ant_dx, ant_y, 6, 11, "#FDD835", "#F9A825"))
        o.append(ell(210 + ant_dx, ant_y, 6, 11, "#FDD835", "#F9A825"))
        px = 135 if kind == "insect" else 186
        anchors = {
            "anther": (210 + ant_dx, ant_y - 2, "R"), "filament": (217 + ant_dx * 0.4, (fy + ant_y) / 2 + 6, "R"),
            "stigma": (214, sty_top - 6, "R"), "style": (210, sty_top + 25, "L"),
            "ovary": (210, 205, "L"), "ovule": (216, 190, "R"),
            "petal": (px, 150 if kind == "insect" else 150, "L"), "sepal": (158, 203, "L"),
            "receptacle": (192, 229, "L"), "pedicel": (210, 270, "R"),
        }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o))


# --------------------------------------------------------------------------- cladogram
def cladogram_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Rectangular cladogram. letters keys: vascular, seeds, flowers (innovation nodes) and
    bryo/fern/gymno/angio (tip names replaced by pointer letters when supplied)."""
    x0, x1, xe = 30, 320, 322
    bx = [90 + r.randint(-4, 4), 150 + r.randint(-4, 4), 210 + r.randint(-4, 4)]
    ys = {"bryo": 250, "fern": 200, "gymno": 150, "angio": 70}
    names = {"bryo": "Bryophytes", "fern": "Pteridophytes", "gymno": "Gymnosperms", "angio": "Angiosperms"}
    o = [ln(x0, 70, x1, 70, INK, 2.2)]
    for i, key in enumerate(("bryo", "fern", "gymno")):
        o.append(ln(bx[i], 70, bx[i], ys[key], INK, 2.2))
        o.append(ln(bx[i], ys[key], x1, ys[key], INK, 2.2))
    for key in ys:
        if key in letters:
            o.append(circ(xe + 14, ys[key], 11, "#FFFFFF", INK, 1.4) + txt(xe + 14, ys[key] + 4, letters[key], 12, bold=True))
        elif "flowers" in letters and key == "angio":
            o.append(txt(xe + 6, ys[key] + 4, "Division ?", 11, "start"))
        else:
            o.append(txt(xe + 6, ys[key] + 4, names[key], 11, "start"))
    marks = {"vascular": (bx[0] + bx[1]) // 2, "seeds": (bx[1] + bx[2]) // 2, "flowers": (bx[2] + x1) // 2}
    for key, mx in marks.items():
        o.append(rct(mx - 2, 62, 4, 16, "#D32F2F", "#B71C1C", 1))
        if key in letters:
            o.append(ln(mx, 62, mx, 40, INK, 1) + circ(mx, 30, 10, "#FFFFFF", INK, 1.4) + txt(mx, 34, letters[key], 12, bold=True))
    o.append(txt(x0, 100, "algal ancestor", 10, "start"))
    o.append(ln(x0, 230, x0, 270, "#D32F2F", 1.5) + txt(x0 + 6, 285, "time", 10, "start"))
    return svg_wrap("".join(o))


# --------------------------------------------------------------------------- life cycle
def lifecycle_svg(letters: Dict[str, str], r: random.Random, dom: str = "equal", ploidy: str = "",
                  n: int = 0) -> str:
    """Two generation boxes joined by two arrows. keys: gam, spo (boxes), fert, meio (arrows)."""
    big, small = (150, 105), (88, 58)
    if dom == "gam":
        (gw, gh), (sw_, sh) = big, small
    elif dom == "spo":
        (gw, gh), (sw_, sh) = small, big
    else:
        (gw, gh), (sw_, sh) = (118, 80), (118, 80)
    gx, sx, cy = 20, 420 - 20 - sw_, 165
    o = [
        rct(gx, cy - gh / 2, gw, gh, "#E8F5E9", GREEN, 2, 8),
        rct(sx, cy - sh / 2, sw_, sh, "#EFEBE9", BROWN, 2, 8),
    ]
    for i in range(4):
        o.append(ell(gx + gw * (0.25 + 0.17 * i), cy + 6 * ((i % 2) * 2 - 1), 11, 5, LGREEN, GREEN, 1, -25 + 17 * i))
    o.append(ln(sx + sw_ / 2, cy + sh / 2 - 6, sx + sw_ / 2, cy - sh / 2 + 10, BROWN, 3))
    o.append(ell(sx + sw_ / 2, cy - sh / 2 + 10, 9, 6, "#8D6E63", BROWN, 1))
    if ploidy and n:
        o.append(txt(gx + gw / 2, cy + gh / 2 - 6, f"cells: {n} chromosomes" if ploidy == "gam" else "cells: ? chromosomes", 9))
        o.append(txt(sx + sw_ / 2, cy + sh / 2 - 6, f"cells: {n} chromosomes" if ploidy == "spo" else "cells: ? chromosomes", 9))
    o.append(pth(f"M{gx + gw} {cy - 14} Q210 {cy - 60} {sx} {cy - 14}", "none", INK, 1.6))
    o.append(f'<polygon points="{sx},{cy - 14} {sx - 9},{cy - 24} {sx - 4},{cy - 8}" fill="{INK}"/>')
    o.append(pth(f"M{sx} {cy + 14} Q210 {cy + 60} {gx + gw} {cy + 14}", "none", INK, 1.6))
    o.append(f'<polygon points="{gx + gw},{cy + 14} {gx + gw + 9},{cy + 8} {gx + gw + 4},{cy + 24}" fill="{INK}"/>')
    for key, (x, y) in {"gam": (gx + 14, cy - gh / 2 - 12), "spo": (sx + sw_ - 14, cy - sh / 2 - 12),
                        "fert": (210, cy - 46), "meio": (210, cy + 52)}.items():
        if key in letters:
            o.append(circ(x, y, 11, "#FFFFFF", INK, 1.4) + txt(x, y + 4, letters[key], 12, bold=True))
    return svg_wrap("".join(o))


def lifecycle_item(seed: int, r: random.Random, facts: Sequence[Tuple[str, str]], dom: str = "equal",
                   n: int = 0, ploidy: str = "", alt: str = "Two-generation life cycle sketch") -> Dict[str, Any]:
    letters = pick_letters(r, ["gam", "spo", "fert", "meio"])
    svg = lifecycle_svg(letters, r, dom=dom, ploidy=ploidy, n=n)
    statement, key = facts[seed % len(facts)]
    names = {"gam": "the gametophyte generation", "spo": "the sporophyte generation",
             "fert": "the fertilisation arrow", "meio": "the spore-forming (meiosis) arrow"}
    stem = f"Which letter indicates {statement}?"
    correct = f"Pointer {letters[key]}"
    wrong = [f"Pointer {letters[k]}" for k in letters if k != key]
    why = f"{statement[0].upper() + statement[1:]} corresponds to {names[key]}, marked {letters[key]}."
    return T(stem, correct, wrong, why, f"Decide whether this is a box (a generation) or an arrow (a process).", svg, alt)


# --------------------------------------------------------------------------- plants (local 200x200 box)
def _plant_local(group: str, r: random.Random) -> Tuple[str, Dict[str, Tuple[float, float]]]:
    j = r.randint(-6, 6)
    o: List[str] = []
    if group == "moss":
        o.append(rct(10, 168, 180, 22, "#D7CCC8", BROWN, 1))
        for x in (62 + j, 100, 138 - j):
            o.append(ln(x, 170, x, 108 + (x % 7), "#8D6E63", 1.6))
            o.append(ell(x, 102 + (x % 7), 5, 8, "#A1887F", BROWN, 1))
        for i in range(8):
            o.append(ell(50 + i * 14, 160, 10, 5, LGREEN, GREEN, 1, -30 + 9 * i))
        for x in (58, 80, 100, 124, 142):
            o.append(ln(x, 172, x + (x % 5) - 2, 186, BROWN, 1))
        return "".join(o), {"leaflets": (60, 158), "rhizoid": (100, 181), "seta": (62 + j, 130), "capsule": (62 + j, 100)}
    if group == "fern":
        o.append(ln(25, 150, 175, 150, BROWN, 6))
        for x in (55, 105, 150):
            o.append(ln(x, 152, x + (x % 3) - 1, 192, BROWN, 1.4))
        o.append(pth(f"M70 150 Q{62 + j} 95 78 35", "none", GREEN, 2))
        for i in range(7):
            y = 48 + i * 14
            o.append(ell(60 + i // 3, y, 12, 4, LGREEN, GREEN, 1, -15))
            o.append(ell(94 - i // 3, y + 4, 12, 4, LGREEN, GREEN, 1, 15))
            o.append(circ(58 + i // 3, y + 5, 1.6, BROWN, BROWN, 0.5) + circ(94 - i // 3, y + 9, 1.6, BROWN, BROWN, 0.5))
        o.append(pth("M130 150 Q142 105 128 70", "none", GREEN, 2))
        for i in range(4):
            o.append(ell(122, 80 + i * 16, 10, 4, LGREEN, GREEN, 1, -15) + ell(136, 86 + i * 16, 10, 4, LGREEN, GREEN, 1, 15))
        return "".join(o), {"frond": (60, 60), "rhizome": (160, 150), "root": (105, 180), "sorus": (59, 75)}
    if group == "pine":
        o.append(rct(10, 160, 180, 6, "#D7CCC8", BROWN, 1))
        o.append(rct(95, 40, 10, 120, "#8D6E63", BROWN, 1))
        for i, w in enumerate((46, 62, 78)):
            y = 50 + i * 32
            o.append(f'<polygon points="100,{y - 22 + j // 3} {100 - w},{y + 28} {100 + w},{y + 28}" fill="{GREEN}" stroke="{DGREEN}" stroke-width="1.2"/>')
        o.append(ell(128, 118, 7, 11, "#A1887F", BROWN, 1))
        for x in (60, 80, 100, 120, 140):
            o.append(ln(100, 166, x, 192, BROWN, 1.2))
        return "".join(o), {"needle": (72, 88), "trunk": (100, 150), "root": (80, 182), "cone": (129, 118)}
    o.append(rct(10, 160, 180, 6, "#D7CCC8", BROWN, 1))
    o.append(ln(100, 160, 100, 64, GREEN, 3))
    for y, s in ((130, -1), (92, 1)):
        o.append(ell(100 + s * 28, y - 6, 26, 9, LGREEN, GREEN, 1, s * 22))
    for i in range(5):
        o.append(ell(100 + 14 * [-1.4, -0.7, 0, 0.7, 1.4][i], 56 - (i % 2) * 3, 8, 14, r.choice(PETALS), "#6A1B9A", 1, [-60, -30, 0, 30, 60][i]))
    o.append(circ(100, 58, 5, "#FDD835", "#F9A825", 1))
    o.append(ln(100, 166, 100, 196, BROWN, 3))
    for dx in (-22, -12, 12, 22):
        o.append(ln(100, 178, 100 + dx, 190, BROWN, 1))
    return "".join(o), {"leaf": (74, 124), "node": (100, 130), "internode": (100, 110), "flower": (100, 52), "root": (100, 190)}


def plant_svg(group: str, letters: Dict[str, str], r: random.Random) -> str:
    inner, anc = _plant_local(group, r)
    s, tx, ty = 1.3, 80, 12
    o = [f'<g transform="translate({tx} {ty}) scale({s})">{inner}</g>']
    anchors = {k: (tx + x * s, ty + y * s, "L" if x < 100 else "R") for k, (x, y) in anc.items()}
    if group == "fern":
        anchors["rhizome"] = (tx + 160 * s, ty + 150 * s, "R")
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o), 285)


def panel_svg(letters: Dict[str, str], r: random.Random) -> str:
    order = ["moss", "fern", "pine", "angio"]
    o: List[str] = []
    for i, g in enumerate(order):
        inner, _ = _plant_local(g, r)
        x, y = (i % 2) * 205 + 4, (i // 2) * 145
        o.append(f'<g transform="translate({x} {y}) scale(0.7)">{inner}</g>')
        o.append(circ(x + 150, y + 22, 11, "#FFFFFF", INK, 1.4) + txt(x + 150, y + 26, letters[g], 12, bold=True))
    return svg_wrap("".join(o), 290)


def roots_svg(order: Sequence[str], letters: Dict[str, str], r: random.Random) -> str:
    o: List[str] = []
    for i, kind in enumerate(order):
        cx = 105 + i * 210
        o.append(ln(cx - 90, 70, cx + 90, 70, BROWN, 2))
        o.append(ln(cx, 70, cx, 30, GREEN, 4) + ell(cx - 14, 36, 14, 6, LGREEN, GREEN, 1, -20) + ell(cx + 14, 30, 14, 6, LGREEN, GREEN, 1, 20))
        if kind == "tap":
            o.append(pth(f"M{cx} 70 L{cx} 230", "none", BROWN, 5))
            for k in range(6):
                y = 95 + k * 22
                s = 1 if k % 2 else -1
                o.append(ln(cx, y, cx + s * (34 - k * 3 + r.randint(-3, 3)), y + 20, BROWN, 1.6))
        else:
            for k in range(9):
                dx = (k - 4) * 14
                o.append(pth(f"M{cx + dx // 3} 70 Q{cx + dx} 130 {cx + dx * 1.3 + r.randint(-5, 5)} {185 + r.randint(0, 35)}", "none", BROWN, 1.6))
        o.append(circ(cx, 262, 12, "#FFFFFF", INK, 1.4) + txt(cx, 266, letters[kind], 12, bold=True))
    return svg_wrap("".join(o), 285)


# --------------------------------------------------------------------------- seeds
def seed_svg(kind: str, letters: Dict[str, str], r: random.Random) -> str:
    j = r.randint(-5, 5)
    o: List[str] = []
    if kind == "dicot":
        o.append(ell(210, 150, 122, 82, "#D7A86E", "#5D4037", 3))
        o.append(ell(180, 150, 100, 60 + j, "#FFF3E0", "#8D6E63", 1.5, 0))
        o.append(ell(240, 150, 100, 60 - j, "#FFF3E0", "#8D6E63", 1.5, 0))
        o.append(pth("M196 118 Q188 92 204 84", "none", GREEN, 4))
        o.append(pth("M210 206 Q214 238 234 236", "none", "#A1887F", 6))
        anchors = {"testa": (110, 108, "L"), "cotyledon": (160, 166, "L"), "plumule": (200, 90, "R"), "radicle": (228, 232, "R")}
    else:
        o.append(pth("M150 90 Q210 40 280 90 Q320 190 250 250 Q210 270 170 250 Q100 190 150 90 Z", "#E0B060", "#5D4037", 3))
        o.append(pth("M162 100 Q210 58 268 100 Q300 190 244 240 Q210 256 176 240 Q124 190 162 100 Z", "#FFF8E1", "#8D6E63", 1.5))
        o.append(pth(f"M165 150 Q190 {110 + j} 215 150 Q222 215 195 235 Q150 215 165 150 Z", "#FFE0B2", "#8D6E63", 1.5))
        o.append(pth("M180 128 Q176 105 192 98", "none", GREEN, 4))
        o.append(pth("M196 232 Q198 252 214 252", "none", "#A1887F", 6))
        anchors = {"testa": (300, 150, "R"), "cotyledon": (190, 190, "L"), "plumule": (186, 100, "L"),
                   "radicle": (206, 250, "L"), "endosperm": (250, 170, "R")}
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o))


# --------------------------------------------------------------------------- bar graph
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


# --------------------------------------------------------------------------- phylogenetic tree
def phylo_svg(numbers: Dict[str, str], times: Dict[str, int], r: random.Random) -> str:
    """Tips: pine, protea, palm, maize. Nodes n1 (root), n2, n3 numbered with `numbers`; times in MYA."""
    top, bottom, tmax = 50, 262, 320

    def y(t: int) -> float:
        return top + (bottom - top) * t / tmax

    tx = {"pine": 130, "protea": 215, "palm": 295, "maize": 370}
    n3x = (tx["palm"] + tx["maize"]) / 2
    n2x = (tx["protea"] + n3x) / 2
    n1x = (tx["pine"] + n2x) / 2
    y1, y2, y3 = y(times["n1"]), y(times["n2"]), y(times["n3"])
    o = [ln(50, top, 50, bottom + 6, INK, 1.4)]
    for t in range(0, tmax + 1, 80):
        o.append(ln(46, y(t), 50, y(t), INK, 1) + txt(42, y(t) + 3, f"{t}", 9, "end"))
    o.append(f'<text x="14" y="{(top + bottom) // 2}" font-size="9" text-anchor="middle" fill="{INK}" font-family="Arial" '
             f'transform="rotate(-90 14 {(top + bottom) // 2})">millions of years ago</text>')
    for a, b, yy in ((tx["pine"], n2x, y1), (tx["protea"], n3x, y2), (tx["palm"], tx["maize"], y3)):
        o.append(ln(a, yy, b, yy, INK, 2))
    o.append(ln(tx["pine"], y1, tx["pine"], top, INK, 2) + ln(tx["protea"], y2, tx["protea"], top, INK, 2))
    o.append(ln(tx["palm"], y3, tx["palm"], top, INK, 2) + ln(tx["maize"], y3, tx["maize"], top, INK, 2))
    o.append(ln(n1x, y1, n1x, y1 + 0, INK, 2) + ln(n2x, y2, n2x, y1, INK, 2) + ln(n3x, y3, n3x, y2, INK, 2))
    for k, (nx, yy) in {"n1": (n1x, y1), "n2": (n2x, y2), "n3": (n3x, y3)}.items():
        o.append(circ(round(nx, 1), round(yy, 1), 10, "#1F2937", INK, 1) + txt(round(nx, 1), round(yy + 4, 1), numbers[k], 11, fill="#FFFFFF", bold=True))
    for name, x in tx.items():
        o.append(txt(x, top - 8, name.capitalize(), 10, bold=True))
    return svg_wrap("".join(o), 285)


# --------------------------------------------------------------------------- germination tubes
def tubes_svg(conds: Sequence[Dict[str, Any]], letters: Sequence[str], r: random.Random) -> str:
    o: List[str] = []
    for i, (c, lt) in enumerate(zip(conds, letters)):
        x = 30 + i * 96
        o.append(rct(x, 80, 54, 150, "#F5FAFF", "#455A64", 2, 8))
        o.append(rct(x + 6, 62, 42, 22, "#FFFFFF", "#9E9E9E", 1, 4) if c["air"] else rct(x - 2, 72, 58, 10, "#795548", "#4E342E", 1))
        if c["water"]:
            o.append(rct(x + 3, 170, 48, 58, "#90CAF9", "none", 0, 6))
        if not c["air"]:
            o.append(rct(x + 3, 158, 48, 12, "#FFEE58", "none", 0))
        o.append(rct(x + 8, 150, 38, 16, "#EEEEEE", "#BDBDBD", 1))
        for s in range(3):
            o.append(ell(x + 16 + s * 11, 156, 4, 3, "#A1887F", BROWN, 1))
        temp = c["temp"]
        o.append(txt(x + 27, 252, f"{temp} °C", 10, bold=True))
        o.append(circ(x + 27, 38, 11, "#FFFFFF", INK, 1.4) + txt(x + 27, 42, lt, 12, bold=True))
    return svg_wrap("".join(o), 270)


# --------------------------------------------------------------------------- pine reproduction
def pine_repro_svg(letters: Dict[str, str], r: random.Random) -> str:
    j = r.randint(-8, 8)
    o = [pth(f"M20 {60 + j} Q200 40 400 {72 - j}", "none", BROWN, 6)]
    for x in range(50, 390, 34):
        yb = 58 + (x - 20) * 0.03 + j * (1 - x / 400)
        for a in (-24, -12, 0, 12, 24):
            o.append(ln(x, round(yb, 1), x + a, round(yb + 26, 1), GREEN, 1.4))
    for i in range(5):
        o.append(ell(110 + (i % 3) * 9, 96 + (i // 3) * 12 + i, 7, 11, "#FFCC80", "#E65100", 1))
    o.append(ln(300, 68, 300, 98, BROWN, 3))
    for i in range(4):
        for k in range(3):
            o.append(ell(292 + k * 8, 112 + i * 14, 11, 7, "#A1887F", "#4E342E", 1, 20 - k * 20))
    o.append(ell(210, 232, 7, 12, "#8D6E63", BROWN, 1, 20))
    o.append(ell(222, 222, 8, 17, "#E0E0E0", "#9E9E9E", 1, 35))
    o.append(pth("M320 250 Q335 205 372 214 Q380 240 348 258 Z", "#A1887F", "#4E342E", 1.4))
    o.append(ell(343, 236, 6, 10, "#E0E0E0", "#9E9E9E", 1, 30) + ell(358, 230, 6, 10, "#E0E0E0", "#9E9E9E", 1, 30))
    anchors = {"male_cone": (118, 100, "L"), "female_cone": (302, 126, "R"), "seed": (208, 236, "L"), "scale": (352, 246, "R")}
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o))


# --------------------------------------------------------------------------- fertilisation
def fert_svg(letters: Dict[str, str], r: random.Random) -> str:
    j = r.randint(-6, 6)
    o = [
        rct(196, 60, 28, 6, "#C5E1A5", GREEN, 1),
        ell(210, 56, 12, 8, "#FDD835", "#F9A825"),
        rct(204, 66, 12, 90, "#DCEDC8", GREEN, 1.2),
        pth(f"M210 64 Q{214 + j} 120 210 176", "none", "#F57F17", 2.4),
        ell(210, 250, 70, 64, "#F1F8E9", GREEN, 2),
        ell(210, 222, 34, 42, "#FFFFFF", "#33691E", 1.5),
        circ(210, 182, 3, "#F57F17", "#E65100", 1),
        circ(207, 196, 3, "#F57F17", "#E65100", 1),
        circ(210, 212, 5, "#F48FB1", "#AD1457", 1),
        circ(204, 230, 5, "#CE93D8", "#6A1B9A", 1) + circ(216, 230, 5, "#CE93D8", "#6A1B9A", 1),
        circ(210, 252, 4, "#BCAAA4", BROWN, 1),
    ]
    anchors = {
        "pollen_grain": (216, 54, "R"), "style": (204, 100, "L"), "pollen_tube": (214, 140, "R"),
        "ovary": (150, 270, "L"), "egg": (210, 212, "L"), "polar": (216, 230, "R"),
    }
    o.append(pointers(anchors, letters))
    return svg_wrap("".join(o))


# --------------------------------------------------------------------------- pollen grains
def pollen_svg(types: Sequence[str], sizes: Sequence[int], letters: Sequence[str], r: random.Random) -> str:
    o: List[str] = []
    for i, (t, d, lt) in enumerate(zip(types, sizes, letters)):
        cx, cy, rad = 105 + i * 210, 125, 28 + d * 0.5
        o.append(circ(cx, cy, rad, "#FFF59D", "#F57F17", 2))
        if t == "spiny":
            for k in range(24):
                import math
                a = k * math.pi / 12
                o.append(ln(round(cx + rad * math.cos(a), 1), round(cy + rad * math.sin(a), 1),
                            round(cx + (rad + 9) * math.cos(a), 1), round(cy + (rad + 9) * math.sin(a), 1), "#E65100", 1.6))
        o.append(txt(cx, 215, f"diameter {d} µm", 11))
        o.append(circ(cx, 245, 12, "#FFFFFF", INK, 1.4) + txt(cx, 249, lt, 12, bold=True))
    return svg_wrap("".join(o), 270)


def num_wrong(correct: float, cands: Sequence[float], fmt: Callable[[float], str]) -> List[str]:
    """Unique, positive numeric distractors (formatted) that differ from the correct value."""
    out: List[str] = []
    for c in cands:
        if c > 0 and abs(c - correct) > 1e-9 and fmt(c) not in out and fmt(c) != fmt(correct):
            out.append(fmt(c))
    return out

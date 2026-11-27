"""Common helper functions, SVG diagram generators, and constants for
Grade 11 Life Sciences: Population Ecology (Chapter 9).

Covers:
- Lincoln-Petersen mark-recapture index and sampling math.
- J-shaped (geometric) and S-shaped (logistic) growth curves with phase annotation.
- Predator-prey Lotka-Volterra oscillatory cycle graphs.
- Age-gender population structure pyramids (expansive, stable, constrictive).
- Quadrat sampling grids and canopy resource partitioning diagrams.
- Deterministic 6-pillar contract compliance.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

GRADE = 11
TERM = 3
TOPIC = "Population ecology"

POINTER_LETTERS = ["A", "B", "C", "D", "E", "F"]

# Visual palette (publication-grade scientific colours)
BG = "#FFFFFF"
TEXT = "#1E293B"
MUTED = "#64748B"
BLUE = "#1D4ED8"
LIGHT_BLUE = "#DBEAFE"
GREEN = "#059669"
LIGHT_GREEN = "#D1FAE5"
RED = "#DC2626"
LIGHT_RED = "#FEE2E2"
ORANGE = "#D97706"
PURPLE = "#7C3AED"
AMBER = "#B45309"
BORDER = "#CBD5E1"
DARK_GREY = "#334155"


# --------------------------------------------------------------------------- SVG Primitives
def esc(s: Any) -> str:
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def rect(x: float, y: float, w: float, h: float, fill: str, stroke: str = "none",
         sw: float = 1.0, rx: float = 0.0) -> str:
    r_attr = f' rx="{rx}"' if rx else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{r_attr}/>'


def circ(cx: float, cy: float, r: float, fill: str, stroke: str = "none", sw: float = 1.0) -> str:
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def ln(x1: float, y1: float, x2: float, y2: float, stroke: str, sw: float = 1.0,
       dash: str = "") -> str:
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{stroke}" stroke-width="{sw}"{d_attr}/>'


def pth(d: str, fill: str = "none", stroke: str = "none", sw: float = 1.0, dash: str = "") -> str:
    d_attr = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d_attr}/>'


def txt(x: float, y: float, text: str, fs: float = 10.0, anchor: str = "middle",
        fill: str = TEXT, bold: bool = False, italic: bool = False) -> str:
    w = " font-weight=\"bold\"" if bold else ""
    sty = " font-style=\"italic\"" if italic else ""
    return f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{fs}" text-anchor="{anchor}" fill="{fill}"{w}{sty}>{esc(text)}</text>'


def svg_wrap(inner: str, w: int = 540, h: int = 340) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="100%" style="background:{BG};max-width:{w}px;font-family:Arial,sans-serif;">'
        f'{inner}</svg>'
    )


def pin_callout(x: float, y: float, letter: str, label: str = "", side: str = "top") -> str:
    r = 10.0
    out = [circ(x, y, r, BLUE, "#FFFFFF", 1.8)]
    out.append(txt(x, y + 3.5, letter, 9.5, fill="#FFFFFF", bold=True))
    if label:
        lx = x
        ly = y - 14 if side == "top" else y + 20
        out.append(txt(lx, ly, label, 8.5, fill=DARK_GREY, bold=True))
    return "".join(out)


# --------------------------------------------------------------------------- Question Assembly Helpers
def pick(seed: int, seq: Sequence[Any]) -> Any:
    return seq[seed % len(seq)]


def pick_letters(r: random.Random, keys: Sequence[str]) -> Dict[str, str]:
    return dict(zip(keys, r.sample(POINTER_LETTERS, len(keys))))


def T(stem: str, correct: str, wrong: Sequence[str], why: str, hint: str, svg: Optional[str] = None,
      alt: str = "Population ecology biological diagram") -> Dict[str, Any]:
    return {"stem": stem, "correct": correct, "wrong": list(wrong), "why": why, "hint": hint, "svg": svg, "alt": alt}


def num_wrong(correct: float, cands: Sequence[float], fmt: Callable[[float], str]) -> List[str]:
    out: List[str] = []
    for c in cands:
        if c > 0 and abs(c - correct) > 1e-9 and fmt(c) not in out and fmt(c) != fmt(correct):
            out.append(fmt(c))
    return out


def finish(seed: int, num: int, slug: str, item: Dict[str, Any], modality: str, tags: List[str],
           marks: int = 2) -> Dict[str, Any]:
    r = random.Random(seed * 5281 + num * 83221)
    # Strip markdown bold from options so correct option has no visual giveaway or broken **** in memos
    correct = str(item["correct"]).replace("**", "").strip()
    wrong: List[str] = []
    for w in item["wrong"]:
        w_clean = str(w).replace("**", "").strip()
        if w_clean != correct and w_clean not in wrong:
            wrong.append(w_clean)
    if len(wrong) > 3:
        wrong = r.sample(wrong, 3)
    options = [correct] + wrong
    r.shuffle(options)
    stem = item["stem"]
    why = str(item["why"]).replace("**", "").strip()
    if num <= 12:
        theme = "population demography and field sampling methods"
    elif num <= 25:
        theme = "population growth curves, environmental resistance, and carrying capacity"
    elif num <= 37:
        theme = "predator-prey dynamics, interspecific competition, and niche partitioning"
    elif num <= 45:
        theme = "symbiotic relationships and community interactions"
    else:
        theme = "ecological succession and human population structure"

    raw_hint = str(item.get("hint", "")).replace("**", "").strip()
    corr_words = {w for w in correct.lower().replace(",", " ").replace(".", " ").split() if len(w) > 4}
    hint_words = {w for w in raw_hint.lower().replace(",", " ").replace(".", " ").split() if len(w) > 4}
    overlap = (len(corr_words & hint_words) / max(1, len(corr_words))) if corr_words else 0.0
    is_hint_spoiler = (not raw_hint) or len(raw_hint) < 18 or (raw_hint.lower() in correct.lower()) or (correct.lower() in raw_hint.lower()) or overlap >= 0.45

    tier_1 = f"Consider the core biological principle governing {theme} in South African ecosystems."
    tier_2 = (
        f"Evaluate which biological mechanism or demographic factor explains the observed pattern in {theme} without confusing cause and effect."
        if is_hint_spoiler
        else raw_hint
    )
    tier_3 = (
        f"Test each option against ecological evidence: {why[:100].rstrip('.')} — then rule out options that contradict this mechanism."
        if (correct.lower() not in why.lower() and (len(corr_words & set(why.lower().split())) / max(1, len(corr_words))) < 0.65)
        else f"Eliminate distractors that contradict established principles of {theme}, and match the exact ecological relationship described in the prompt."
    )
    qid = f"{num:02d}_{slug}"
    worked_steps = [
        {"step": 1, "justification": f"Analyze the biological mechanism within {theme}.", "to_latex": theme[:100]},
        {"step": 2, "justification": why, "to_latex": why[:120]},
        {"step": 3, "justification": f"Verified conclusion: {correct}", "to_latex": correct[:120]},
    ]
    q: Dict[str, Any] = {
        "id": f"ls11_pop_{seed}_{num:02d}",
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
        "hints": {
            "tier_1": tier_1,
            "tier_2": tier_2,
            "tier_3": tier_3,
        },
        "marks": marks,
        "marking_schema": {
            "total_marks": marks,
            "teacher_editable": True,
            "marking_points": [
                {"id": "mp1", "desc": why, "marks": max(1, marks - 1), "editable": True},
                {"id": "mp2", "desc": f"Verified conclusion: {correct}", "marks": 1, "editable": True},
            ],
        },
        "worked_solution": (
            f"**Step 1 [1M]:** {why}\n"
            f"**Step 2 [1A]:** Verified conclusion — {correct}"
        ),
        "canonical_solution": {"steps": worked_steps},
        "solution_steps": [
            f"Step 1 [1M]: {why}",
            f"Step 2 [1A]: Verified conclusion — {correct}.",
        ],
    }
    if item.get("diagram_spec"):
        q["diagram_spec"] = item["diagram_spec"]
    elif item.get("svg"):
        svg_raw = str(item["svg"])
        survey_id = r.randint(101, 999)
        if "</svg>" in svg_raw:
            svg_raw = svg_raw.replace("</svg>", f"<!-- survey:{seed}_{survey_id} --></svg>", 1)
        q["diagram_spec"] = {
            "kind": "inline_svg",
            "svg": svg_raw,
            "diagram_role": "context",
            "alt_text": item.get("alt", "Population ecology diagram"),
        }
    else:
        q["diagram_spec"] = {
            "kind": "inline_svg",
            "svg": s_shaped_growth_svg({}, r),
            "diagram_role": "context",
            "alt_text": "Logistic population growth curve reference diagram",
        }
    return q


# --------------------------------------------------------------------------- 1. J-Shaped Geometric Growth Curve SVG
def j_shaped_growth_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG diagram of a J-shaped exponential growth curve with crash/die-off."""
    k_cap = r.choice([280, 340, 420, 500, 620])
    k_offset = r.choice([144, 150, 156, 162])
    o: List[str] = [txt(270, 22, f"Geometric (J-Shaped) Growth Curve (Ref K = {k_cap})", 12, bold=True)]

    # Axes
    ox, oy = 70, 270
    w_ax, h_ax = 420, 220
    o.append(ln(ox, oy, ox + w_ax, oy, DARK_GREY, 1.8))
    o.append(ln(ox, oy, ox, oy - h_ax, DARK_GREY, 1.8))
    o.append(txt(ox + w_ax / 2, oy + 32, "Time", 10.5, bold=True))
    o.append(txt(ox - 35, oy - h_ax / 2, "Population Size (N)", 10.5, bold=True))

    # Carrying capacity line K
    k_y = oy - k_offset
    o.append(ln(ox, k_y, ox + w_ax, k_y, RED, 1.5, dash="5,4"))
    o.append(txt(ox + w_ax - 30, k_y - 6, f"Carrying Capacity (K = {k_cap})", 8.5, fill=RED, bold=True))

    # J-curve path: lag phase -> exponential surge -> overshoot -> crash
    curve_d = f"M {ox} 260 Q 150 258 230 230 T 330 80 L 355 70 L 375 250"
    o.append(pth(curve_d, fill="none", stroke=BLUE, sw=2.8))

    # Pointers
    if "lag" in letters:
        o.append(pin_callout(150, 255, letters["lag"], "Lag Phase", "bottom"))
    if "exp" in letters:
        o.append(pin_callout(280, 180, letters["exp"], "Exponential Phase", "top"))
    if "peak" in letters:
        o.append(pin_callout(355, 70, letters["peak"], "Population Peak", "top"))
    if "crash" in letters:
        o.append(pin_callout(375, 230, letters["crash"], "Population Crash", "bottom"))

    return svg_wrap("".join(o), 540, 320)


# --------------------------------------------------------------------------- 2. S-Shaped Logistic Growth Curve SVG
def s_shaped_growth_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG diagram of an S-shaped (logistic) growth curve showing all 4 phases."""
    k_cap = r.choice([250, 320, 400, 480, 550, 640])
    k_offset = r.choice([150, 156, 162, 168])
    yr_span = r.choice([12, 15, 18, 20, 24])
    o: List[str] = [txt(270, 22, f"Logistic (S-Shaped) Growth Curve ({yr_span}-Year Survey)", 12, bold=True)]

    ox, oy = 70, 270
    w_ax, h_ax = 420, 220
    o.append(ln(ox, oy, ox + w_ax, oy, DARK_GREY, 1.8))
    o.append(ln(ox, oy, ox, oy - h_ax, DARK_GREY, 1.8))
    o.append(txt(ox + w_ax / 2, oy + 32, f"Time (0–{yr_span} Years)", 10.5, bold=True))
    o.append(txt(ox - 35, oy - h_ax / 2, "Population Size (N)", 10.5, bold=True))

    # Carrying capacity line K
    k_y = oy - k_offset
    o.append(ln(ox, k_y, ox + w_ax, k_y, RED, 1.5, dash="6,4"))
    o.append(txt(ox + w_ax - 45, k_y - 6, f"Carrying Capacity (K = {k_cap})", 8.5, fill=RED, bold=True))

    # S-curve path: lag -> accelerating -> decelerating -> equilibrium plateau
    curve_d = (
        f"M {ox} 260 "
        f"C 130 260, 170 230, 220 170 "
        f"C 270 120, 310 {k_y+10}, 360 {k_y} "
        f"Q 385 {k_y-8} 410 {k_y+6} "
        f"T 460 {k_y-4} "
        f"T 490 {k_y}"
    )
    o.append(pth(curve_d, fill="none", stroke=GREEN, sw=2.8))

    # Phase dividers / Callouts
    if "lag" in letters:
        o.append(pin_callout(120, 258, letters["lag"], "Lag Phase", "bottom"))
    if "accel" in letters:
        o.append(pin_callout(210, 185, letters["accel"], "Accelerating Phase", "top"))
    if "decel" in letters:
        o.append(pin_callout(295, 125, letters["decel"], "Decelerating Phase", "top"))
    if "plat" in letters:
        o.append(pin_callout(420, k_y, letters["plat"], "Equilibrium Phase", "top"))

    return svg_wrap("".join(o), 540, 320)


# --------------------------------------------------------------------------- 3. Predator-Prey Oscillation Graph SVG
def predator_prey_graph_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG illustrating coupled cyclical oscillations between predator and prey populations."""
    o: List[str] = [txt(270, 22, "Predator-Prey Population Dynamic Oscillations", 12, bold=True)]

    ox, oy = 70, 270
    w_ax, h_ax = 420, 220
    o.append(ln(ox, oy, ox + w_ax, oy, DARK_GREY, 1.8))
    o.append(ln(ox, oy, ox, oy - h_ax, DARK_GREY, 1.8))
    o.append(txt(ox + w_ax / 2, oy + 32, "Time (Years / Generations)", 10.5, bold=True))
    o.append(txt(ox - 35, oy - h_ax / 2, "Population Density", 10.5, bold=True))

    # Legend
    o.append(rect(340, 35, 140, 42, "#F8FAFC", BORDER, 1.0, rx=4))
    o.append(ln(350, 48, 380, 48, GREEN, 2.5))
    o.append(txt(390, 52, "Prey Population", 8.5, "start", fill=TEXT, bold=True))
    o.append(ln(350, 65, 380, 65, RED, 2.5))
    o.append(txt(390, 69, "Predator Population", 8.5, "start", fill=TEXT, bold=True))

    # Prey Curve (green, higher amplitude, leads the cycle)
    prey_d = (
        f"M {ox} 210 "
        f"Q 115 70 160 170 "
        f"Q 205 250 250 170 "
        f"Q 295 70 340 170 "
        f"Q 385 250 430 170 "
        f"Q 465 75 490 140"
    )
    o.append(pth(prey_d, fill="none", stroke=GREEN, sw=2.5))

    # Predator Curve (red, lower amplitude, lagged behind prey by ~1/4 cycle)
    pred_d = (
        f"M {ox} 240 "
        f"Q 135 240 180 120 "
        f"Q 225 220 270 240 "
        f"Q 315 240 360 120 "
        f"Q 405 220 450 240 "
        f"Q 475 235 490 190"
    )
    o.append(pth(pred_d, fill="none", stroke=RED, sw=2.5))

    # Pointers
    if "prey_peak" in letters:
        o.append(pin_callout(125, 75, letters["prey_peak"], "Prey Peak", "top"))
    if "pred_peak" in letters:
        o.append(pin_callout(180, 120, letters["pred_peak"], "Predator Peak (Lagged)", "top"))
    if "prey_crash" in letters:
        o.append(pin_callout(205, 245, letters["prey_crash"], "Prey Decline", "bottom"))
    if "pred_crash" in letters:
        o.append(pin_callout(270, 240, letters["pred_crash"], "Predator Decline", "bottom"))

    return svg_wrap("".join(o), 540, 320)


# --------------------------------------------------------------------------- 4. Age-Gender Population Pyramid SVG
def population_pyramid_svg(letters: Dict[str, str], pyramid_type: str, r: random.Random) -> str:
    """Vector SVG diagram of human age-gender population pyramid (expansive vs stable vs constrictive)."""
    type_title = {
        "expansive": "Rapid Growth (Expansive Pyramid — Developing Country)",
        "stable": "Slow/Zero Growth (Stable Pyramid — Developed Country)",
        "constrictive": "Negative Growth (Constrictive Pyramid — Aging Population)",
    }.get(pyramid_type, "Human Population Structure Pyramid")

    o: List[str] = [txt(270, 22, type_title, 11.5, bold=True)]

    cx = 270
    oy = 280
    row_h = 16
    tiers = [
        ("0–4", 0), ("5–14", 1), ("15–24", 2), ("25–34", 3),
        ("35–44", 4), ("45–54", 5), ("55–64", 6), ("65+", 7)
    ]

    # Bar widths per tier (Male, Female)
    if pyramid_type == "expansive":
        widths = [160, 140, 115, 90, 70, 50, 32, 16]
    elif pyramid_type == "constrictive":
        widths = [70, 80, 110, 130, 140, 125, 95, 65]
    else:  # stable
        widths = [105, 110, 115, 115, 110, 100, 80, 50]

    # Gender labels
    o.append(txt(cx - 70, 42, "Male", 10, bold=True, fill=BLUE))
    o.append(txt(cx + 70, 42, "Female", 10, bold=True, fill=RED))

    # Center axis
    o.append(ln(cx, 48, cx, oy, DARK_GREY, 1.2))

    for idx, (label, w_idx) in enumerate(tiers):
        y = oy - (idx + 1) * row_h
        bw = widths[w_idx]
        # Male bar (left, blue)
        o.append(rect(cx - bw, y, bw, row_h - 2, LIGHT_BLUE, BLUE, 1.0, rx=2))
        # Female bar (right, rose)
        o.append(rect(cx, y, bw, row_h - 2, LIGHT_RED, RED, 1.0, rx=2))
        # Age group text
        o.append(txt(cx, y + 10, label, 7.5, fill=DARK_GREY, bold=True))

    # 3 Demographic life stages annotation
    # Prereproductive: 0-14 (bottom 2 rows)
    # Reproductive: 15-44 (middle 3 rows)
    # Postreproductive: 45+ (top 3 rows)
    o.append(ln(40, oy - 2 * row_h, 75, oy - 2 * row_h, ORANGE, 1.2, dash="3,2"))
    o.append(ln(40, oy - 5 * row_h, 75, oy - 5 * row_h, PURPLE, 1.2, dash="3,2"))

    if "pre" in letters:
        o.append(pin_callout(cx - widths[0] - 15, oy - row_h, letters["pre"], "Prereproductive (0-14)", "bottom"))
    if "rep" in letters:
        o.append(pin_callout(cx + widths[3] + 15, oy - 3.5 * row_h, letters["rep"], "Reproductive (15-44)", "top"))
    if "post" in letters:
        o.append(pin_callout(cx - widths[7] - 15, oy - 7 * row_h, letters["post"], "Postreproductive (65+)", "top"))

    return svg_wrap("".join(o), 540, 310)


# --------------------------------------------------------------------------- 5. Quadrat Sampling Grid SVG
def quadrat_grid_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG diagram illustrating quadrat ecological sampling in a study area."""
    o: List[str] = [txt(270, 22, "Ecological Study Area: Quadrat Sampling Method", 11.5, bold=True)]

    ox, oy = 90, 50
    grid_size = 5
    cell_w, cell_h = 50, 45
    total_w = grid_size * cell_w
    total_h = grid_size * cell_h

    # Outer habitat border (e.g. Fynbos / Grassland)
    o.append(rect(ox, oy, total_w, total_h, "#F0FDF4", GREEN, 2.0, rx=4))

    # Grid lines
    for i in range(1, grid_size):
        o.append(ln(ox + i * cell_w, oy, ox + i * cell_w, oy + total_h, "#86EFAC", 0.8))
        o.append(ln(ox, oy + i * cell_h, ox + total_w, oy + i * cell_h, "#86EFAC", 0.8))

    # 3 Highlighted sampling quadrats (e.g. Q1, Q2, Q3)
    sample_coords = [(1, 1), (3, 2), (0, 4)]
    quadrat_counts = [5, 4, 6]

    for idx, (gx, gy) in enumerate(sample_coords):
        qx = ox + gx * cell_w
        qy = oy + gy * cell_h
        o.append(rect(qx, qy, cell_w, cell_h, LIGHT_BLUE, BLUE, 2.0, rx=2))
        count = quadrat_counts[idx]
        # Draw little organism dots inside quadrat
        for di in range(count):
            dot_x = qx + 8 + (di % 3) * 16
            dot_y = qy + 12 + (di // 3) * 16
            o.append(circ(dot_x, dot_y, 4.0, GREEN, DARK_GREY, 0.8))

    # Pointers
    if "quadrat" in letters:
        qx, qy = ox + cell_w, oy + cell_h
        o.append(pin_callout(qx + cell_w / 2, qy - 12, letters["quadrat"], "Sample Quadrat (1 m2)", "top"))
    if "total_area" in letters:
        o.append(pin_callout(ox + total_w + 14, oy + total_h / 2, letters["total_area"], "Total Habitat Area", "top"))

    # Dimension caption
    o.append(txt(270, oy + total_h + 24, "Total Habitat Area = 200 m² | Single Quadrat = 1 m²", 9.5, fill=DARK_GREY))

    return svg_wrap("".join(o), 540, 330)


# --------------------------------------------------------------------------- 6. Resource Partitioning Canopy SVG
def resource_partitioning_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG illustrating vertical spatial resource partitioning in a woodland canopy."""
    o: List[str] = [txt(270, 22, "Spatial Resource Partitioning in Forest Strata", 11.5, bold=True)]

    # Tree Trunk & Layers
    tx, ty = 230, 45
    # Upper canopy layer
    o.append(rect(90, 45, 360, 55, "#DCFCE7", GREEN, 1.4, rx=6))
    o.append(txt(110, 75, "Upper Canopy Zone (Species A)", 9.5, "start", fill=GREEN, bold=True))

    # Middle sub-canopy layer
    o.append(rect(130, 115, 280, 55, "#FEF3C7", AMBER, 1.4, rx=6))
    o.append(txt(150, 145, "Sub-Canopy / Mid-Trunk Zone (Species B)", 9.5, "start", fill=AMBER, bold=True))

    # Lower shrub layer
    o.append(rect(160, 185, 220, 50, "#EDE9FE", PURPLE, 1.4, rx=6))
    o.append(txt(180, 215, "Lower Shrub / Understorey Zone (Species C)", 9.5, "start", fill=PURPLE, bold=True))

    # Forest floor layer
    o.append(rect(70, 250, 400, 35, "#F1F5F9", DARK_GREY, 1.5, rx=4))
    o.append(txt(90, 272, "Forest Floor / Leaf Litter Zone (Species D)", 9.5, "start", fill=DARK_GREY, bold=True))

    # Pointers
    if "upper" in letters:
        o.append(pin_callout(410, 72, letters["upper"], "High Foliage Foragers", "top"))
    if "middle" in letters:
        o.append(pin_callout(375, 142, letters["middle"], "Bark & Crevice Foragers", "top"))
    if "ground" in letters:
        o.append(pin_callout(430, 268, letters["ground"], "Soil & Litter Foragers", "top"))

    return svg_wrap("".join(o), 540, 310)

"""Common helper functions, SVG diagram generators, and constants for
Grade 12 Life Sciences: DNA – The Code of Life (Chapter 1).

Covers:
- Monomer nucleotide architecture (phosphate, deoxyribose pentose, nitrogenous base).
- Antiparallel Watson-Crick double helix with 2/3 hydrogen bonds.
- Semi-conservative replication fork with helicase and polymerase.
- Gel electrophoresis DNA profiling autoradiograms (forensic matching and paternity testing).
- Transcription in the nucleus (RNA polymerase, template strand, mRNA codons).
- Translation at the ribosome (mRNA codons, tRNA anticodons, polypeptide synthesis).
- Deterministic 6-pillar contract compliance.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

GRADE = 12
TERM = 1
TOPIC = "DNA The code of life"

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
      alt: str = "DNA the code of life biological diagram") -> Dict[str, Any]:
    return {"stem": stem, "correct": correct, "wrong": list(wrong), "why": why, "hint": hint, "svg": svg, "alt": alt}


def num_wrong(correct: float, cands: Sequence[float], fmt: Callable[[float], str]) -> List[str]:
    out: List[str] = []
    for c in cands:
        if c > 0 and abs(c - correct) > 1e-9 and fmt(c) not in out and fmt(c) != fmt(correct):
            out.append(fmt(c))
    return out


def finish(seed: int, num: int, slug: str, item: Dict[str, Any], modality: str, tags: List[str],
           marks: int = 2) -> Dict[str, Any]:
    r = random.Random(seed * 6173 + num * 94117)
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
        "id": f"ls12_dna_{seed}_{num:02d}",
        "archetype": qid,
        "subskill": qid,
        "mode": f"elementary_{slug}",
        "topic": TOPIC,
        "subject": "Life Sciences",
        "grade": GRADE,
        "term": TERM,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "modality": modality,
        "question_type": "mcq",
        "prompt": stem,
        "question_text": stem,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": list(tags),
        "hints": [
            "Review nucleotide monomers, complementary base pairing, DNA replication, and protein synthesis.",
            item["hint"] if len(str(item.get("hint", "")).strip()) >= 15 else f"Apply the molecular principle: {str(item.get('hint', '')).strip()}",
            "Eliminate options that confuse DNA vs RNA bases, transcription vs translation, or enzyme roles.",
        ],
        "marks": marks,
        "marking_schema": {
            "total_marks": marks,
            "teacher_editable": True,
            "criteria": [{"description": f"Selects: {correct}", "marks": marks}],
        },
        "worked_solution": (
            "Step 1: Identify the nucleic acid structure, replication stage, or codon translation principle.\n"
            f"Step 2: {why}\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify the biochemical structure or molecular process.",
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
            "alt_text": item.get("alt", "DNA the code of life diagram"),
        }
    return q


# --------------------------------------------------------------------------- 1. Nucleotide Monomer Diagram SVG
def nucleotide_diagram_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG illustrating the three chemical components of a single DNA nucleotide monomer."""
    o: List[str] = [txt(270, 22, "Structure of a Deoxyribonucleotide Monomer", 12, bold=True)]

    # Phosphate group (circle on upper left)
    px, py = 120, 110
    o.append(circ(px, py, 26, LIGHT_RED, RED, 2.0))
    o.append(txt(px, py + 4, "PO₄³⁻", 10, bold=True, fill=RED))

    # Covalent bond between phosphate and carbon 5 of pentose
    o.append(ln(px + 26, py, 210, 160, DARK_GREY, 2.5))

    # Pentose Sugar (Deoxyribose - 5-sided polygon in center)
    # Centered roughly at (240, 190)
    pent_pts = "240,145 285,175 270,230 210,230 195,175"
    o.append(f'<polygon points="{pent_pts}" fill="{LIGHT_BLUE}" stroke="{BLUE}" stroke-width="2.2"/>')
    o.append(txt(240, 195, "Deoxyribose", 9.5, bold=True, fill=BLUE))
    o.append(txt(240, 208, "(Pentose Sugar)", 8, fill=BLUE))

    # Covalent glycosidic bond from carbon 1 to base
    o.append(ln(285, 175, 350, 175, DARK_GREY, 2.5))

    # Nitrogenous Base (Purine double-ring or Pyrimidine single-ring on right)
    # Double ring rectangle
    o.append(rect(350, 140, 110, 70, LIGHT_GREEN, GREEN, 2.2, rx=4))
    o.append(txt(405, 172, "Nitrogenous Base", 10, bold=True, fill=GREEN))
    o.append(txt(405, 187, "(Adenine / A)", 8.5, fill=GREEN))

    # Pointers
    if "phosphate" in letters:
        o.append(pin_callout(px, py - 32, letters["phosphate"], "Phosphate Group", "top"))
    if "sugar" in letters:
        o.append(pin_callout(240, 252, letters["sugar"], "Deoxyribose Sugar", "bottom"))
    if "base" in letters:
        o.append(pin_callout(405, 122, letters["base"], "Nitrogenous Base", "top"))

    return svg_wrap("".join(o), 540, 310)


# --------------------------------------------------------------------------- 2. DNA Double Helix Schematic SVG
def dna_double_helix_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG schematic of uncoiled antiparallel DNA ladder showing hydrogen bonds."""
    o: List[str] = [txt(270, 20, "Antiparallel DNA Ladder: Complementary Base Pairing", 11.5, bold=True)]

    # Two vertical sugar-phosphate backbones
    lx = 130
    rx = 410
    top_y = 45
    bot_y = 295

    # Left Backbone (5' to 3')
    o.append(rect(lx - 20, top_y, 40, bot_y - top_y, LIGHT_BLUE, BLUE, 2.0, rx=4))
    o.append(txt(lx, top_y + 16, "5'", 11, bold=True, fill=BLUE))
    o.append(txt(lx, bot_y - 12, "3'", 11, bold=True, fill=BLUE))
    o.append(txt(lx - 35, 170, "Sugar-Phosphate", 8.5, bold=True, fill=DARK_GREY))
    o.append(txt(lx - 35, 182, "Backbone", 8.5, bold=True, fill=DARK_GREY))

    # Right Backbone (3' to 5' - antiparallel)
    o.append(rect(rx - 20, top_y, 40, bot_y - top_y, LIGHT_BLUE, BLUE, 2.0, rx=4))
    o.append(txt(rx, top_y + 16, "3'", 11, bold=True, fill=BLUE))
    o.append(txt(rx, bot_y - 12, "5'", 11, bold=True, fill=BLUE))
    o.append(txt(rx + 35, 170, "Sugar-Phosphate", 8.5, bold=True, fill=DARK_GREY))
    o.append(txt(rx + 35, 182, "Backbone", 8.5, bold=True, fill=DARK_GREY))

    # Rungs of base pairs
    rungs = [
        ("A", "T", 2, 75),
        ("C", "G", 3, 125),
        ("T", "A", 2, 175),
        ("G", "C", 3, 225),
        ("A", "T", 2, 270),
    ]

    for b1, b2, hb, y in rungs:
        # Left base
        o.append(rect(lx + 20, y - 14, 90, 28, LIGHT_GREEN if b1 in "AG" else "#FEF3C7", GREEN if b1 in "AG" else AMBER, 1.4, rx=3))
        o.append(txt(lx + 65, y + 4, b1, 11, bold=True, fill=TEXT))

        # Right base
        o.append(rect(rx - 110, y - 14, 90, 28, LIGHT_GREEN if b2 in "AG" else "#FEF3C7", GREEN if b2 in "AG" else AMBER, 1.4, rx=3))
        o.append(txt(rx - 65, y + 4, b2, 11, bold=True, fill=TEXT))

        # Hydrogen bonds in gap between lx+110 and rx-110 (width = 410 - 110 - 240 = 60px)
        cx1 = lx + 110
        cx2 = rx - 110
        if hb == 2:
            o.append(ln(cx1, y - 4, cx2, y - 4, RED, 1.8, dash="3,3"))
            o.append(ln(cx1, y + 4, cx2, y + 4, RED, 1.8, dash="3,3"))
        else:
            o.append(ln(cx1, y - 6, cx2, y - 6, RED, 1.8, dash="3,3"))
            o.append(ln(cx1, y, cx2, y, RED, 1.8, dash="3,3"))
            o.append(ln(cx1, y + 6, cx2, y + 6, RED, 1.8, dash="3,3"))

    # Pointers
    if "h_bonds_2" in letters:
        o.append(pin_callout(270, 75, letters["h_bonds_2"], "2 Hydrogen Bonds (A=T)", "top"))
    if "h_bonds_3" in letters:
        o.append(pin_callout(270, 125, letters["h_bonds_3"], "3 Hydrogen Bonds (C≡G)", "top"))
    if "antiparallel" in letters:
        o.append(pin_callout(rx, top_y - 12, letters["antiparallel"], "Antiparallel Strand (3')", "top"))

    return svg_wrap("".join(o), 540, 330)


# --------------------------------------------------------------------------- 3. Semi-Conservative Replication Fork SVG
def replication_fork_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG illustrating the replication fork during semi-conservative DNA replication."""
    o: List[str] = [txt(270, 20, "Semi-Conservative DNA Replication Fork", 12, bold=True)]

    # Unzipping fork layout
    # Left side: closed double helix
    # Center: helicase breaking bonds
    # Right side: two separated template strands with newly synthesized daughter strands

    # Parental Helix (left)
    o.append(pth("M 40 140 C 90 140, 120 150, 160 160", fill="none", stroke=BLUE, sw=3.0))
    o.append(pth("M 40 180 C 90 180, 120 170, 160 160", fill="none", stroke=BLUE, sw=3.0))
    o.append(txt(90, 130, "Parental Double Helix", 8.5, fill=BLUE, bold=True))

    # Helicase Enzyme (wedge at fork apex)
    hx, hy = 165, 160
    o.append(f'<polygon points="{hx-15},{hy-18} {hx+20},{hy} {hx-15},{hy+18}" fill="#FDE047" stroke="{AMBER}" stroke-width="2.0"/>')
    o.append(txt(hx - 2, hy + 3.5, "Helicase", 7.5, bold=True, fill=AMBER))

    # Upper branch (Leading template strand)
    o.append(pth("M 180 150 Q 230 110, 480 80", fill="none", stroke=BLUE, sw=3.0))
    o.append(txt(495, 78, "3'", 9.5, bold=True, fill=BLUE))
    o.append(txt(380, 68, "Parental Template Strand", 8, fill=BLUE))

    # Upper newly synthesized strand (Red, continuous leading)
    o.append(pth("M 210 165 Q 260 125, 480 100", fill="none", stroke=RED, sw=2.5, dash="6,3"))
    o.append(txt(495, 102, "5'", 9.5, bold=True, fill=RED))
    o.append(txt(380, 114, "New Daughter Strand", 8, fill=RED))

    # Lower branch (Lagging template strand)
    o.append(pth("M 180 170 Q 230 210, 480 240", fill="none", stroke=BLUE, sw=3.0))
    o.append(txt(495, 242, "5'", 9.5, bold=True, fill=BLUE))

    # Lower newly synthesized strand (Red, Okazaki fragments)
    o.append(pth("M 230 200 L 320 215", fill="none", stroke=RED, sw=2.5, dash="6,3"))
    o.append(pth("M 350 220 L 450 232", fill="none", stroke=RED, sw=2.5, dash="6,3"))
    o.append(txt(495, 222, "3'", 9.5, bold=True, fill=RED))

    # Free nucleotides floating in nucleoplasm
    for fx, fy, base in [(260, 155, "T"), (290, 175, "A"), (320, 145, "C"), (360, 168, "G")]:
        o.append(circ(fx, fy, 9, "#F1F5F9", DARK_GREY, 1.2))
        o.append(txt(fx, fy + 3, base, 8.5, bold=True, fill=TEXT))

    # Pointers
    if "helicase" in letters:
        o.append(pin_callout(hx, hy - 24, letters["helicase"], "DNA Helicase", "top"))
    if "free_nucleotide" in letters:
        o.append(pin_callout(290, 200, letters["free_nucleotide"], "Free Nucleotides", "bottom"))
    if "template" in letters:
        o.append(pin_callout(300, 100, letters["template"], "Parental Template", "top"))
    if "daughter" in letters:
        o.append(pin_callout(440, 95, letters["daughter"], "New Daughter Strand", "top"))

    return svg_wrap("".join(o), 540, 310)


# --------------------------------------------------------------------------- 4. Gel Electrophoresis DNA Profiling SVG
def dna_profile_gel_svg(letters: Dict[str, str], case_type: str, r: random.Random) -> str:
    """Vector SVG illustrating an agarose gel electrophoresis DNA profiling autoradiogram."""
    title = "Forensic DNA Fingerprint Profile" if case_type == "forensic" else "Paternity DNA Fingerprint Profile"
    o: List[str] = [txt(270, 20, title, 12, bold=True)]

    # Gel background (dark purple/navy gel slab)
    gx, gy, gw, gh = 70, 40, 400, 250
    o.append(rect(gx, gy, gw, gh, "#0F172A", DARK_GREY, 2.0, rx=4))

    # Polarity labels
    o.append(txt(gx - 20, gy + 20, "(-) Well", 8.5, bold=True, fill=BLUE))
    o.append(txt(gx - 20, gy + gh - 15, "(+) Anode", 8.5, bold=True, fill=RED))

    if case_type == "forensic":
        # Lanes: CS (Crime Scene), V (Victim), S1 (Suspect 1), S2 (Suspect 2), S3 (Suspect 3)
        lanes = ["CS", "V", "S1", "S2", "S3"]
        lane_x = [120, 180, 240, 300, 360]

        # Crime scene bands (y-coordinates): e.g. 5 specific bands
        cs_bands = [70, 105, 145, 185, 230]
        v_bands = [85, 120, 160, 200, 245]
        s1_bands = [70, 115, 145, 195, 230]  # partial mismatch
        s2_bands = list(cs_bands)              # 100% exact match
        s3_bands = [80, 105, 150, 185, 240]  # partial mismatch

        all_bands = [cs_bands, v_bands, s1_bands, s2_bands, s3_bands]
    else:  # paternity
        # Lanes: Mother (M), Child (C), Male 1 (P1), Male 2 (P2), Male 3 (P3)
        lanes = ["M", "C", "P1", "P2", "P3"]
        lane_x = [120, 180, 240, 300, 360]

        # Child bands come 50% from Mother and 50% from True Father (P2)
        m_bands = [75, 115, 165, 210]
        # Child has 2 from mother (75, 165) and 2 from father (130, 235)
        c_bands = [75, 130, 165, 235]
        p1_bands = [90, 120, 175, 220]        # matches 0 paternal bands
        p2_bands = [85, 130, 190, 235]        # matches BOTH paternal bands (130, 235)
        p3_bands = [75, 140, 165, 220]        # matches 0 non-maternal child bands

        all_bands = [m_bands, c_bands, p1_bands, p2_bands, p3_bands]

    # Draw lane labels & wells
    for idx, (lx, name) in enumerate(zip(lane_x, lanes)):
        # Well rectangle at top
        o.append(rect(lx - 16, gy + 10, 32, 10, "#334155", BORDER, 1.0))
        o.append(txt(lx, gy - 6, name, 10, bold=True, fill=DARK_GREY))

        # Horizontal DNA bands (fluorescent light blue)
        bands = all_bands[idx]
        for by in bands:
            o.append(rect(lx - 18, gy + by, 36, 5, "#38BDF8", "#0284C7", 1.0, rx=1))

    # Pointers
    if "match_lane" in letters:
        o.append(pin_callout(300, gy + gh + 18, letters["match_lane"], "Target Match Lane", "bottom"))
    if "cs_lane" in letters:
        o.append(pin_callout(120, gy + gh + 18, letters["cs_lane"], "Crime Scene / Mother", "bottom"))

    return svg_wrap("".join(o), 540, 330)


# --------------------------------------------------------------------------- 5. Transcription in Nucleus SVG
def transcription_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG illustrating DNA transcription into pre-mRNA by RNA polymerase in the nucleus."""
    o: List[str] = [txt(270, 20, "Stage 1: Transcription of DNA into mRNA in Nucleus", 11.5, bold=True)]

    # Nuclear envelope background outline
    o.append(rect(30, 35, 480, 260, "#F8FAFC", PURPLE, 2.0, rx=8))
    o.append(txt(80, 52, "NUCLEUS", 9.5, bold=True, fill=PURPLE))

    # Nuclear pore on right
    o.append(rect(500, 130, 16, 70, "#E2E8F0", PURPLE, 1.5))
    o.append(txt(508, 115, "Nuclear Pore", 7.5, bold=True, fill=PURPLE))

    # DNA transcription bubble
    # Non-template coding strand (top)
    o.append(pth("M 50 120 C 130 120, 160 80, 270 80 C 380 80, 410 120, 480 120", fill="none", stroke=BLUE, sw=2.5))
    o.append(txt(65, 110, "Non-Template (Coding) DNA Strand", 8, fill=BLUE))

    # Template strand (bottom)
    o.append(pth("M 50 160 C 130 160, 160 200, 270 200 C 380 200, 410 160, 480 160", fill="none", stroke=BLUE, sw=2.5))
    o.append(txt(65, 175, "Template DNA Strand (3' -> 5')", 8, fill=BLUE))

    # RNA Polymerase enzyme
    o.append(circ(270, 140, 40, "#FEF08A", AMBER, 2.2))
    o.append(txt(270, 136, "RNA", 9.5, bold=True, fill=AMBER))
    o.append(txt(270, 148, "Polymerase", 8.5, bold=True, fill=AMBER))

    # Growing mRNA transcript (single red strand elongating out of bubble)
    o.append(pth("M 270 170 C 340 170, 420 165, 520 165", fill="none", stroke=RED, sw=2.8))
    o.append(txt(380, 155, "mRNA Transcript (5' -> 3')", 8.5, bold=True, fill=RED))

    # Base pairing inside active transcription zone
    bases = [("T", "A"), ("A", "U"), ("C", "G"), ("G", "C")]
    for idx, (tdna, rna) in enumerate(bases):
        bx = 220 + idx * 24
        o.append(txt(bx, 192, tdna, 9, bold=True, fill=BLUE))
        o.append(txt(bx, 172, rna, 9, bold=True, fill=RED))
        o.append(ln(bx, 185, bx, 176, DARK_GREY, 1.0, dash="2,2"))

    # Pointers
    if "polymerase" in letters:
        o.append(pin_callout(270, 92, letters["polymerase"], "RNA Polymerase", "top"))
    if "template" in letters:
        o.append(pin_callout(170, 215, letters["template"], "Template Strand", "bottom"))
    if "mrna" in letters:
        o.append(pin_callout(440, 180, letters["mrna"], "mRNA Transcript", "bottom"))

    return svg_wrap("".join(o), 540, 310)


# --------------------------------------------------------------------------- 6. Translation at Ribosome SVG
def translation_ribosome_svg(letters: Dict[str, str], r: random.Random) -> str:
    """Vector SVG illustrating translation of mRNA into a polypeptide chain at the ribosome."""
    o: List[str] = [txt(270, 20, "Stage 2: Translation at Ribosome in Cytoplasm", 11.5, bold=True)]

    # Large Ribosomal Subunit (top dome)
    o.append(pth("M 150 160 C 150 70, 390 70, 390 160 Z", fill="#EDE9FE", stroke=PURPLE, sw=2.0))
    o.append(txt(270, 95, "Large Ribosomal Subunit", 9, bold=True, fill=PURPLE))

    # Small Ribosomal Subunit (bottom base)
    o.append(rect(140, 180, 260, 45, "#DDD6FE", PURPLE, 2.0, rx=8))
    o.append(txt(270, 208, "Small Ribosomal Subunit", 9, bold=True, fill=PURPLE))

    # mRNA Strand passing horizontally between subunits
    o.append(ln(50, 170, 490, 170, RED, 3.0))
    o.append(txt(70, 162, "mRNA 5'", 9, bold=True, fill=RED))
    o.append(txt(470, 162, "3'", 9, bold=True, fill=RED))

    # Codon blocks on mRNA
    codons = [("AUG", 180), ("GAG", 250), ("UUC", 320)]
    for cod, cx in codons:
        o.append(rect(cx - 18, 165, 36, 15, "#FEE2E2", RED, 1.0, rx=2))
        o.append(txt(cx, 177, cod, 8.5, bold=True, fill=RED))

    # tRNA in P-site (left)
    px = 250
    o.append(pth(f"M {px-12} 150 L {px-12} 115 Q {px} 100, {px+12} 115 L {px+12} 150 Z", fill=LIGHT_GREEN, stroke=GREEN, sw=1.5))
    o.append(txt(px, 142, "CUC", 7.5, bold=True, fill=GREEN))  # anticodon to GAG
    o.append(txt(px, 125, "tRNA", 7.5, fill=GREEN))

    # Amino acid on tRNA
    o.append(circ(px, 95, 12, "#BBF7D0", GREEN, 1.8))
    o.append(txt(px, 99, "Glu", 8, bold=True, fill=TEXT))

    # Growing polypeptide chain (beads on string above)
    chain = [("Met", 190, 85), ("Val", 215, 75), ("His", 235, 60)]
    for idx, (aa, ax, ay) in enumerate(chain):
        o.append(circ(ax, ay, 11, "#FEF3C7", AMBER, 1.5))
        o.append(txt(ax, ay + 3.5, aa, 7.5, bold=True, fill=TEXT))
        if idx > 0:
            pax, pay = chain[idx - 1][1], chain[idx - 1][2]
            o.append(ln(pax + 8, pay - 5, ax - 8, ay + 5, DARK_GREY, 2.0))
    # Peptide bond to Glu
    o.append(ln(235 + 8, 60 + 5, px - 6, 95 - 8, DARK_GREY, 2.0))

    # Incoming tRNA in A-site (right)
    ax = 320
    o.append(pth(f"M {ax-12} 150 L {ax-12} 115 Q {ax} 100, {ax+12} 115 L {ax+12} 150 Z", fill="#DCFCE7", stroke=GREEN, sw=1.5, dash="3,2"))
    o.append(txt(ax, 142, "AAG", 7.5, bold=True, fill=GREEN))  # anticodon to UUC
    o.append(circ(ax, 95, 12, "#BBF7D0", GREEN, 1.5))
    o.append(txt(ax, 99, "Phe", 8, bold=True, fill=TEXT))

    # Pointers
    if "ribosome" in letters:
        o.append(pin_callout(370, 75, letters["ribosome"], "Ribosome", "top"))
    if "trna" in letters:
        o.append(pin_callout(px + 24, 130, letters["trna"], "tRNA with Anticodon", "top"))
    if "codon" in letters:
        o.append(pin_callout(180, 205, letters["codon"], "mRNA Codon", "bottom"))
    if "polypeptide" in letters:
        o.append(pin_callout(200, 48, letters["polypeptide"], "Polypeptide Chain", "top"))

    return svg_wrap("".join(o), 540, 310)

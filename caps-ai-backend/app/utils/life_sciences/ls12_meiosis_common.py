"""Grade 12 Life Sciences: Meiosis - Common Helpers, Campbell Plate Loader & SVG Builders.

Grounding:
- curriculum_docs_auto/LifeSciences_Gr12/Term 1/03. Meiosis.md (62 KB authoritative doc)
- Campbell Curated Plate: 'meiosis_crossing_over' (master="meiosis_crossing_over", view="prophase_i_synapsis_recombination")
- Anchors: homologous_pair, sister_chromatids, non_sister_chromatids, chiasma, centromere, recombinant_chromatids, non_recombinant_chromatids
- Vector 2D SVGs: Chromosome structure, Diploid vs Haploid, Karyotype Down Syndrome, Metaphase I vs II, Anaphase I vs II, Non-disjunction flows, Mitosis vs Meiosis pathways
"""

from __future__ import annotations

import json
import os
import random
from hashlib import sha256
from typing import Any, Dict, List, Optional

# Visual Color Palette
INK = "#212121"
MUTED = "#616161"
BG = "#FFFFFF"
RED = "#D32F2F"
BLUE = "#1976D2"
GREEN = "#388E3C"
ORANGE = "#F57C00"
PURPLE = "#7B1FA2"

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


CROSSING_OVER_DATA = _load_anchors("meiosis_crossing_over")


def _make_ref(seed: int, key: str, index: int) -> str:
    raw = f"{seed}_{key}_{index}_meiosis_recombination"
    return sha256(raw.encode("utf-8")).hexdigest()[:8]


# ---------------------------------------------------------------------------
# Campbell Curated Plate Pin Isolation for 'meiosis_crossing_over'
# ---------------------------------------------------------------------------

def build_curated_crossing_over_plate_spec(seed: int, target_key: str) -> Dict[str, Any]:
    """Generates Campbell curated anatomical plate diagram_spec for 'meiosis_crossing_over'.

    Implements strict pin isolation: displays target pin + 3 distractors with dynamic letters.
    """
    data = CROSSING_OVER_DATA
    anchors = data.get("anchors", {})
    allowed_keys = list(anchors.keys())
    rng = random.Random(seed)

    if target_key not in allowed_keys:
        target_key = rng.choice(allowed_keys) if allowed_keys else "chiasma"
    target = anchors.get(target_key, {
        "name": "Chiasma",
        "description": "X-shaped crossover junction",
        "anchor": [375, 295],
        "default_box": [60, 340],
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
        "image_type": "meiosis_crossing_over",
        "master": "meiosis_crossing_over",
        "view": "prophase_i_synapsis_recombination",
        "viewBox": data.get("viewBox", "0 0 600 480"),
        "target_key": target_key,
        "target_name": target.get("name", "Chiasma"),
        "target_pin": target_pin,
        "pins": pins_payload,
        "seed": seed,
    }


# ---------------------------------------------------------------------------
# Vector 2D / Inline SVG Builders
# ---------------------------------------------------------------------------

def build_chromosome_structure_overview_svg(seed: int) -> str:
    """Emits an SVG of a replicated double-stranded chromosome showing sister chromatids and centromere."""
    rng = random.Random(seed)
    dx = (seed % 7) - 3
    dy = (seed % 5) - 2

    return f"""<svg viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;">
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">Structure of a Replicated Double-Stranded Chromosome</text>

  <!-- Left Chromatid -->
  <path d="M {260 + dx},60 Q {240 + dx},120 {260 + dx},170 Q {280 + dx},185 {290 + dx},190 Q {280 + dx},195 {260 + dx},210 Q {240 + dx},260 {260 + dx},320" fill="none" stroke="#2563eb" stroke-width="26" stroke-linecap="round"/>
  <!-- Right Chromatid -->
  <path d="M {340 + dx},60 Q {360 + dx},120 {340 + dx},170 Q {320 + dx},185 {310 + dx},190 Q {320 + dx},195 {340 + dx},210 Q {360 + dx},260 {340 + dx},320" fill="none" stroke="#3b82f6" stroke-width="26" stroke-linecap="round"/>

  <!-- Centromere -->
  <circle cx="{300 + dx}" cy="{190 + dy}" r="18" fill="#e11d48" stroke="#9f1239" stroke-width="3"/>
  <text x="{300 + dx}" y="{195 + dy}" fill="#ffffff" font-size="10" font-weight="bold" text-anchor="middle">C</text>

  <!-- Sister Chromatids Bracket & Labels -->
  <line x1="{200 + dx}" y1="80" x2="{245 + dx}" y2="80" stroke="#0f172a" stroke-width="1.5"/>
  <text x="{190 + dx}" y="84" fill="#1d4ed8" font-size="11" font-weight="bold" text-anchor="end">Sister Chromatid 1</text>
  
  <line x1="{400 + dx}" y1="80" x2="{355 + dx}" y2="80" stroke="#0f172a" stroke-width="1.5"/>
  <text x="{410 + dx}" y="84" fill="#1d4ed8" font-size="11" font-weight="bold">Sister Chromatid 2</text>

  <!-- Short Arm p and Long Arm q -->
  <text x="{190 + dx}" y="130" fill="#475569" font-size="11">Short arm (p arm)</text>
  <text x="{190 + dx}" y="270" fill="#475569" font-size="11">Long arm (q arm)</text>

  <!-- Centromere Callout -->
  <line x1="{400 + dx}" y1="{190 + dy}" x2="{325 + dx}" y2="{190 + dy}" stroke="#0f172a" stroke-width="1.5"/>
  <text x="{410 + dx}" y="{194 + dy}" fill="#e11d48" font-size="11" font-weight="bold">Centromere with Kinetochores</text>

  <!-- Gene Loci Markings -->
  <rect x="{247 + dx}" y="110" width="26" height="6" fill="#fbbf24"/>
  <rect x="{327 + dx}" y="110" width="26" height="6" fill="#fbbf24"/>
  <text x="{235 + dx}" y="116" fill="#b45309" font-size="10" font-weight="bold" text-anchor="end">Allele A</text>
  <text x="{365 + dx}" y="116" fill="#b45309" font-size="10" font-weight="bold">Allele A</text>

  <!-- Bottom Annotation -->
  <rect x="50" y="340" width="500" height="30" rx="4" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="300" y="360" fill="#0f172a" font-size="10" text-anchor="middle">Sister chromatids are 100% identical copies formed during Interphase DNA replication.</text>
</svg>"""


def build_diploid_vs_haploid_schematic_svg(seed: int) -> str:
    """Emits an SVG contrasting a diploid somatic cell (2n=4) with a haploid gamete (n=2)."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 6) - 3

    return f"""<svg viewBox="0 0 600 370" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;">
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">Diploid (2n = 4) Somatic Cell vs Haploid (n = 2) Gamete</text>

  <!-- Left: Diploid Cell -->
  <g transform="translate({40 + dx},{45 + dy})">
    <circle cx="120" cy="140" r="110" fill="#f0f9ff" stroke="#0284c7" stroke-width="2.5"/>
    <text x="120" y="25" fill="#0369a1" font-size="12" font-weight="bold" text-anchor="middle">Diploid Somatic Cell (2n = 4)</text>
    <text x="120" y="42" fill="#64748b" font-size="10" text-anchor="middle">Two complete sets of chromosomes</text>

    <!-- Pair 1: Long (Maternal Red, Paternal Blue) -->
    <path d="M 80,75 L 80,145" stroke="#ef4444" stroke-width="12" stroke-linecap="round"/>
    <path d="M 105,75 L 105,145" stroke="#3b82f6" stroke-width="12" stroke-linecap="round"/>
    <text x="92" y="165" fill="#0f172a" font-size="9" text-anchor="middle">Pair 1 (Long)</text>

    <!-- Pair 2: Short (Maternal Red, Paternal Blue) -->
    <path d="M 135,95 L 135,145" stroke="#ef4444" stroke-width="12" stroke-linecap="round"/>
    <path d="M 160,95 L 160,145" stroke="#3b82f6" stroke-width="12" stroke-linecap="round"/>
    <text x="148" y="165" fill="#0f172a" font-size="9" text-anchor="middle">Pair 2 (Short)</text>

    <text x="120" y="200" fill="#0f172a" font-size="10" font-weight="bold" text-anchor="middle">Homologous Pairs Present</text>
  </g>

  <!-- Middle Division Arrow -->
  <g transform="translate(275,170)">
    <line x1="0" y1="0" x2="45" y2="0" stroke="#0f172a" stroke-width="2"/>
    <polygon points="45,-5 55,0 45,5" fill="#0f172a"/>
    <text x="25" y="-12" fill="#7c3aed" font-size="10" font-weight="bold" text-anchor="middle">MEIOSIS</text>
    <text x="25" y="20" fill="#64748b" font-size="9" text-anchor="middle">Reduction</text>
  </g>

  <!-- Right: Haploid Gamete -->
  <g transform="translate({340 + dx},{45 + dy})">
    <circle cx="120" cy="140" r="110" fill="#fdf4ff" stroke="#a855f7" stroke-width="2.5"/>
    <text x="120" y="25" fill="#7e22ce" font-size="12" font-weight="bold" text-anchor="middle">Haploid Gamete (n = 2)</text>
    <text x="120" y="42" fill="#64748b" font-size="10" text-anchor="middle">One single set of chromosomes</text>

    <!-- One Long, One Short -->
    <path d="M 95,85 L 95,155" stroke="#3b82f6" stroke-width="12" stroke-linecap="round"/>
    <text x="95" y="175" fill="#0f172a" font-size="9" text-anchor="middle">1 Long</text>

    <path d="M 145,105 L 145,155" stroke="#ef4444" stroke-width="12" stroke-linecap="round"/>
    <text x="145" y="175" fill="#0f172a" font-size="9" text-anchor="middle">1 Short</text>

    <text x="120" y="200" fill="#7e22ce" font-size="10" font-weight="bold" text-anchor="middle">No Homologous Pairs</text>
  </g>

  <!-- Bottom Comparison Card -->
  <rect x="40" y="285" width="520" height="70" rx="6" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="300" y="308" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle">CAPS Human Chromosome Reference:</text>
  <text x="60" y="328" fill="#1e293b" font-size="10">• Somatic cell: 2n = 46 chromosomes (22 pairs of autosomes + 1 pair of gonosomes XX/XY)</text>
  <text x="60" y="344" fill="#1e293b" font-size="10">• Gamete (sperm/ovum): n = 23 chromosomes (22 autosomes + 1 gonosome X or Y)</text>
</svg>"""


def build_human_karyotype_down_syndrome_svg(seed: int) -> str:
    """Emits an SVG showing a G-banded human karyotype with Trisomy 21 (Down syndrome)."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 6) - 3
    is_male = (seed % 2) == 0
    gonosome_label = "XY (Male)" if is_male else "XX (Female)"

    return f"""<svg viewBox="0 0 600 390" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;">
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">Human Karyotype: Trisomy 21 (Down Syndrome) - 47, {gonosome_label[:2]}</text>

  <!-- Grid of Autosome Pairs 1 to 20 Representation -->
  <rect x="30" y="45" width="540" height="230" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="45" y="68" fill="#475569" font-size="11" font-weight="bold">Autosomes (Pairs 1–20 normal homologous pairs):</text>
  
  <!-- Row 1: Pairs 1-5 -->
  <g transform="translate(50,80)" stroke="#334155" stroke-width="7" stroke-linecap="round">
    <line x1="10" y1="0" x2="10" y2="40"/><line x1="22" y1="0" x2="22" y2="40"/>
    <line x1="110" y1="0" x2="110" y2="36"/><line x1="122" y1="0" x2="122" y2="36"/>
    <line x1="210" y1="0" x2="210" y2="34"/><line x1="222" y1="0" x2="222" y2="34"/>
    <line x1="310" y1="0" x2="310" y2="32"/><line x1="322" y1="0" x2="322" y2="32"/>
    <line x1="410" y1="0" x2="410" y2="30"/><line x1="422" y1="0" x2="422" y2="30"/>
  </g>
  <text x="66" y="132" fill="#64748b" font-size="9" text-anchor="middle">1</text>
  <text x="166" y="132" fill="#64748b" font-size="9" text-anchor="middle">2</text>
  <text x="266" y="132" fill="#64748b" font-size="9" text-anchor="middle">3</text>
  <text x="366" y="132" fill="#64748b" font-size="9" text-anchor="middle">4</text>
  <text x="466" y="132" fill="#64748b" font-size="9" text-anchor="middle">5</text>

  <!-- Row 2: Pairs 6-10 -->
  <g transform="translate(50,145)" stroke="#334155" stroke-width="6" stroke-linecap="round">
    <line x1="10" y1="0" x2="10" y2="28"/><line x1="20" y1="0" x2="20" y2="28"/>
    <line x1="110" y1="0" x2="110" y2="26"/><line x1="120" y1="0" x2="120" y2="26"/>
    <line x1="210" y1="0" x2="210" y2="24"/><line x1="220" y1="0" x2="220" y2="24"/>
    <line x1="310" y1="0" x2="310" y2="22"/><line x1="320" y1="0" x2="320" y2="22"/>
    <line x1="410" y1="0" x2="410" y2="20"/><line x1="420" y1="0" x2="420" y2="20"/>
  </g>
  <text x="65" y="185" fill="#64748b" font-size="9" text-anchor="middle">6–10</text>
  <text x="165" y="185" fill="#64748b" font-size="9" text-anchor="middle">11–15</text>
  <text x="265" y="185" fill="#64748b" font-size="9" text-anchor="middle">16–18</text>
  <text x="365" y="185" fill="#64748b" font-size="9" text-anchor="middle">19–20</text>

  <!-- Highlight Box: Chromosome 21 TRISOMY -->
  <rect x="{60 + dx}" y="200" width="130" height="65" rx="6" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>
  <g transform="translate({80 + dx},212)" stroke="#dc2626" stroke-width="5" stroke-linecap="round">
    <line x1="15" y1="0" x2="15" y2="22"/>
    <line x1="35" y1="0" x2="35" y2="22"/>
    <line x1="55" y1="0" x2="55" y2="22"/>
  </g>
  <text x="{125 + dx}" y="252" fill="#b91c1c" font-size="10" font-weight="bold" text-anchor="middle">Position 21: TRISOMY (3 copies)</text>

  <!-- Pair 22 -->
  <g transform="translate(250,212)" stroke="#334155" stroke-width="5" stroke-linecap="round">
    <line x1="15" y1="0" x2="15" y2="20"/><line x1="28" y1="0" x2="28" y2="20"/>
  </g>
  <text x="272" y="248" fill="#64748b" font-size="9" text-anchor="middle">Position 22</text>

  <!-- Pair 23: Gonosomes (Sex Chromosomes) -->
  <rect x="360" y="200" width="180" height="65" rx="6" fill="#eff6ff" stroke="#2563eb" stroke-width="2"/>
  <g transform="translate(410,210)" stroke="#2563eb" stroke-width="6" stroke-linecap="round">
    <line x1="15" y1="0" x2="15" y2="28"/>
    {f'<line x1="38" y1="12" x2="38" y2="28"/>' if is_male else '<line x1="38" y1="0" x2="38" y2="28"/>'}
  </g>
  <text x="450" y="252" fill="#1d4ed8" font-size="10" font-weight="bold" text-anchor="middle">Pair 23: {gonosome_label}</text>

  <!-- Diagnosis Diagnostic Banner -->
  <rect x="30" y="290" width="540" height="85" rx="6" fill="#fef2f2" stroke="#f87171"/>
  <text x="300" y="312" fill="#991b1b" font-size="11" font-weight="bold" text-anchor="middle">Karyotype Diagnosis Analysis:</text>
  <text x="50" y="332" fill="#0f172a" font-size="10">• Total chromosome count: 47 (45 autosomes + 2 gonosomes)</text>
  <text x="50" y="348" fill="#0f172a" font-size="10">• Genetic defect: Non-disjunction of chromosome 21 leading to Trisomy 21 (Down syndrome)</text>
  <text x="50" y="364" fill="#0f172a" font-size="10">• Biological gender: {gonosome_label}</text>
</svg>"""


def build_metaphase_i_vs_metaphase_ii_svg(seed: int) -> str:
    """Emits an SVG comparing Metaphase I (double row bivalents) with Metaphase II (single row individual chromosomes)."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 6) - 3

    return f"""<svg viewBox="0 0 600 370" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;">
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">Equatorial Alignment: Metaphase I vs Metaphase II</text>

  <!-- Left: Metaphase I -->
  <g transform="translate({40 + dx},{45 + dy})">
    <ellipse cx="120" cy="130" rx="110" ry="110" fill="#f8fafc" stroke="#0284c7" stroke-width="2"/>
    <text x="120" y="20" fill="#0369a1" font-size="12" font-weight="bold" text-anchor="middle">Metaphase I</text>
    <text x="120" y="36" fill="#64748b" font-size="9" text-anchor="middle">Homologous pairs in DOUBLE row</text>

    <!-- Equator line (dashed) -->
    <line x1="20" y1="130" x2="220" y2="130" stroke="#94a3b8" stroke-dasharray="4,4"/>
    <text x="215" y="125" fill="#94a3b8" font-size="8">Equator</text>

    <!-- Centrosomes & Spindle fibers -->
    <circle cx="120" cy="30" r="5" fill="#f59e0b"/><circle cx="120" cy="230" r="5" fill="#f59e0b"/>
    <line x1="120" y1="35" x2="90" y2="115" stroke="#fcd34d" stroke-width="1.5"/>
    <line x1="120" y1="35" x2="150" y2="115" stroke="#fcd34d" stroke-width="1.5"/>
    <line x1="120" y1="225" x2="90" y2="145" stroke="#fcd34d" stroke-width="1.5"/>
    <line x1="120" y1="225" x2="150" y2="145" stroke="#fcd34d" stroke-width="1.5"/>

    <!-- Double row of Bivalents -->
    <!-- Top row -->
    <path d="M 85,105 L 95,125" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>
    <path d="M 95,105 L 85,125" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>
    <path d="M 145,105 L 155,125" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>
    <path d="M 155,105 L 145,125" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>

    <!-- Bottom row -->
    <path d="M 85,135 L 95,155" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>
    <path d="M 95,135 L 85,155" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>
    <path d="M 145,135 L 155,155" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>
    <path d="M 155,135 L 145,155" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>
  </g>

  <!-- Right: Metaphase II -->
  <g transform="translate({340 + dx},{45 + dy})">
    <ellipse cx="120" cy="130" rx="110" ry="110" fill="#f8fafc" stroke="#a855f7" stroke-width="2"/>
    <text x="120" y="20" fill="#7e22ce" font-size="12" font-weight="bold" text-anchor="middle">Metaphase II</text>
    <text x="120" y="36" fill="#64748b" font-size="9" text-anchor="middle">Individual chromosomes in SINGLE row</text>

    <!-- Equator line (dashed) -->
    <line x1="20" y1="130" x2="220" y2="130" stroke="#94a3b8" stroke-dasharray="4,4"/>
    <text x="215" y="125" fill="#94a3b8" font-size="8">Equator</text>

    <!-- Centrosomes & Spindle fibers -->
    <circle cx="120" cy="30" r="5" fill="#f59e0b"/><circle cx="120" cy="230" r="5" fill="#f59e0b"/>
    <line x1="120" y1="35" x2="90" y2="130" stroke="#fcd34d" stroke-width="1.5"/>
    <line x1="120" y1="35" x2="150" y2="130" stroke="#fcd34d" stroke-width="1.5"/>
    <line x1="120" y1="225" x2="90" y2="130" stroke="#fcd34d" stroke-width="1.5"/>
    <line x1="120" y1="225" x2="150" y2="130" stroke="#fcd34d" stroke-width="1.5"/>

    <!-- Single row of 2 chromosomes along equator -->
    <path d="M 85,120 L 95,140" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>
    <path d="M 95,120 L 85,140" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>

    <path d="M 145,120 L 155,140" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>
    <path d="M 155,120 L 145,140" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>
  </g>

  <!-- Key Difference Summary -->
  <rect x="40" y="295" width="520" height="60" rx="6" fill="#f8fafc" stroke="#94a3b8"/>
  <text x="300" y="318" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle">Crucial Diagnostic Distinction for Examinations:</text>
  <text x="60" y="338" fill="#0369a1" font-size="10">• Metaphase I: Homologous pairs lie on either side of the equator (bivalents in double row).</text>
  <text x="60" y="352" fill="#7e22ce" font-size="10">• Metaphase II: Single double-stranded chromosomes align directly on the equator line.</text>
</svg>"""


def build_anaphase_i_vs_anaphase_ii_svg(seed: int) -> str:
    """Emits an SVG contrasting Anaphase I (centromeres intact) with Anaphase II (centromeres split)."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 6) - 3

    return f"""<svg viewBox="0 0 600 370" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;">
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">Segregation Dynamics: Anaphase I vs Anaphase II</text>

  <!-- Left: Anaphase I -->
  <g transform="translate({40 + dx},{45 + dy})">
    <ellipse cx="120" cy="130" rx="110" ry="110" fill="#f8fafc" stroke="#0284c7" stroke-width="2"/>
    <text x="120" y="20" fill="#0369a1" font-size="12" font-weight="bold" text-anchor="middle">Anaphase I</text>
    <text x="120" y="36" fill="#64748b" font-size="9" text-anchor="middle">Centromeres DO NOT split</text>

    <!-- Whole chromosomes moving to poles -->
    <!-- Moving Up -->
    <path d="M 85,85 L 95,100" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>
    <path d="M 95,85 L 85,100" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>
    <path d="M 145,85 L 155,100" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>
    <path d="M 155,85 L 145,100" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>
    
    <!-- Moving Down -->
    <path d="M 85,160 L 95,175" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>
    <path d="M 95,160 L 85,175" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>
    <path d="M 145,160 L 155,175" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>
    <path d="M 155,160 L 145,175" stroke="#ef4444" stroke-width="8" stroke-linecap="round"/>

    <text x="120" y="135" fill="#dc2626" font-size="10" font-weight="bold" text-anchor="middle">Whole Chromosomes Move</text>
  </g>

  <!-- Right: Anaphase II -->
  <g transform="translate({340 + dx},{45 + dy})">
    <ellipse cx="120" cy="130" rx="110" ry="110" fill="#f8fafc" stroke="#a855f7" stroke-width="2"/>
    <text x="120" y="20" fill="#7e22ce" font-size="12" font-weight="bold" text-anchor="middle">Anaphase II</text>
    <text x="120" y="36" fill="#64748b" font-size="9" text-anchor="middle">Centromeres SPLIT / Divide</text>

    <!-- Single chromatids (daughter chromosomes) moving to poles -->
    <!-- Moving Up (V-shaped) -->
    <path d="M 85,85 L 90,75 L 95,85" fill="none" stroke="#ef4444" stroke-width="7" stroke-linecap="round"/>
    <path d="M 145,85 L 150,75 L 155,85" fill="none" stroke="#3b82f6" stroke-width="7" stroke-linecap="round"/>

    <!-- Moving Down (Inverted V-shaped) -->
    <path d="M 85,175 L 90,185 L 95,175" fill="none" stroke="#ef4444" stroke-width="7" stroke-linecap="round"/>
    <path d="M 145,175 L 150,185 L 155,175" fill="none" stroke="#3b82f6" stroke-width="7" stroke-linecap="round"/>

    <text x="120" y="135" fill="#7e22ce" font-size="10" font-weight="bold" text-anchor="middle">Sister Chromatids Separate</text>
  </g>

  <!-- Comparison Footer -->
  <rect x="40" y="295" width="520" height="60" rx="6" fill="#f8fafc" stroke="#94a3b8"/>
  <text x="300" y="318" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle">Centromere &amp; Chromatid Behaviour:</text>
  <text x="60" y="338" fill="#0369a1" font-size="10">• Anaphase I: Homologous pairs separate; chromosomes remain composed of 2 sister chromatids.</text>
  <text x="60" y="352" fill="#7e22ce" font-size="10">• Anaphase II: Centromeres split; sister chromatids become individual single-stranded daughter chromosomes.</text>
</svg>"""


def build_non_disjunction_meiosis_i_vs_ii_svg(seed: int) -> str:
    """Emits an SVG flow comparing non-disjunction in Meiosis I vs Meiosis II."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 6) - 3

    return f"""<svg viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;">
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">Consequences of Non-Disjunction: Meiosis I vs Meiosis II</text>

  <!-- Pathway A: Non-disjunction in Meiosis I -->
  <g transform="translate({30 + dx},{45 + dy})">
    <rect width="250" height="235" rx="6" fill="#fef2f2" stroke="#ef4444" stroke-width="1.5"/>
    <text x="125" y="20" fill="#b91c1c" font-size="11" font-weight="bold" text-anchor="middle">Non-Disjunction in Meiosis I</text>
    <text x="125" y="36" fill="#7f1d1d" font-size="9" text-anchor="middle">Homologous pair fails to segregate</text>

    <!-- Cells outcome after Meiosis I -->
    <circle cx="70" cy="80" r="30" fill="#fee2e2" stroke="#dc2626"/>
    <text x="70" y="85" fill="#dc2626" font-size="11" font-weight="bold" text-anchor="middle">2n (extra)</text>

    <circle cx="180" cy="80" r="30" fill="#fee2e2" stroke="#dc2626"/>
    <text x="180" y="85" fill="#dc2626" font-size="11" font-weight="bold" text-anchor="middle">0 (empty)</text>

    <!-- 4 Gametes after Meiosis II -->
    <rect x="15" y="140" width="48" height="40" rx="4" fill="#fecaca"/>
    <text x="39" y="165" fill="#991b1b" font-size="11" font-weight="bold" text-anchor="middle">n + 1</text>

    <rect x="75" y="140" width="48" height="40" rx="4" fill="#fecaca"/>
    <text x="99" y="165" fill="#991b1b" font-size="11" font-weight="bold" text-anchor="middle">n + 1</text>

    <rect x="135" y="140" width="48" height="40" rx="4" fill="#fecaca"/>
    <text x="159" y="165" fill="#991b1b" font-size="11" font-weight="bold" text-anchor="middle">n - 1</text>

    <rect x="195" y="140" width="48" height="40" rx="4" fill="#fecaca"/>
    <text x="219" y="165" fill="#991b1b" font-size="11" font-weight="bold" text-anchor="middle">n - 1</text>

    <text x="125" y="210" fill="#b91c1c" font-size="11" font-weight="bold" text-anchor="middle">100% Abnormal Gametes</text>
    <text x="125" y="225" fill="#7f1d1d" font-size="9" text-anchor="middle">(All gametes carry n+1 or n-1)</text>
  </g>

  <!-- Pathway B: Non-disjunction in Meiosis II -->
  <g transform="translate({320 + dx},{45 + dy})">
    <rect width="250" height="235" rx="6" fill="#fffbeb" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="125" y="20" fill="#b45309" font-size="11" font-weight="bold" text-anchor="middle">Non-Disjunction in Meiosis II</text>
    <text x="125" y="36" fill="#78350f" font-size="9" text-anchor="middle">Sister chromatids fail to separate</text>

    <!-- Normal Meiosis I -->
    <circle cx="70" cy="80" r="30" fill="#fef3c7" stroke="#d97706"/>
    <text x="70" y="85" fill="#d97706" font-size="11" font-weight="bold" text-anchor="middle">n (normal)</text>

    <circle cx="180" cy="80" r="30" fill="#fef3c7" stroke="#d97706"/>
    <text x="180" y="85" fill="#d97706" font-size="11" font-weight="bold" text-anchor="middle">n (normal)</text>

    <!-- 4 Gametes after Meiosis II -->
    <rect x="15" y="140" width="48" height="40" rx="4" fill="#fecaca"/>
    <text x="39" y="165" fill="#991b1b" font-size="11" font-weight="bold" text-anchor="middle">n + 1</text>

    <rect x="75" y="140" width="48" height="40" rx="4" fill="#fecaca"/>
    <text x="99" y="165" fill="#991b1b" font-size="11" font-weight="bold" text-anchor="middle">n - 1</text>

    <rect x="135" y="140" width="48" height="40" rx="4" fill="#dcfce7"/>
    <text x="159" y="165" fill="#15803d" font-size="11" font-weight="bold" text-anchor="middle">n (ok)</text>

    <rect x="195" y="140" width="48" height="40" rx="4" fill="#dcfce7"/>
    <text x="219" y="165" fill="#15803d" font-size="11" font-weight="bold" text-anchor="middle">n (ok)</text>

    <text x="125" y="210" fill="#b45309" font-size="11" font-weight="bold" text-anchor="middle">50% Normal : 50% Abnormal</text>
    <text x="125" y="225" fill="#78350f" font-size="9" text-anchor="middle">(2 normal gametes n, 1 n+1, 1 n-1)</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <rect x="30" y="295" width="540" height="70" rx="6" fill="#f8fafc" stroke="#94a3b8"/>
  <text x="300" y="318" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle">Ploidy Mathematical Summary for Exams:</text>
  <text x="50" y="338" fill="#b91c1c" font-size="10">• Meiosis I failure: 100% of gametes are abnormal (two are n+1, two are n-1).</text>
  <text x="50" y="354" fill="#b45309" font-size="10">• Meiosis II failure: 50% abnormal (one n+1, one n-1) and 50% normal (two n).</text>
</svg>"""

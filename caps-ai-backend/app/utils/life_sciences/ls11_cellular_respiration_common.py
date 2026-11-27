"""Grade 11 Life Sciences: Cellular Respiration SVG Diagram Generators and Common Utilities.

Provides publication-grade, seed-varied inline 2D SVG diagrams for:
- Mitochondrion ultrastructure (outer/inner membranes, folded cristae, matrix, mtDNA, ribosomes)
- ATP-ADP high-energy chemical cycle and energy currency
- Aerobic respiration 3-stage biochemical roadmap (Glycolysis, Krebs cycle, Oxidative phosphorylation)
- Krebs cycle cyclical decarboxylation and coenzyme reduction in matrix
- Oxidative phosphorylation electron transport chain, proton pumping, and ATP synthase
- Anaerobic fermentation pathways (lactic acid in muscle vs alcoholic in yeast)
- Respirometer germinating seeds apparatus with KOH and capillary manometer
- Carbon dioxide release apparatus with limewater precipitation test
- Vacuum thermos flask metabolic heat energy release experiment
- Anaerobic yeast fermentation setup with liquid paraffin barrier
- Temperature vs cellular respiration rate enzymatic bell curve

Strictly complies with the 6-Pillar Generator Contract and Zero-Leak Diagram Policy.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


def _fmt_sa(val: float | int, decimals: int = 1) -> str:
    """Format numbers using South African comma decimal separator."""
    if isinstance(val, int) or val == int(val):
        return str(int(val))
    s = f"{val:.{decimals}f}".rstrip("0").rstrip(".")
    return s.replace(".", ",")


def _make_id(prefix: str, seed: Optional[int], idx: int) -> str:
    s_val = seed if seed is not None else random.randint(1000, 9999)
    return f"{prefix}_{s_val}_{idx}"


# =============================================================================
# SVG BUILDERS (Dynamic seed variance across seeds 101, 102, 103)
# =============================================================================

def build_mitochondrion_ultrastructure_svg(seed: int, highlight: Optional[str] = None) -> str:
    """Ultrastructure cross-section of a mitochondrion showing cristae and matrix."""
    rx = 240 + (seed % 15)
    ry = 130 + (seed % 11)
    cx, cy = 300, 170
    rot = (seed % 7) - 3

    # Folded cristae paths
    num_folds = 5 + (seed % 2)
    cristae_svg = []
    for i in range(num_folds):
        x_fold = 160 + i * 55 + ((seed + i) % 7) - 3
        h_fold = 65 + ((seed * (i + 1)) % 25)
        # Alternate upper and lower folds
        if i % 2 == 0:
            cristae_svg.append(
                f'<path d="M {x_fold} {cy - ry + 12} '
                f'C {x_fold - 15} {cy - ry + 40}, {x_fold - 10} {cy + h_fold - 60}, {x_fold} {cy + h_fold - 30} '
                f'C {x_fold + 12} {cy + h_fold - 60}, {x_fold + 15} {cy - ry + 40}, {x_fold + 20} {cy - ry + 12}" '
                f'fill="#ffe0b2" stroke="#e65100" stroke-width="2.2"/>'
            )
        else:
            cristae_svg.append(
                f'<path d="M {x_fold} {cy + ry - 12} '
                f'C {x_fold - 15} {cy + ry - 40}, {x_fold - 10} {cy - h_fold + 60}, {x_fold} {cy - h_fold + 30} '
                f'C {x_fold + 12} {cy - h_fold + 60}, {x_fold + 15} {cy + ry - 40}, {x_fold + 20} {cy + ry - 12}" '
                f'fill="#ffe0b2" stroke="#e65100" stroke-width="2.2"/>'
            )

    # Ribosomes and mtDNA loops
    ribo_svg = []
    for r_idx in range(7 + (seed % 4)):
        rx_pos = cx + ((seed * (r_idx + 2) * 29) % 320) - 160
        ry_pos = cy + ((seed * (r_idx + 3) * 17) % 110) - 55
        ribo_svg.append(f'<circle cx="{rx_pos}" cy="{ry_pos}" r="2.5" fill="#37474f"/>')

    # Circular mtDNA plasmid
    dna_x = cx + ((seed % 17) - 8)
    dna_y = cy + 20 + ((seed % 11) - 5)
    dna_svg = (
        f'<ellipse cx="{dna_x}" cy="{dna_y}" rx="18" ry="9" fill="none" stroke="#1565c0" stroke-width="1.8" stroke-dasharray="3,1"/>'
        f'<text x="{dna_x}" y="{dna_y + 3}" font-family="Arial" font-size="8" text-anchor="middle" fill="#0d47a1">mtDNA</text>'
    )

    outer_stroke = "#d32f2f" if highlight == "outer_membrane" else "#bf360c"
    matrix_fill = "#fff3e0" if highlight != "matrix" else "#ffe0b2"

    return (
        f'<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<g transform="rotate({rot} {cx} {cy})">'
        f'  <!-- Outer Smooth Membrane -->'
        f'  <ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#ffcc80" stroke="{outer_stroke}" stroke-width="3"/>'
        f'  <!-- Intermembrane Space -->'
        f'  <ellipse cx="{cx}" cy="{cy}" rx="{rx-8}" ry="{ry-7}" fill="{matrix_fill}" stroke="#e65100" stroke-width="2"/>'
        f'  <!-- Folded Cristae of Inner Membrane -->'
        f'  {"".join(cristae_svg)}'
        f'  <!-- mtDNA -->'
        f'  {dna_svg}'
        f'  <!-- Ribosomes (70S) -->'
        f'  {"".join(ribo_svg)}'
        f'</g>'
        f'<!-- Callouts -->'
        f'<line x1="70" y1="55" x2="{cx-170}" y2="{cy-65}" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="65" y="50" font-family="Arial" font-size="11" font-weight="bold" text-anchor="end" fill="#bf360c">Outer membrane (Smooth)</text>'
        f'<line x1="80" y1="285" x2="200" y2="{cy+40}" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="75" y="290" font-family="Arial" font-size="11" font-weight="bold" text-anchor="end" fill="#e65100">Crista (Inner membrane fold)</text>'
        f'<line x1="510" y1="65" x2="350" y2="{cy-30}" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="515" y="65" font-family="Arial" font-size="11" font-weight="bold" text-anchor="start" fill="#d84315">Fluid Matrix (Krebs enzymes)</text>'
        f'<line x1="510" y1="285" x2="{cx+80}" y2="{cy+30}" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="515" y="290" font-family="Arial" font-size="11" font-weight="bold" text-anchor="start" fill="#1565c0">Circular mtDNA &amp; 70S ribosomes</text>'
        f'</svg>'
    )


def build_atp_adp_cycle_svg(seed: int) -> str:
    """Adenosine triphosphate (ATP) structure and rechargeable high-energy cycle."""
    adenine_x = 70 + (seed % 7) - 3
    p3_x = 340 + (seed % 9) - 4
    energy_kj = 30.6

    return (
        f'<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="250" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- ATP Molecule Diagram (Top) -->'
        f'<!-- Adenine Base -->'
        f'<rect x="{adenine_x}" y="45" width="80" height="45" rx="6" fill="#e8eaf6" stroke="#3949ab" stroke-width="1.8"/>'
        f'<text x="{adenine_x+40}" y="72" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#1a237e">Adenine</text>'
        f'<!-- Ribose Sugar -->'
        f'<polygon points="{adenine_x+95},68 {adenine_x+120},48 {adenine_x+145},68 {adenine_x+138},92 {adenine_x+102},92" fill="#e0f2f1" stroke="#00897b" stroke-width="1.8"/>'
        f'<text x="{adenine_x+120}" y="73" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#004d40">Ribose</text>'
        f'<!-- Three Phosphate Groups (P) -->'
        f'<circle cx="{adenine_x+180}" cy="68" r="16" fill="#fff9c4" stroke="#fbc02d" stroke-width="1.8"/>'
        f'<text x="{adenine_x+180}" y="73" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#f57f17">P</text>'
        f'<line x1="{adenine_x+196}" y1="68" x2="{adenine_x+214}" y2="68" stroke="#37474f" stroke-width="2"/>'
        f'<circle cx="{adenine_x+230}" cy="68" r="16" fill="#fff9c4" stroke="#fbc02d" stroke-width="1.8"/>'
        f'<text x="{adenine_x+230}" y="73" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#f57f17">P</text>'
        f'<!-- High energy bond -->'
        f'<path d="M {adenine_x+246} 68 Q {adenine_x+255} 60, {adenine_x+264} 68" fill="none" stroke="#d32f2f" stroke-width="3"/>'
        f'<circle cx="{adenine_x+280}" cy="68" r="16" fill="#ffebee" stroke="#d32f2f" stroke-width="2"/>'
        f'<text x="{adenine_x+280}" y="73" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#c62828">P</text>'
        f'<text x="{adenine_x+280}" y="103" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#d32f2f">High-energy bond</text>'
        f'<!-- Phosphorylation & Hydrolysis Cycle (Bottom) -->'
        f'<g transform="translate(100, 140)">'
        f'  <rect x="20" y="20" width="100" height="45" rx="6" fill="#fff3e0" stroke="#f57f17" stroke-width="1.8"/>'
        f'  <text x="70" y="47" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#e65100">ATP</text>'
        f'  <!-- Hydrolysis Arrow (Rightward) -->'
        f'  <path d="M 125 35 C 190 10, 230 10, 285 35" fill="none" stroke="#d32f2f" stroke-width="2.5"/>'
        f'  <polygon points="283,28 292,37 280,41" fill="#d32f2f"/>'
        f'  <text x="205" y="20" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#d32f2f">Hydrolysis: -{energy_kj} kJ/mol</text>'
        f'  <text x="205" y="32" font-family="Arial" font-size="8" text-anchor="middle" fill="#37474f">Powers cellular work</text>'
        f'  <!-- ADP + Pi -->'
        f'  <rect x="295" y="20" width="115" height="45" rx="6" fill="#e8f5e9" stroke="#388e3c" stroke-width="1.8"/>'
        f'  <text x="352" y="47" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#1b5e20">ADP + Pi</text>'
        f'  <!-- Phosphorylation Arrow (Leftward) -->'
        f'  <path d="M 295 55 C 230 80, 190 80, 125 55" fill="none" stroke="#1976d2" stroke-width="2.5"/>'
        f'  <polygon points="127,62 118,53 130,49" fill="#1976d2"/>'
        f'  <text x="205" y="75" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#0d47a1">Phosphorylation: +Energy</text>'
        f'  <text x="205" y="87" font-family="Arial" font-size="8" text-anchor="middle" fill="#37474f">From cellular respiration</text>'
        f'</g>'
        f'</svg>'
    )


def build_aerobic_pathway_overview_svg(seed: int, highlight_stage: Optional[str] = None) -> str:
    """Roadmap diagram of the three aerobic cellular respiration stages."""
    box_w = 145
    dx = (seed % 7) - 3

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="290" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="42" font-family="Arial" font-size="14" font-weight="bold" text-anchor="middle" fill="#263238">Three Stages of Aerobic Cellular Respiration</text>'
        f'<!-- Stage 1: Glycolysis -->'
        f'<rect x="{40+dx}" y="65" width="{box_w}" height="190" rx="8" fill="#e3f2fd" stroke="#1976d2" stroke-width="2"/>'
        f'<text x="{112+dx}" y="90" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#0d47a1">1. Glycolysis</text>'
        f'<text x="{112+dx}" y="108" font-family="Arial" font-size="9" text-anchor="middle" fill="#1565c0">Site: Cytosol / Cytoplasm</text>'
        f'<rect x="{55+dx}" y="125" width="115" height="35" rx="4" fill="#ffffff" stroke="#90caf9"/>'
        f'<text x="{112+dx}" y="142" font-family="Arial" font-size="10" text-anchor="middle" fill="#263238">Glucose (6C)</text>'
        f'<text x="{112+dx}" y="154" font-family="Arial" font-size="8" text-anchor="middle" fill="#546e7a">-> 2 Pyruvate (3C)</text>'
        f'<text x="{112+dx}" y="195" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#e65100">Net: 2 ATP</text>'
        f'<text x="{112+dx}" y="215" font-family="Arial" font-size="10" text-anchor="middle" fill="#0d47a1">+ 2 NADH</text>'
        f'<text x="{112+dx}" y="240" font-family="Arial" font-size="8" text-anchor="middle" fill="#37474f">No O₂ required</text>'
        f'<!-- Arrow to Krebs -->'
        f'<path d="M {190+dx} 150 L {225+dx} 150" stroke="#455a64" stroke-width="2.5"/>'
        f'<polygon points="{223+dx},146 {230+dx},150 {223+dx},154" fill="#455a64"/>'
        f'<!-- Stage 2: Krebs Cycle -->'
        f'<rect x="{225+dx}" y="65" width="{box_w}" height="190" rx="8" fill="#fff3e0" stroke="#f57f17" stroke-width="2"/>'
        f'<text x="{297+dx}" y="90" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#e65100">2. Krebs Cycle</text>'
        f'<text x="{297+dx}" y="108" font-family="Arial" font-size="9" text-anchor="middle" fill="#ef6c00">Site: Mitochondrial Matrix</text>'
        f'<circle cx="{297+dx}" cy="142" r="24" fill="#ffffff" stroke="#ffb74d" stroke-width="1.5"/>'
        f'<text x="{297+dx}" y="146" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#e65100">Acetyl-CoA</text>'
        f'<text x="{297+dx}" y="195" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#e65100">2 ATP</text>'
        f'<text x="{297+dx}" y="215" font-family="Arial" font-size="10" text-anchor="middle" fill="#bf360c">+ 6 NADH, 2 FADH₂</text>'
        f'<text x="{297+dx}" y="240" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#c62828">Releases 4-6 CO₂</text>'
        f'<!-- Arrow to Oxidative Phosphorylation -->'
        f'<path d="M {375+dx} 150 L {410+dx} 150" stroke="#455a64" stroke-width="2.5"/>'
        f'<polygon points="{408+dx},146 {415+dx},150 {408+dx},154" fill="#455a64"/>'
        f'<!-- Stage 3: Oxidative Phosphorylation -->'
        f'<rect x="{410+dx}" y="65" width="{box_w}" height="190" rx="8" fill="#e8f5e9" stroke="#388e3c" stroke-width="2"/>'
        f'<text x="{482+dx}" y="90" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#1b5e20">3. Oxidative Phos.</text>'
        f'<text x="{482+dx}" y="108" font-family="Arial" font-size="9" text-anchor="middle" fill="#2e7d32">Site: Inner Cristae</text>'
        f'<rect x="{425+dx}" y="125" width="115" height="35" rx="4" fill="#ffffff" stroke="#a5d6a7"/>'
        f'<text x="{482+dx}" y="142" font-family="Arial" font-size="9" text-anchor="middle" fill="#263238">Electron Transport Chain</text>'
        f'<text x="{482+dx}" y="154" font-family="Arial" font-size="8" text-anchor="middle" fill="#388e3c">O₂ + e⁻ + H⁺ -> H₂O</text>'
        f'<text x="{482+dx}" y="195" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#1b5e20">~32 to 34 ATP</text>'
        f'<text x="{482+dx}" y="215" font-family="Arial" font-size="9" text-anchor="middle" fill="#388e3c">ATP Synthase chemiosmosis</text>'
        f'<text x="{482+dx}" y="240" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#004d40">Final O₂ acceptor</text>'
        f'<!-- Total Summary Banner -->'
        f'<rect x="120" y="270" width="360" height="30" rx="5" fill="#263238"/>'
        f'<text x="300" y="290" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#ffeb3b">Total Aerobic Yield: 36 to 38 ATP per Glucose Molecule</text>'
        f'</svg>'
    )


def build_krebs_cycle_svg(seed: int) -> str:
    """Detailed cyclical reactions of the Krebs cycle within the mitochondrial matrix."""
    r_cycle = 75 + (seed % 9)
    cx_k, cy_k = 300, 165
    rot_k = (seed % 7) - 3

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="290" rx="10" fill="#fffde7" stroke="#fbc02d" stroke-width="1.5"/>'
        f'<text x="300" y="40" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#e65100">Krebs Cycle (Citric Acid Cycle) in Matrix</text>'
        f'<!-- Acetyl CoA entry at top -->'
        f'<rect x="225" y="55" width="150" height="30" rx="4" fill="#e0f7fa" stroke="#00838f" stroke-width="1.5"/>'
        f'<text x="300" y="74" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#006064">Acetyl-CoA (2C) Enters</text>'
        f'<!-- Main Central Cycle Ring -->'
        f'<circle cx="{cx_k}" cy="{cy_k}" r="{r_cycle}" fill="none" stroke="#f57f17" stroke-width="3" stroke-dasharray="6,3"/>'
        f'<!-- Intermediates around cycle -->'
        f'<!-- 6C Citric Acid (Top Right) -->'
        f'<circle cx="{cx_k + 65}" cy="{cy_k - 40}" r="22" fill="#ffe0b2" stroke="#e65100" stroke-width="1.5"/>'
        f'<text x="{cx_k + 65}" y="{cy_k - 36}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#bf360c">Citric (6C)</text>'
        f'<!-- 5C Intermediate (Bottom Right) -->'
        f'<circle cx="{cx_k + 65}" cy="{cy_k + 45}" r="22" fill="#ffe0b2" stroke="#e65100" stroke-width="1.5"/>'
        f'<text x="{cx_k + 65}" y="{cy_k + 49}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#bf360c">5C Acid</text>'
        f'<!-- CO2 & NADH Exit 1 -->'
        f'<path d="M {cx_k + 85} {cy_k} L {cx_k + 145} {cy_k - 10}" stroke="#d32f2f" stroke-width="2"/>'
        f'<text x="{cx_k + 150}" y="{cy_k - 7}" font-family="Arial" font-size="9" font-weight="bold" fill="#c62828">CO₂ + NADH</text>'
        f'<!-- 4C Intermediate (Bottom Left) -->'
        f'<circle cx="{cx_k - 65}" cy="{cy_k + 45}" r="22" fill="#ffe0b2" stroke="#e65100" stroke-width="1.5"/>'
        f'<text x="{cx_k - 65}" y="{cy_k + 49}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#bf360c">4C Acid</text>'
        f'<!-- CO2, ATP & FADH2 Exit 2 -->'
        f'<path d="M {cx_k} {cy_k + 75} L {cx_k} {cy_k + 115}" stroke="#d32f2f" stroke-width="2"/>'
        f'<text x="{cx_k}" y="{cy_k + 128}" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#c62828">CO₂ + ATP + FADH₂</text>'
        f'<!-- 4C Oxaloacetate (Top Left) -->'
        f'<circle cx="{cx_k - 65}" cy="{cy_k - 40}" r="22" fill="#ffe0b2" stroke="#e65100" stroke-width="1.5"/>'
        f'<text x="{cx_k - 65}" y="{cy_k - 36}" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#bf360c">Oxaloacetate</text>'
        f'<text x="{cx_k - 65}" y="{cy_k - 25}" font-family="Arial" font-size="8" text-anchor="middle" fill="#bf360c">(4C)</text>'
        f'<!-- Summary Box on left -->'
        f'<rect x="30" y="115" width="130" height="90" rx="6" fill="#ffffff" stroke="#ffb74d"/>'
        f'<text x="95" y="133" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#e65100">Per Glucose (2 turns):</text>'
        f'<text x="40" y="153" font-family="Arial" font-size="9" fill="#263238">• 4 CO₂ released</text>'
        f'<text x="40" y="170" font-family="Arial" font-size="9" fill="#263238">• 6 NADH produced</text>'
        f'<text x="40" y="187" font-family="Arial" font-size="9" fill="#263238">• 2 FADH₂ produced</text>'
        f'<text x="40" y="200" font-family="Arial" font-size="9" font-weight="bold" fill="#2e7d32">• 2 ATP synthesized</text>'
        f'</svg>'
    )


def build_oxidative_phosphorylation_etc_svg(seed: int) -> str:
    """Chemiosmosis and electron transport chain across inner mitochondrial membrane."""
    proton_count = 6 + (seed % 3)
    rotor_angle = (seed * 37) % 360

    h_plus_elements = []
    for h_i in range(proton_count):
        hx = 90 + h_i * 65 + ((seed + h_i) % 11) - 5
        h_plus_elements.append(
            f'<circle cx="{hx}" cy="75" r="9" fill="#e3f2fd" stroke="#1976d2" stroke-width="1.2"/>'
            f'<text x="{hx}" y="79" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#0d47a1">H⁺</text>'
        )

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="290" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="38" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#1b5e20">Oxidative Phosphorylation &amp; Chemiosmosis (Cristae)</text>'
        f'<!-- Intermembrane Space (High H+ Concentration) -->'
        f'<rect x="40" y="55" width="520" height="40" fill="#bbdefb" opacity="0.6"/>'
        f'<text x="50" y="70" font-family="Arial" font-size="9" font-weight="bold" fill="#0d47a1">Intermembrane Space (High [H⁺])</text>'
        f'{"".join(h_plus_elements)}'
        f'<!-- Inner Mitochondrial Membrane Bilayer -->'
        f'<rect x="40" y="105" width="520" height="60" fill="#fff3e0" stroke="#ffb74d" stroke-width="1.8"/>'
        f'<text x="50" y="140" font-family="Arial" font-size="9" font-weight="bold" fill="#e65100">Inner Membrane</text>'
        f'<!-- Cytochrome Protein Complexes (I, II, III, IV) -->'
        f'<rect x="130" y="110" width="45" height="50" rx="6" fill="#7986cb" stroke="#3949ab" stroke-width="1.5"/>'
        f'<text x="152" y="138" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#ffffff">I</text>'
        f'<rect x="200" y="115" width="40" height="45" rx="6" fill="#7986cb" stroke="#3949ab" stroke-width="1.5"/>'
        f'<text x="220" y="142" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#ffffff">II</text>'
        f'<rect x="265" y="110" width="45" height="50" rx="6" fill="#7986cb" stroke="#3949ab" stroke-width="1.5"/>'
        f'<text x="287" y="138" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#ffffff">III</text>'
        f'<rect x="335" y="110" width="45" height="50" rx="6" fill="#7986cb" stroke="#3949ab" stroke-width="1.5"/>'
        f'<text x="357" y="138" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#ffffff">IV</text>'
        f'<!-- ATP Synthase Complex on right -->'
        f'<rect x="440" y="110" width="30" height="50" rx="4" fill="#81c784" stroke="#2e7d32" stroke-width="2"/>'
        f'<circle cx="455" cy="185" r="22" fill="#a5d6a7" stroke="#2e7d32" stroke-width="2"/>'
        f'<text x="455" y="185" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#1b5e20">ATP</text>'
        f'<text x="455" y="195" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#1b5e20">Synthase</text>'
        f'<!-- H+ flow through ATP Synthase -->'
        f'<path d="M 455 95 L 455 160" stroke="#1565c0" stroke-width="2.5" stroke-dasharray="3,2"/>'
        f'<polygon points="452,158 455,165 458,158" fill="#1565c0"/>'
        f'<text x="455" y="235" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#1b5e20">ADP + Pi -> ATP (~34)</text>'
        f'<!-- Terminal Oxygen Acceptance in Matrix -->'
        f'<g transform="translate(180, 205)">'
        f'  <rect x="0" y="0" width="180" height="55" rx="6" fill="#e8f5e9" stroke="#4caf50" stroke-width="1.5"/>'
        f'  <text x="90" y="22" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#1b5e20">Final Electron Acceptor</text>'
        f'  <text x="90" y="42" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#004d40">½ O₂ + 2H⁺ + 2e⁻ -> H₂O</text>'
        f'</g>'
        f'<!-- Matrix Area Label -->'
        f'<text x="50" y="220" font-family="Arial" font-size="10" font-weight="bold" fill="#5d4037">Mitochondrial Matrix (Low [H⁺])</text>'
        f'</svg>'
    )


def build_fermentation_comparison_svg(seed: int, fermentation_type: str = "both") -> str:
    """Comparative visual branching of lactic acid vs alcoholic fermentation."""
    dx = (seed % 7) - 3

    return (
        f'<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="250" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="40" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#263238">Anaerobic Respiration Pathways (Fermentation)</text>'
        f'<!-- Common Glycolysis -->'
        f'<rect x="220" y="55" width="160" height="45" rx="6" fill="#e3f2fd" stroke="#1976d2" stroke-width="2"/>'
        f'<text x="300" y="75" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#0d47a1">Glucose (6C)</text>'
        f'<text x="300" y="90" font-family="Arial" font-size="9" text-anchor="middle" fill="#1565c0">-> 2 Pyruvate (3C) + 2 ATP</text>'
        f'<!-- Branch Left: Lactic Acid Fermentation (Animals/Humans) -->'
        f'<path d="M 240 100 L 140 145" stroke="#d32f2f" stroke-width="2.5"/>'
        f'<polygon points="138,140 135,147 144,146" fill="#d32f2f"/>'
        f'<rect x="{45+dx}" y="150" width="190" height="95" rx="8" fill="#ffebee" stroke="#d32f2f" stroke-width="2"/>'
        f'<text x="{140+dx}" y="172" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#b71c1c">Lactic Acid Fermentation</text>'
        f'<text x="{140+dx}" y="190" font-family="Arial" font-size="9" text-anchor="middle" fill="#c62828">Site: Skeletal Muscle during exercise</text>'
        f'<text x="{140+dx}" y="210" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#b71c1c">Pyruvate -> Lactic Acid</text>'
        f'<text x="{140+dx}" y="230" font-family="Arial" font-size="8" text-anchor="middle" fill="#5d4037">Causes cramps; regenerates NAD⁺</text>'
        f'<!-- Branch Right: Alcoholic Fermentation (Yeast & Plants) -->'
        f'<path d="M 360 100 L 460 145" stroke="#388e3c" stroke-width="2.5"/>'
        f'<polygon points="456,146 465,147 462,140" fill="#388e3c"/>'
        f'<rect x="{365+dx}" y="150" width="190" height="95" rx="8" fill="#e8f5e9" stroke="#388e3c" stroke-width="2"/>'
        f'<text x="{460+dx}" y="172" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#1b5e20">Alcoholic Fermentation</text>'
        f'<text x="{460+dx}" y="190" font-family="Arial" font-size="9" text-anchor="middle" fill="#2e7d32">Organism: Yeast (fungi) &amp; plants</text>'
        f'<text x="{460+dx}" y="210" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#1b5e20">Pyruvate -> Ethanol + CO₂</text>'
        f'<text x="{460+dx}" y="230" font-family="Arial" font-size="8" text-anchor="middle" fill="#33691e">Brewing &amp; bread baking; 2 ATP net</text>'
        f'</svg>'
    )


def build_respirometer_germinating_seeds_svg(seed: int, manometer_mm: int = 25) -> str:
    """Respirometer measuring oxygen consumption by germinating seeds using manometer."""
    fluid_mm = manometer_mm if manometer_mm != 25 else (18 + (seed % 19))
    num_seeds = 4 + (seed % 3)

    seeds_svg = []
    for i in range(num_seeds):
        sx = 135 + ((seed + i * 17) % 35)
        sy = 130 + i * 14 + ((seed + i) % 7) - 3
        seeds_svg.append(
            f'<ellipse cx="{sx}" cy="{sy}" rx="8" ry="5" fill="#8d6e63" stroke="#5d4037" stroke-width="1.2"/>'
            f'<path d="M {sx+4} {sy} Q {sx+10} {sy-6}, {sx+12} {sy-10}" stroke="#81c784" stroke-width="1.5" fill="none"/>'
        )

    return (
        f'<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="270" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Boiling Tube Chamber -->'
        f'<rect x="110" y="60" width="85" height="180" rx="10" fill="#e1f5fe" stroke="#0288d1" stroke-width="2"/>'
        f'<!-- Wire Mesh Partition -->'
        f'<line x1="112" y1="185" x2="193" y2="185" stroke="#78909c" stroke-width="2" stroke-dasharray="3,2"/>'
        f'<text x="90" y="188" font-family="Arial" font-size="8" font-weight="bold" text-anchor="end" fill="#546e7a">Wire gauze</text>'
        f'<!-- Germinating Seeds on mesh -->'
        f'{"".join(seeds_svg)}'
        f'<text x="60" y="145" font-family="Arial" font-size="9" font-weight="bold" fill="#5d4037">Germinating seeds</text>'
        f'<!-- KOH Pellets at bottom absorbing CO2 -->'
        f'<rect x="115" y="195" width="75" height="40" rx="4" fill="#ffebee" stroke="#c62828" stroke-width="1.5"/>'
        f'<text x="152" y="215" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#b71c1c">KOH Pellets</text>'
        f'<text x="152" y="228" font-family="Arial" font-size="8" text-anchor="middle" fill="#c62828">(Absorbs CO₂)</text>'
        f'<!-- Stopper and Delivery Tube -->'
        f'<rect x="110" y="50" width="85" height="15" fill="#37474f"/>'
        f'<path d="M 152 50 L 152 35 L 360 35 L 360 120 L 510 120" fill="none" stroke="#455a64" stroke-width="3"/>'
        f'<!-- Capillary Manometer with Millimeter Scale -->'
        f'<rect x="365" y="130" width="140" height="24" fill="#fff9c4" stroke="#fbc02d" stroke-width="1.2"/>'
        f'<text x="435" y="146" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#f57f17">Capillary Scale (mm)</text>'
        f'<!-- Coloured Liquid Droplet -->'
        f'<rect x="{370 + fluid_mm}" y="116" width="16" height="8" rx="2" fill="#d32f2f" stroke="#b71c1c" stroke-width="1"/>'
        f'<path d="M {378 + fluid_mm} 105 L {378 + fluid_mm} 113" stroke="#b71c1c" stroke-width="1.8"/>'
        f'<text x="{378 + fluid_mm}" y="98" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#b71c1c">{fluid_mm} mm</text>'
        f'<!-- Direction of Movement Arrow -->'
        f'<path d="M 460 110 L 410 110" stroke="#1565c0" stroke-width="2.5"/>'
        f'<polygon points="412,106 405,110 412,114" fill="#1565c0"/>'
        f'<text x="435" y="175" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#1565c0">Fluid moves inward</text>'
        f'<text x="435" y="190" font-family="Arial" font-size="8" text-anchor="middle" fill="#37474f">Pressure drops as O₂ is consumed</text>'
        f'<text x="300" y="270" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#263238">Respirometer: Direct Measurement of Oxygen Consumption</text>'
        f'</svg>'
    )


def build_carbon_dioxide_limewater_apparatus_svg(seed: int, is_control: bool = False) -> str:
    """Experiment proving CO2 release during respiration using limewater turning milky."""
    cloud_opacity = "0.15" if is_control else "0.85"
    lw_text = "Clear (Negative)" if is_control else "Milky / Cloudy (Positive)"
    lw_color = "#37474f" if is_control else "#b71c1c"
    seed_color = "#9e9e9e" if is_control else "#8d6e63"
    seed_type = "Boiled & Disinfected (Dead)" if is_control else "Germinating (Living)"

    # Seed-derived dynamic variance across seeds 101, 102, 103
    dx_seed = (seed % 7) - 3
    dy_seed = (seed % 5) - 2
    bubble_count = 2 + (seed % 3)
    bubble_elements = []
    for bi in range(bubble_count):
        bx = 388 + ((seed + bi * 11) % 7) - 3
        by = 160 + bi * 18 + ((seed + bi) % 5)
        bubble_elements.append(f'<circle cx="{bx}" cy="{by}" r="{2.5 + (bi % 2) * 0.5}" fill="#ffffff" stroke="#0288d1"/>')

    return (
        f'<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="260" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Flask containing seeds -->'
        f'<polygon points="120,80 180,80 230,220 70,220" fill="#e1f5fe" stroke="#0288d1" stroke-width="2" opacity="0.6"/>'
        f'<rect x="125" y="70" width="50" height="15" fill="#37474f"/>'
        f'<!-- Seeds inside flask -->'
        f'<ellipse cx="{130 + dx_seed}" cy="{205 + dy_seed}" rx="10" ry="6" fill="{seed_color}"/>'
        f'<ellipse cx="{155 - dx_seed}" cy="205" rx="10" ry="6" fill="{seed_color}"/>'
        f'<ellipse cx="{175 + dx_seed}" cy="{205 - dy_seed}" rx="10" ry="6" fill="{seed_color}"/>'
        f'<ellipse cx="145" cy="{190 + dy_seed}" rx="10" ry="6" fill="{seed_color}"/>'
        f'<text x="150" y="245" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#37474f">{seed_type} Seeds</text>'
        f'<!-- Delivery Tube connecting flask to limewater test tube -->'
        f'<path d="M 150 70 L 150 45 L 390 45 L 390 160" fill="none" stroke="#455a64" stroke-width="3"/>'
        f'<!-- Test Tube with Limewater -->'
        f'<rect x="375" y="90" width="30" height="130" rx="6" fill="#ffffff" stroke="#263238" stroke-width="1.8"/>'
        f'<rect x="376" y="130" width="28" height="88" fill="#e0f7fa" stroke="none"/>'
        f'<rect x="376" y="130" width="28" height="88" fill="#ffffff" opacity="{cloud_opacity}"/>'
        f'<!-- Bubbles in limewater -->'
        f'{"".join(bubble_elements)}'
        f'<text x="420" y="160" font-family="Arial" font-size="11" font-weight="bold" fill="{lw_color}">{lw_text}</text>'
        f'<text x="420" y="175" font-family="Arial" font-size="9" fill="#546e7a">Ca(OH)₂ + CO₂ -> CaCO₃↓</text>'
        f'<text x="300" y="265" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#263238">Limewater CO₂ Precipitation Test: Living vs Dead Seed Control</text>'
        f'</svg>'
    )


def build_vacuum_thermos_heat_release_svg(seed: int, temp_c: int = 34) -> str:
    """Dewar vacuum flask experiment demonstrating release of heat energy during cellular respiration."""
    mercury_h1 = 60 + ((seed % 9) * 3)
    mercury_h2 = 25

    return (
        f'<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="270" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Flask A (Germinating Seeds) -->'
        f'<g transform="translate(60, 30)">'
        f'  <text x="90" y="20" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#b71c1c">Flask A (Living Seeds)</text>'
        f'  <!-- Vacuum Flask double walls -->'
        f'  <rect x="35" y="70" width="110" height="145" rx="8" fill="#e0e0e0" stroke="#757575" stroke-width="2"/>'
        f'  <rect x="42" y="77" width="96" height="131" rx="6" fill="#f5f5f5" stroke="#9e9e9e" stroke-width="1.5"/>'
        f'  <text x="90" y="65" font-family="Arial" font-size="8" text-anchor="middle" fill="#616161">Cotton wool plug</text>'
        f'  <!-- Germinating Seeds -->'
        f'  <ellipse cx="75" cy="180" rx="10" ry="6" fill="#8d6e63"/>'
        f'  <ellipse cx="105" cy="180" rx="10" ry="6" fill="#8d6e63"/>'
        f'  <ellipse cx="90" cy="165" rx="10" ry="6" fill="#8d6e63"/>'
        f'  <!-- Thermometer -->'
        f'  <rect x="86" y="30" width="8" height="140" rx="2" fill="#ffffff" stroke="#263238" stroke-width="1.2"/>'
        f'  <rect x="87" y="{170 - mercury_h1}" width="6" height="{mercury_h1}" fill="#d32f2f"/>'
        f'  <circle cx="90" cy="170" r="6" fill="#d32f2f"/>'
        f'  <text x="90" y="235" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#d32f2f">Temp: ~{temp_c}°C (Elevated)</text>'
        f'  <text x="90" y="248" font-family="Arial" font-size="8" text-anchor="middle" fill="#37474f">Exergonic heat released</text>'
        f'</g>'
        f'<!-- Flask B (Boiled Disinfected Seeds Control) -->'
        f'<g transform="translate(340, 30)">'
        f'  <text x="90" y="20" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#2e7d32">Flask B (Dead Seed Control)</text>'
        f'  <rect x="35" y="70" width="110" height="145" rx="8" fill="#e0e0e0" stroke="#757575" stroke-width="2"/>'
        f'  <rect x="42" y="77" width="96" height="131" rx="6" fill="#f5f5f5" stroke="#9e9e9e" stroke-width="1.5"/>'
        f'  <text x="90" y="65" font-family="Arial" font-size="8" text-anchor="middle" fill="#616161">Cotton wool plug</text>'
        f'  <!-- Boiled Seeds (Grey) -->'
        f'  <ellipse cx="75" cy="180" rx="10" ry="6" fill="#9e9e9e"/>'
        f'  <ellipse cx="105" cy="180" rx="10" ry="6" fill="#9e9e9e"/>'
        f'  <ellipse cx="90" cy="165" rx="10" ry="6" fill="#9e9e9e"/>'
        f'  <!-- Thermometer -->'
        f'  <rect x="86" y="30" width="8" height="140" rx="2" fill="#ffffff" stroke="#263238" stroke-width="1.2"/>'
        f'  <rect x="87" y="{170 - mercury_h2}" width="6" height="{mercury_h2}" fill="#d32f2f"/>'
        f'  <circle cx="90" cy="170" r="6" fill="#d32f2f"/>'
        f'  <text x="90" y="235" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#2e7d32">Temp: ~20°C (Room temp)</text>'
        f'  <text x="90" y="248" font-family="Arial" font-size="8" text-anchor="middle" fill="#37474f">Zero respiration</text>'
        f'</g>'
        f'</svg>'
    )


def build_anaerobic_yeast_paraffin_apparatus_svg(seed: int) -> str:
    """Anaerobic fermentation in yeast with boiled deoxygenated glucose and oil seal."""
    paraffin_h = 16 + (seed % 7)
    bubbles = 3 + (seed % 3)

    bubble_svg = []
    for b_i in range(bubbles):
        bx = 135 + ((seed + b_i * 7) % 25)
        by = 160 - b_i * 12
        bubble_svg.append(f'<circle cx="{bx}" cy="{by}" r="2.5" fill="#ffffff" stroke="#f57f17"/>')

    return (
        f'<svg viewBox="0 0 600 290" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="260" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Yeast Test Tube -->'
        f'<rect x="100" y="60" width="80" height="175" rx="8" fill="#ffffff" stroke="#263238" stroke-width="2"/>'
        f'<!-- Boiled Glucose + Yeast Suspension -->'
        f'<rect x="102" y="125" width="76" height="108" fill="#fff9c4" stroke="none"/>'
        f'<text x="140" y="195" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#f57f17">Yeast + Glucose</text>'
        f'{"".join(bubble_svg)}'
        f'<!-- Liquid Paraffin / Oil Seal Barrier -->'
        f'<rect x="102" y="{125 - paraffin_h}" width="76" height="{paraffin_h}" fill="#fff59d" stroke="#fbc02d" stroke-width="1"/>'
        f'<text x="140" y="{125 - paraffin_h // 2 + 4}" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#f57f17">Liquid Paraffin Seal</text>'
        f'<!-- Stopper and Delivery Tube -->'
        f'<rect x="100" y="50" width="80" height="14" fill="#37474f"/>'
        f'<path d="M 140 50 L 140 30 L 370 30 L 370 145" fill="none" stroke="#455a64" stroke-width="3"/>'
        f'<!-- Test Tube with Limewater -->'
        f'<rect x="355" y="80" width="30" height="135" rx="6" fill="#ffffff" stroke="#263238" stroke-width="1.8"/>'
        f'<rect x="356" y="120" width="28" height="93" fill="#ffffff" stroke="none"/>'
        f'<rect x="356" y="120" width="28" height="93" fill="#e0f7fa" opacity="0.6"/>'
        f'<circle cx="370" cy="165" r="3" fill="#ffffff" stroke="#0288d1"/>'
        f'<circle cx="370" cy="185" r="2.5" fill="#ffffff" stroke="#0288d1"/>'
        f'<text x="400" y="150" font-family="Arial" font-size="11" font-weight="bold" fill="#b71c1c">Limewater turns Milky</text>'
        f'<text x="400" y="165" font-family="Arial" font-size="9" fill="#546e7a">Confirms CO₂ released</text>'
        f'<text x="400" y="180" font-family="Arial" font-size="9" fill="#e65100">Ethanol formed in tube</text>'
        f'<text x="300" y="265" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#263238">Anaerobic Yeast Fermentation: Liquid Paraffin Oxygen Barrier</text>'
        f'</svg>'
    )


def build_respiration_temperature_curve_svg(seed: int, optimum_temp: int = 38) -> str:
    """Enzymatic bell curve for rate of cellular respiration vs ambient temperature."""
    opt_t = optimum_temp if optimum_temp != 38 else (36 + (seed % 7))
    x_opt = 100 + int(opt_t * 8) + ((seed % 9) - 4)
    y_peak = 60 + (seed % 11)

    curve_d = (
        f"M 100 240 Q {x_opt - 90} 230, {x_opt - 40} 145 "
        f"Q {x_opt} {y_peak}, {x_opt + 30} 140 "
        f"L {x_opt + 65} 240"
    )
    hue = (seed * 43) % 360
    line_color = f"hsl({hue}, 70%, 35%)"

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="290" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Axes -->'
        f'<line x1="100" y1="240" x2="530" y2="240" stroke="#263238" stroke-width="2"/>'
        f'<polygon points="530,237 538,240 530,243" fill="#263238"/>'
        f'<line x1="100" y1="240" x2="100" y2="40" stroke="#263238" stroke-width="2"/>'
        f'<polygon points="97,40 100,32 103,40" fill="#263238"/>'
        f'<text x="320" y="275" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#263238">Temperature (°C)</text>'
        f'<text x="35" y="140" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#263238" transform="rotate(-90 35 140)">Rate of Respiration</text>'
        f'<!-- Grid markings -->'
        f'<line x1="100" y1="180" x2="520" y2="180" stroke="#eceff1" stroke-width="1" stroke-dasharray="3,3"/>'
        f'<line x1="100" y1="110" x2="520" y2="110" stroke="#eceff1" stroke-width="1" stroke-dasharray="3,3"/>'
        f'<!-- Bell Curve -->'
        f'<path d="{curve_d}" fill="none" stroke="{line_color}" stroke-width="3.5"/>'
        f'<circle cx="{x_opt}" cy="{y_peak}" r="5" fill="#c62828"/>'
        f'<line x1="{x_opt}" y1="{y_peak}" x2="{x_opt + 60}" y2="55" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="{x_opt + 65}" y="55" font-family="Arial" font-size="11" font-weight="bold" fill="#c62828">Optimum (~{opt_t}°C)</text>'
        f'<text x="{x_opt + 65}" y="70" font-family="Arial" font-size="9" fill="#546e7a">Respiratory enzymes denature above 45°C</text>'
        f'</svg>'
    )

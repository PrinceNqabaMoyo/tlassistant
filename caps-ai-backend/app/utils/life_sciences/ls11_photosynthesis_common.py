"""Grade 11 Life Sciences: Photosynthesis SVG Diagram Generators and Common Utilities.

Provides high-quality, seed-varied inline 2D SVG diagrams for:
- Chloroplast ultrastructure (membranes, grana, stroma, starch granules, ribosomes)
- Photosynthesis overall biochemical energy flow and stoichiometry
- Light-dependent phase in thylakoid membranes (photolysis, ATP synthase, NADPH)
- Light-independent phase (Calvin cycle in stroma: carbon fixation, reduction, regeneration)
- Limiting factor curves: light intensity, CO2 concentration, and temperature bell curves
- Dual bivariate limiting factor curves
- Modern agronomic greenhouse environmental controls
- Starch test laboratory sequence (boiling water, ethanol bath, rinse, iodine on tile)
- Light requirement investigation using foil strip
- Variegated leaf chlorophyll requirement investigation
- Carbon dioxide requirement investigation (KOH bell jar vs water control)
- Oxygen release investigation (Elodea under funnel with gas collection tube)
- Audus micro-burette apparatus
- Action spectrum and optical wavelength cellophane filters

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

def build_chloroplast_ultrastructure_svg(seed: int, highlight: Optional[str] = None) -> str:
    """Ultrastructure cross-section of a plant chloroplast."""
    rx = 235 + (seed % 17)
    ry = 132 + (seed % 11)
    cx, cy = 300, 175
    rot = (seed % 7) - 3

    num_grana = 4 + (seed % 2)
    grana_x = [160, 230, 310, 390, 440][:num_grana]
    grana_heights = [4 + ((seed + idx * 3) % 4) for idx in range(num_grana)]

    grana_svg = []
    for idx, (gx, gh) in enumerate(zip(grana_x, grana_heights)):
        base_y = cy + ((seed + idx) % 15) - 7
        for layer in range(gh):
            ly = base_y - (gh * 4) + (layer * 9)
            grana_svg.append(
                f'<rect x="{gx-24}" y="{ly}" width="48" height="6" rx="3" '
                f'fill="#2e7d32" stroke="#1b5e20" stroke-width="1.2"/>'
            )
        bridge_end_x = gx + 52 + ((seed + idx) % 9)
        grana_svg.append(
            f'<path d="M {gx+24} {base_y} L {bridge_end_x} {base_y + ((seed * idx) % 11) - 5}" '
            f'stroke="#388e3c" stroke-width="2" fill="none" stroke-dasharray="2,1"/>'
        )

    # Starch granules
    num_starch = 2 + (seed % 2)
    starch_svg = []
    for s_idx in range(num_starch):
        sx = cx + ((seed * (s_idx + 1) * 37) % 220) - 110
        sy = cy + 40 + ((seed + s_idx * 13) % 30)
        s_rx = 18 + ((seed + s_idx) % 7)
        s_ry = 10 + ((seed + s_idx) % 5)
        starch_svg.append(
            f'<ellipse cx="{sx}" cy="{sy}" rx="{s_rx}" ry="{s_ry}" fill="#fdd835" stroke="#f57f17" stroke-width="1.5"/>'
            f'<text x="{sx}" y="{sy+3}" font-family="Arial" font-size="9" text-anchor="middle" fill="#5d4037">Starch</text>'
        )

    # Ribosomes
    ribo_svg = []
    for r_idx in range(6 + (seed % 4)):
        rx_pos = cx + ((seed * (r_idx + 2) * 23) % 340) - 170
        ry_pos = cy + ((seed * (r_idx + 3) * 19) % 130) - 65
        ribo_svg.append(f'<circle cx="{rx_pos}" cy="{ry_pos}" r="2.5" fill="#455a64"/>')

    outer_stroke = "#d32f2f" if highlight == "outer_membrane" else "#1b5e20"
    stroma_fill = "#e8f5e9" if highlight != "stroma" else "#c8e6c9"

    return (
        f'<svg viewBox="0 0 600 350" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<defs>'
        f'  <linearGradient id="chlGrad_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'    <stop offset="0%" stop-color="{stroma_fill}"/>'
        f'    <stop offset="100%" stop-color="#c8e6c9"/>'
        f'  </linearGradient>'
        f'</defs>'
        f'<g transform="rotate({rot} {cx} {cy})">'
        f'  <ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#chlGrad_{seed})" stroke="{outer_stroke}" stroke-width="3"/>'
        f'  <ellipse cx="{cx}" cy="{cy}" rx="{rx-8}" ry="{ry-7}" fill="none" stroke="#2e7d32" stroke-width="2" stroke-dasharray="6,2"/>'
        f'  {"".join(grana_svg)}'
        f'  {"".join(starch_svg)}'
        f'  {"".join(ribo_svg)}'
        f'</g>'
        f'<line x1="80" y1="60" x2="{cx-170}" y2="{cy-60}" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="75" y="55" font-family="Arial" font-size="11" text-anchor="end" font-weight="bold" fill="#263238">Double membrane</text>'
        f'<line x1="500" y1="70" x2="340" y2="{cy-50}" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="505" y="70" font-family="Arial" font-size="11" text-anchor="start" font-weight="bold" fill="#1b5e20">Stroma (Fluid matrix)</text>'
        f'<line x1="100" y1="290" x2="{grana_x[0]}" y2="{cy+20}" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="95" y="295" font-family="Arial" font-size="11" text-anchor="end" font-weight="bold" fill="#1b5e20">Granum (Thylakoid stack)</text>'
        f'<line x1="490" y1="280" x2="{cx+80}" y2="{cy+45}" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="495" y="285" font-family="Arial" font-size="11" text-anchor="start" font-weight="bold" fill="#e65100">Starch granule</text>'
        f'</svg>'
    )


def build_photosynthesis_equation_svg(seed: int, mode_var: str = "standard") -> str:
    """Vector representation of overall photosynthesis energy conversion & stoichiometry."""
    sun_r = 25 + (seed % 7)
    box_x = 175 + (seed % 5) - 2

    return (
        f'<svg viewBox="0 0 600 240" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="210" rx="12" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.5"/>'
        f'<!-- Sunlight Radiant Energy -->'
        f'<circle cx="85" cy="75" r="{sun_r}" fill="#ffb300" stroke="#ff8f00" stroke-width="2"/>'
        f'<text x="85" y="125" font-family="Arial" font-size="11" text-anchor="middle" font-weight="bold" fill="#e65100">Radiant Energy</text>'
        f'<text x="85" y="140" font-family="Arial" font-size="9" text-anchor="middle" fill="#546e7a">(Photons)</text>'
        f'<!-- Reactant Inputs -->'
        f'<rect x="{box_x}" y="45" width="105" height="50" rx="8" fill="#e3f2fd" stroke="#1976d2" stroke-width="1.5"/>'
        f'<text x="{box_x + 52}" y="68" font-family="Arial" font-size="12" text-anchor="middle" font-weight="bold" fill="#0d47a1">6 CO₂</text>'
        f'<text x="{box_x + 52}" y="85" font-family="Arial" font-size="10" text-anchor="middle" fill="#1565c0">Carbon dioxide</text>'
        f'<rect x="{box_x}" y="120" width="105" height="50" rx="8" fill="#e0f7fa" stroke="#0097a7" stroke-width="1.5"/>'
        f'<text x="{box_x + 52}" y="143" font-family="Arial" font-size="12" text-anchor="middle" font-weight="bold" fill="#006064">6 H₂O</text>'
        f'<text x="{box_x + 52}" y="160" font-family="Arial" font-size="10" text-anchor="middle" fill="#00838f">Water</text>'
        f'<!-- Chlorophyll / Catalyst arrow -->'
        f'<path d="M 295 107 L 380 107" stroke="#455a64" stroke-width="3" fill="none"/>'
        f'<polygon points="380,102 392,107 380,112" fill="#455a64"/>'
        f'<text x="338" y="93" font-family="Arial" font-size="10" text-anchor="middle" font-style="italic" fill="#2e7d32">Chlorophyll</text>'
        f'<text x="338" y="127" font-family="Arial" font-size="10" text-anchor="middle" font-style="italic" fill="#37474f">Enzymes</text>'
        f'<!-- Product Outputs -->'
        f'<rect x="405" y="45" width="115" height="50" rx="8" fill="#fff8e1" stroke="#ffa000" stroke-width="1.5"/>'
        f'<text x="462" y="68" font-family="Arial" font-size="12" text-anchor="middle" font-weight="bold" fill="#e65100">C₆H₁₂O₆</text>'
        f'<text x="462" y="85" font-family="Arial" font-size="10" text-anchor="middle" fill="#ff6f00">Glucose (Stored energy)</text>'
        f'<rect x="405" y="120" width="115" height="50" rx="8" fill="#e8f5e9" stroke="#388e3c" stroke-width="1.5"/>'
        f'<text x="462" y="143" font-family="Arial" font-size="12" text-anchor="middle" font-weight="bold" fill="#1b5e20">6 O₂</text>'
        f'<text x="462" y="160" font-family="Arial" font-size="10" text-anchor="middle" fill="#2e7d32">Oxygen gas by-product</text>'
        f'<text x="300" y="205" font-family="Arial" font-size="11" text-anchor="middle" font-weight="bold" fill="#37474f">Anabolic Synthesis: Radiant to Chemical Potential Energy</text>'
        f'</svg>'
    )


def build_light_dependent_phase_svg(seed: int) -> str:
    """Light-dependent phase biochemical events occurring within thylakoid membranes."""
    photon_offset = (seed % 17) - 8
    atp_box_y = 232 + (seed % 7)

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="20" y="20" width="560" height="280" rx="10" fill="#f1f8e9" stroke="#7cb342" stroke-width="1.5"/>'
        f'<text x="300" y="45" font-family="Arial" font-size="14" font-weight="bold" text-anchor="middle" fill="#2e7d32">Light-Dependent Phase (Thylakoid Membrane / Grana)</text>'
        f'<!-- Sunlight photon ray -->'
        f'<path d="M {70+photon_offset} 65 L 140 135" stroke="#fbc02d" stroke-width="4" stroke-dasharray="5,3"/>'
        f'<polygon points="142,130 148,143 135,138" fill="#f57f17"/>'
        f'<text x="75" y="65" font-family="Arial" font-size="11" font-weight="bold" fill="#e65100">Radiant Energy</text>'
        f'<!-- Chlorophyll activation in thylakoid -->'
        f'<rect x="120" y="145" width="130" height="70" rx="6" fill="#388e3c" stroke="#1b5e20" stroke-width="2"/>'
        f'<text x="185" y="172" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#ffffff">Chlorophyll</text>'
        f'<text x="185" y="195" font-family="Arial" font-size="10" text-anchor="middle" fill="#e8f5e9">Traps light energy</text>'
        f'<!-- Photolysis of Water -->'
        f'<rect x="70" y="235" width="100" height="40" rx="6" fill="#e1f5fe" stroke="#0288d1" stroke-width="1.5"/>'
        f'<text x="120" y="260" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#01579b">Water (H₂O)</text>'
        f'<path d="M 120 235 L 150 215" stroke="#0288d1" stroke-width="2"/>'
        f'<!-- Splitting into O2 and H+ -->'
        f'<path d="M 250 160 L 330 110" stroke="#e65100" stroke-width="2"/>'
        f'<circle cx="370" cy="105" r="28" fill="#ffebee" stroke="#c62828" stroke-width="1.8"/>'
        f'<text x="370" y="103" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#b71c1c">O₂</text>'
        f'<text x="370" y="120" font-family="Arial" font-size="9" text-anchor="middle" fill="#c62828">Exits stomata</text>'
        f'<path d="M 250 185 L 340 185" stroke="#1565c0" stroke-width="2.5"/>'
        f'<rect x="345" y="160" width="115" height="50" rx="6" fill="#e8eaf6" stroke="#3949ab" stroke-width="1.8"/>'
        f'<text x="402" y="182" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#1a237e">NADPH (H⁺)</text>'
        f'<text x="402" y="198" font-family="Arial" font-size="9" text-anchor="middle" fill="#303f9f">Hydrogen carrier</text>'
        f'<!-- Photophosphorylation ATP synthesis -->'
        f'<path d="M 250 205 L 345 {atp_box_y+20}" stroke="#f57f17" stroke-width="2.5"/>'
        f'<rect x="345" y="{atp_box_y}" width="115" height="50" rx="6" fill="#fff9c4" stroke="#fbc02d" stroke-width="1.8"/>'
        f'<text x="402" y="{atp_box_y+23}" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#f57f17">ATP</text>'
        f'<text x="402" y="{atp_box_y+38}" font-family="Arial" font-size="9" text-anchor="middle" fill="#f57f17">Chemical energy</text>'
        f'<!-- Arrow towards stroma -->'
        f'<path d="M 465 210 L 540 210" stroke="#2e7d32" stroke-width="3" stroke-dasharray="4,2"/>'
        f'<polygon points="540,205 552,210 540,215" fill="#2e7d32"/>'
        f'<text x="510" y="198" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#2e7d32">To Stroma</text>'
        f'<text x="510" y="230" font-family="Arial" font-size="9" text-anchor="middle" fill="#33691e">(Calvin cycle)</text>'
        f'</svg>'
    )


def build_calvin_cycle_svg(seed: int) -> str:
    """Light-independent phase (Calvin cycle) occurring in the liquid stroma."""
    r_rubisco = 43 + (seed % 6)
    cy_cycle = 180 + (seed % 9) - 4
    hue = 220 + (seed % 50)
    rubisco_color = f"hsl({hue}, 55%, 50%)"

    return (
        f'<svg viewBox="0 0 600 340" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="310" rx="12" fill="#fffde7" stroke="#fbc02d" stroke-width="1.5"/>'
        f'<text x="300" y="42" font-family="Arial" font-size="14" font-weight="bold" text-anchor="middle" fill="#f57f17">Light-Independent Phase / Calvin Cycle (Stroma)</text>'
        f'<!-- Atmospheric CO2 entry -->'
        f'<rect x="240" y="60" width="120" height="42" rx="6" fill="#e0f2f1" stroke="#00897b" stroke-width="1.8"/>'
        f'<text x="300" y="80" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#004d40">CO₂ (Atmosphere)</text>'
        f'<text x="300" y="94" font-family="Arial" font-size="9" text-anchor="middle" fill="#00796b">Enters through stomata</text>'
        f'<path d="M 300 102 L 300 135" stroke="#004d40" stroke-width="2.5"/>'
        f'<polygon points="296,133 300,140 304,133" fill="#004d40"/>'
        f'<!-- Enzyme Rubisco & Carbon Fixation -->'
        f'<circle cx="300" cy="{cy_cycle}" r="{r_rubisco}" fill="{rubisco_color}" stroke="#1a237e" stroke-width="2"/>'
        f'<text x="300" y="{cy_cycle-5}" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#ffffff">RuBisCO</text>'
        f'<text x="300" y="{cy_cycle+10}" font-family="Arial" font-size="9" text-anchor="middle" fill="#e8eaf6">Carbon Fixation</text>'
        f'<!-- Inputs from light phase: ATP and NADPH -->'
        f'<rect x="35" y="150" width="130" height="60" rx="6" fill="#fff9c4" stroke="#fbc02d" stroke-width="1.8"/>'
        f'<text x="100" y="172" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#f57f17">ATP &amp; NADPH</text>'
        f'<text x="100" y="190" font-family="Arial" font-size="9" text-anchor="middle" fill="#616161">From Grana</text>'
        f'<path d="M 165 180 L 250 180" stroke="#f57f17" stroke-width="2.5"/>'
        f'<polygon points="248,176 255,180 248,184" fill="#f57f17"/>'
        f'<!-- Regeneration of ADP and NADP+ -->'
        f'<path d="M 265 {cy_cycle+35} C 220 {cy_cycle+70}, 160 {cy_cycle+70}, 115 {cy_cycle+40}" stroke="#757575" stroke-width="1.8" stroke-dasharray="3,2" fill="none"/>'
        f'<polygon points="112,{cy_cycle+43} 110,{cy_cycle+35} 118,{cy_cycle+38}" fill="#757575"/>'
        f'<text x="180" y="{cy_cycle+80}" font-family="Arial" font-size="9" text-anchor="middle" fill="#424242">ADP + Pi &amp; NADP⁺ returned to Grana</text>'
        f'<!-- Glucose product output -->'
        f'<path d="M 345 180 L 440 180" stroke="#2e7d32" stroke-width="2.5"/>'
        f'<polygon points="438,176 445,180 438,184" fill="#2e7d32"/>'
        f'<rect x="445" y="150" width="125" height="60" rx="6" fill="#e8f5e9" stroke="#388e3c" stroke-width="2"/>'
        f'<text x="507" y="175" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#1b5e20">Glucose</text>'
        f'<text x="507" y="192" font-family="Arial" font-size="9" text-anchor="middle" fill="#2e7d32">(C₆H₁₂O₆)</text>'
        f'<!-- Starch condensation -->'
        f'<path d="M 507 210 L 507 245" stroke="#f57f17" stroke-width="2"/>'
        f'<polygon points="503,243 507,250 511,243" fill="#f57f17"/>'
        f'<rect x="450" y="250" width="115" height="40" rx="6" fill="#fff3e0" stroke="#ff9800" stroke-width="1.5"/>'
        f'<text x="507" y="272" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#e65100">Starch Storage</text>'
        f'</svg>'
    )


def build_limiting_factor_curve_svg(
    seed: int,
    factor_type: str = "light",
    plateau_val: int = 80,
    optimum_temp: int = 32,
) -> str:
    """Graph illustrating rate of photosynthesis against a single limiting factor."""
    y_plat = 210 - ((seed % 17) * 3)

    if factor_type == "temperature":
        opt_t = optimum_temp if optimum_temp else (28 + (seed % 7))
        x_opt = 100 + int(opt_t * 7.5) + (seed % 9)
        curve_d = (
            f"M 100 240 Q {x_opt - 80} 230, {x_opt - 40} 140 "
            f"Q {x_opt} 50, {x_opt + 30} 130 "
            f"L {x_opt + 70} 240"
        )
        x_label = "Temperature (°C)"
        peak_text = f"Optimum Temp (~{opt_t}°C)"
        note_text = "Enzymes denature above optimum"
        y_annot = 65
    elif factor_type == "carbon_dioxide":
        curve_d = f"M 100 240 Q 180 {y_plat + 30}, 270 {y_plat} L 520 {y_plat}"
        x_label = "Carbon Dioxide Concentration (% or ppm)"
        peak_text = "Light or temperature becomes limiting"
        note_text = "Atmospheric CO₂ (~0.04%) is normally limiting"
        y_annot = y_plat
    else:
        curve_d = f"M 100 240 Q 190 {y_plat + 25}, 280 {y_plat} L 520 {y_plat}"
        x_label = "Light Intensity (arbitrary units or lux)"
        peak_text = "Light saturation point (plateau)"
        note_text = "CO₂ or temperature becomes limiting factor"
        y_annot = y_plat

    hue = (seed * 53) % 360
    line_color = f"hsl({hue}, 70%, 35%)"

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="290" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Axes -->'
        f'<line x1="100" y1="240" x2="530" y2="240" stroke="#263238" stroke-width="2"/>'
        f'<polygon points="530,237 538,240 530,243" fill="#263238"/>'
        f'<line x1="100" y1="240" x2="100" y2="40" stroke="#263238" stroke-width="2"/>'
        f'<polygon points="97,40 100,32 103,40" fill="#263238"/>'
        f'<!-- Axis Labels -->'
        f'<text x="320" y="275" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#263238">{x_label}</text>'
        f'<text x="35" y="140" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#263238" transform="rotate(-90 35 140)">Rate of Photosynthesis</text>'
        f'<!-- Grid markings -->'
        f'<line x1="100" y1="180" x2="520" y2="180" stroke="#eceff1" stroke-width="1" stroke-dasharray="3,3"/>'
        f'<line x1="100" y1="110" x2="520" y2="110" stroke="#eceff1" stroke-width="1" stroke-dasharray="3,3"/>'
        f'<!-- Limiting Curve -->'
        f'<path d="{curve_d}" fill="none" stroke="{line_color}" stroke-width="3.5"/>'
        f'<!-- Annotations -->'
        f'<circle cx="360" cy="{y_annot}" r="5" fill="#c62828"/>'
        f'<line x1="360" y1="{y_annot}" x2="430" y2="55" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="435" y="55" font-family="Arial" font-size="11" font-weight="bold" fill="#c62828">{peak_text}</text>'
        f'<text x="435" y="70" font-family="Arial" font-size="9" fill="#546e7a">{note_text}</text>'
        f'</svg>'
    )


def build_bivariate_limiting_factor_svg(seed: int) -> str:
    """Bivariate graph demonstrating combined limiting factors (e.g. low vs high CO2)."""
    y_low = 170 + ((seed % 11) - 5)
    y_high = 100 + ((seed % 13) - 6)

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="290" rx="8" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<line x1="100" y1="240" x2="530" y2="240" stroke="#263238" stroke-width="2"/>'
        f'<polygon points="530,237 538,240 530,243" fill="#263238"/>'
        f'<line x1="100" y1="240" x2="100" y2="40" stroke="#263238" stroke-width="2"/>'
        f'<polygon points="97,40 100,32 103,40" fill="#263238"/>'
        f'<text x="320" y="275" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#263238">Light Intensity (arbitrary units)</text>'
        f'<text x="35" y="140" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#263238" transform="rotate(-90 35 140)">Rate of Photosynthesis</text>'
        f'<!-- Curve A: Low CO2 (0.04%) -->'
        f'<path d="M 100 240 Q 180 {y_low + 20}, 270 {y_low} L 520 {y_low}" fill="none" stroke="#d32f2f" stroke-width="3"/>'
        f'<text x="440" y="{y_low - 10}" font-family="Arial" font-size="11" font-weight="bold" fill="#d32f2f">Curve A: 0,04% CO₂ (Atmospheric)</text>'
        f'<!-- Curve B: Enriched CO2 (0.10%) -->'
        f'<path d="M 100 240 Q 200 {y_high + 25}, 320 {y_high} L 520 {y_high}" fill="none" stroke="#2e7d32" stroke-width="3"/>'
        f'<text x="440" y="{y_high - 10}" font-family="Arial" font-size="11" font-weight="bold" fill="#2e7d32">Curve B: 0,10% CO₂ (Enriched)</text>'
        f'<!-- Explanation box -->'
        f'<rect x="130" y="55" width="220" height="50" rx="6" fill="#e8f5e9" stroke="#81c784" stroke-width="1.2"/>'
        f'<text x="140" y="75" font-family="Arial" font-size="10" font-weight="bold" fill="#1b5e20">Liebig\'s Law of the Minimum:</text>'
        f'<text x="140" y="92" font-family="Arial" font-size="9" fill="#2e7d32">Enriching CO₂ elevates saturation plateau</text>'
        f'</svg>'
    )


def build_greenhouse_diagram_svg(seed: int, co2_ppm: int = 900, temp_c: int = 26) -> str:
    """Agronomic greenhouse showing environmental control systems for maximum crop yield."""
    num_plants = 4 + (seed % 2)
    disp_ppm = co2_ppm if co2_ppm != 900 else (850 + (seed % 15) * 20)
    disp_temp = temp_c if temp_c != 26 else (24 + (seed % 5))

    plants_svg = []
    for i in range(num_plants):
        px = 160 + i * 70 + ((seed + i) % 7) - 3
        plants_svg.append(
            f'<path d="M {px} 230 Q {px-15} 190, {px-25} 175 M {px} 230 Q {px+15} 185, {px+25} 170 M {px} 230 L {px} 160" '
            f'stroke="#2e7d32" stroke-width="3" fill="none"/>'
            f'<ellipse cx="{px-25}" cy="175" rx="10" ry="6" fill="#4caf50"/>'
            f'<ellipse cx="{px+25}" cy="170" rx="10" ry="6" fill="#4caf50"/>'
            f'<ellipse cx="{px}" cy="155" rx="8" ry="12" fill="#388e3c"/>'
            f'<circle cx="{px+8}" cy="190" r="5" fill="#e53935"/>'
        )

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<polygon points="80,130 300,50 520,130 520,260 80,260" fill="#e1f5fe" stroke="#0288d1" stroke-width="2.5" opacity="0.75"/>'
        f'<line x1="300" y1="50" x2="300" y2="260" stroke="#81d4fa" stroke-width="2"/>'
        f'<line x1="80" y1="130" x2="520" y2="130" stroke="#81d4fa" stroke-width="2"/>'
        f'<!-- Lighting -->'
        f'<rect x="220" y="80" width="45" height="15" rx="3" fill="#fbc02d" stroke="#f57f17" stroke-width="1.5"/>'
        f'<path d="M 230 95 L 210 140 M 255 95 L 275 140" stroke="#fff59d" stroke-width="2" stroke-dasharray="2,2"/>'
        f'<rect x="340" y="80" width="45" height="15" rx="3" fill="#fbc02d" stroke="#f57f17" stroke-width="1.5"/>'
        f'<path d="M 350 95 L 330 140 M 375 95 L 395 140" stroke="#fff59d" stroke-width="2" stroke-dasharray="2,2"/>'
        f'<!-- CO2 Dispenser -->'
        f'<rect x="100" y="160" width="30" height="70" rx="4" fill="#78909c" stroke="#455a64" stroke-width="2"/>'
        f'<text x="115" y="195" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#ffffff" transform="rotate(-90 115 195)">CO₂</text>'
        f'<path d="M 115 160 Q 130 145, 150 150" stroke="#90a4ae" stroke-width="2" fill="none"/>'
        f'{"".join(plants_svg)}'
        f'<!-- Thermostat Display -->'
        f'<rect x="420" y="150" width="85" height="65" rx="5" fill="#263238" stroke="#37474f" stroke-width="2"/>'
        f'<text x="462" y="170" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#81c784">TEMP: {disp_temp}°C</text>'
        f'<text x="462" y="190" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#4fc3f7">CO₂: {disp_ppm} ppm</text>'
        f'<text x="462" y="205" font-family="Arial" font-size="8" text-anchor="middle" fill="#ffd54f">OPTIMAL</text>'
        f'<rect x="80" y="235" width="440" height="25" fill="#8d6e63"/>'
        f'<text x="300" y="295" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#37474f">Commercial Greenhouse: Controlled CO₂, Light &amp; Temperature</text>'
        f'</svg>'
    )


def build_starch_test_steps_svg(seed: int, highlight_step: int = 1) -> str:
    """The 4 standard stages of testing a green leaf for starch."""
    temp_boil = 95 + (seed % 9)
    water_bubble_y = 110 + ((seed % 9) - 4)
    leaf_curve = (seed % 7) - 3
    hl1 = "#fff9c4" if highlight_step == 1 else "#ffffff"
    hl2 = "#fff9c4" if highlight_step == 2 else "#ffffff"
    hl3 = "#fff9c4" if highlight_step == 3 else "#ffffff"
    hl4 = "#fff9c4" if highlight_step == 4 else "#ffffff"

    return (
        f'<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="10" y="10" width="580" height="260" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Step 1: Boiling Water -->'
        f'<rect x="25" y="30" width="125" height="200" rx="8" fill="{hl1}" stroke="#b0bec5" stroke-width="1.5"/>'
        f'<text x="87" y="52" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#d32f2f">1. Boiling Water</text>'
        f'<rect x="52" y="70" width="70" height="85" rx="4" fill="#e1f5fe" stroke="#0288d1" stroke-width="1.5"/>'
        f'<circle cx="70" cy="{water_bubble_y}" r="3" fill="#ffffff" stroke="#0288d1" stroke-width="1"/>'
        f'<circle cx="95" cy="{water_bubble_y + 8}" r="2" fill="#ffffff" stroke="#0288d1" stroke-width="1"/>'
        f'<path d="M 67 {110 + leaf_curve} C 72 100, 80 120, 85 105" stroke="#2e7d32" stroke-width="4" fill="none"/>'
        f'<text x="87" y="172" font-family="Arial" font-size="9" text-anchor="middle" fill="#e65100">Temp: ~{temp_boil}°C</text>'
        f'<text x="87" y="187" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">Kills cells,</text>'
        f'<text x="87" y="200" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">stops metabolism</text>'
        f'<!-- Step 2: Boiling Ethanol in Water Bath -->'
        f'<rect x="165" y="30" width="125" height="200" rx="8" fill="{hl2}" stroke="#b0bec5" stroke-width="1.5"/>'
        f'<text x="227" y="52" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#d32f2f">2. Ethanol Bath</text>'
        f'<rect x="185" y="70" width="85" height="85" rx="4" fill="#e0f7fa" stroke="#0097a7" stroke-width="1.5"/>'
        f'<rect x="215" y="60" width="25" height="85" rx="3" fill="#fffde7" stroke="#fbc02d" stroke-width="1.5"/>'
        f'<line x1="227" y1="{85 + leaf_curve}" x2="227" y2="125" stroke="#81c784" stroke-width="3"/>'
        f'<text x="227" y="180" font-family="Arial" font-size="9" text-anchor="middle" fill="#d32f2f">Extracts chlorophyll</text>'
        f'<text x="227" y="195" font-family="Arial" font-size="8" text-anchor="middle" fill="#c62828">Water bath (flammable!)</text>'
        f'<!-- Step 3: Warm Water Rinse -->'
        f'<rect x="305" y="30" width="125" height="200" rx="8" fill="{hl3}" stroke="#b0bec5" stroke-width="1.5"/>'
        f'<text x="367" y="52" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#0288d1">3. Warm Rinse</text>'
        f'<ellipse cx="367" cy="115" rx="45" ry="25" fill="#e1f5fe" stroke="#0288d1" stroke-width="1.5"/>'
        f'<path d="M 350 115 C 360 110, 375 120, 385 112" stroke="#cfd8dc" stroke-width="4" fill="none"/>'
        f'<text x="367" y="180" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">Softens brittle leaf</text>'
        f'<text x="367" y="195" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">removes ethanol</text>'
        f'<!-- Step 4: Iodine Solution on Tile -->'
        f'<rect x="445" y="30" width="125" height="200" rx="8" fill="{hl4}" stroke="#b0bec5" stroke-width="1.5"/>'
        f'<text x="507" y="52" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#f57f17">4. Iodine Test</text>'
        f'<rect x="460" y="80" width="95" height="55" rx="3" fill="#ffffff" stroke="#90a4ae" stroke-width="1.5"/>'
        f'<ellipse cx="507" cy="107" rx="32" ry="18" fill="#1a237e" stroke="#0d47a1" stroke-width="1.2"/>'
        f'<text x="507" y="180" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#1a237e">Blue-Black</text>'
        f'<text x="507" y="195" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">Starch present</text>'
        f'<text x="300" y="255" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#263238">Standard Starch Test Protocol (CAPS Life Sciences)</text>'
        f'</svg>'
    )


def build_foil_strip_investigation_svg(seed: int, covered_shape: str = "strip") -> str:
    """Investigation demonstrating light requirement using an opaque foil mask."""
    leaf_tilt = (seed % 9) - 4
    foil_w = 78 + (seed % 15)
    foil_h = 32 + (seed % 9)
    sun_hours = 5 + (seed % 3)
    fx = 112 - foil_w // 2
    fy = 107 - foil_h // 2

    return (
        f'<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="250" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Panel 1: Destarched leaf with foil during light exposure -->'
        f'<g transform="translate(40, 30) rotate({leaf_tilt} 110 115)">'
        f'  <text x="110" y="20" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#2e7d32">Leaf with Foil Mask</text>'
        f'  <path d="M 50 160 C 40 80, 100 50, 150 40 C 200 50, 210 110, 180 170 C 150 200, 70 190, 50 160 Z" fill="#4caf50" stroke="#2e7d32" stroke-width="2"/>'
        f'  <line x1="50" y1="160" x2="160" y2="70" stroke="#2e7d32" stroke-width="2"/>'
        f'  <!-- Foil mask -->'
        f'  <rect x="{fx}" y="{fy}" width="{foil_w}" height="{foil_h}" fill="#78909c" stroke="#37474f" stroke-width="2"/>'
        f'  <text x="112" y="112" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#ffffff">Opaque Foil</text>'
        f'  <text x="110" y="210" font-family="Arial" font-size="10" text-anchor="middle" fill="#37474f">Exposed to sunlight for {sun_hours} hours</text>'
        f'</g>'
        f'<!-- Arrow -->'
        f'<path d="M 285 130 L 335 130" stroke="#455a64" stroke-width="3"/>'
        f'<polygon points="333,125 342,130 333,135" fill="#455a64"/>'
        f'<!-- Panel 2: Result after iodine test -->'
        f'<g transform="translate(340, 30)">'
        f'  <text x="110" y="20" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#1a237e">Iodine Starch Result</text>'
        f'  <path d="M 50 160 C 40 80, 100 50, 150 40 C 200 50, 210 110, 180 170 C 150 200, 70 190, 50 160 Z" fill="#1a237e" stroke="#0d47a1" stroke-width="2"/>'
        f'  <rect x="{fx}" y="{fy}" width="{foil_w}" height="{foil_h}" fill="#d7ccc8" stroke="#8d6e63" stroke-width="1.5"/>'
        f'  <text x="112" y="112" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#5d4037">Yellow-Brown</text>'
        f'  <text x="110" y="210" font-family="Arial" font-size="10" text-anchor="middle" fill="#1a237e">Exposed: Blue-Black (Starch)</text>'
        f'  <text x="110" y="225" font-family="Arial" font-size="9" text-anchor="middle" fill="#5d4037">Masked: No starch synthesized</text>'
        f'</g>'
        f'</svg>'
    )


def build_variegated_leaf_investigation_svg(seed: int) -> str:
    """Chlorophyll requirement investigation using a variegated green-and-white leaf."""
    margin_w = 18 + (seed % 13)
    leaf_rot = (seed % 7) - 3

    return (
        f'<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="250" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Panel 1: Fresh variegated leaf -->'
        f'<g transform="translate(45, 30) rotate({leaf_rot} 105 115)">'
        f'  <text x="105" y="20" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#2e7d32">Variegated Leaf (Before Test)</text>'
        f'  <ellipse cx="105" cy="115" rx="75" ry="60" fill="#fff9c4" stroke="#fbc02d" stroke-width="1.8"/>'
        f'  <ellipse cx="105" cy="115" rx="{75 - margin_w}" ry="{60 - margin_w + 5}" fill="#388e3c" stroke="#1b5e20" stroke-width="1.8"/>'
        f'  <text x="105" y="118" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#ffffff">Green Zone</text>'
        f'  <text x="105" y="132" font-family="Arial" font-size="8" text-anchor="middle" fill="#e8f5e9">(Chlorophyll)</text>'
        f'  <text x="105" y="65" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#f57f17">White Margin (No chlorophyll)</text>'
        f'</g>'
        f'<!-- Arrow -->'
        f'<path d="M 285 130 L 335 130" stroke="#455a64" stroke-width="3"/>'
        f'<polygon points="333,125 342,130 333,135" fill="#455a64"/>'
        f'<!-- Panel 2: After iodine test -->'
        f'<g transform="translate(345, 30)">'
        f'  <text x="105" y="20" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#1a237e">Iodine Starch Result</text>'
        f'  <ellipse cx="105" cy="115" rx="75" ry="60" fill="#d7ccc8" stroke="#8d6e63" stroke-width="1.8"/>'
        f'  <ellipse cx="105" cy="115" rx="{75 - margin_w}" ry="{60 - margin_w + 5}" fill="#1a237e" stroke="#0d47a1" stroke-width="2"/>'
        f'  <text x="105" y="118" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#ffffff">Blue-Black</text>'
        f'  <text x="105" y="132" font-family="Arial" font-size="8" text-anchor="middle" fill="#e8eaf6">(Starch present)</text>'
        f'  <text x="105" y="65" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#5d4037">Yellow-Brown (No starch)</text>'
        f'</g>'
        f'<text x="300" y="250" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#37474f">Conclusion: Chlorophyll is mandatory for starch synthesis</text>'
        f'</svg>'
    )


def build_carbon_dioxide_bell_jar_svg(seed: int) -> str:
    """Apparatus to prove CO2 is required for photosynthesis (KOH jar vs control)."""
    dish_w = 38 + (seed % 11)
    plant_stem_y = 115 + (seed % 11)
    leaf_spread = (seed % 9) - 4
    dx = 60 - dish_w // 2

    return (
        f'<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="270" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Flask A (Experimental): KOH absorbs CO2 -->'
        f'<g transform="translate(60, 30)">'
        f'  <text x="100" y="25" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#c62828">Apparatus A (Experimental)</text>'
        f'  <path d="M 25 210 L 25 100 C 25 50, 175 50, 175 100 L 175 210 Z" fill="#e1f5fe" stroke="#0288d1" stroke-width="2" opacity="0.6"/>'
        f'  <rect x="75" y="170" width="50" height="35" rx="3" fill="#8d6e63"/>'
        f'  <path d="M 100 170 L 100 {plant_stem_y} M 100 {plant_stem_y+20} Q 80 {plant_stem_y}, 65 {plant_stem_y+10+leaf_spread} M 100 {plant_stem_y+15} Q 120 {plant_stem_y-5}, 135 {plant_stem_y+5-leaf_spread}" stroke="#2e7d32" stroke-width="3" fill="none"/>'
        f'  <rect x="{dx}" y="190" width="{dish_w}" height="15" rx="2" fill="#ffebee" stroke="#c62828" stroke-width="1.5"/>'
        f'  <text x="60" y="184" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#b71c1c">KOH</text>'
        f'  <text x="100" y="235" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#c62828">KOH absorbs CO₂</text>'
        f'  <text x="100" y="250" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">Result: Yellow-Brown (No starch)</text>'
        f'</g>'
        f'<!-- Flask B (Control): Water / Ambient CO2 -->'
        f'<g transform="translate(340, 30)">'
        f'  <text x="100" y="25" font-family="Arial" font-size="12" font-weight="bold" text-anchor="middle" fill="#2e7d32">Apparatus B (Control)</text>'
        f'  <path d="M 25 210 L 25 100 C 25 50, 175 50, 175 100 L 175 210 Z" fill="#e1f5fe" stroke="#0288d1" stroke-width="2" opacity="0.6"/>'
        f'  <rect x="75" y="170" width="50" height="35" rx="3" fill="#8d6e63"/>'
        f'  <path d="M 100 170 L 100 {plant_stem_y} M 100 {plant_stem_y+20} Q 80 {plant_stem_y}, 65 {plant_stem_y+10+leaf_spread} M 100 {plant_stem_y+15} Q 120 {plant_stem_y-5}, 135 {plant_stem_y+5-leaf_spread}" stroke="#2e7d32" stroke-width="3" fill="none"/>'
        f'  <rect x="{dx}" y="190" width="{dish_w}" height="15" rx="2" fill="#e0f7fa" stroke="#0097a7" stroke-width="1.5"/>'
        f'  <text x="60" y="184" font-family="Arial" font-size="8" font-weight="bold" text-anchor="middle" fill="#006064">Water</text>'
        f'  <text x="100" y="235" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#2e7d32">CO₂ is present</text>'
        f'  <text x="100" y="250" font-family="Arial" font-size="9" text-anchor="middle" fill="#1a237e">Result: Blue-Black (Starch)</text>'
        f'</g>'
        f'</svg>'
    )


def build_oxygen_release_elodea_svg(
    seed: int,
    bubbles_count: int = 15,
    distance_cm: int = 20,
) -> str:
    """Oxygen gas collection from Elodea water plant and glowing splint test."""
    water_y = 68 + (seed % 7)
    b_count = bubbles_count if bubbles_count != 15 else (10 + (seed % 10))
    d_lamp = distance_cm if distance_cm != 20 else (15 + (seed % 17))

    bubble_elements = []
    for b in range(min(b_count, 12)):
        bx = 220 + ((seed + b * 5) % 19) - 9
        by = 170 - (b * 10)
        bubble_elements.append(
            f'<circle cx="{bx}" cy="{by}" r="{2 + (seed + b) % 3}" fill="#e0f7fa" stroke="#0097a7" stroke-width="1"/>'
        )

    return (
        f'<svg viewBox="0 0 600 320" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="290" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Beaker -->'
        f'<rect x="120" y="{water_y}" width="200" height="190" rx="4" fill="#e0f7fa" stroke="#0288d1" stroke-width="2" opacity="0.8"/>'
        f'<!-- Funnel -->'
        f'<polygon points="140,240 300,240 230,130 210,130" fill="#e1f5fe" stroke="#37474f" stroke-width="1.8" opacity="0.6"/>'
        f'<rect x="215" y="80" width="10" height="50" fill="#e1f5fe" stroke="#37474f" stroke-width="1.5"/>'
        f'<!-- Tube -->'
        f'<rect x="208" y="45" width="24" height="85" rx="3" fill="#ffffff" stroke="#263238" stroke-width="1.5"/>'
        f'<rect x="209" y="46" width="22" height="25" fill="#e8f5e9" stroke="#81c784" stroke-width="1"/>'
        f'<text x="220" y="62" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#1b5e20">O₂ gas</text>'
        f'<path d="M 160 235 L 220 180 M 180 235 L 220 190 M 260 235 L 220 180 M 240 235 L 220 195" stroke="#2e7d32" stroke-width="3"/>'
        f'{"".join(bubble_elements)}'
        f'<!-- Lamp -->'
        f'<line x1="330" y1="200" x2="480" y2="200" stroke="#455a64" stroke-width="2"/>'
        f'<text x="405" y="190" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#455a64">{d_lamp} cm distance</text>'
        f'<polygon points="500,165 470,200 500,235" fill="#ffca28" stroke="#ff8f00" stroke-width="2"/>'
        f'<rect x="500" y="180" width="30" height="40" fill="#455a64"/>'
        f'<!-- Splint Box -->'
        f'<rect x="360" y="45" width="190" height="90" rx="6" fill="#fff8e1" stroke="#ffa000" stroke-width="1.5"/>'
        f'<text x="455" y="65" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#e65100">Confirmatory Gas Test</text>'
        f'<line x1="380" y1="95" x2="440" y2="85" stroke="#8d6e63" stroke-width="3"/>'
        f'<circle cx="442" cy="85" r="5" fill="#ff5722"/>'
        f'<text x="455" y="105" font-family="Arial" font-size="9" text-anchor="middle" fill="#bf360c">Glowing splint relights</text>'
        f'<text x="455" y="120" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#bf360c">Proves gas is Oxygen (O₂)</text>'
        f'<text x="300" y="295" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#37474f">Elodea Oxygen Bubble Collection Apparatus</text>'
        f'</svg>'
    )


def build_audus_microburette_svg(seed: int, bubble_len_mm: int = 18) -> str:
    """Audus apparatus / micro-burette measuring volume of oxygen gas collected."""
    b_len = bubble_len_mm if bubble_len_mm != 18 else (14 + (seed % 17))
    sy_x = 440 + (seed % 9)

    return (
        f'<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="270" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<!-- Tube with Elodea -->'
        f'<rect x="60" y="80" width="40" height="150" rx="6" fill="#e0f7fa" stroke="#0288d1" stroke-width="2"/>'
        f'<path d="M 80 210 L 80 130 M 70 180 L 80 150 M 90 170 L 80 140" stroke="#2e7d32" stroke-width="3"/>'
        f'<rect x="58" y="70" width="44" height="14" fill="#37474f"/>'
        f'<path d="M 80 70 L 80 50 L 260 50 L 260 120 L 440 120" fill="none" stroke="#607d8b" stroke-width="3"/>'
        f'<!-- Millimeter Scale -->'
        f'<rect x="270" y="130" width="160" height="25" fill="#fff9c4" stroke="#fbc02d" stroke-width="1.2"/>'
        f'<text x="350" y="147" font-family="Arial" font-size="10" font-weight="bold" text-anchor="middle" fill="#f57f17">Capillary Scale (mm)</text>'
        f'<!-- Oxygen Bubble -->'
        f'<rect x="320" y="116" width="{b_len * 2}" height="8" rx="2" fill="#e8f5e9" stroke="#388e3c" stroke-width="1.2"/>'
        f'<text x="{320 + b_len}" y="110" font-family="Arial" font-size="9" font-weight="bold" text-anchor="middle" fill="#2e7d32">{b_len} mm length</text>'
        f'<!-- Syringe Plunger -->'
        f'<rect x="{sy_x}" y="112" width="60" height="16" fill="#eceff1" stroke="#455a64" stroke-width="1.5"/>'
        f'<rect x="{sy_x + 55}" y="115" width="40" height="10" fill="#90a4ae" stroke="#37474f" stroke-width="1.2"/>'
        f'<text x="{sy_x + 30}" y="145" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">Syringe plunger</text>'
        f'<text x="300" y="255" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#263238">Audus Micro-Burette: Quantitative Volume Measurement of O₂ Gas</text>'
        f'</svg>'
    )


def build_wavelength_filters_svg(seed: int) -> str:
    """Action spectrum investigation comparing photosynthesis rates across light wavelengths."""
    r_blue = 22 + (seed % 9)
    r_red = 18 + (seed % 7)
    r_green = 2 + (seed % 3)
    r_white = 21 + (seed % 8)

    return (
        f'<svg viewBox="0 0 600 280" xmlns="http://www.w3.org/2000/svg" style="background:#ffffff; max-width:100%; height:auto;">'
        f'<rect x="15" y="15" width="570" height="250" rx="10" fill="#fafafa" stroke="#cfd8dc" stroke-width="1.2"/>'
        f'<text x="300" y="42" font-family="Arial" font-size="13" font-weight="bold" text-anchor="middle" fill="#37474f">Photosynthetic Action Spectrum: Coloured Cellophane Light Filters</text>'
        f'<!-- Blue Light -->'
        f'<rect x="50" y="70" width="105" height="140" rx="6" fill="#e3f2fd" stroke="#1976d2" stroke-width="2"/>'
        f'<text x="102" y="95" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#0d47a1">Blue Light</text>'
        f'<text x="102" y="110" font-family="Arial" font-size="9" text-anchor="middle" fill="#1565c0">(~450 nm)</text>'
        f'<text x="102" y="160" font-family="Arial" font-size="14" font-weight="bold" text-anchor="middle" fill="#0d47a1">{r_blue}</text>'
        f'<text x="102" y="180" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">bubbles/min</text>'
        f'<!-- Red Light -->'
        f'<rect x="180" y="70" width="105" height="140" rx="6" fill="#ffebee" stroke="#d32f2f" stroke-width="2"/>'
        f'<text x="232" y="95" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#b71c1c">Red Light</text>'
        f'<text x="232" y="110" font-family="Arial" font-size="9" text-anchor="middle" fill="#c62828">(~680 nm)</text>'
        f'<text x="232" y="160" font-family="Arial" font-size="14" font-weight="bold" text-anchor="middle" fill="#b71c1c">{r_red}</text>'
        f'<text x="232" y="180" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">bubbles/min</text>'
        f'<!-- Green Light -->'
        f'<rect x="310" y="70" width="105" height="140" rx="6" fill="#e8f5e9" stroke="#388e3c" stroke-width="2"/>'
        f'<text x="362" y="95" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#1b5e20">Green Light</text>'
        f'<text x="362" y="110" font-family="Arial" font-size="9" text-anchor="middle" fill="#2e7d32">(~520 nm)</text>'
        f'<text x="362" y="160" font-family="Arial" font-size="14" font-weight="bold" text-anchor="middle" fill="#1b5e20">{r_green}</text>'
        f'<text x="362" y="180" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">bubbles/min</text>'
        f'<!-- White Light -->'
        f'<rect x="440" y="70" width="105" height="140" rx="6" fill="#fffde7" stroke="#fbc02d" stroke-width="2"/>'
        f'<text x="492" y="95" font-family="Arial" font-size="11" font-weight="bold" text-anchor="middle" fill="#f57f17">White Light</text>'
        f'<text x="492" y="110" font-family="Arial" font-size="9" text-anchor="middle" fill="#f57f17">(Control)</text>'
        f'<text x="492" y="160" font-family="Arial" font-size="14" font-weight="bold" text-anchor="middle" fill="#e65100">{r_white}</text>'
        f'<text x="492" y="180" font-family="Arial" font-size="9" text-anchor="middle" fill="#37474f">bubbles/min</text>'
        f'<text x="300" y="240" font-family="Arial" font-size="10" text-anchor="middle" fill="#546e7a">Chlorophyll absorbs red and blue light strongly, reflecting green light</text>'
        f'</svg>'
    )

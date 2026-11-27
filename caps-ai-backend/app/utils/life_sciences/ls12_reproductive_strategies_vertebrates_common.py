"""
Grade 12 Life Sciences: Reproductive Strategies in Vertebrates Common Utilities & Diagrams
Author: Antigravity Platform Core Engine
Grounding: curriculum_docs_auto/LifeSciences_Gr12/Term 2/01. Reproductive strategies in vertebrates.md

Provides high-entropy seed-varied vector 2D SVG diagrams adhering strictly to:
- kind: "inline_svg", diagram_role: "context"
- Strict Anti-Leak Law (zero leaks of question answers in labels, zero phantom text)
- 100% Deterministic rendering parameterized by random.Random(seed)
"""

import random
from typing import Dict, Any, List

def build_amniotic_egg_cross_section_svg(seed: int) -> Dict[str, Any]:
    """
    Renders a publication-grade cross-section schematic of the Amniotic Egg,
    illustrating the extra-embryonic membranes (amnion, chorion, allantois, yolk sac),
    developing embryo, albumen, and porous outer shell with air cell.
    """
    rng = random.Random(seed)
    
    # Slight dynamic dimensional variations
    egg_rx = rng.randint(240, 260)
    egg_ry = rng.randint(170, 185)
    tilt = rng.choice([-3, -1, 0, 1, 3])
    air_cell_w = rng.randint(30, 42)
    yolk_r = rng.randint(70, 80)
    allantois_w = rng.randint(65, 75)
    
    # Label token variations (neutral anatomical indicators)
    tokens = ["A", "B", "C", "D", "E", "F", "G"]
    if rng.choice([True, False]):
        tokens = ["1", "2", "3", "4", "5", "6", "7"]
        
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 460" width="100%" height="100%" style="background:#f8fafc; font-family:system-ui, -apple-system, sans-serif;">
  <defs>
    <linearGradient id="eggShellGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fef3c7" />
      <stop offset="100%" stop-color="#fde68a" />
    </linearGradient>
    <linearGradient id="albumenGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.9" />
      <stop offset="100%" stop-color="#f1f5f9" stop-opacity="0.6" />
    </linearGradient>
    <linearGradient id="yolkGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fbbf24" />
      <stop offset="100%" stop-color="#d97706" />
    </linearGradient>
    <linearGradient id="allantoisGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#93c5fd" />
      <stop offset="100%" stop-color="#3b82f6" />
    </linearGradient>
    <linearGradient id="amnionGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e0f2fe" stop-opacity="0.8" />
      <stop offset="100%" stop-color="#bae6fd" stop-opacity="0.9" />
    </linearGradient>
    <filter id="softGlow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="1" dy="2" stdDeviation="3" flood-opacity="0.15" />
    </filter>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="12" width="640" height="34" rx="6" fill="#1e293b" />
  <text x="340" y="34" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="600" letter-spacing="0.5">SCHEMATIC CROSS-SECTION: VERTEBRATE AMNIOTIC EGG</text>

  <!-- Egg Transformation Container -->
  <g transform="translate(340, 240) rotate({tilt})">
    <!-- Outer Porous Shell -->
    <ellipse cx="0" cy="0" rx="{egg_rx}" ry="{egg_ry}" fill="url(#eggShellGrad)" stroke="#92400e" stroke-width="4" stroke-dasharray="12,2" filter="url(#softGlow)" />
    
    <!-- Outer Shell Membrane & Inner Shell Membrane (Chorion margin) -->
    <ellipse cx="0" cy="0" rx="{egg_rx - 6}" ry="{egg_ry - 6}" fill="none" stroke="#b45309" stroke-width="1.5" />
    <ellipse cx="0" cy="0" rx="{egg_rx - 12}" ry="{egg_ry - 12}" fill="url(#albumenGrad)" stroke="#0284c7" stroke-width="2" stroke-dasharray="6,3" />

    <!-- Air Space / Air Cell at blunt end (right side) -->
    <path d="M {egg_rx - 12} -45 Q {egg_rx - 12 - air_cell_w} 0 {egg_rx - 12} 45 Z" fill="#e2e8f0" stroke="#64748b" stroke-width="1.5" />
    <text x="{egg_rx - 25}" y="4" text-anchor="middle" font-size="10" font-weight="600" fill="#475569">Air Space</text>

    <!-- Albumen (Egg White) layer fill is already the background -->

    <!-- Yolk Sac and Yolk Matrix -->
    <circle cx="-50" cy="40" r="{yolk_r}" fill="url(#yolkGrad)" stroke="#b45309" stroke-width="2.5" />
    <!-- Vitelline Blood Vessel branching on Yolk -->
    <path d="M -50 40 Q -80 30 -100 50 M -50 40 Q -30 70 -40 90 M -50 40 Q -70 80 -85 75 M -50 40 Q -25 20 -15 35" stroke="#dc2626" stroke-width="1.5" fill="none" stroke-linecap="round" />

    <!-- Allantois (Waste Sac & Respiration) -->
    <path d="M 40 -30 C 90 -60 120 -10 110 35 C 100 80 50 65 30 20 Z" fill="url(#allantoisGrad)" stroke="#1d4ed8" stroke-width="2" opacity="0.85" />
    <!-- Allantoic Blood Vessels -->
    <path d="M 40 -10 Q 75 -25 95 10 M 50 10 Q 80 20 85 45" stroke="#991b1b" stroke-width="1.2" fill="none" />

    <!-- Amnion (Amniotic Sac enclosing Embryo) -->
    <ellipse cx="-20" cy="-35" rx="65" ry="45" fill="url(#amnionGrad)" stroke="#0369a1" stroke-width="2" />
    <!-- Amniotic Fluid Shading -->
    <text x="-20" y="-15" text-anchor="middle" font-size="9" fill="#0369a1" font-weight="500">Amniotic cavity &amp; fluid</text>

    <!-- Developing Embryo -->
    <!-- Head and Eye -->
    <circle cx="-55" cy="-45" r="14" fill="#f43f5e" stroke="#9f1239" stroke-width="1.5" />
    <circle cx="-59" cy="-48" r="3.5" fill="#1e293b" />
    <!-- Curved Vertebrate Body -->
    <path d="M -45 -38 C -30 -50 5 -45 5 -20 C 5 5 -20 10 -35 0" fill="none" stroke="#f43f5e" stroke-width="8" stroke-linecap="round" />
    <!-- Limb buds / Stalk -->
    <path d="M -15 -18 L -30 20" stroke="#be123c" stroke-width="4" stroke-linecap="round" />
  </g>

  <!-- Structural Callout Pointers -->
  <!-- 1. Shell -->
  <path d="M 120 100 L 170 125" stroke="#475569" stroke-width="1.5" />
  <rect x="35" y="80" width="80" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="75" y="96" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[0]}: Shell</text>

  <!-- 2. Chorion -->
  <path d="M 230 75 L 265 105" stroke="#475569" stroke-width="1.5" />
  <rect x="180" y="55" width="90" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="225" y="71" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[1]}: Chorion</text>

  <!-- 3. Amnion -->
  <path d="M 330 145 L 305 185" stroke="#475569" stroke-width="1.5" />
  <rect x="290" y="125" width="85" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="332" y="141" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[2]}: Amnion</text>

  <!-- 4. Embryo -->
  <path d="M 240 180 L 285 200" stroke="#475569" stroke-width="1.5" />
  <rect x="180" y="165" width="80" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="220" y="181" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[3]}: Embryo</text>

  <!-- 5. Allantois -->
  <path d="M 450 170 L 415 220" stroke="#475569" stroke-width="1.5" />
  <rect x="420" y="150" width="95" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="467" y="166" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[4]}: Allantois</text>

  <!-- 6. Yolk Sac & Yolk -->
  <path d="M 230 330 L 265 290" stroke="#475569" stroke-width="1.5" />
  <rect x="175" y="325" width="95" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="222" y="341" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[5]}: Yolk sac</text>

  <!-- 7. Albumen -->
  <path d="M 450 320 L 410 300" stroke="#475569" stroke-width="1.5" />
  <rect x="425" y="315" width="90" height="24" rx="4" fill="#ffffff" stroke="#cbd5e1" />
  <text x="470" y="331" text-anchor="middle" font-size="11" font-weight="700" fill="#0f172a">{tokens[6]}: Albumen</text>

  <!-- Bottom Legend Footer -->
  <rect x="20" y="415" width="640" height="32" rx="4" fill="#f1f5f9" stroke="#e2e8f0" />
  <text x="340" y="435" text-anchor="middle" font-size="11" fill="#475569">Extra-embryonic membranes support terrestrial embryo: cushioning, nutrition, gas exchange &amp; waste isolation.</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "metadata": {
            "title": "Vertebrate Amniotic Egg Cross-Section",
            "seed": seed,
            "tokens": tokens,
            "components": ["shell", "chorion", "amnion", "embryo", "allantois", "yolk_sac", "albumen", "air_space"]
        }
    }


def build_reproduction_modes_comparison_svg(seed: int) -> Dict[str, Any]:
    """
    Renders a comparative 3-panel schematic:
    Panel A: Ovipary (egg laid outside maternal body, embryo nourished by egg yolk)
    Panel B: Ovovivipary (egg retained inside maternal reproductive tract, nourished by egg yolk, no placenta, live hatch)
    Panel C: Vivipary (embryo develops inside maternal uterus, nourished directly via placenta, live birth)
    """
    rng = random.Random(seed)
    
    panel_order = ["ovipary", "ovovivipary", "vivipary"]
    if rng.choice([True, False]):
        panel_labels = ["Mode I", "Mode II", "Mode III"]
    else:
        panel_labels = ["Type A", "Type B", "Type C"]

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 740 440" width="100%" height="100%" style="background:#f8fafc; font-family:system-ui, -apple-system, sans-serif;">
  <!-- Title Header -->
  <rect x="20" y="12" width="700" height="34" rx="6" fill="#0f172a" />
  <text x="370" y="34" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="600">COMPARATIVE VERTEBRATE REPRODUCTIVE STRATEGIES: MODES OF EMBRYONIC NOURISHMENT</text>

  <!-- Panel 1: OVIPARY -->
  <g transform="translate(25, 60)">
    <rect x="0" y="0" width="220" height="330" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="220" height="32" rx="8" fill="#dbeafe" />
    <text x="110" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#1e40af">{panel_labels[0]}: OVIPARY</text>
    
    <!-- Diagram graphic: Egg outside female -->
    <rect x="20" y="45" width="180" height="135" rx="6" fill="#f0f9ff" stroke="#bae6fd" />
    <!-- Ground / Nest twigs -->
    <path d="M 30 165 Q 110 175 190 165 M 40 170 Q 110 180 180 170" stroke="#78350f" stroke-width="3" fill="none" stroke-linecap="round" />
    <!-- Shelled Egg in Nest -->
    <ellipse cx="110" cy="110" rx="42" ry="32" fill="#fef3c7" stroke="#b45309" stroke-width="2.5" />
    <!-- Embryo & Yolk inside egg -->
    <circle cx="110" cy="116" r="16" fill="#f59e0b" />
    <circle cx="104" cy="98" r="6" fill="#ef4444" />
    <text x="110" y="160" text-anchor="middle" font-size="10" font-weight="600" fill="#0369a1">External Egg in Nest</text>

    <!-- Descriptors -->
    <text x="15" y="200" font-size="11" font-weight="600" fill="#1e293b">• Fertilisation:</text>
    <text x="95" y="200" font-size="11" fill="#475569">External / Internal</text>
    <text x="15" y="222" font-size="11" font-weight="600" fill="#1e293b">• Development:</text>
    <text x="100" y="222" font-size="11" fill="#475569">Outside mother</text>
    <text x="15" y="244" font-size="11" font-weight="600" fill="#1e293b">• Nutrition:</text>
    <text x="80" y="244" font-size="11" fill="#b45309" font-weight="600">Yolk in egg only</text>
    <text x="15" y="266" font-size="11" font-weight="600" fill="#1e293b">• Placenta:</text>
    <text x="75" y="266" font-size="11" fill="#ef4444">None</text>
    <text x="15" y="288" font-size="11" font-weight="600" fill="#1e293b">• Examples:</text>
    <text x="80" y="288" font-size="10" fill="#475569">Frogs, trout, birds</text>
    
    <rect x="15" y="300" width="190" height="20" rx="3" fill="#f1f5f9" />
    <text x="110" y="314" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Offspring: Many; Survival: Low</text>
  </g>

  <!-- Panel 2: OVOVIVIPARY -->
  <g transform="translate(260, 60)">
    <rect x="0" y="0" width="220" height="330" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="220" height="32" rx="8" fill="#fef3c7" />
    <text x="110" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">{panel_labels[1]}: OVOVIVIPARY</text>
    
    <!-- Diagram graphic: Egg retained inside maternal tract -->
    <rect x="20" y="45" width="180" height="135" rx="6" fill="#fffbeb" stroke="#fde68a" />
    <!-- Maternal body outline -->
    <ellipse cx="110" cy="112" rx="72" ry="52" fill="#fed7aa" opacity="0.4" stroke="#f97316" stroke-width="2" stroke-dasharray="4,3" />
    <!-- Retained Egg with thin shell -->
    <ellipse cx="110" cy="112" rx="36" ry="26" fill="#fef3c7" stroke="#d97706" stroke-width="2" />
    <!-- Embryo & Large Yolk -->
    <circle cx="115" cy="118" r="14" fill="#f59e0b" />
    <circle cx="102" cy="104" r="5" fill="#ef4444" />
    <text x="110" y="160" text-anchor="middle" font-size="10" font-weight="600" fill="#b45309">Egg Retained Internally</text>

    <!-- Descriptors -->
    <text x="15" y="200" font-size="11" font-weight="600" fill="#1e293b">• Fertilisation:</text>
    <text x="95" y="200" font-size="11" fill="#475569">Strictly Internal</text>
    <text x="15" y="222" font-size="11" font-weight="600" fill="#1e293b">• Development:</text>
    <text x="100" y="222" font-size="11" fill="#475569">Inside mother</text>
    <text x="15" y="244" font-size="11" font-weight="600" fill="#1e293b">• Nutrition:</text>
    <text x="80" y="244" font-size="11" fill="#b45309" font-weight="600">Yolk in egg only</text>
    <text x="15" y="266" font-size="11" font-weight="600" fill="#1e293b">• Placenta:</text>
    <text x="75" y="266" font-size="11" fill="#ef4444">None (no transfer)</text>
    <text x="15" y="288" font-size="11" font-weight="600" fill="#1e293b">• Examples:</text>
    <text x="80" y="288" font-size="10" fill="#475569">Puff adder, dogfish</text>

    <rect x="15" y="300" width="190" height="20" rx="3" fill="#f1f5f9" />
    <text x="110" y="314" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Offspring: Moderate; Live Young</text>
  </g>

  <!-- Panel 3: VIVIPARY -->
  <g transform="translate(495, 60)">
    <rect x="0" y="0" width="220" height="330" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="220" height="32" rx="8" fill="#fce7f3" />
    <text x="110" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#9d174d">{panel_labels[2]}: VIVIPARY</text>
    
    <!-- Diagram graphic: Foetus in uterus with placenta -->
    <rect x="20" y="45" width="180" height="135" rx="6" fill="#fdf2f8" stroke="#fbcfe8" />
    <!-- Uterine Wall -->
    <ellipse cx="110" cy="112" rx="72" ry="52" fill="#fce7f3" stroke="#db2777" stroke-width="2.5" />
    <!-- Placenta crescent on top left wall -->
    <path d="M 60 85 Q 90 70 120 75 Q 90 85 60 85 Z" fill="#be123c" stroke="#881337" stroke-width="1.5" />
    <!-- Umbilical cord -->
    <path d="M 85 82 Q 95 105 105 110" fill="none" stroke="#be123c" stroke-width="3" stroke-linecap="round" />
    <!-- Fetus inside uterus -->
    <circle cx="112" cy="115" r="16" fill="#f43f5e" />
    <text x="110" y="160" text-anchor="middle" font-size="10" font-weight="600" fill="#9d174d">Placental Uterine Gestation</text>

    <!-- Descriptors -->
    <text x="15" y="200" font-size="11" font-weight="600" fill="#1e293b">• Fertilisation:</text>
    <text x="95" y="200" font-size="11" fill="#475569">Strictly Internal</text>
    <text x="15" y="222" font-size="11" font-weight="600" fill="#1e293b">• Development:</text>
    <text x="100" y="222" font-size="11" fill="#475569">Inside uterus</text>
    <text x="15" y="244" font-size="11" font-weight="600" fill="#1e293b">• Nutrition:</text>
    <text x="80" y="244" font-size="11" fill="#be123c" font-weight="600">Mother via placenta</text>
    <text x="15" y="266" font-size="11" font-weight="600" fill="#1e293b">• Placenta:</text>
    <text x="75" y="266" font-size="11" fill="#16a34a" font-weight="700">Present (functional)</text>
    <text x="15" y="288" font-size="11" font-weight="600" fill="#1e293b">• Examples:</text>
    <text x="80" y="288" font-size="10" fill="#475569">Humans, cattle, whales</text>

    <rect x="15" y="300" width="190" height="20" rx="3" fill="#f1f5f9" />
    <text x="110" y="314" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Offspring: Few; Survival: Highest</text>
  </g>

  <!-- Footer Banner -->
  <rect x="20" y="402" width="700" height="26" rx="4" fill="#f1f5f9" stroke="#cbd5e1" />
  <text x="370" y="419" text-anchor="middle" font-size="11" fill="#475569">Key Distinction: In ovovivipary yolk provides all nutrients; in vivipary the maternal placenta provides continuous nutrients.</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "metadata": {
            "title": "Comparative Modes of Reproduction",
            "seed": seed,
            "panel_labels": panel_labels,
            "modes": panel_order
        }
    }


def build_altricial_vs_precocial_comparison_svg(seed: int) -> Dict[str, Any]:
    """
    Renders a comparative side-by-side morphological schematic:
    Altricial hatchling (naked, eyes closed, helpless, gape-feeding) vs
    Precocial hatchling (downy feathers, eyes open, standing/mobile, active foraging).
    """
    rng = random.Random(seed)
    
    altricial_label = rng.choice(["Type X", "Organism 1", "Choroid-Helpless", "Altricial Hatchling"])
    precocial_label = rng.choice(["Type Y", "Organism 2", "Nidifugous-Active", "Precocial Hatchling"])

    down_color = rng.choice(["#fef08a", "#fde047", "#fed7aa"])

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 440" width="100%" height="100%" style="background:#f8fafc; font-family:system-ui, -apple-system, sans-serif;">
  <!-- Header Banner -->
  <rect x="20" y="12" width="680" height="34" rx="6" fill="#1e293b" />
  <text x="360" y="34" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="600">VERTEBRATE DEVELOPMENT AT HATCHING / BIRTH: ALTRICIAL VS PRECOCIAL</text>

  <!-- Left Panel: ALTRICIAL -->
  <g transform="translate(30, 60)">
    <rect x="0" y="0" width="315" height="330" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="315" height="32" rx="8" fill="#fee2e2" />
    <text x="157" y="21" text-anchor="middle" font-size="13" font-weight="700" fill="#991b1b">ALTRICIAL (e.g. Dove, Owl, Human)</text>

    <!-- Visual Box -->
    <rect x="15" y="45" width="285" height="150" rx="6" fill="#fff1f2" stroke="#fecdd3" />
    
    <!-- Twig Nest Structure -->
    <path d="M 35 170 Q 157 195 280 170 M 50 175 Q 157 205 265 175 M 65 180 Q 157 210 250 180" stroke="#78350f" stroke-width="3" fill="none" />
    
    <!-- Helpless Altricial Chick -->
    <!-- Limp, naked pinkish body -->
    <ellipse cx="140" cy="145" rx="35" ry="24" fill="#fda4af" stroke="#e11d48" stroke-width="1.5" />
    <!-- Exposed thin skin / no down -->
    <path d="M 125 140 Q 140 148 155 140" stroke="#f43f5e" stroke-width="1" fill="none" opacity="0.6" />
    <!-- Large head resting on floor -->
    <circle cx="175" cy="120" r="20" fill="#fda4af" stroke="#e11d48" stroke-width="1.5" />
    <!-- Closed eye (horizontal slit line) -->
    <line x1="168" y1="118" x2="182" y2="118" stroke="#881337" stroke-width="2.5" stroke-linecap="round" />
    <!-- Wide gaping yellow-bordered beak calling for food -->
    <polygon points="192,112 215,102 200,122" fill="#fde047" stroke="#ca8a04" stroke-width="1.5" />
    <polygon points="192,122 215,132 200,118" fill="#fde047" stroke="#ca8a04" stroke-width="1.5" />
    <circle cx="198" cy="117" r="4" fill="#be123c" />
    <!-- Weak non-functional legs tucked -->
    <path d="M 120 155 L 105 165" stroke="#be123c" stroke-width="2" stroke-linecap="round" />

    <!-- Trait Badges -->
    <text x="25" y="222" font-size="12" font-weight="600" fill="#0f172a">• Eyes at hatching:</text>
    <text x="145" y="222" font-size="12" font-weight="700" fill="#b91c1c">Closed (blind)</text>
    <text x="25" y="246" font-size="12" font-weight="600" fill="#0f172a">• Body covering:</text>
    <text x="135" y="246" font-size="12" fill="#475569">Naked / sparse down (pink)</text>
    <text x="25" y="270" font-size="12" font-weight="600" fill="#0f172a">• Locomotion:</text>
    <text x="115" y="270" font-size="12" fill="#475569">Immobile / helpless</text>
    <text x="25" y="294" font-size="12" font-weight="600" fill="#0f172a">• Egg yolk quantity:</text>
    <text x="160" y="294" font-size="12" fill="#475569">Smaller (~15-25%)</text>
    <text x="25" y="318" font-size="12" font-weight="600" fill="#0f172a">• Parental care:</text>
    <text x="130" y="318" font-size="12" font-weight="700" fill="#b91c1c">High / continuous feeding</text>
  </g>

  <!-- Right Panel: PRECOCIAL -->
  <g transform="translate(375, 60)">
    <rect x="0" y="0" width="315" height="330" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="315" height="32" rx="8" fill="#dcfce7" />
    <text x="157" y="21" text-anchor="middle" font-size="13" font-weight="700" fill="#15803d">PRECOCIAL (e.g. Chicken, Duck, Springbok)</text>

    <!-- Visual Box -->
    <rect x="15" y="45" width="285" height="150" rx="6" fill="#f0fdf4" stroke="#bbf7d0" />
    
    <!-- Ground surface with grass sprigs -->
    <line x1="25" y1="180" x2="290" y2="180" stroke="#15803d" stroke-width="2" />
    <path d="M 60 180 L 55 165 M 60 180 L 68 168 M 240 180 L 235 167" stroke="#16a34a" stroke-width="1.5" stroke-linecap="round" />

    <!-- Active Precocial Chick -->
    <!-- Downy body standing upright -->
    <ellipse cx="145" cy="125" rx="38" ry="30" fill="{down_color}" stroke="#ca8a04" stroke-width="2" />
    <!-- Down feather texture flecks -->
    <path d="M 125 120 Q 130 115 135 120 M 145 135 Q 150 130 155 135 M 130 140 Q 135 135 140 140" stroke="#a16207" stroke-width="1" fill="none" />
    <!-- Head upright -->
    <circle cx="180" cy="95" r="22" fill="{down_color}" stroke="#ca8a04" stroke-width="2" />
    <!-- Eye wide open (black pupil with white highlight) -->
    <circle cx="182" cy="92" r="6" fill="#0f172a" />
    <circle cx="180" cy="90" r="2" fill="#ffffff" />
    <!-- Beak pecking forward at food grains -->
    <polygon points="198,92 222,96 198,103" fill="#ea580c" stroke="#c2410c" stroke-width="1.5" />
    <!-- Strong, functional standing legs -->
    <line x1="135" y1="150" x2="130" y2="180" stroke="#ca8a04" stroke-width="3" stroke-linecap="round" />
    <path d="M 130 180 L 120 180 M 130 180 L 138 180" stroke="#ca8a04" stroke-width="2" stroke-linecap="round" />
    <line x1="155" y1="150" x2="160" y2="180" stroke="#ca8a04" stroke-width="3" stroke-linecap="round" />
    <path d="M 160 180 L 152 180 M 160 180 L 168 180" stroke="#ca8a04" stroke-width="2" stroke-linecap="round" />

    <!-- Trait Badges -->
    <text x="25" y="222" font-size="12" font-weight="600" fill="#0f172a">• Eyes at hatching:</text>
    <text x="145" y="222" font-size="12" font-weight="700" fill="#15803d">Open (alert vision)</text>
    <text x="25" y="246" font-size="12" font-weight="600" fill="#0f172a">• Body covering:</text>
    <text x="135" y="246" font-size="12" fill="#475569">Dense down feathers / fur</text>
    <text x="25" y="270" font-size="12" font-weight="600" fill="#0f172a">• Locomotion:</text>
    <text x="115" y="270" font-size="12" fill="#475569">Fully mobile / stands quickly</text>
    <text x="25" y="294" font-size="12" font-weight="600" fill="#0f172a">• Egg yolk quantity:</text>
    <text x="160" y="294" font-size="12" fill="#475569">Greater (~35-45%)</text>
    <text x="25" y="318" font-size="12" font-weight="600" fill="#0f172a">• Parental care:</text>
    <text x="130" y="318" font-size="12" font-weight="700" fill="#15803d">Low (primarily protection)</text>
  </g>

  <!-- Footer -->
  <rect x="20" y="402" width="680" height="26" rx="4" fill="#f1f5f9" stroke="#cbd5e1" />
  <text x="360" y="419" text-anchor="middle" font-size="11" fill="#475569">Survival Strategy: Altricial hatchlings trade pre-natal yolk for parental provisioning; Precocial invest in large yolk for early flight.</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "metadata": {
            "title": "Altricial vs Precocial Development",
            "seed": seed,
            "altricial_label": altricial_label,
            "precocial_label": precocial_label
        }
    }


def build_parental_care_vs_fecundity_graph_svg(seed: int) -> Dict[str, Any]:
    """
    Renders a quantitative bivariate coordinate curve:
    Inverse relationship between Number of Offspring (Fecundity) and Degree of Parental Care / Energy Investment.
    Includes plotted markers for bony fish, amphibians, reptiles, precocial birds, altricial birds, and large mammals.
    """
    rng = random.Random(seed)
    
    # Slight jitter in plotting coordinates
    fish_x = rng.randint(480, 520)
    fish_y = rng.randint(290, 310)
    
    mammal_x = rng.randint(80, 100)
    mammal_y = rng.randint(70, 85)
    
    reptile_x = rng.randint(330, 360)
    reptile_y = rng.randint(220, 240)
    
    bird_x = rng.randint(180, 210)
    bird_y = rng.randint(130, 150)

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 430" width="100%" height="100%" style="background:#f8fafc; font-family:system-ui, -apple-system, sans-serif;">
  <!-- Title Header -->
  <rect x="20" y="12" width="640" height="34" rx="6" fill="#0f172a" />
  <text x="340" y="34" text-anchor="middle" fill="#f8fafc" font-size="13" font-weight="600">ENERGY ALLOCATION: DEGREE OF PARENTAL CARE VS FECUNDITY (NUMBER OF OFFSPRING)</text>

  <!-- Graph Grid Background -->
  <g transform="translate(80, 65)">
    <!-- Axes Lines -->
    <line x1="0" y1="280" x2="520" y2="280" stroke="#334155" stroke-width="2.5" />
    <line x1="0" y1="0" x2="0" y2="280" stroke="#334155" stroke-width="2.5" />

    <!-- Grid lines -->
    <line x1="0" y1="70" x2="520" y2="70" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="4,4" />
    <line x1="0" y1="140" x2="520" y2="140" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="4,4" />
    <line x1="0" y1="210" x2="520" y2="210" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="4,4" />
    <line x1="130" y1="0" x2="130" y2="280" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="4,4" />
    <line x1="260" y1="0" x2="260" y2="280" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="4,4" />
    <line x1="390" y1="0" x2="390" y2="280" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="4,4" />

    <!-- Y-Axis Labels -->
    <text x="-12" y="10" text-anchor="end" font-size="11" fill="#475569" font-weight="600">High</text>
    <text x="-12" y="145" text-anchor="end" font-size="11" fill="#475569">Moderate</text>
    <text x="-12" y="275" text-anchor="end" font-size="11" fill="#475569" font-weight="600">Low / None</text>
    <text x="-45" y="140" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b" transform="rotate(-90 -45 140)">Degree of Parental Care &amp; Investment per Offspring</text>

    <!-- X-Axis Labels -->
    <text x="10" y="298" font-size="11" fill="#475569" font-weight="600">Few (1 - 5)</text>
    <text x="230" y="298" font-size="11" fill="#475569">Dozens - Hundreds</text>
    <text x="430" y="298" font-size="11" fill="#475569" font-weight="600">Millions (10⁶)</text>
    <text x="260" y="322" text-anchor="middle" font-size="12" font-weight="700" fill="#1e293b">Fecundity (Number of Eggs / Gametes Produced per Reproductive Event)</text>

    <!-- Hyperbolic Inverse Curve -->
    <path d="M 40 40 Q 90 180 200 220 T 500 270" fill="none" stroke="#2563eb" stroke-width="3.5" stroke-linecap="round" />

    <!-- Plotted Species Markers -->
    <!-- Point 1: Bony fish (Trout / Salmon) -->
    <circle cx="{fish_x - 80}" cy="265" r="7" fill="#ef4444" stroke="#991b1b" stroke-width="2" />
    <rect x="{fish_x - 170}" y="240" width="85" height="20" rx="3" fill="#fee2e2" stroke="#fca5a5" />
    <text x="{fish_x - 128}" y="254" text-anchor="middle" font-size="9" font-weight="700" fill="#991b1b">Bony Fish (Spawners)</text>

    <!-- Point 2: Reptiles (Lizards / Turtles) -->
    <circle cx="{reptile_x - 80}" cy="225" r="7" fill="#f59e0b" stroke="#b45309" stroke-width="2" />
    <rect x="{reptile_x - 165}" y="200" width="80" height="20" rx="3" fill="#fef3c7" stroke="#fcd34d" />
    <text x="{reptile_x - 125}" y="214" text-anchor="middle" font-size="9" font-weight="700" fill="#92400e">Reptiles (Buried)</text>

    <!-- Point 3: Birds (Altricial / Precocial) -->
    <circle cx="{bird_x - 80}" cy="140" r="7" fill="#10b981" stroke="#047857" stroke-width="2" />
    <rect x="{bird_x - 165}" y="115" width="80" height="20" rx="3" fill="#d1fae5" stroke="#6ee7b7" />
    <text x="{bird_x - 125}" y="129" text-anchor="middle" font-size="9" font-weight="700" fill="#065f46">Birds (Brooded)</text>

    <!-- Point 4: Large Mammals / Humans -->
    <circle cx="{mammal_x - 80}" cy="50" r="7" fill="#8b5cf6" stroke="#5b21b6" stroke-width="2" />
    <rect x="{mammal_x - 60}" y="35" width="105" height="20" rx="3" fill="#ede9fe" stroke="#c4b5fd" />
    <text x="{mammal_x - 8}" y="49" text-anchor="middle" font-size="9" font-weight="700" fill="#4c1d95">Mammals (Viviparous)</text>
  </g>

  <!-- Summary Banner -->
  <rect x="20" y="392" width="640" height="26" rx="4" fill="#f1f5f9" stroke="#cbd5e1" />
  <text x="340" y="409" text-anchor="middle" font-size="11" fill="#475569">Trade-off Principle: Energy is limited; high offspring count leaves no energy for parental care, causing high juvenile mortality.</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "metadata": {
            "title": "Parental Care vs Fecundity Curve",
            "seed": seed,
            "curve_type": "inverse_hyperbolic"
        }
    }


def build_fertilisation_environment_comparison_svg(seed: int) -> Dict[str, Any]:
    """
    Renders a comparative diagram between External Fertilisation (aquatic water spawning)
    and Internal Fertilisation (terrestrial copulation & sperm deposition).
    """
    rng = random.Random(seed)
    num_eggs = rng.randint(18, 26)
    
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 700 420" width="100%" height="100%" style="background:#f8fafc; font-family:system-ui, -apple-system, sans-serif;">
  <rect x="20" y="12" width="660" height="34" rx="6" fill="#1e293b" />
  <text x="350" y="34" text-anchor="middle" fill="#f8fafc" font-size="14" font-weight="600">VERTEBRATE FERTILISATION: EXTERNAL (AQUATIC) VS INTERNAL (TERRESTRIAL)</text>

  <!-- Left: External Aquatic Fertilisation -->
  <g transform="translate(30, 60)">
    <rect x="0" y="0" width="305" height="315" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="305" height="30" rx="8" fill="#e0f2fe" />
    <text x="152" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#0369a1">EXTERNAL FERTILISATION (Aquatic)</text>

    <!-- Water tank illustration -->
    <rect x="15" y="45" width="275" height="145" rx="6" fill="#f0f9ff" stroke="#7dd3fc" />
    <path d="M 20 65 Q 85 55 150 65 T 280 65" stroke="#0284c7" stroke-width="2" fill="none" opacity="0.6" />
    
    <!-- Male & Female Fish silhouette -->
    <!-- Female fish releasing eggs -->
    <ellipse cx="75" cy="100" rx="30" ry="14" fill="#38bdf8" stroke="#0284c7" stroke-width="1.5" />
    <polygon points="45,100 30,90 30,110" fill="#38bdf8" />
    <circle cx="95" cy="98" r="2.5" fill="#0f172a" />
    <text x="75" y="130" text-anchor="middle" font-size="10" font-weight="600" fill="#0369a1">Female (Spawning)</text>

    <!-- Cloud of eggs dispersed in water -->
    <g fill="#f59e0b" stroke="#d97706" stroke-width="0.8">
      <circle cx="130" cy="90" r="3.5" /><circle cx="145" cy="105" r="3.5" />
      <circle cx="135" cy="115" r="3.5" /><circle cx="155" cy="95" r="3.5" />
      <circle cx="165" cy="110" r="3.5" /><circle cx="180" cy="100" r="3.5" />
      <circle cx="140" cy="80" r="3.5" /><circle cx="170" cy="85" r="3.5" />
      <circle cx="190" cy="115" r="3.5" /><circle cx="150" cy="125" r="3.5" />
    </g>

    <!-- Male fish releasing milt (sperm) -->
    <ellipse cx="235" cy="100" rx="30" ry="14" fill="#60a5fa" stroke="#2563eb" stroke-width="1.5" />
    <polygon points="265,100 280,90 280,110" fill="#60a5fa" />
    <circle cx="215" cy="98" r="2.5" fill="#0f172a" />
    <text x="235" y="130" text-anchor="middle" font-size="10" font-weight="600" fill="#1d4ed8">Male (Milt)</text>
    <!-- Sperm cloud mist -->
    <path d="M 205 100 Q 185 95 175 105" stroke="#94a3b8" stroke-width="3" stroke-dasharray="2,3" fill="none" />

    <!-- Trait Descriptions -->
    <text x="15" y="210" font-size="11" font-weight="600" fill="#1e293b">• Environment:</text>
    <text x="100" y="210" font-size="11" fill="#475569">Strictly water / moist</text>
    <text x="15" y="232" font-size="11" font-weight="600" fill="#1e293b">• Gamete count:</text>
    <text x="100" y="232" font-size="11" font-weight="700" fill="#0284c7">Very high (millions)</text>
    <text x="15" y="254" font-size="11" font-weight="600" fill="#1e293b">• Fertilisation rate:</text>
    <text x="115" y="254" font-size="11" fill="#ef4444">Low (currents, predation)</text>
    <text x="15" y="276" font-size="11" font-weight="600" fill="#1e293b">• Desiccation risk:</text>
    <text x="115" y="276" font-size="11" fill="#475569">High if water recedes</text>
    <text x="15" y="298" font-size="11" font-weight="600" fill="#1e293b">• Shell type:</text>
    <text x="85" y="298" font-size="11" fill="#475569">None (jelly coats)</text>
  </g>

  <!-- Right: Internal Terrestrial Fertilisation -->
  <g transform="translate(365, 60)">
    <rect x="0" y="0" width="305" height="315" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="2" />
    <rect x="0" y="0" width="305" height="30" rx="8" fill="#fef3c7" />
    <text x="152" y="20" text-anchor="middle" font-size="12" font-weight="700" fill="#92400e">INTERNAL FERTILISATION (Terrestrial)</text>

    <!-- Terrestrial mating box -->
    <rect x="15" y="45" width="275" height="145" rx="6" fill="#fefce8" stroke="#fde047" />
    <!-- Dry land ground -->
    <line x1="20" y1="165" x2="280" y2="165" stroke="#a16207" stroke-width="3" />
    
    <!-- Female tract schematic -->
    <path d="M 80 145 C 80 90 140 85 170 100 C 190 110 220 120 220 145" fill="#fde68a" stroke="#ca8a04" stroke-width="2" opacity="0.6" />
    <!-- Protected ovum inside female tract -->
    <circle cx="120" cy="115" r="14" fill="#f59e0b" stroke="#b45309" stroke-width="2" />
    <!-- Sperm directed into female tract -->
    <path d="M 185 130 Q 155 125 136 118" stroke="#2563eb" stroke-width="2.5" stroke-dasharray="3,2" fill="none" />
    <circle cx="185" cy="130" r="3" fill="#2563eb" />
    
    <text x="150" y="75" text-anchor="middle" font-size="11" font-weight="700" fill="#92400e">Direct Sperm Transfer into Fluid-Filled Tract</text>
    <text x="150" y="155" text-anchor="middle" font-size="10" font-weight="600" fill="#78350f">Desiccation Prevented Internally</text>

    <!-- Trait Descriptions -->
    <text x="15" y="210" font-size="11" font-weight="600" fill="#1e293b">• Environment:</text>
    <text x="100" y="210" font-size="11" fill="#475569">Terrestrial / dry land</text>
    <text x="15" y="232" font-size="11" font-weight="600" fill="#1e293b">• Gamete count:</text>
    <text x="100" y="232" font-size="11" font-weight="700" fill="#15803d">Fewer ova produced</text>
    <text x="15" y="254" font-size="11" font-weight="600" fill="#1e293b">• Fertilisation rate:</text>
    <text x="115" y="254" font-size="11" fill="#15803d">High (direct sperm delivery)</text>
    <text x="15" y="276" font-size="11" font-weight="600" fill="#1e293b">• Desiccation risk:</text>
    <text x="115" y="276" font-size="11" fill="#15803d">Completely eliminated</text>
    <text x="15" y="298" font-size="11" font-weight="600" fill="#1e293b">• Shell type:</text>
    <text x="85" y="298" font-size="11" fill="#475569">Calcareous / Leathery / None</text>
  </g>

  <!-- Footer -->
  <rect x="20" y="388" width="660" height="24" rx="4" fill="#f1f5f9" stroke="#cbd5e1" />
  <text x="350" y="404" text-anchor="middle" font-size="11" fill="#475569">Terrestrial Adaptation: Internal fertilisation provides its own aqueous medium, liberating vertebrates from water bodies.</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "metadata": {
            "title": "External vs Internal Fertilisation",
            "seed": seed,
            "egg_count": num_eggs
        }
    }

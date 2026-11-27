"""
Common utilities and vector SVG diagram builders for Grade 12 Life Sciences:
Topic: 'Human evolution' (Term 3).

Provides 5 publication-grade seed-varying inline SVG diagrams:
  1. build_skull_comparison_svg: Lateral crania comparison (Human vs Ape: foramen magnum, brow ridge, prognathism, vault, chin)
  2. build_pelvic_girdle_comparison_svg: Pelvic morphology (Bipedal bowl-shaped vs Quadrupedal elongated ilium)
  3. build_phylogenetic_tree_svg: Hominin evolutionary tree with chronometric timeline (7 Ma to Present)
  4. build_tool_culture_progression_svg: Stone tool culture sequence (Oldowan -> Acheulean -> Mousterian -> Microlith)
  5. build_out_of_africa_migration_svg: Global migration routes from African origin with divergence timeline
"""
from __future__ import annotations

import random
from typing import Any, Dict


def build_skull_comparison_svg(seed: int) -> Dict[str, Any]:
    """Generates an SVG comparing lateral cranial morphology between a modern human and an African ape."""
    rng = random.Random(seed)
    highlight_feature = rng.choice(["foramen_magnum", "facial_prognathism", "cranial_vault", "brow_ridge"])
    accent_color = rng.choice(["#38BDF8", "#F59E0B", "#10B981", "#EC4899"])

    fm_stroke = accent_color if highlight_feature == "foramen_magnum" else "#94A3B8"
    prog_stroke = accent_color if highlight_feature == "facial_prognathism" else "#94A3B8"
    vault_stroke = accent_color if highlight_feature == "cranial_vault" else "#94A3B8"
    brow_stroke = accent_color if highlight_feature == "brow_ridge" else "#94A3B8"

    svg = f"""<svg viewBox="0 0 660 380" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <defs>
    <linearGradient id="bg_grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>

  <!-- Background -->
  <rect width="660" height="380" rx="12" fill="url(#bg_grad)"/>

  <!-- Title & Legend -->
  <text x="330" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle" letter-spacing="0.5">
    COMPARATIVE CRANIAL MORPHOLOGY: AFRICAN APE VS MODERN HUMAN
  </text>
  <rect x="220" y="38" width="220" height="18" rx="4" fill="#334155" opacity="0.8"/>
  <text x="330" y="51" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#E2E8F0" text-anchor="middle">
    Key Diagnostic Feature: {highlight_feature.replace('_', ' ').upper()}
  </text>

  <!-- LEFT PANEL: African Ape (Chimpanzee) Skull -->
  <g id="ape_skull">
    <rect x="25" y="65" width="290" height="295" rx="8" fill="#1E293B" stroke="#334155" stroke-width="1.5"/>
    <text x="170" y="88" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#CBD5E1" text-anchor="middle">
      African Ape (Chimpanzee)
    </text>

    <!-- Braincase Vault Outline (Low, Flat, ~400 cm³) -->
    <path d="M 70,200 C 65,150 90,120 160,120 C 210,120 230,140 235,170" fill="none" stroke="{vault_stroke}" stroke-width="2.5"/>
    <!-- Massive Supraorbital Torus (Brow Ridge) -->
    <path d="M 235,170 Q 255,165 260,178 Q 255,188 245,188" fill="none" stroke="{brow_stroke}" stroke-width="3.5"/>
    <!-- Sloping Facial Snout (Marked Prognathism) -->
    <path d="M 245,188 L 285,245 L 255,270 L 220,265" fill="none" stroke="{prog_stroke}" stroke-width="2.5"/>
    <!-- Basicranium & Posterior Foramen Magnum -->
    <path d="M 220,265 L 140,260 L 70,200" fill="none" stroke="#64748B" stroke-width="2"/>

    <!-- Large Interlocking Canine Tooth & Diastema -->
    <polygon points="275,245 285,245 280,262" fill="#E2E8F0" stroke="#94A3B8" stroke-width="1"/>
    <text x="278" y="278" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">Canine + Diastema</text>

    <!-- Foramen Magnum (Posterior, backward angled) -->
    <circle cx="105" cy="245" r="9" fill="#EF4444" opacity="0.8" stroke="#FCA5A5" stroke-width="1.5"/>
    <line x1="105" y1="245" x2="80" y2="280" stroke="{fm_stroke}" stroke-width="2" marker-end="url(#arrow)"/>
    <text x="75" y="295" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#F87171" text-anchor="middle">
      Posterior Foramen Magnum
    </text>

    <!-- Morphological Attributes List -->
    <text x="40" y="325" font-family="system-ui, sans-serif" font-size="9.5" fill="#94A3B8">
      • Cranial capacity: 400–500 cm³
    </text>
    <text x="40" y="342" font-family="system-ui, sans-serif" font-size="9.5" fill="#94A3B8">
      • Marked prognathism (sloping face, no chin)
    </text>
  </g>

  <!-- RIGHT PANEL: Modern Human (Homo sapiens) Skull -->
  <g id="human_skull">
    <rect x="345" y="65" width="290" height="295" rx="8" fill="#1E293B" stroke="#334155" stroke-width="1.5"/>
    <text x="490" y="88" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#38BDF8" text-anchor="middle">
      Modern Human (Homo sapiens)
    </text>

    <!-- High Domed Cranial Vault (~1400 cm³) -->
    <path d="M 390,210 C 375,130 430,95 515,95 C 570,95 600,125 595,170" fill="none" stroke="{vault_stroke}" stroke-width="2.5"/>
    <!-- Smooth Forehead, Reduced Brow Ridge -->
    <path d="M 595,170 Q 598,180 590,188" fill="none" stroke="{brow_stroke}" stroke-width="2"/>
    <!-- Flat Vertical Face (Orthognathism) with Chin -->
    <path d="M 590,188 L 585,245 L 592,260 L 575,268 L 535,265" fill="none" stroke="{prog_stroke}" stroke-width="2.5"/>
    <!-- Basicranium & Central/Anterior Foramen Magnum -->
    <path d="M 535,265 L 470,265 L 390,210" fill="none" stroke="#64748B" stroke-width="2"/>

    <!-- Small Level Incisors/Canines (Zero Diastema) -->
    <rect x="580" y="245" width="6" height="8" rx="1" fill="#E2E8F0" stroke="#94A3B8"/>
    <text x="582" y="282" font-family="system-ui, sans-serif" font-size="9" fill="#38BDF8" text-anchor="middle">No Diastema / Chin (+)</text>

    <!-- Foramen Magnum (Central / Anterior, vertical balance) -->
    <circle cx="485" cy="265" r="9" fill="#10B981" opacity="0.8" stroke="#6EE7B7" stroke-width="1.5"/>
    <line x1="485" y1="265" x2="485" y2="305" stroke="{fm_stroke}" stroke-width="2"/>
    <text x="485" y="320" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#34D399" text-anchor="middle">
      Anterior / Central Foramen Magnum
    </text>

    <!-- Morphological Attributes List -->
    <text x="360" y="338" font-family="system-ui, sans-serif" font-size="9.5" fill="#94A3B8">
      • Cranial capacity: 1300–1450 cm³
    </text>
    <text x="360" y="353" font-family="system-ui, sans-serif" font-size="9.5" fill="#94A3B8">
      • Orthognathic vertical face, distinct chin
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "highlight_feature": highlight_feature
    }


def build_pelvic_girdle_comparison_svg(seed: int) -> Dict[str, Any]:
    """Generates an SVG comparing pelvic girdle architecture for bipedalism vs quadrupedalism."""
    rng = random.Random(seed)
    accent = rng.choice(["#38BDF8", "#A78BFA", "#34D399"])
    angle_offset = rng.randint(-3, 3)

    svg = f"""<svg viewBox="0 0 660 360" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <defs>
    <linearGradient id="p_grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="660" height="360" rx="12" fill="url(#p_grad)"/>

  <text x="330" y="30" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    PELVIC GIRDLE MORPHOLOGY: QUADRUPEDAL APE VS BIPEDAL HUMAN
  </text>

  <!-- Left: Quadrupedal Pelvis (Chimpanzee) -->
  <g id="ape_pelvis">
    <rect x="35" y="55" width="280" height="280" rx="8" fill="#1E293B" stroke="#334155" stroke-width="1.5"/>
    <text x="175" y="80" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="#CBD5E1" text-anchor="middle">
      African Ape (Quadrupedal)
    </text>

    <!-- Elongated, narrow ilium blades -->
    <path d="M 120,110 C 110,130 115,200 135,240 L 155,270 L 175,250 L 195,270 L 215,240 C 235,200 240,130 230,110 C 200,105 180,115 175,120 C 170,115 150,105 120,110 Z"
          fill="#334155" stroke="#94A3B8" stroke-width="2"/>
    <!-- Sacrum in center -->
    <polygon points="165,115 185,115 180,185 170,185" fill="#475569" stroke="#64748B"/>

    <!-- Callouts -->
    <text x="175" y="295" font-family="system-ui, sans-serif" font-size="10.5" font-weight="600" fill="#F87171" text-anchor="middle">
      Long, Narrow &amp; Flat Ilium Blade
    </text>
    <text x="175" y="315" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
      Center of gravity positioned forward of hips
    </text>
  </g>

  <!-- Right: Bipedal Pelvis (Human) -->
  <g id="human_pelvis" transform="rotate({angle_offset}, 485, 195)">
    <rect x="345" y="55" width="280" height="280" rx="8" fill="#1E293B" stroke="#334155" stroke-width="1.5"/>
    <text x="485" y="80" font-family="system-ui, sans-serif" font-size="13" font-weight="700" fill="{accent}" text-anchor="middle">
      Modern Human (Bipedal)
    </text>

    <!-- Broad, short, bowl-shaped ilium flared outwards -->
    <path d="M 400,140 C 390,165 410,215 440,245 L 465,260 L 485,245 L 505,260 L 530,245 C 560,215 580,165 570,140 C 530,135 500,155 485,155 C 470,155 440,135 400,140 Z"
          fill="#1E3A5F" stroke="{accent}" stroke-width="2.5"/>
    <!-- Broad Sacrum -->
    <polygon points="465,145 505,145 495,195 475,195" fill="#2563EB" opacity="0.6" stroke="{accent}"/>

    <!-- Callouts -->
    <text x="485" y="295" font-family="system-ui, sans-serif" font-size="10.5" font-weight="600" fill="{accent}" text-anchor="middle">
      Broad, Short, Bowl-Shaped Basin
    </text>
    <text x="485" y="315" font-family="system-ui, sans-serif" font-size="9" fill="#CBD5E1" text-anchor="middle">
      Supports viscera &amp; stabilizes abductor gluteal muscles
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "pelvis_type": "bipedal_vs_quadrupedal"
    }


def build_phylogenetic_tree_svg(seed: int) -> Dict[str, Any]:
    """Generates an SVG showing hominin phylogenetic branching relationships across geological time."""
    rng = random.Random(seed)
    highlight_clade = rng.choice(["Homo", "Australopithecus", "Paranthropus", "Root"])
    clade_color = "#38BDF8" if highlight_clade == "Homo" else ("#F59E0B" if highlight_clade == "Australopithecus" else "#EC4899")

    svg = f"""<svg viewBox="0 0 680 400" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <defs>
    <linearGradient id="tree_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="400" rx="12" fill="url(#tree_bg)"/>

  <text x="340" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    PHYLOGENETIC CHRONOLOGY OF HOMININ EVOLUTION (7 Ma – Present)
  </text>

  <!-- Geological Time Axis (Vertical, Left) -->
  <line x1="60" y1="60" x2="60" y2="360" stroke="#64748B" stroke-width="2"/>
  <text x="30" y="70" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#94A3B8" text-anchor="middle">0 Ma</text>
  <text x="30" y="130" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#94A3B8" text-anchor="middle">1 Ma</text>
  <text x="30" y="190" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#94A3B8" text-anchor="middle">2 Ma</text>
  <text x="30" y="250" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#94A3B8" text-anchor="middle">3 Ma</text>
  <text x="30" y="310" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#94A3B8" text-anchor="middle">4 Ma</text>
  <text x="30" y="360" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#94A3B8" text-anchor="middle">6 Ma</text>
  <text x="20" y="210" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#64748B" transform="rotate(-90, 20, 210)" text-anchor="middle">
    Time (Millions of years ago)
  </text>

  <!-- Horizontal Time Guide Lines -->
  <line x1="60" y1="70" x2="650" y2="70" stroke="#334155" stroke-dasharray="3,3"/>
  <line x1="60" y1="130" x2="650" y2="130" stroke="#334155" stroke-dasharray="3,3"/>
  <line x1="60" y1="190" x2="650" y2="190" stroke="#334155" stroke-dasharray="3,3"/>
  <line x1="60" y1="250" x2="650" y2="250" stroke="#334155" stroke-dasharray="3,3"/>
  <line x1="60" y1="310" x2="650" y2="310" stroke="#334155" stroke-dasharray="3,3"/>

  <!-- Phylogenetic Tree Branches -->
  <!-- Common Ancestor Node at 6 Ma -->
  <circle cx="280" cy="360" r="5" fill="#94A3B8"/>
  <text x="280" y="380" font-family="system-ui, sans-serif" font-size="9.5" fill="#94A3B8" text-anchor="middle">Common Ancestor (~6 Ma)</text>

  <!-- Chimpanzee lineage branch off left -->
  <path d="M 280,360 C 200,340 140,200 130,70" fill="none" stroke="#64748B" stroke-width="2"/>
  <text x="130" y="60" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#94A3B8" text-anchor="middle">Pan (Chimpanzee)</text>

  <!-- Hominin Stem: Ardipithecus ramidus (4.4 Ma) -->
  <path d="M 280,360 C 310,350 330,340 340,320" fill="none" stroke="#F59E0B" stroke-width="2.5"/>
  <circle cx="340" cy="320" r="4.5" fill="#F59E0B"/>
  <text x="410" y="325" font-family="system-ui, sans-serif" font-size="9.5" fill="#FDE68A">Ardipithecus ramidus (4.4 Ma)</text>

  <!-- Australopithecus afarensis (3.9–2.9 Ma) -->
  <path d="M 340,320 L 370,270" fill="none" stroke="#F59E0B" stroke-width="2.5"/>
  <circle cx="370" cy="270" r="4.5" fill="#F59E0B"/>
  <text x="440" y="275" font-family="system-ui, sans-serif" font-size="9.5" fill="#FDE68A">Au. afarensis (Lucy) (~3.2 Ma)</text>

  <!-- Branching Node at ~2.8 Ma into Au. africanus & Paranthropus -->
  <circle cx="385" cy="240" r="4.5" fill="#F59E0B"/>

  <!-- Extinct Paranthropus robust side branch -->
  <path d="M 385,240 C 440,210 460,170 470,140" fill="none" stroke="#EC4899" stroke-width="2.5" stroke-dasharray="4,2"/>
  <circle cx="470" cy="140" r="4" fill="#EC4899"/>
  <text x="560" y="145" font-family="system-ui, sans-serif" font-size="9.5" fill="#F472B6">Paranthropus robustus (Extinct dead-end)</text>

  <!-- Australopithecus africanus (Taung / Mrs Ples) & Au. sediba -->
  <path d="M 385,240 L 370,210" fill="none" stroke="#F59E0B" stroke-width="2.5"/>
  <circle cx="370" cy="210" r="4" fill="#F59E0B"/>
  <text x="270" y="215" font-family="system-ui, sans-serif" font-size="9.5" fill="#FDE68A">Au. africanus (~2.5 Ma)</text>

  <path d="M 370,210 L 350,185" fill="none" stroke="#F59E0B" stroke-width="2.5"/>
  <circle cx="350" cy="185" r="4" fill="#F59E0B"/>
  <text x="260" y="185" font-family="system-ui, sans-serif" font-size="9.5" fill="#FDE68A">Au. sediba (1.98 Ma)</text>

  <!-- Emergence of Genus Homo at ~2.3 Ma -->
  <path d="M 370,210 C 375,195 385,180 395,160" fill="none" stroke="#38BDF8" stroke-width="3"/>
  <circle cx="395" cy="160" r="4.5" fill="#38BDF8"/>
  <text x="475" y="165" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#38BDF8">Homo habilis (Oldowan tools)</text>

  <!-- Homo erectus (~1.8 Ma to 0.2 Ma) -->
  <path d="M 395,160 L 360,120" fill="none" stroke="#38BDF8" stroke-width="3"/>
  <circle cx="360" cy="120" r="4.5" fill="#38BDF8"/>
  <text x="250" y="125" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#38BDF8">H. erectus (Acheulean fire)</text>

  <!-- Divergence to Neanderthals & Homo sapiens -->
  <circle cx="330" cy="90" r="4.5" fill="#38BDF8"/>
  <path d="M 360,120 L 330,90" fill="none" stroke="#38BDF8" stroke-width="3"/>

  <!-- H. neanderthalensis (Extinct ~40 ka) -->
  <path d="M 330,90 L 290,72" fill="none" stroke="#A78BFA" stroke-width="2"/>
  <circle cx="290" cy="72" r="4" fill="#A78BFA"/>
  <text x="280" y="60" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#C4B5FD" text-anchor="middle">H. neanderthalensis</text>

  <!-- Homo sapiens (Present) -->
  <path d="M 330,90 L 350,70" fill="none" stroke="#38BDF8" stroke-width="3.5"/>
  <circle cx="350" cy="70" r="6" fill="#10B981" stroke="#38BDF8" stroke-width="2"/>
  <text x="350" y="55" font-family="system-ui, sans-serif" font-size="11" font-weight="800" fill="#34D399" text-anchor="middle">HOMO SAPIENS</text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "highlight_clade": highlight_clade
    }


def build_tool_culture_progression_svg(seed: int) -> Dict[str, Any]:
    """Generates an SVG depicting the chronological evolution of hominin lithic tool cultures."""
    rng = random.Random(seed)
    accent_idx = rng.randint(0, 3)

    cultures = [
        {"name": "Oldowan (Mode 1)", "maker": "Homo habilis", "date": "~2.6–1.7 Ma", "shape": "Chopper with jagged edge"},
        {"name": "Acheulean (Mode 2)", "maker": "Homo erectus", "date": "~1.7–0.3 Ma", "shape": "Bifacial teardrop handaxe"},
        {"name": "Mousterian (Mode 3)", "maker": "H. neanderthalensis", "date": "~300–40 ka", "shape": "Prepared Levallois flakes"},
        {"name": "Microlithic (Mode 4/5)", "maker": "Homo sapiens", "date": "~70 ka–Present", "shape": "Composite bladelets & spears"}
    ]

    svg = f"""<svg viewBox="0 0 680 340" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <defs>
    <linearGradient id="tool_bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="340" rx="12" fill="url(#tool_bg)"/>

  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    CHRONOLOGICAL PROGRESSION OF HOMININ STONE TOOL CULTURES
  </text>

  <!-- 4 Progression Panels -->
  <!-- 1. Oldowan -->
  <g transform="translate(20, 50)">
    <rect width="145" height="260" rx="8" fill="#1E293B" stroke="{ '#38BDF8' if accent_idx == 0 else '#334155' }" stroke-width="2"/>
    <text x="72" y="24" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#38BDF8" text-anchor="middle">1. Oldowan</text>
    <!-- Pebble Chopper Drawing -->
    <path d="M 40,90 Q 30,130 50,150 Q 80,165 105,145 Q 115,110 95,80 Q 60,70 40,90 Z" fill="#475569" stroke="#94A3B8" stroke-width="2"/>
    <path d="M 40,90 L 65,110 L 80,95 L 95,115" stroke="#E2E8F0" stroke-width="1.5" fill="none"/>
    <text x="72" y="185" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#F1F5F9" text-anchor="middle">Homo habilis</text>
    <text x="72" y="202" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8" text-anchor="middle">2.6 – 1.7 Ma</text>
    <text x="72" y="222" font-family="system-ui, sans-serif" font-size="8" fill="#CBD5E1" text-anchor="middle">Simple river pebble</text>
    <text x="72" y="235" font-family="system-ui, sans-serif" font-size="8" fill="#CBD5E1" text-anchor="middle">with unifacial flakes</text>
  </g>

  <!-- 2. Acheulean -->
  <g transform="translate(180, 50)">
    <rect width="145" height="260" rx="8" fill="#1E293B" stroke="{ '#38BDF8' if accent_idx == 1 else '#334155' }" stroke-width="2"/>
    <text x="72" y="24" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#F59E0B" text-anchor="middle">2. Acheulean</text>
    <!-- Bifacial Teardrop Handaxe Drawing -->
    <path d="M 72,65 Q 40,110 45,145 Q 55,165 72,165 Q 90,165 100,145 Q 105,110 72,65 Z" fill="#475569" stroke="#F59E0B" stroke-width="2"/>
    <line x1="72" y1="65" x2="72" y2="165" stroke="#FDE68A" stroke-width="1" stroke-dasharray="2,2"/>
    <text x="72" y="185" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#F1F5F9" text-anchor="middle">Homo erectus</text>
    <text x="72" y="202" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8" text-anchor="middle">1.7 – 0.3 Ma</text>
    <text x="72" y="222" font-family="system-ui, sans-serif" font-size="8" fill="#CBD5E1" text-anchor="middle">Symmetrical teardrop</text>
    <text x="72" y="235" font-family="system-ui, sans-serif" font-size="8" fill="#CBD5E1" text-anchor="middle">biface handaxe</text>
  </g>

  <!-- 3. Mousterian -->
  <g transform="translate(340, 50)">
    <rect width="145" height="260" rx="8" fill="#1E293B" stroke="{ '#38BDF8' if accent_idx == 2 else '#334155' }" stroke-width="2"/>
    <text x="72" y="24" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#A78BFA" text-anchor="middle">3. Mousterian</text>
    <!-- Prepared Core Flake (Levallois) -->
    <polygon points="72,70 105,100 95,150 50,150 40,100" fill="#475569" stroke="#A78BFA" stroke-width="2"/>
    <line x1="72" y1="70" x2="65" y2="150" stroke="#DDD6FE" stroke-width="1"/>
    <line x1="72" y1="70" x2="85" y2="150" stroke="#DDD6FE" stroke-width="1"/>
    <text x="72" y="185" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#F1F5F9" text-anchor="middle">H. neanderthalensis</text>
    <text x="72" y="202" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8" text-anchor="middle">300 – 40 ka</text>
    <text x="72" y="222" font-family="system-ui, sans-serif" font-size="8" fill="#CBD5E1" text-anchor="middle">Prepared Levallois core</text>
    <text x="72" y="235" font-family="system-ui, sans-serif" font-size="8" fill="#CBD5E1" text-anchor="middle">sharp scrapers &amp; points</text>
  </g>

  <!-- 4. Microlithic / Upper Paleolithic -->
  <g transform="translate(500, 50)">
    <rect width="145" height="260" rx="8" fill="#1E293B" stroke="{ '#38BDF8' if accent_idx == 3 else '#334155' }" stroke-width="2"/>
    <text x="72" y="24" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#34D399" text-anchor="middle">4. Microlithic</text>
    <!-- Long Thin Blade / Harpoon Point -->
    <polygon points="72,60 82,100 80,165 65,165 62,100" fill="#475569" stroke="#34D399" stroke-width="2"/>
    <text x="72" y="185" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#F1F5F9" text-anchor="middle">Homo sapiens</text>
    <text x="72" y="202" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8" text-anchor="middle">70 ka – Present</text>
    <text x="72" y="222" font-family="system-ui, sans-serif" font-size="8" fill="#CBD5E1" text-anchor="middle">Long slender blades,</text>
    <text x="72" y="235" font-family="system-ui, sans-serif" font-size="8" fill="#CBD5E1" text-anchor="middle">hafted bone tools</text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "active_culture": cultures[accent_idx]["name"]
    }


def build_out_of_africa_migration_svg(seed: int) -> Dict[str, Any]:
    """Generates an SVG showing the 'Out of Africa' global dispersal routes of Homo sapiens with seed entropy."""
    waves = [
        "Southern & Eastern African Origin (~200–300 ka)",
        "Levantine Corridor Dispersal (~70–100 ka)",
        "South Asian & Australian Expansion (~50–60 ka)",
        "European Colonization & Mousterian Replacement (~40–45 ka)",
        "Beringia Crossing into the Americas (~15–20 ka)"
    ]
    accents = ["#F59E0B", "#38BDF8", "#10B981", "#EC4899", "#A78BFA"]

    active_wave = waves[seed % len(waves)]
    accent = accents[seed % len(accents)]
    r_core = 7 + (seed % 4)
    dash_style = f"{3 + (seed % 3)},{2 + (seed % 2)}"

    svg = f"""<svg viewBox="0 0 680 360" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <defs>
    <linearGradient id="map_bg_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <marker id="arrow_mig_{seed}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="{accent}"/>
    </marker>
  </defs>

  <rect width="680" height="360" rx="12" fill="url(#map_bg_{seed})"/>

  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    'OUT OF AFRICA' DISPERSAL MODEL OF MODERN HOMO SAPIENS
  </text>
  <rect x="180" y="38" width="320" height="18" rx="4" fill="#334155" opacity="0.8"/>
  <text x="340" y="51" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="{accent}" text-anchor="middle">
    Active Study Focus: {active_wave}
  </text>

  <!-- Simplified Continents Outlines -->
  <!-- Africa -->
  <path d="M 270,120 Q 250,150 260,200 Q 280,260 295,290 Q 320,250 330,180 Q 320,130 270,120 Z" fill="#334155" stroke="#64748B" stroke-width="1.5"/>
  <!-- Europe -->
  <path d="M 280,80 Q 320,70 340,90 Q 330,120 280,120 Z" fill="#334155" stroke="#64748B" stroke-width="1.5"/>
  <!-- Asia -->
  <path d="M 340,80 Q 450,70 510,110 Q 480,160 410,160 Q 340,120 340,80 Z" fill="#334155" stroke="#64748B" stroke-width="1.5"/>
  <!-- Australia -->
  <path d="M 480,240 Q 520,240 530,270 Q 500,290 470,270 Z" fill="#334155" stroke="#64748B" stroke-width="1.5"/>
  <!-- Americas -->
  <path d="M 580,70 Q 640,100 630,160 L 600,220 L 610,310 Q 590,320 580,260 Z" fill="#334155" stroke="#64748B" stroke-width="1.5"/>

  <!-- Cradle / Origin: East & Southern Africa -->
  <circle cx="295" cy="220" r="{r_core}" fill="#EF4444" stroke="#FCA5A5" stroke-width="2"/>
  <circle cx="295" cy="220" r="{r_core + 6}" fill="none" stroke="#EF4444" stroke-width="1.5" stroke-dasharray="{dash_style}"/>
  <text x="235" y="225" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700" fill="#EF4444" text-anchor="end">African Origin (~200–300 ka)</text>

  <!-- Migration Vectors -->
  <!-- Vector 1: Northwards out of Africa to Middle East (~70–100 ka) -->
  <path d="M 305,200 Q 320,160 335,140" fill="none" stroke="{accent}" stroke-width="2.5" marker-end="url(#arrow_mig_{seed})"/>
  <!-- Vector 2: Into Europe (~45 ka) -->
  <path d="M 335,140 Q 325,115 310,100" fill="none" stroke="{accent}" stroke-width="2" marker-end="url(#arrow_mig_{seed})"/>
  <!-- Vector 3: Across South Asia to Australia (~50–60 ka) -->
  <path d="M 340,140 Q 400,160 450,200 Q 480,220 500,245" fill="none" stroke="{accent}" stroke-width="2.5" marker-end="url(#arrow_mig_{seed})"/>
  <!-- Vector 4: North Asia across Beringia into Americas (~15–20 ka) -->
  <path d="M 450,110 Q 520,80 580,85 Q 600,110 610,150" fill="none" stroke="{accent}" stroke-width="2" marker-end="url(#arrow_mig_{seed})"/>

  <!-- Migration Labels -->
  <text x="315" y="90" font-family="system-ui, sans-serif" font-size="8.5" fill="#E2E8F0">Europe (~45 ka)</text>
  <text x="410" y="145" font-family="system-ui, sans-serif" font-size="8.5" fill="#E2E8F0">Asia (~60 ka)</text>
  <text x="515" y="235" font-family="system-ui, sans-serif" font-size="8.5" fill="#E2E8F0">Australia (~50 ka)</text>
  <text x="615" y="115" font-family="system-ui, sans-serif" font-size="8.5" fill="#E2E8F0">Americas (~15 ka)</text>

  <!-- Evidence Panel Box -->
  <rect x="25" y="280" width="220" height="65" rx="6" fill="#0F172A" stroke="#334155"/>
  <text x="35" y="298" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="{accent}">Genetic Evidence Base:</text>
  <text x="35" y="315" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• Highest genetic diversity in Africa</text>
  <text x="35" y="330" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">• mtDNA 'Mitochondrial Eve' ~150 ka</text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "model": "out_of_africa",
        "active_wave": active_wave,
        "accent_color": accent,
        "seed_variant": seed
    }

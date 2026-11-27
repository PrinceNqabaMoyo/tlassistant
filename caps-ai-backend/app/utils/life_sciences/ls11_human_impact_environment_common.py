"""Grade 11 Life Sciences: Human Impact on the Environment - Common Helpers & SVG Builders.

Grounding:
- curriculum_docs_auto/LifeSciences_Gr11/Term 4/PDF - Human impact on the environment.md
- Atmosphere and climate change (greenhouse gases, global warming, ozone depletion)
- Water availability (scarcity, wetlands, alien plants, dams)
- Water quality (eutrophication, AMD, thermal pollution, miniSASS bioindicators)
- Food security (pesticides, biomagnification, sustainable agriculture, GM crops)
- Loss of biodiversity (habitat fragmentation, poaching, alien invasives, conservation)
- Solid waste disposal (sanitary landfills, leachate, methane capture, 5 Rs waste hierarchy)
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


def build_greenhouse_radiation_balance_svg(seed: int) -> str:
    """Emits a publication-grade SVG showing the planetary radiation balance and greenhouse effect."""
    rng = random.Random(seed)
    dx = (seed % 7) - 3
    dy = (seed % 5) - 2
    solar_flux = 340 + (seed % 9)
    trapped_pct = 75 + (seed % 10)

    return f"""<svg viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg" style="background-color:#0b1d3a;font-family:Arial,sans-serif;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <!-- Space Background -->
  <rect width="600" height="260" fill="#0b1d3a"/>
  <!-- Earth Surface -->
  <path d="M 0,310 Q 300,{295 + dy} 600,310 L 600,400 L 0,400 Z" fill="#2d6a4f"/>
  <rect x="0" y="325" width="600" height="75" fill="#1b4332"/>
  
  <!-- Atmosphere Layer / Greenhouse Blanket -->
  <path d="M 0,{140 + dy} Q 300,{125 + dy} 600,{140 + dy} L 600,{185 + dy} Q 300,{170 + dy} 0,{185 + dy} Z" fill="#48cae4" fill-opacity="0.32" stroke="#00b4d8" stroke-dasharray="4,3"/>
  <text x="{300 + dx}" y="{162 + dy}" fill="#caf0f8" font-size="12" font-weight="bold" text-anchor="middle">Greenhouse Gas Layer (CO₂, CH₄, N₂O, H₂O)</text>

  <!-- Sun -->
  <circle cx="{60 + dx}" cy="{50 + dy}" r="32" fill="#ffb703" stroke="#fd9e02" stroke-width="3"/>
  <text x="{60 + dx}" y="{54 + dy}" fill="#000" font-size="11" font-weight="bold" text-anchor="middle">Sun</text>

  <!-- Incoming Shortwave Solar Radiation -->
  <path d="M {90 + dx},{75 + dy} L {220 + dx},{295 + dy}" stroke="#ffd166" stroke-width="4" marker-end="url(#arrow-solar)"/>
  <text x="{120 + dx}" y="{135 + dy}" fill="#ffd166" font-size="11" font-weight="bold" transform="rotate(58,{120 + dx},{135 + dy})">Incoming Solar ({solar_flux} W/m²)</text>

  <!-- Reflected Solar Radiation -->
  <path d="M {155 + dx},{160 + dy} L {185 + dx},{35 + dy}" stroke="#f8f9fa" stroke-width="2.5" stroke-dasharray="4,2"/>
  <text x="{155 + dx}" y="{25 + dy}" fill="#f8f9fa" font-size="10">Reflected (~30%)</text>

  <!-- Surface Re-radiation: Longwave Infrared -->
  <path d="M {280 + dx},{295 + dy} L {350 + dx},{180 + dy}" stroke="#e63946" stroke-width="4"/>
  <text x="{280 + dx}" y="{240 + dy}" fill="#ff6b6b" font-size="11" font-weight="bold" transform="rotate(-58,{280 + dx},{240 + dy})">Infrared Heat (IR)</text>

  <!-- Absorbed and Re-emitted Back to Earth (Enhanced Greenhouse Effect) -->
  <path d="M {350 + dx},{180 + dy} Q {390 + dx},{230 + dy} {430 + dx},{300 + dy}" stroke="#e63946" stroke-width="3.5" stroke-dasharray="5,3"/>
  <polygon points="{430 + dx},{305 + dy} {422 + dx},{293 + dy} {435 + dx},{293 + dy}" fill="#e63946"/>
  <text x="{410 + dx}" y="{245 + dy}" fill="#ff9999" font-size="10" font-weight="bold">Re-radiated heat ({trapped_pct}%)</text>

  <!-- Escaping Infrared -->
  <path d="M {350 + dx},{180 + dy} L {430 + dx},{40 + dy}" stroke="#e63946" stroke-width="2" stroke-dasharray="3,3"/>
  <text x="{440 + dx}" y="{50 + dy}" fill="#e63946" font-size="10">Escaping IR (loss)</text>

  <!-- Annotations on Earth -->
  <text x="300" y="355" fill="#f8f9fa" font-size="13" font-weight="bold" text-anchor="middle">Earth's Surface (Mean Temp ~15°C)</text>
  <text x="300" y="375" fill="#a7c957" font-size="11" text-anchor="middle">Absorbs shortwave energy, warms up, re-emits longwave infrared</text>
</svg>"""


def build_co2_temperature_trend_graph_svg(seed: int) -> str:
    """Emits an SVG graph comparing atmospheric CO2 (ppm) and global surface temperature anomaly."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 6) - 3
    co2_latest = 418 + (seed % 5)
    temp_anomaly_latest = 1.15 + ((seed % 8) * 0.02)

    return f"""<svg viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <!-- Title & Legend -->
  <text x="300" y="25" fill="#1e293b" font-size="13" font-weight="bold" text-anchor="middle">Global Atmospheric CO₂ Concentration vs Temperature Anomaly (1880–Present)</text>
  
  <rect x="140" y="40" width="14" height="4" fill="#2563eb"/>
  <text x="160" y="45" fill="#1e293b" font-size="11">CO₂ (ppm) [Left Axis]</text>
  <rect x="340" y="40" width="14" height="4" fill="#dc2626"/>
  <text x="360" y="45" fill="#1e293b" font-size="11">Temp Anomaly (°C) [Right Axis]</text>

  <!-- Graph Grid -->
  <rect x="70" y="60" width="460" height="260" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5"/>
  
  <!-- Horizontal Grid lines -->
  <line x1="70" y1="125" x2="530" y2="125" stroke="#e2e8f0" stroke-width="1"/>
  <line x1="70" y1="190" x2="530" y2="190" stroke="#e2e8f0" stroke-width="1"/>
  <line x1="70" y1="255" x2="530" y2="255" stroke="#e2e8f0" stroke-width="1"/>

  <!-- Left Y-Axis: CO2 ppm -->
  <text x="60" y="65" fill="#2563eb" font-size="10" text-anchor="end">420</text>
  <text x="60" y="130" fill="#2563eb" font-size="10" text-anchor="end">370</text>
  <text x="60" y="195" fill="#2563eb" font-size="10" text-anchor="end">320</text>
  <text x="60" y="260" fill="#2563eb" font-size="10" text-anchor="end">280</text>
  <text x="25" y="190" fill="#2563eb" font-size="11" font-weight="bold" text-anchor="middle" transform="rotate(-90,25,190)">CO₂ (ppm)</text>

  <!-- Right Y-Axis: Temp anomaly °C -->
  <text x="540" y="65" fill="#dc2626" font-size="10">+1.2°C</text>
  <text x="540" y="130" fill="#dc2626" font-size="10">+0.8°C</text>
  <text x="540" y="195" fill="#dc2626" font-size="10">+0.4°C</text>
  <text x="540" y="260" fill="#dc2626" font-size="10">0.0°C</text>
  <text x="575" y="190" fill="#dc2626" font-size="11" font-weight="bold" text-anchor="middle" transform="rotate(90,575,190)">Temp Anomaly (°C)</text>

  <!-- X-Axis Labels -->
  <text x="80" y="335" fill="#475569" font-size="10" text-anchor="middle">1880</text>
  <text x="180" y="335" fill="#475569" font-size="10" text-anchor="middle">1920</text>
  <text x="280" y="335" fill="#475569" font-size="10" text-anchor="middle">1960</text>
  <text x="380" y="335" fill="#475569" font-size="10" text-anchor="middle">1990</text>
  <text x="480" y="335" fill="#475569" font-size="10" text-anchor="middle">2024</text>
  <text x="300" y="355" fill="#1e293b" font-size="11" font-weight="bold" text-anchor="middle">Year</text>

  <!-- CO2 Curve (Blue) -->
  <path d="M 80,265 Q 220,{258 + dy} 280,{230 + dy} T 380,{175 + dy} T 480,{70 + dy}" fill="none" stroke="#2563eb" stroke-width="3"/>
  <circle cx="480" cy="{70 + dy}" r="4" fill="#2563eb"/>
  <text x="480" y="{55 + dy}" fill="#2563eb" font-size="10" font-weight="bold">{co2_latest} ppm</text>

  <!-- Temperature Curve (Red) -->
  <path d="M 80,{280 + dy} L 120,{275 + dy} L 160,{282 + dy} L 200,{270 + dy} L 240,{265 + dy} L 280,{260 + dy} L 320,{240 + dy} L 360,{210 + dy} L 400,{170 + dy} L 440,{125 + dy} L 480,{75 + dy}" fill="none" stroke="#dc2626" stroke-width="2.5"/>
  <circle cx="480" cy="{75 + dy}" r="4" fill="#dc2626"/>
  <text x="485" y="{95 + dy}" fill="#dc2626" font-size="10" font-weight="bold">+{temp_anomaly_latest:.2f}°C</text>
</svg>"""


def build_ozone_depletion_mechanism_svg(seed: int) -> str:
    """Emits an SVG illustrating catalytic breakdown of ozone by chlorine free radicals."""
    rng = random.Random(seed)
    dx = (seed % 7) - 3
    dy = (seed % 5) - 2

    return f"""<svg viewBox="0 0 600 360" xmlns="http://www.w3.org/2000/svg" style="background-color:#0f172a;font-family:Arial,sans-serif;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <text x="300" y="26" fill="#f8fafc" font-size="13" font-weight="bold" text-anchor="middle">Catalytic Breakdown of Stratospheric Ozone (O₃) by CFC Free Radicals</text>

  <!-- Step 1: CFC photodissociation -->
  <g transform="translate({30 + dx},{50 + dy})">
    <rect width="160" height="110" rx="8" fill="#1e293b" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="80" y="22" fill="#38bdf8" font-size="11" font-weight="bold" text-anchor="middle">1. Photodissociation</text>
    <text x="80" y="45" fill="#f8fafc" font-size="11" text-anchor="middle">CF₂Cl₂ + UV light</text>
    <text x="80" y="65" fill="#cbd5e1" font-size="11" text-anchor="middle">↓</text>
    <text x="80" y="85" fill="#fbbf24" font-size="11" font-weight="bold" text-anchor="middle">CF₂Cl + Cl• (radical)</text>
  </g>

  <!-- Arrow 1 to 2 -->
  <line x1="{195 + dx}" y1="{105 + dy}" x2="{225 + dx}" y2="{105 + dy}" stroke="#f8fafc" stroke-width="2" marker-end="url(#arrow-head)"/>

  <!-- Step 2: Chlorine attacks Ozone -->
  <g transform="translate({230 + dx},{50 + dy})">
    <rect width="160" height="110" rx="8" fill="#1e293b" stroke="#f43f5e" stroke-width="1.5"/>
    <text x="80" y="22" fill="#f43f5e" font-size="11" font-weight="bold" text-anchor="middle">2. Ozone Destruction</text>
    <text x="80" y="45" fill="#f8fafc" font-size="11" text-anchor="middle">Cl• + O₃ (ozone)</text>
    <text x="80" y="65" fill="#cbd5e1" font-size="11" text-anchor="middle">↓</text>
    <text x="80" y="85" fill="#fbbf24" font-size="11" font-weight="bold" text-anchor="middle">ClO• + O₂ (oxygen)</text>
  </g>

  <!-- Arrow 2 to 3 -->
  <line x1="{395 + dx}" y1="{105 + dy}" x2="{425 + dx}" y2="{105 + dy}" stroke="#f8fafc" stroke-width="2"/>

  <!-- Step 3: Regeneration of Cl radical -->
  <g transform="translate({430 + dx},{50 + dy})">
    <rect width="145" height="110" rx="8" fill="#1e293b" stroke="#10b981" stroke-width="1.5"/>
    <text x="72" y="22" fill="#10b981" font-size="11" font-weight="bold" text-anchor="middle">3. Cl Regeneration</text>
    <text x="72" y="45" fill="#f8fafc" font-size="11" text-anchor="middle">ClO• + O (free O)</text>
    <text x="72" y="65" fill="#cbd5e1" font-size="11" text-anchor="middle">↓</text>
    <text x="72" y="85" fill="#fbbf24" font-size="11" font-weight="bold" text-anchor="middle">Cl• (re-released) + O₂</text>
  </g>

  <!-- Catalytic Loop Back Arrow -->
  <path d="M {500 + dx},{165 + dy} C {500 + dx},{240 + dy} {310 + dx},{250 + dy} {310 + dx},{170 + dy}" fill="none" stroke="#fbbf24" stroke-width="2.5" stroke-dasharray="6,4"/>
  <polygon points="{310 + dx},{165 + dy} {305 + dx},{175 + dy} {315 + dx},{175 + dy}" fill="#fbbf24"/>
  <text x="{410 + dx}" y="{240 + dy}" fill="#fbbf24" font-size="11" font-weight="bold" text-anchor="middle">Single Cl• destroys &gt;100,000 O₃ molecules!</text>

  <!-- Impact banner -->
  <rect x="50" y="270" width="500" height="70" rx="6" fill="#334155" stroke="#64748b"/>
  <text x="300" y="292" fill="#e2e8f0" font-size="11" font-weight="bold" text-anchor="middle">Consequences of Stratospheric Ozone Depletion:</text>
  <text x="300" y="312" fill="#94a3b8" font-size="11" text-anchor="middle">• Elevated UV-B reaches Earth's surface • Increased skin cancer (melanoma)</text>
  <text x="300" y="328" fill="#94a3b8" font-size="11" text-anchor="middle">• Cataracts in human eyes • Destruction of ocean phytoplankton (base of marine food webs)</text>
</svg>"""


def build_eutrophication_cascade_svg(seed: int) -> str:
    """Emits an SVG flow diagram illustrating the 6-stage eutrophication cascade."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 6) - 3

    return f"""<svg viewBox="0 0 600 390" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">The 6-Stage Eutrophication Mechanism in Aquatic Ecosystems</text>

  <!-- Stage 1 -->
  <g transform="translate({30 + dx},{45 + dy})">
    <rect width="160" height="75" rx="6" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5"/>
    <text x="80" y="18" fill="#1d4ed8" font-size="11" font-weight="bold" text-anchor="middle">Stage 1: Nutrient Inflow</text>
    <text x="80" y="36" fill="#1e293b" font-size="10" text-anchor="middle">Agricultural fertilizers</text>
    <text x="80" y="52" fill="#1e293b" font-size="10" text-anchor="middle">(NO₃⁻ &amp; PO₄³⁻) or raw sewage</text>
    <text x="80" y="68" fill="#64748b" font-size="9" text-anchor="middle">run into river/dam</text>
  </g>

  <!-- Stage 2 -->
  <g transform="translate({220 + dx},{45 + dy})">
    <rect width="160" height="75" rx="6" fill="#f0fdf4" stroke="#22c55e" stroke-width="1.5"/>
    <text x="80" y="18" fill="#15803d" font-size="11" font-weight="bold" text-anchor="middle">Stage 2: Algal Bloom</text>
    <text x="80" y="36" fill="#1e293b" font-size="10" text-anchor="middle">Rapid explosive growth</text>
    <text x="80" y="52" fill="#1e293b" font-size="10" text-anchor="middle">of surface algae and</text>
    <text x="80" y="68" fill="#15803d" font-size="10" font-weight="bold" text-anchor="middle">cyanobacteria scum</text>
  </g>

  <!-- Stage 3 -->
  <g transform="translate({410 + dx},{45 + dy})">
    <rect width="160" height="75" rx="6" fill="#fef2f2" stroke="#ef4444" stroke-width="1.5"/>
    <text x="80" y="18" fill="#b91c1c" font-size="11" font-weight="bold" text-anchor="middle">Stage 3: Light Blocked</text>
    <text x="80" y="36" fill="#1e293b" font-size="10" text-anchor="middle">Sunlight cannot penetrate</text>
    <text x="80" y="52" fill="#1e293b" font-size="10" text-anchor="middle">deep water; submerged</text>
    <text x="80" y="68" fill="#b91c1c" font-size="10" font-weight="bold" text-anchor="middle">plants die (no photosynthesis)</text>
  </g>

  <!-- Connectors top row -->
  <line x1="{190 + dx}" y1="{82 + dy}" x2="{220 + dx}" y2="{82 + dy}" stroke="#0f172a" stroke-width="2"/>
  <line x1="{380 + dx}" y1="{82 + dy}" x2="{410 + dx}" y2="{82 + dy}" stroke="#0f172a" stroke-width="2"/>

  <!-- Connector right down -->
  <path d="M {490 + dx},{120 + dy} L {490 + dx},{160 + dy}" stroke="#0f172a" stroke-width="2"/>

  <!-- Stage 4 -->
  <g transform="translate({410 + dx},{165 + dy})">
    <rect width="160" height="75" rx="6" fill="#fffbeb" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="80" y="18" fill="#b45309" font-size="11" font-weight="bold" text-anchor="middle">Stage 4: Algae Die</text>
    <text x="80" y="36" fill="#1e293b" font-size="10" text-anchor="middle">Nutrients depleted;</text>
    <text x="80" y="52" fill="#1e293b" font-size="10" text-anchor="middle">dense algae die and sink</text>
    <text x="80" y="68" fill="#b45309" font-size="10" text-anchor="middle">to the lake bed</text>
  </g>

  <!-- Stage 5 -->
  <g transform="translate({220 + dx},{165 + dy})">
    <rect width="160" height="75" rx="6" fill="#fdf4ff" stroke="#a855f7" stroke-width="1.5"/>
    <text x="80" y="18" fill="#7e22ce" font-size="11" font-weight="bold" text-anchor="middle">Stage 5: Bacterial Bloom</text>
    <text x="80" y="36" fill="#1e293b" font-size="10" text-anchor="middle">Aerobic decomposers multiply;</text>
    <text x="80" y="52" fill="#1e293b" font-size="10" text-anchor="middle">bacterial respiration consumes</text>
    <text x="80" y="68" fill="#7e22ce" font-size="10" font-weight="bold" text-anchor="middle">all dissolved oxygen (DO)</text>
  </g>

  <!-- Stage 6 -->
  <g transform="translate({30 + dx},{165 + dy})">
    <rect width="160" height="75" rx="6" fill="#450a0a" stroke="#dc2626" stroke-width="2"/>
    <text x="80" y="18" fill="#fecaca" font-size="11" font-weight="bold" text-anchor="middle">Stage 6: Anoxia &amp; Death</text>
    <text x="80" y="36" fill="#ffffff" font-size="10" text-anchor="middle">DO drops to &lt;2 mg/L;</text>
    <text x="80" y="52" fill="#ffffff" font-size="10" text-anchor="middle">fish &amp; aquatic fauna suffocate</text>
    <text x="80" y="68" fill="#f87171" font-size="10" font-weight="bold" text-anchor="middle">Anaerobic ecosystem collapse</text>
  </g>

  <!-- Connectors bottom row -->
  <line x1="{410 + dx}" y1="{202 + dy}" x2="{380 + dx}" y2="{202 + dy}" stroke="#0f172a" stroke-width="2"/>
  <line x1="{220 + dx}" y1="{202 + dy}" x2="{190 + dx}" y2="{202 + dy}" stroke="#0f172a" stroke-width="2"/>

  <!-- Summary Card -->
  <rect x="40" y="265" width="520" height="105" rx="8" fill="#f8fafc" stroke="#cbd5e1"/>
  <text x="300" y="288" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle">Key Ecological Parameters During Eutrophication Cascade:</text>
  <text x="60" y="312" fill="#1e293b" font-size="10">• Dissolved Oxygen (DO): Normal (8–10 mg/L) → Hypoxic (&lt;4 mg/L) → Anoxic (0 mg/L)</text>
  <text x="60" y="330" fill="#1e293b" font-size="10">• Biological Oxygen Demand (BOD): Spikes dramatically due to microbial respiration</text>
  <text x="60" y="348" fill="#1e293b" font-size="10">• Water Quality Score (miniSASS): Plummets as stoneflies/mayflies die; only bloodworms survive</text>
</svg>"""


def build_minisass_macroinvertebrate_svg(seed: int) -> str:
    """Emits an SVG showing macroinvertebrate indicator groups and ecological condition categories."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 6) - 3
    site_score = 6.2 + ((seed % 7) * 0.4)

    return f"""<svg viewBox="0 0 600 370" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">miniSASS Biological Stream Quality Assessment Framework</text>

  <!-- Table Header -->
  <rect x="30" y="45" width="540" height="30" fill="#0284c7"/>
  <text x="120" y="65" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle">Macroinvertebrate Taxon</text>
  <text x="270" y="65" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle">Sensitivity Score (1–15)</text>
  <text x="450" y="65" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle">Pollution Tolerance</text>

  <!-- Row 1: Stonefly -->
  <rect x="30" y="75" width="540" height="35" fill="#f0f9ff" stroke="#e0f2fe"/>
  <text x="120" y="97" fill="#0369a1" font-size="11" font-weight="bold" text-anchor="middle">Stonefly nymph (Plecoptera)</text>
  <text x="270" y="97" fill="#0369a1" font-size="12" font-weight="bold" text-anchor="middle">13 / 15</text>
  <text x="450" y="97" fill="#15803d" font-size="10" font-weight="bold" text-anchor="middle">Highly sensitive (Clean, cold, high DO)</text>

  <!-- Row 2: Mayfly -->
  <rect x="30" y="110" width="540" height="35" fill="#ffffff" stroke="#e0f2fe"/>
  <text x="120" y="132" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle">Mayfly nymph (Ephemeroptera)</text>
  <text x="270" y="132" fill="#0f172a" font-size="12" font-weight="bold" text-anchor="middle">11 / 15</text>
  <text x="450" y="132" fill="#15803d" font-size="10" text-anchor="middle">Sensitive to organic enrichment</text>

  <!-- Row 3: Dragonfly -->
  <rect x="30" y="145" width="540" height="35" fill="#f0f9ff" stroke="#e0f2fe"/>
  <text x="120" y="167" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle">Dragonfly nymph (Odonata)</text>
  <text x="270" y="167" fill="#0f172a" font-size="12" font-weight="bold" text-anchor="middle">7 / 15</text>
  <text x="450" y="167" fill="#b45309" font-size="10" text-anchor="middle">Moderately tolerant (Intermediate)</text>

  <!-- Row 4: Bloodworms -->
  <rect x="30" y="180" width="540" height="35" fill="#ffffff" stroke="#e0f2fe"/>
  <text x="120" y="202" fill="#b91c1c" font-size="11" font-weight="bold" text-anchor="middle">Bloodworm (Chironomidae)</text>
  <text x="270" y="202" fill="#b91c1c" font-size="12" font-weight="bold" text-anchor="middle">2 / 15</text>
  <text x="450" y="202" fill="#b91c1c" font-size="10" font-weight="bold" text-anchor="middle">Highly tolerant (Hemoglobin binds trace O₂)</text>

  <!-- Row 5: Leeches -->
  <rect x="30" y="215" width="540" height="35" fill="#f0f9ff" stroke="#e0f2fe"/>
  <text x="120" y="237" fill="#b91c1c" font-size="11" font-weight="bold" text-anchor="middle">Leeches (Hirudinea)</text>
  <text x="270" y="237" fill="#b91c1c" font-size="12" font-weight="bold" text-anchor="middle">2 / 15</text>
  <text x="450" y="237" fill="#b91c1c" font-size="10" font-weight="bold" text-anchor="middle">Very tolerant of organic pollution</text>

  <!-- Ecological Categories Scale -->
  <rect x="30" y="265" width="540" height="85" rx="6" fill="#f8fafc" stroke="#94a3b8"/>
  <text x="300" y="285" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle">miniSASS Score Interpretation (Total Score ÷ Number of Taxa):</text>
  <text x="70" y="307" fill="#15803d" font-size="10" font-weight="bold">&gt; 7.2 : Natural / Unmodified (Blue/Green)</text>
  <text x="300" y="307" fill="#d97706" font-size="10" font-weight="bold">5.8 – 7.2 : Moderately Modified (Orange)</text>
  <text x="70" y="330" fill="#dc2626" font-size="10" font-weight="bold">&lt; 5.8 : Severely Modified / Poor (Purple/Red)</text>
  <text x="300" y="330" fill="#0284c7" font-size="10" font-weight="bold">Current Site Score = {site_score:.2f} (Tested Sample)</text>
</svg>"""


def build_sanitary_landfill_cross_section_svg(seed: int) -> str:
    """Emits an SVG cross-section of an engineered modern sanitary landfill."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 6) - 3
    well_depth = 12 + (seed % 4)

    return f"""<svg viewBox="0 0 600 380" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">Cross-Section of an Engineered Sanitary Landfill Site</text>

  <!-- Surrounding Native Soil -->
  <rect x="20" y="45" width="560" height="315" fill="#e2e8f0"/>
  <text x="50" y="70" fill="#475569" font-size="11" font-weight="bold">Native Ground</text>

  <!-- Landfill Bowl Cutout -->
  <polygon points="70,90 140,290 460,290 530,90" fill="#f1f5f9" stroke="#64748b" stroke-width="2"/>

  <!-- Clay Barrier Liner -->
  <polygon points="72,90 142,290 458,290 528,90 522,90 454,284 146,284 78,90" fill="#d97706"/>
  <text x="{300 + dx}" y="306" fill="#b45309" font-size="10" font-weight="bold" text-anchor="middle">Compacted Impermeable Clay Liner (1 m thick)</text>

  <!-- HDPE Synthetic Geomembrane Liner -->
  <polyline points="79,90 147,283 453,283 521,90" fill="none" stroke="#0f172a" stroke-width="3"/>
  <text x="{490 + dx}" y="170" fill="#0f172a" font-size="9" font-weight="bold">HDPE Plastic Liner</text>

  <!-- Leachate Collection Layer & Perforated Pipe -->
  <rect x="150" y="270" width="300" height="12" fill="#cbd5e1"/>
  <circle cx="{300 + dx}" cy="276" r="6" fill="#0284c7" stroke="#0369a1" stroke-width="1.5"/>
  <text x="{300 + dx}" y="266" fill="#0369a1" font-size="10" font-weight="bold" text-anchor="middle">Leachate Collection Pipe → To Treatment Pond</text>

  <!-- Waste Cells (Compacted Solid Refuse) -->
  <polygon points="85,95 152,268 448,268 515,95" fill="#fef3c7"/>
  <line x1="100" y1="150" x2="500" y2="150" stroke="#d97706" stroke-dasharray="4,3"/>
  <line x1="120" y1="210" x2="480" y2="210" stroke="#d97706" stroke-dasharray="4,3"/>
  <text x="300" y="180" fill="#78350f" font-size="11" font-weight="bold" text-anchor="middle">Compacted Solid Waste Cells with Daily Soil Cover</text>

  <!-- Methane Extraction Gas Well -->
  <line x1="{230 + dx}" y1="60" x2="{230 + dx}" y2="250" stroke="#dc2626" stroke-width="3"/>
  <circle cx="{230 + dx}" cy="55" r="7" fill="#dc2626"/>
  <text x="{230 + dx}" y="45" fill="#dc2626" font-size="10" font-weight="bold" text-anchor="middle">Methane (CH₄) Well ({well_depth}m)</text>
  <text x="{230 + dx}" y="32" fill="#dc2626" font-size="9" text-anchor="middle">For electricity generation</text>

  <!-- Groundwater Monitoring Borehole -->
  <line x1="{550 + dx}" y1="60" x2="{550 + dx}" y2="340" stroke="#2563eb" stroke-width="2.5" stroke-dasharray="5,2"/>
  <text x="{550 + dx}" y="52" fill="#2563eb" font-size="9" font-weight="bold" text-anchor="middle">Test Borehole</text>

  <!-- Groundwater Table -->
  <line x1="20" y1="335" x2="580" y2="335" stroke="#3b82f6" stroke-width="2" stroke-dasharray="6,4"/>
  <text x="60" y="350" fill="#1d4ed8" font-size="10" font-weight="bold">Groundwater Table</text>
  <text x="300" y="350" fill="#1d4ed8" font-size="9" text-anchor="middle">Protected from toxic leachate infiltration</text>
</svg>"""


def build_waste_hierarchy_pyramid_svg(seed: int) -> str:
    """Emits an SVG inverted pyramid showing the 5 Rs waste management hierarchy."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 5) - 2

    return f"""<svg viewBox="0 0 600 370" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">The 5 Rs Waste Management Hierarchy (Inverted Pyramid)</text>

  <!-- Inverted Tier 1: Refuse (Most preferred) -->
  <polygon points="50,45 550,45 500,95 100,95" fill="#15803d"/>
  <text x="300" y="65" fill="#ffffff" font-size="12" font-weight="bold" text-anchor="middle">1. REFUSE / AVOID (Most Favoured)</text>
  <text x="300" y="85" fill="#dcfce7" font-size="10" text-anchor="middle">Say no to single-use plastics, unnecessary packaging &amp; bags</text>

  <!-- Inverted Tier 2: Reduce -->
  <polygon points="100,100 500,100 450,150 150,150" fill="#22c55e"/>
  <text x="300" y="120" fill="#ffffff" font-size="12" font-weight="bold" text-anchor="middle">2. REDUCE</text>
  <text x="300" y="140" fill="#f0fdf4" font-size="10" text-anchor="middle">Minimise consumption of goods and natural resources</text>

  <!-- Inverted Tier 3: Reuse -->
  <polygon points="150,155 450,155 400,205 200,205" fill="#eab308"/>
  <text x="300" y="175" fill="#0f172a" font-size="12" font-weight="bold" text-anchor="middle">3. REUSE</text>
  <text x="300" y="195" fill="#422006" font-size="10" text-anchor="middle">Repurpose glass jars, shopping bags, refillable containers</text>

  <!-- Inverted Tier 4: Recycle -->
  <polygon points="200,210 400,210 350,260 250,260" fill="#f97316"/>
  <text x="300" y="230" fill="#ffffff" font-size="12" font-weight="bold" text-anchor="middle">4. RECYCLE</text>
  <text x="300" y="250" fill="#fff7ed" font-size="10" text-anchor="middle">Sort PET, cans, paper, glass for re-manufacturing</text>

  <!-- Inverted Tier 5: Recover (Energy) -->
  <polygon points="250,265 350,265 320,310 280,310" fill="#ef4444"/>
  <text x="300" y="285" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle">5. RECOVER</text>
  <text x="300" y="302" fill="#ffffff" font-size="9" text-anchor="middle">Methane capture / energy</text>

  <!-- Landfill disposal point (Least preferred) -->
  <polygon points="280,315 320,315 300,345" fill="#450a0a"/>
  <text x="300" y="360" fill="#dc2626" font-size="10" font-weight="bold" text-anchor="middle">LANDFILL (Least Favoured Option)</text>
</svg>"""


def build_biomagnification_pyramid_svg(seed: int) -> str:
    """Emits an SVG showing biomagnification of persistent organic pollutants (e.g. DDT) across trophic levels."""
    rng = random.Random(seed)
    dx = (seed % 6) - 3
    dy = (seed % 6) - 3
    ddt_top = 25.0 + ((seed % 5) * 1.5)

    return f"""<svg viewBox="0 0 600 370" xmlns="http://www.w3.org/2000/svg" style="background-color:#ffffff;font-family:Arial,sans-serif;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>
  <text x="300" y="24" fill="#0f172a" font-size="13" font-weight="bold" text-anchor="middle">Biomagnification of Persistent Pesticides (DDT) Along an Aquatic Food Chain</text>

  <!-- Level 5 (Top Predator): Fish-eating bird / Osprey -->
  <polygon points="240,45 360,45 385,100 215,100" fill="#ef4444"/>
  <text x="300" y="65" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle">Apex Predator: Fish Eagle</text>
  <text x="300" y="85" fill="#fee2e2" font-size="11" font-weight="bold" text-anchor="middle">DDT: ~{ddt_top:.1f} ppm (Fatal eggshell thinning)</text>

  <!-- Level 4: Large Fish -->
  <polygon points="215,105 385,105 410,165 190,165" fill="#f97316"/>
  <text x="300" y="127" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle">Secondary Consumer: Large Predatory Fish</text>
  <text x="300" y="147" fill="#ffedd5" font-size="11" font-weight="bold" text-anchor="middle">DDT: ~2.0 ppm</text>

  <!-- Level 3: Small Fish -->
  <polygon points="190,170 410,170 435,225 165,225" fill="#eab308"/>
  <text x="300" y="192" fill="#0f172a" font-size="11" font-weight="bold" text-anchor="middle">Primary Consumer: Small Forage Fish</text>
  <text x="300" y="210" fill="#422006" font-size="11" font-weight="bold" text-anchor="middle">DDT: ~0.5 ppm</text>

  <!-- Level 2: Zooplankton -->
  <polygon points="165,230 435,230 460,285 140,285" fill="#3b82f6"/>
  <text x="300" y="252" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle">Zooplankton (Herbivorous micro-fauna)</text>
  <text x="300" y="270" fill="#dbeafe" font-size="11" font-weight="bold" text-anchor="middle">DDT: ~0.04 ppm</text>

  <!-- Level 1: Water / Phytoplankton -->
  <polygon points="140,290 460,290 485,340 115,340" fill="#0284c7"/>
  <text x="300" y="310" fill="#ffffff" font-size="11" font-weight="bold" text-anchor="middle">Water Column / Phytoplankton (Producers)</text>
  <text x="300" y="328" fill="#e0f2fe" font-size="10" font-weight="bold" text-anchor="middle">DDT in Water: ~0.000003 ppm (Multiplied 10,000,000×)</text>
</svg>"""

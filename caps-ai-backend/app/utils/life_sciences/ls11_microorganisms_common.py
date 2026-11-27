"""Grade 11 Life Sciences: Biodiversity and Classification of Microorganisms - SVG Builders.

Grounding: curriculum_docs_auto/LifeSciences_Gr11/Term 1/01. Biodiversity and classification of microorganisms.md
Publication-grade, seed-varied static 2D vector SVGs for all 50 archetypes.
"""
from __future__ import annotations

import random

def _build_five_kingdoms_and_virus_svg(seed: int) -> str:
    r = random.Random(seed)
    hue = r.choice(["#0284C7", "#0D9488", "#2563EB"])
    return (
        f'<svg viewBox="0 0 420 260" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="210" y="24" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Five Kingdoms of Life vs Acellular Viruses [Model {seed % 1000}]</text>'
        f'<rect x="20" y="45" width="250" height="195" rx="8" fill="#1E293B" stroke="{hue}" stroke-width="2"/>'
        f'<text x="145" y="65" fill="#F8FAFC" font-size="11" font-weight="bold" text-anchor="middle">Living Organisms (Cellular Grade)</text>'
        f'<rect x="35" y="80" width="105" height="32" rx="4" fill="#334155"/>'
        f'<text x="87" y="100" fill="#38BDF8" font-size="9" text-anchor="middle">1. Monera (Bacteria)</text>'
        f'<rect x="150" y="80" width="105" height="32" rx="4" fill="#334155"/>'
        f'<text x="202" y="100" fill="#F59E0B" font-size="9" text-anchor="middle">2. Protista (Algae/Protozoa)</text>'
        f'<rect x="35" y="125" width="105" height="32" rx="4" fill="#334155"/>'
        f'<text x="87" y="145" fill="#A855F7" font-size="9" text-anchor="middle">3. Fungi (Moulds/Yeasts)</text>'
        f'<rect x="150" y="125" width="105" height="32" rx="4" fill="#334155"/>'
        f'<text x="202" y="145" fill="#10B981" font-size="9" text-anchor="middle">4. Plantae (Plants)</text>'
        f'<rect x="92" y="170" width="105" height="32" rx="4" fill="#334155"/>'
        f'<text x="145" y="190" fill="#F43F5E" font-size="9" text-anchor="middle">5. Animalia (Animals)</text>'
        f'<text x="145" y="228" fill="#94A3B8" font-size="8" text-anchor="middle">Possess cytoplasm, cell membrane &amp; metabolic machinery</text>'
        f'<rect x="285" y="45" width="115" height="195" rx="8" fill="#1E293B" stroke="#EF4444" stroke-width="2" stroke-dasharray="4"/>'
        f'<text x="342" y="65" fill="#EF4444" font-size="11" font-weight="bold" text-anchor="middle">Viruses</text>'
        f'<circle cx="342" cy="115" r="28" fill="#450A0A" stroke="#EF4444" stroke-width="1.5"/>'
        f'<path d="M 330 115 Q 342 100 354 115 T 342 130" fill="none" stroke="#F87171" stroke-width="2"/>'
        f'<text x="342" y="160" fill="#FCA5A5" font-size="9" font-weight="bold" text-anchor="middle">Acellular</text>'
        f'<text x="342" y="176" fill="#CBD5E1" font-size="8" text-anchor="middle">No cytoplasm</text>'
        f'<text x="342" y="190" fill="#CBD5E1" font-size="8" text-anchor="middle">DNA or RNA only</text>'
        f'<text x="342" y="204" fill="#CBD5E1" font-size="8" text-anchor="middle">Capsid protein coat</text>'
        f'<text x="342" y="228" fill="#FCA5A5" font-size="7" font-weight="bold" text-anchor="middle">Obligate parasite</text>'
        f'</svg>'
    )


def _build_bacteriophage_svg(seed: int) -> str:
    r = random.Random(seed)
    sheath_color = r.choice(["#38BDF8", "#0284C7", "#0EA5E9"])
    dna_color = r.choice(["#F59E0B", "#FBBF24", "#F43F5E"])
    return (
        f'<svg viewBox="0 0 380 260" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">T4 Bacteriophage Structural Anatomy [Specimen {seed % 1000}]</text>'
        f'<polygon points="190,40 235,65 235,115 190,140 145,115 145,65" fill="#1E293B" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="190" y="75" fill="#F8FAFC" font-size="9" font-weight="bold" text-anchor="middle">Protein Capsid</text>'
        f'<path d="M 175,90 Q 190,75 205,90 T 190,110" fill="none" stroke="{dna_color}" stroke-width="2.5"/>'
        f'<text x="190" y="128" fill="{dna_color}" font-size="8" text-anchor="middle">Viral DNA Core</text>'
        f'<rect x="180" y="140" width="20" height="10" fill="#64748B"/>'
        f'<rect x="183" y="150" width="14" height="45" fill="{sheath_color}" stroke="#CBD5E1" stroke-width="1"/>'
        f'<line x1="183" y1="160" x2="197" y2="160" stroke="#0F172A" stroke-width="1.5"/>'
        f'<line x1="183" y1="170" x2="197" y2="170" stroke="#0F172A" stroke-width="1.5"/>'
        f'<line x1="183" y1="180" x2="197" y2="180" stroke="#0F172A" stroke-width="1.5"/>'
        f'<line x1="183" y1="190" x2="197" y2="190" stroke="#0F172A" stroke-width="1.5"/>'
        f'<polygon points="175,195 205,195 200,202 180,202" fill="#94A3B8"/>'
        f'<line x1="180" y1="202" x2="145" y2="235" stroke="#CBD5E1" stroke-width="2"/>'
        f'<line x1="145" y1="235" x2="135" y2="245" stroke="#CBD5E1" stroke-width="2"/>'
        f'<line x1="200" y1="202" x2="235" y2="235" stroke="#CBD5E1" stroke-width="2"/>'
        f'<line x1="235" y1="235" x2="245" y2="245" stroke="#CBD5E1" stroke-width="2"/>'
        f'<line x1="190" y1="202" x2="170" y2="245" stroke="#CBD5E1" stroke-width="1.5"/>'
        f'<line x1="190" y1="202" x2="210" y2="245" stroke="#CBD5E1" stroke-width="1.5"/>'
        f'<text x="80" y="170" fill="#38BDF8" font-size="8">Contractile Tail Sheath</text>'
        f'<line x1="130" y1="168" x2="180" y2="168" stroke="#38BDF8" stroke-dasharray="2"/>'
        f'<text x="295" y="210" fill="#CBD5E1" font-size="8">Baseplate &amp; Tail Pins</text>'
        f'<text x="295" y="235" fill="#CBD5E1" font-size="8">Tail Fibres (Docking)</text>'
        f'</svg>'
    )


def _build_hiv_structure_svg(seed: int) -> str:
    r = random.Random(seed)
    spike_color = r.choice(["#F43F5E", "#E11D48", "#FB7185"])
    return (
        f'<svg viewBox="0 0 380 260" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Human Immunodeficiency Virus (HIV) Ultrastructure</text>'
        f'<circle cx="190" cy="135" r="75" fill="#1E293B" stroke="#0284C7" stroke-width="4"/>'
        f'<circle cx="190" cy="135" r="68" fill="#1E293B" stroke="#38BDF8" stroke-width="2" stroke-dasharray="3"/>'
        f'<circle cx="190" cy="135" r="58" fill="#0F172A" stroke="#64748B" stroke-width="1.5"/>'
        f'<polygon points="190,95 215,115 210,165 170,165 165,115" fill="#334155" stroke="#F59E0B" stroke-width="2"/>'
        f'<path d="M 183,120 Q 188,135 183,150" fill="none" stroke="#F43F5E" stroke-width="2.5"/>'
        f'<path d="M 197,120 Q 192,135 197,150" fill="none" stroke="#F43F5E" stroke-width="2.5"/>'
        f'<circle cx="185" cy="153" r="3.5" fill="#10B981"/>'
        f'<circle cx="195" cy="153" r="3.5" fill="#10B981"/>'
        f'<circle cx="190" cy="56" r="4" fill="{spike_color}"/>'
        f'<line x1="190" y1="60" x2="190" y2="68" stroke="{spike_color}" stroke-width="2"/>'
        f'<circle cx="190" cy="214" r="4" fill="{spike_color}"/>'
        f'<line x1="190" y1="210" x2="190" y2="202" stroke="{spike_color}" stroke-width="2"/>'
        f'<circle cx="111" cy="135" r="4" fill="{spike_color}"/>'
        f'<line x1="115" y1="135" x2="123" y2="135" stroke="{spike_color}" stroke-width="2"/>'
        f'<circle cx="269" cy="135" r="4" fill="{spike_color}"/>'
        f'<line x1="265" y1="135" x2="257" y2="135" stroke="{spike_color}" stroke-width="2"/>'
        f'<circle cx="134" cy="79" r="4" fill="{spike_color}"/>'
        f'<circle cx="246" cy="79" r="4" fill="{spike_color}"/>'
        f'<circle cx="134" cy="191" r="4" fill="{spike_color}"/>'
        f'<circle cx="246" cy="191" r="4" fill="{spike_color}"/>'
        f'<text x="60" y="55" fill="{spike_color}" font-size="8">gp120 Glycoprotein</text>'
        f'<text x="45" y="100" fill="#0284C7" font-size="8">Lipid Bilayer Envelope</text>'
        f'<text x="290" y="115" fill="#F59E0B" font-size="8">p24 Capsid</text>'
        f'<text x="290" y="135" fill="#F43F5E" font-size="8">2x ssRNA strands</text>'
        f'<text x="290" y="155" fill="#10B981" font-size="8">Reverse Transcriptase</text>'
        f'<text x="190" y="248" fill="#94A3B8" font-size="9" text-anchor="middle">Retrovirus: transcribes viral RNA into DNA inside CD4+ T-lymphocytes</text>'
        f'</svg>'
    )


def _build_influenza_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Influenza Virion Architecture [Strain {seed % 1000}]</text>'
        f'<circle cx="190" cy="130" r="70" fill="#1E293B" stroke="#0284C7" stroke-width="3"/>'
        f'<circle cx="190" cy="130" r="62" fill="#0F172A" stroke="#64748B" stroke-width="1.5"/>'
        f'<circle cx="190" cy="56" r="4" fill="#38BDF8"/>'
        f'<line x1="190" y1="60" x2="190" y2="68" stroke="#38BDF8" stroke-width="2"/>'
        f'<rect x="210" y="58" width="6" height="6" fill="#F59E0B"/>'
        f'<line x1="213" y1="64" x2="213" y2="70" stroke="#F59E0B" stroke-width="2"/>'
        f'<circle cx="264" cy="130" r="4" fill="#38BDF8"/>'
        f'<rect x="250" y="150" width="6" height="6" fill="#F59E0B"/>'
        f'<circle cx="116" cy="130" r="4" fill="#38BDF8"/>'
        f'<rect x="125" y="100" width="6" height="6" fill="#F59E0B"/>'
        f'<line x1="165" y1="110" x2="215" y2="110" stroke="#EF4444" stroke-width="2"/>'
        f'<line x1="160" y1="120" x2="220" y2="120" stroke="#EF4444" stroke-width="2"/>'
        f'<line x1="165" y1="130" x2="215" y2="130" stroke="#EF4444" stroke-width="2"/>'
        f'<line x1="170" y1="140" x2="210" y2="140" stroke="#EF4444" stroke-width="2"/>'
        f'<line x1="175" y1="150" x2="205" y2="150" stroke="#EF4444" stroke-width="2"/>'
        f'<text x="65" y="70" fill="#38BDF8" font-size="8">Hemagglutinin (HA Spikes)</text>'
        f'<text x="280" y="70" fill="#F59E0B" font-size="8">Neuraminidase (NA Spikes)</text>'
        f'<text x="190" y="175" fill="#EF4444" font-size="8" text-anchor="middle">Segmented RNA Genome (8 Segments)</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Antigenic drift through point mutations necessitates annual vaccination</text>'
        f'</svg>'
    )


def _build_lytic_cycle_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 420 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="210" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Phage Lytic Replication Cycle [Flow {seed % 1000}]</text>'
        f'<rect x="15" y="45" width="70" height="75" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="50" y="62" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">1. Attachment</text>'
        f'<text x="50" y="85" fill="#CBD5E1" font-size="7" text-anchor="middle">Tail fibres bind</text>'
        f'<text x="50" y="100" fill="#CBD5E1" font-size="7" text-anchor="middle">bacterial wall</text>'
        f'<rect x="95" y="45" width="70" height="75" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="130" y="62" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">2. Penetration</text>'
        f'<text x="130" y="85" fill="#CBD5E1" font-size="7" text-anchor="middle">Sheath contracts</text>'
        f'<text x="130" y="100" fill="#CBD5E1" font-size="7" text-anchor="middle">DNA injected</text>'
        f'<rect x="175" y="45" width="70" height="75" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="210" y="62" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">3. Biosynthesis</text>'
        f'<text x="210" y="85" fill="#CBD5E1" font-size="7" text-anchor="middle">Host synthesises</text>'
        f'<text x="210" y="100" fill="#CBD5E1" font-size="7" text-anchor="middle">viral parts</text>'
        f'<rect x="255" y="45" width="70" height="75" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="290" y="62" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">4. Maturation</text>'
        f'<text x="290" y="85" fill="#CBD5E1" font-size="7" text-anchor="middle">Assembly of</text>'
        f'<text x="290" y="100" fill="#CBD5E1" font-size="7" text-anchor="middle">virion capsids</text>'
        f'<rect x="335" y="45" width="70" height="75" rx="6" fill="#1E293B" stroke="#EF4444"/>'
        f'<text x="370" y="62" fill="#EF4444" font-size="8" font-weight="bold" text-anchor="middle">5. Lysis</text>'
        f'<text x="370" y="85" fill="#CBD5E1" font-size="7" text-anchor="middle">Lysozyme bursts</text>'
        f'<text x="370" y="100" fill="#CBD5E1" font-size="7" text-anchor="middle">bacterial cell</text>'
        f'<path d="M 85,82 L 95,82" stroke="#38BDF8" stroke-width="2"/>'
        f'<path d="M 165,82 L 175,82" stroke="#38BDF8" stroke-width="2"/>'
        f'<path d="M 245,82 L 255,82" stroke="#38BDF8" stroke-width="2"/>'
        f'<path d="M 325,82 L 335,82" stroke="#EF4444" stroke-width="2"/>'
        f'<rect x="20" y="140" width="380" height="85" rx="6" fill="#0F172A" stroke="#334155"/>'
        f'<text x="210" y="165" fill="#F59E0B" font-size="9" font-weight="bold" text-anchor="middle">Contrast: Lysogenic Pathway</text>'
        f'<text x="210" y="185" fill="#94A3B8" font-size="8" text-anchor="middle">Viral DNA integrates into bacterial chromosome as an inactive prophage</text>'
        f'<text x="210" y="202" fill="#94A3B8" font-size="8" text-anchor="middle">Replicates harmlessly with bacterial genome until induced into lytic cycle</text>'
        f'</svg>'
    )


def _build_bacterial_morphology_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Major Bacterial Morphologies [Variant {seed % 1000}]</text>'
        f'<rect x="15" y="45" width="80" height="150" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="55" y="65" fill="#38BDF8" font-size="9" font-weight="bold" text-anchor="middle">Coccus</text>'
        f'<circle cx="55" cy="100" r="12" fill="#0284C7"/>'
        f'<circle cx="45" cy="125" r="12" fill="#0284C7"/>'
        f'<circle cx="65" cy="125" r="12" fill="#0284C7"/>'
        f'<text x="55" y="160" fill="#94A3B8" font-size="8" text-anchor="middle">Spherical</text>'
        f'<text x="55" y="175" fill="#CBD5E1" font-size="7" text-anchor="middle">e.g. Streptococcus</text>'
        f'<rect x="105" y="45" width="80" height="150" rx="6" fill="#1E293B" stroke="#10B981"/>'
        f'<text x="145" y="65" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Bacillus</text>'
        f'<rect x="125" y="90" width="40" height="16" rx="8" fill="#10B981"/>'
        f'<rect x="125" y="115" width="40" height="16" rx="8" fill="#10B981"/>'
        f'<text x="145" y="160" fill="#94A3B8" font-size="8" text-anchor="middle">Rod-shaped</text>'
        f'<text x="145" y="175" fill="#CBD5E1" font-size="7" text-anchor="middle">e.g. Lactobacillus</text>'
        f'<rect x="195" y="45" width="80" height="150" rx="6" fill="#1E293B" stroke="#F59E0B"/>'
        f'<text x="235" y="65" fill="#F59E0B" font-size="9" font-weight="bold" text-anchor="middle">Spirillum</text>'
        f'<path d="M 220,95 Q 235,105 235,115 T 250,125 T 235,135" fill="none" stroke="#F59E0B" stroke-width="3" stroke-linecap="round"/>'
        f'<text x="235" y="160" fill="#94A3B8" font-size="8" text-anchor="middle">Spiral / Helical</text>'
        f'<text x="235" y="175" fill="#CBD5E1" font-size="7" text-anchor="middle">e.g. Spirillum</text>'
        f'<rect x="285" y="45" width="80" height="150" rx="6" fill="#1E293B" stroke="#EC4899"/>'
        f'<text x="325" y="65" fill="#EC4899" font-size="9" font-weight="bold" text-anchor="middle">Vibrio</text>'
        f'<path d="M 315,100 C 335,105 335,125 320,135" fill="none" stroke="#EC4899" stroke-width="4" stroke-linecap="round"/>'
        f'<text x="325" y="160" fill="#94A3B8" font-size="8" text-anchor="middle">Comma-shaped</text>'
        f'<text x="325" y="175" fill="#CBD5E1" font-size="7" text-anchor="middle">e.g. Vibrio cholerae</text>'
        f'<text x="190" y="232" fill="#CBD5E1" font-size="9" text-anchor="middle">Unicellular prokaryotes enclosed by a peptidoglycan cell wall</text>'
        f'</svg>'
    )


def _build_bacterial_ultrastructure_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 260" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="200" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Bacillus Bacterial Ultrastructure [Slide {seed % 1000}]</text>'
        f'<rect x="60" y="60" width="240" height="120" rx="60" fill="#1E293B" stroke="#047857" stroke-width="7"/>'
        f'<rect x="65" y="65" width="230" height="110" rx="55" fill="#1E293B" stroke="#10B981" stroke-width="3"/>'
        f'<rect x="70" y="70" width="220" height="100" rx="50" fill="#0F172A" stroke="#0284C7" stroke-width="2"/>'
        f'<path d="M 130,120 C 150,90 200,90 220,110 C 230,130 190,150 160,135 Z" fill="none" stroke="#F59E0B" stroke-width="2.5"/>'
        f'<text x="175" y="125" fill="#F59E0B" font-size="9" font-weight="bold" text-anchor="middle">Nucleoid DNA</text>'
        f'<circle cx="115" cy="140" r="8" fill="none" stroke="#EC4899" stroke-width="2"/>'
        f'<circle cx="115" cy="140" r="1.5" fill="#EC4899"/>'
        f'<circle cx="240" cy="95" r="2.5" fill="#38BDF8"/>'
        f'<circle cx="250" cy="110" r="2.5" fill="#38BDF8"/>'
        f'<circle cx="230" cy="130" r="2.5" fill="#38BDF8"/>'
        f'<circle cx="105" cy="100" r="2.5" fill="#38BDF8"/>'
        f'<path d="M 60,120 C 20,110 30,150 10,135" fill="none" stroke="#CBD5E1" stroke-width="2.5"/>'
        f'<text x="35" y="100" fill="#CBD5E1" font-size="8">Flagellum</text>'
        f'<text x="315" y="75" fill="#047857" font-size="8">Slime Capsule</text>'
        f'<text x="315" y="95" fill="#10B981" font-size="8">Peptidoglycan Cell Wall</text>'
        f'<text x="315" y="115" fill="#0284C7" font-size="8">Plasma Membrane</text>'
        f'<text x="315" y="135" fill="#EC4899" font-size="8">Plasmid Ring</text>'
        f'<text x="315" y="155" fill="#38BDF8" font-size="8">70S Ribosomes</text>'
        f'<text x="200" y="240" fill="#94A3B8" font-size="9" text-anchor="middle">Prokaryotic: lack of nuclear envelope and membrane-bound organelles</text>'
        f'</svg>'
    )


def _build_plasmid_transfer_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Bacterial Conjugation &amp; Plasmid Transfer</text>'
        f'<rect x="25" y="60" width="130" height="90" rx="20" fill="#1E293B" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="90" y="80" fill="#38BDF8" font-size="9" font-weight="bold" text-anchor="middle">Donor Bacterium (F+)</text>'
        f'<path d="M 50,110 Q 70,95 90,110 T 60,130" fill="none" stroke="#F59E0B" stroke-width="2"/>'
        f'<circle cx="120" cy="115" r="9" fill="none" stroke="#EC4899" stroke-width="2.5"/>'
        f'<line x1="155" y1="105" x2="225" y2="105" stroke="#CBD5E1" stroke-width="4"/>'
        f'<line x1="155" y1="105" x2="225" y2="105" stroke="#F43F5E" stroke-width="1.5" stroke-dasharray="3"/>'
        f'<text x="190" y="95" fill="#CBD5E1" font-size="8" text-anchor="middle">Sex Pilus (Bridge)</text>'
        f'<rect x="225" y="60" width="130" height="90" rx="20" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="290" y="80" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Recipient Bacterium (F-)</text>'
        f'<path d="M 260,110 Q 280,95 300,110 T 270,130" fill="none" stroke="#F59E0B" stroke-width="2"/>'
        f'<circle cx="240" cy="115" r="5" fill="none" stroke="#EC4899" stroke-width="1.5" stroke-dasharray="2"/>'
        f'<text x="90" y="175" fill="#EC4899" font-size="8" text-anchor="middle">Resistance Plasmid (R-factor)</text>'
        f'<text x="290" y="175" fill="#10B981" font-size="8" text-anchor="middle">Acquires Antibiotic Resistance</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Horizontal gene transfer accelerates spread of multidrug resistance</text>'
        f'</svg>'
    )


def _build_flagellum_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Bacterial Flagellum: Rotary Motor Complex</text>'
        f'<line x1="20" y1="130" x2="360" y2="130" stroke="#10B981" stroke-width="4"/>'
        f'<text x="60" y="122" fill="#10B981" font-size="8">Peptidoglycan Cell Wall</text>'
        f'<line x1="20" y1="155" x2="360" y2="155" stroke="#0284C7" stroke-width="4"/>'
        f'<text x="60" y="150" fill="#0284C7" font-size="8">Plasma Membrane</text>'
        f'<rect x="180" y="120" width="20" height="45" fill="#64748B"/>'
        f'<ellipse cx="190" cy="130" rx="16" ry="5" fill="#F59E0B"/>'
        f'<ellipse cx="190" cy="155" rx="16" ry="5" fill="#F59E0B"/>'
        f'<path d="M 183,120 Q 183,90 197,75" fill="none" stroke="#CBD5E1" stroke-width="6"/>'
        f'<path d="M 197,75 C 220,60 170,30 200,10" fill="none" stroke="#38BDF8" stroke-width="5" stroke-linecap="round"/>'
        f'<text x="240" y="45" fill="#38BDF8" font-size="8">Helical Flagellin Filament</text>'
        f'<text x="240" y="90" fill="#CBD5E1" font-size="8">Curved Hook</text>'
        f'<text x="240" y="145" fill="#F59E0B" font-size="8">Basal Rotary Motor Rings</text>'
        f'<text x="190" y="200" fill="#F87171" font-size="8" text-anchor="middle">Driven by trans-membrane proton gradient (H+ influx)</text>'
        f'<text x="190" y="235" fill="#94A3B8" font-size="9" text-anchor="middle">Counter-clockwise rotation produces forward swimming runs</text>'
        f'</svg>'
    )


def _build_binary_fission_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="200" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Bacterial Binary Fission Progression</text>'
        f'<rect x="20" y="45" width="75" height="40" rx="15" fill="#1E293B" stroke="#0284C7" stroke-width="1.5"/>'
        f'<circle cx="57" cy="65" r="7" fill="none" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="57" y="105" fill="#38BDF8" font-size="8" text-anchor="middle">1. DNA Replicates</text>'
        f'<rect x="115" y="45" width="85" height="40" rx="15" fill="#1E293B" stroke="#0284C7" stroke-width="1.5"/>'
        f'<circle cx="140" cy="65" r="7" fill="none" stroke="#F59E0B" stroke-width="2"/>'
        f'<circle cx="175" cy="65" r="7" fill="none" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="157" y="105" fill="#38BDF8" font-size="8" text-anchor="middle">2. Cell Elongates</text>'
        f'<path d="M 220,45 L 290,45 A 20,20 0 0,1 310,65 A 20,20 0 0,1 290,85 L 220,85 A 20,20 0 0,1 200,65 A 20,20 0 0,1 220,45" fill="#1E293B" stroke="#0284C7" stroke-width="1.5"/>'
        f'<line x1="255" y1="45" x2="255" y2="58" stroke="#10B981" stroke-width="2"/>'
        f'<line x1="255" y1="72" x2="255" y2="85" stroke="#10B981" stroke-width="2"/>'
        f'<circle cx="230" cy="65" r="6" fill="none" stroke="#F59E0B" stroke-width="2"/>'
        f'<circle cx="280" cy="65" r="6" fill="none" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="255" y="105" fill="#10B981" font-size="8" text-anchor="middle">3. Septum Ingrowth</text>'
        f'<rect x="325" y="35" width="60" height="28" rx="10" fill="#1E293B" stroke="#10B981" stroke-width="1.5"/>'
        f'<circle cx="355" cy="49" r="5" fill="none" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<rect x="325" y="70" width="60" height="28" rx="10" fill="#1E293B" stroke="#10B981" stroke-width="1.5"/>'
        f'<circle cx="355" cy="84" r="5" fill="none" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="355" y="115" fill="#10B981" font-size="8" text-anchor="middle">4. Two Clones</text>'
        f'<rect x="25" y="140" width="350" height="85" rx="6" fill="#0F172A" stroke="#334155"/>'
        f'<text x="200" y="165" fill="#F8FAFC" font-size="9" font-weight="bold" text-anchor="middle">Exponential Growth Kinetics (Generation Time G)</text>'
        f'<text x="200" y="185" fill="#CBD5E1" font-size="8" text-anchor="middle">Population doubles every 20-30 min under optimal warmth and nutrients</text>'
        f'<text x="200" y="205" fill="#38BDF8" font-size="8" text-anchor="middle">Asexual process yielding genetically identical daughter cells</text>'
        f'</svg>'
    )


def _build_endospore_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Bacillus Bacterial Endospore Dormancy</text>'
        f'<rect x="30" y="60" width="230" height="100" rx="40" fill="#1E293B" stroke="#64748B" stroke-width="2"/>'
        f'<text x="90" y="105" fill="#94A3B8" font-size="8" text-anchor="middle">Mother Cell (Sporangium)</text>'
        f'<circle cx="200" cy="110" r="32" fill="#334155" stroke="#F59E0B" stroke-width="4"/>'
        f'<circle cx="200" cy="110" r="22" fill="#451A03" stroke="#FDE047" stroke-width="2"/>'
        f'<circle cx="200" cy="110" r="10" fill="#0F172A" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="200" y="113" fill="#38BDF8" font-size="6" text-anchor="middle">DNA</text>'
        f'<text x="295" y="90" fill="#F59E0B" font-size="8">Keratin Protein Coat</text>'
        f'<text x="295" y="110" fill="#FDE047" font-size="8">Peptidoglycan Cortex</text>'
        f'<text x="295" y="130" fill="#38BDF8" font-size="8">Core with Dipicolinic Acid</text>'
        f'<text x="190" y="195" fill="#F87171" font-size="8" text-anchor="middle">Extreme resistance to boiling (100°C), UV radiation, chemical disinfectants</text>'
        f'<text x="190" y="228" fill="#CBD5E1" font-size="9" text-anchor="middle">Germinates into active vegetative cell once moisture &amp; food return</text>'
        f'</svg>'
    )


def _build_bacterial_nutrition_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="200" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Bacterial Nutritional Classifications</text>'
        f'<rect x="20" y="45" width="170" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="105" y="68" fill="#10B981" font-size="10" font-weight="bold" text-anchor="middle">Autotrophic Bacteria</text>'
        f'<text x="105" y="90" fill="#F8FAFC" font-size="8" font-weight="bold">1. Photoautotrophs:</text>'
        f'<text x="105" y="105" fill="#94A3B8" font-size="7">Sunlight + CO2 (Cyanobacteria)</text>'
        f'<text x="105" y="130" fill="#F8FAFC" font-size="8" font-weight="bold">2. Chemoautotrophs:</text>'
        f'<text x="105" y="145" fill="#94A3B8" font-size="7">Inorganic oxidation (Nitrobacter)</text>'
        f'<text x="105" y="160" fill="#94A3B8" font-size="7">Ammonia -&gt; Nitrites -&gt; Nitrates</text>'
        f'<rect x="210" y="45" width="170" height="150" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="295" y="68" fill="#F59E0B" font-size="10" font-weight="bold" text-anchor="middle">Heterotrophic Bacteria</text>'
        f'<text x="295" y="90" fill="#F8FAFC" font-size="8" font-weight="bold">1. Saprotrophs (Decomposers):</text>'
        f'<text x="295" y="105" fill="#94A3B8" font-size="7">Digest dead organic remains</text>'
        f'<text x="295" y="125" fill="#F8FAFC" font-size="8" font-weight="bold">2. Parasites (Pathogens):</text>'
        f'<text x="295" y="140" fill="#94A3B8" font-size="7">Feed on living hosts e.g. TB</text>'
        f'<text x="295" y="160" fill="#F8FAFC" font-size="8" font-weight="bold">3. Mutualists (Symbionts):</text>'
        f'<text x="295" y="175" fill="#94A3B8" font-size="7">Beneficial partners e.g. E. coli</text>'
        f'<text x="200" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Vast metabolic diversity drives biosphere carbon and nitrogen recycling</text>'
        f'</svg>'
    )


def _build_protista_overview_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Kingdom Protista: Polyphyletic Eukaryotic Triad</text>'
        f'<rect x="15" y="45" width="105" height="150" rx="8" fill="#1E293B" stroke="#0284C7" stroke-width="1.5"/>'
        f'<text x="67" y="68" fill="#38BDF8" font-size="9" font-weight="bold" text-anchor="middle">Protozoa</text>'
        f'<text x="67" y="85" fill="#94A3B8" font-size="7" text-anchor="middle">(Animal-like)</text>'
        f'<text x="67" y="110" fill="#CBD5E1" font-size="8" text-anchor="middle">Amoeba</text>'
        f'<text x="67" y="125" fill="#CBD5E1" font-size="8" text-anchor="middle">Paramecium</text>'
        f'<text x="67" y="150" fill="#F59E0B" font-size="7" text-anchor="middle">Heterotrophic</text>'
        f'<text x="67" y="165" fill="#F59E0B" font-size="7" text-anchor="middle">Motile by cilia/pseudopodia</text>'
        f'<rect x="135" y="45" width="105" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="187" y="68" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Protist Algae</text>'
        f'<text x="187" y="85" fill="#94A3B8" font-size="7" text-anchor="middle">(Plant-like)</text>'
        f'<text x="187" y="110" fill="#CBD5E1" font-size="8" text-anchor="middle">Diatoms</text>'
        f'<text x="187" y="125" fill="#CBD5E1" font-size="8" text-anchor="middle">Spirogyra / Seaweed</text>'
        f'<text x="187" y="150" fill="#10B981" font-size="7" text-anchor="middle">Photosynthetic</text>'
        f'<text x="187" y="165" fill="#10B981" font-size="7" text-anchor="middle">Produce oceanic O2</text>'
        f'<rect x="255" y="45" width="105" height="150" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="307" y="68" fill="#F59E0B" font-size="9" font-weight="bold" text-anchor="middle">Slime Moulds</text>'
        f'<text x="307" y="85" fill="#94A3B8" font-size="7" text-anchor="middle">(Fungus-like)</text>'
        f'<text x="307" y="110" fill="#CBD5E1" font-size="8" text-anchor="middle">Plasmodial moulds</text>'
        f'<text x="307" y="130" fill="#CBD5E1" font-size="8" text-anchor="middle">Cellular moulds</text>'
        f'<text x="307" y="150" fill="#F59E0B" font-size="7" text-anchor="middle">Saprotrophic</text>'
        f'<text x="307" y="165" fill="#F59E0B" font-size="7" text-anchor="middle">Produce spores</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Defined by exclusion: eukaryotes lacking true multicellular tissue differentiation</text>'
        f'</svg>'
    )


def _build_amoeba_anatomy_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Amoeba proteus Cytological Anatomy [Specimen {seed % 1000}]</text>'
        f'<path d="M 90,80 C 40,110 50,160 80,180 C 120,200 170,190 200,210 C 250,220 300,180 310,140 C 320,100 270,70 230,85 C 190,60 130,50 90,80 Z" fill="#1E293B" stroke="#0284C7" stroke-width="2.5"/>'
        f'<circle cx="160" cy="120" r="18" fill="#334155" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="160" y="124" fill="#F59E0B" font-size="8" text-anchor="middle">Nucleus</text>'
        f'<circle cx="230" cy="140" r="14" fill="#0284C7" opacity="0.6"/>'
        f'<circle cx="230" cy="140" r="14" fill="none" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="230" y="144" fill="#F8FAFC" font-size="7" text-anchor="middle">Contractile Vacuole</text>'
        f'<circle cx="120" cy="155" r="9" fill="#10B981" opacity="0.5"/>'
        f'<text x="120" y="158" fill="#F8FAFC" font-size="6" text-anchor="middle">Food Vacuole</text>'
        f'<text x="50" y="140" fill="#38BDF8" font-size="8">Pseudopodium</text>'
        f'<text x="250" y="195" fill="#94A3B8" font-size="7">Endoplasm (Granular)</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Contractile vacuole pumps out water to prevent osmotic lysis</text>'
        f'</svg>'
    )


def _build_paramecium_anatomy_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Paramecium caudatum Slipper Anatomy</text>'
        f'<ellipse cx="190" cy="125" rx="110" ry="45" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<path d="M 80,125 L 75,120 M 95,95 L 90,88 M 140,82 L 138,74 M 190,80 L 190,72 M 240,82 L 242,74 M 285,95 L 290,88 M 300,125 L 305,125 M 285,155 L 290,162 M 240,168 L 242,176 M 190,170 L 190,178 M 140,168 L 138,176 M 95,155 L 90,162" stroke="#FDE047" stroke-width="2"/>'
        f'<ellipse cx="195" cy="115" rx="20" ry="12" fill="#334155" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="195" y="118" fill="#F59E0B" font-size="7" text-anchor="middle">Macronucleus</text>'
        f'<circle cx="215" cy="128" r="4" fill="#EC4899"/>'
        f'<text x="235" y="132" fill="#EC4899" font-size="6">Micronucleus</text>'
        f'<path d="M 170,125 C 160,135 155,145 150,155" fill="none" stroke="#38BDF8" stroke-width="3"/>'
        f'<text x="130" y="145" fill="#38BDF8" font-size="7">Oral Groove</text>'
        f'<circle cx="120" cy="115" r="10" fill="none" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="120" y="118" fill="#38BDF8" font-size="6" text-anchor="middle">Vacuole</text>'
        f'<circle cx="260" cy="125" r="10" fill="none" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Cilia beat synchronously for forward swimming and food sweeping</text>'
        f'</svg>'
    )


def _build_euglena_anatomy_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Euglena gracilis Mixotrophic Architecture</text>'
        f'<ellipse cx="200" cy="130" rx="90" ry="35" fill="#1E293B" stroke="#10B981" stroke-width="2.5"/>'
        f'<path d="M 110,130 C 80,120 70,80 50,60" fill="none" stroke="#FDE047" stroke-width="2.5"/>'
        f'<text x="50" y="52" fill="#FDE047" font-size="8">Locomotory Flagellum</text>'
        f'<circle cx="125" cy="120" r="5" fill="#EF4444"/>'
        f'<text x="125" y="110" fill="#EF4444" font-size="7" text-anchor="middle">Stigma (Eyespot)</text>'
        f'<circle cx="220" cy="130" r="16" fill="#334155" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="220" y="134" fill="#F59E0B" font-size="7" text-anchor="middle">Nucleus</text>'
        f'<ellipse cx="170" cy="125" rx="10" ry="5" fill="#10B981" opacity="0.8"/>'
        f'<ellipse cx="255" cy="120" rx="10" ry="5" fill="#10B981" opacity="0.8"/>'
        f'<ellipse cx="185" cy="145" rx="10" ry="5" fill="#10B981" opacity="0.8"/>'
        f'<text x="255" y="145" fill="#10B981" font-size="7">Chloroplasts</text>'
        f'<text x="190" y="232" fill="#CBD5E1" font-size="9" text-anchor="middle">Mixotrophic: photosynthesises in light; absorbs dissolved organics in dark</text>'
        f'</svg>'
    )


def _build_phytoplankton_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Marine Phytoplankton: Diatoms &amp; Dinoflagellates</text>'
        f'<rect x="25" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="100" y="68" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Diatoms (Bacillariophyta)</text>'
        f'<ellipse cx="100" cy="115" rx="45" ry="18" fill="#0F172A" stroke="#F59E0B" stroke-width="2"/>'
        f'<line x1="60" y1="115" x2="140" y2="115" stroke="#F59E0B" stroke-width="1.5" stroke-dasharray="2"/>'
        f'<text x="100" y="155" fill="#CBD5E1" font-size="8" text-anchor="middle">Silica (SiO2) Frustule Shell</text>'
        f'<rect x="205" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="280" y="68" fill="#10B981" font-size="10" font-weight="bold" text-anchor="middle">Dinoflagellates</text>'
        f'<polygon points="280,85 310,115 280,145 250,115" fill="#0F172A" stroke="#10B981" stroke-width="2"/>'
        f'<line x1="250" y1="115" x2="310" y2="115" stroke="#FDE047" stroke-width="2"/>'
        f'<text x="280" y="165" fill="#CBD5E1" font-size="8" text-anchor="middle">Cellulose Thecal Plates</text>'
        f'<text x="190" y="230" fill="#38BDF8" font-size="9" text-anchor="middle">Oceanic primary producers generating over 50% of planetary oxygen</text>'
        f'</svg>'
    )


def _build_gelidium_agar_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Gelidium Red Seaweed &amp; Agar Production</text>'
        f'<rect x="20" y="45" width="160" height="150" rx="8" fill="#1E293B" stroke="#F43F5E" stroke-width="2"/>'
        f'<text x="100" y="68" fill="#F43F5E" font-size="9" font-weight="bold" text-anchor="middle">Gelidium pristoides (Rhodophyta)</text>'
        f'<path d="M 100,170 Q 90,140 100,120 Q 80,100 85,85 M 100,120 Q 120,100 115,85" fill="none" stroke="#F43F5E" stroke-width="3" stroke-linecap="round"/>'
        f'<text x="100" y="185" fill="#94A3B8" font-size="7" text-anchor="middle">Intertidal Rocky Reefs (SA Coast)</text>'
        f'<rect x="200" y="45" width="160" height="150" rx="8" fill="#1E293B" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="280" y="68" fill="#38BDF8" font-size="9" font-weight="bold" text-anchor="middle">Microbiological Agar-Agar</text>'
        f'<ellipse cx="280" cy="115" rx="45" ry="20" fill="#334155" stroke="#38BDF8" stroke-width="2"/>'
        f'<ellipse cx="280" cy="113" rx="40" ry="16" fill="#F59E0B" opacity="0.7"/>'
        f'<text x="280" y="155" fill="#CBD5E1" font-size="8" text-anchor="middle">Solidifying Nutrient Matrix</text>'
        f'<text x="280" y="170" fill="#94A3B8" font-size="7" text-anchor="middle">Melts at 85°C; gels at 40°C</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Inert polysaccharide not degraded by most cultured microorganisms</text>'
        f'</svg>'
    )


def _build_fungi_hyphae_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Kingdom Fungi: Hyphae &amp; Chitinous Wall Architecture</text>'
        f'<rect x="20" y="55" width="340" height="50" rx="8" fill="#1E293B" stroke="#D97706" stroke-width="3"/>'
        f'<text x="35" y="50" fill="#D97706" font-size="8">Chitin Cell Wall</text>'
        f'<line x1="120" y1="55" x2="120" y2="105" stroke="#D97706" stroke-width="2.5"/>'
        f'<line x1="220" y1="55" x2="220" y2="105" stroke="#D97706" stroke-width="2.5"/>'
        f'<circle cx="70" cy="80" r="7" fill="#F59E0B"/>'
        f'<circle cx="170" cy="80" r="7" fill="#F59E0B"/>'
        f'<circle cx="270" cy="80" r="7" fill="#F59E0B"/>'
        f'<text x="190" y="130" fill="#F59E0B" font-size="8" text-anchor="middle">Septate Hypha with Central Pores &amp; Nuclei</text>'
        f'<path d="M 60,165 Q 120,150 180,180 T 320,165 M 100,160 Q 140,210 240,200" fill="none" stroke="#FDE047" stroke-width="2"/>'
        f'<text x="190" y="225" fill="#CBD5E1" font-size="8" text-anchor="middle">Interwoven Mycelium Network Exploring Substrate</text>'
        f'</svg>'
    )


def _build_rhizopus_anatomy_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Rhizopus stolonifer (Black Bread Mould) Morphology</text>'
        f'<line x1="20" y1="170" x2="360" y2="170" stroke="#78350F" stroke-width="4"/>'
        f'<text x="50" y="165" fill="#A16207" font-size="8">Bread Substrate</text>'
        f'<path d="M 60,150 Q 140,130 220,150" fill="none" stroke="#F59E0B" stroke-width="3"/>'
        f'<text x="140" y="135" fill="#F59E0B" font-size="8">Horizontal Stolon</text>'
        f'<line x1="100" y1="170" x2="100" y2="80" stroke="#CBD5E1" stroke-width="2.5"/>'
        f'<circle cx="100" cy="70" r="16" fill="#1E293B" stroke="#0F172A" stroke-width="2"/>'
        f'<circle cx="100" cy="70" r="14" fill="#0F172A"/>'
        f'<text x="100" y="45" fill="#CBD5E1" font-size="8" text-anchor="middle">Mature Sporangium</text>'
        f'<text x="100" y="55" fill="#94A3B8" font-size="7" text-anchor="middle">(Black Spores)</text>'
        f'<path d="M 100,170 L 90,195 M 100,170 L 100,205 M 100,170 L 115,195 M 90,195 L 80,215" stroke="#F59E0B" stroke-width="2" fill="none"/>'
        f'<text x="145" y="205" fill="#F59E0B" font-size="8">Rhizoids (Enzymatic Absorption)</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Sporangiophore elevates sporangium into air currents for dispersal</text>'
        f'</svg>'
    )


def _build_yeast_budding_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Saccharomyces cerevisiae: Asymmetric Budding</text>'
        f'<ellipse cx="140" cy="130" rx="45" ry="35" fill="#1E293B" stroke="#F59E0B" stroke-width="2.5"/>'
        f'<circle cx="140" cy="130" r="12" fill="#334155" stroke="#FDE047" stroke-width="1.5"/>'
        f'<ellipse cx="205" cy="100" rx="22" ry="18" fill="#1E293B" stroke="#F59E0B" stroke-width="2"/>'
        f'<circle cx="205" cy="100" r="6" fill="#334155" stroke="#FDE047" stroke-width="1.5"/>'
        f'<ellipse cx="238" cy="80" rx="12" ry="10" fill="#1E293B" stroke="#F59E0B" stroke-width="1.5" stroke-dasharray="2"/>'
        f'<text x="140" y="180" fill="#F59E0B" font-size="8" text-anchor="middle">Mother Yeast Cell</text>'
        f'<text x="210" y="60" fill="#FDE047" font-size="8">Daughter Bud</text>'
        f'<text x="105" y="105" fill="#CBD5E1" font-size="7">Bud Scar</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Unicellular ascomycete fungus reproducing asexually via mitosis and budding</text>'
        f'</svg>'
    )


def _build_saprotrophic_digestion_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Fungal Saprotrophic Extracellular Digestion</text>'
        f'<rect x="30" y="50" width="320" height="40" rx="8" fill="#1E293B" stroke="#D97706" stroke-width="2"/>'
        f'<text x="190" y="75" fill="#FDE047" font-size="9" font-weight="bold" text-anchor="middle">Fungal Hypha Tip</text>'
        f'<line x1="80" y1="90" x2="80" y2="125" stroke="#EF4444" stroke-width="2" stroke-dasharray="3"/>'
        f'<line x1="190" y1="90" x2="190" y2="125" stroke="#EF4444" stroke-width="2" stroke-dasharray="3"/>'
        f'<line x1="300" y1="90" x2="300" y2="125" stroke="#EF4444" stroke-width="2" stroke-dasharray="3"/>'
        f'<text x="190" y="115" fill="#EF4444" font-size="8" text-anchor="middle">Exoenzymes Secreted (Amylases, Proteases, Cellulases)</text>'
        f'<rect x="30" y="135" width="320" height="50" rx="6" fill="#78350F" opacity="0.8"/>'
        f'<text x="190" y="165" fill="#FEF3C7" font-size="9" font-weight="bold" text-anchor="middle">Insoluble Organic Substrate (Dead Plant / Animal Matter)</text>'
        f'<line x1="120" y1="135" x2="120" y2="90" stroke="#10B981" stroke-width="2"/>'
        f'<line x1="240" y1="135" x2="240" y2="90" stroke="#10B981" stroke-width="2"/>'
        f'<text x="190" y="210" fill="#10B981" font-size="8" text-anchor="middle">Soluble Monomers (Glucose, Amino Acids) Absorbed</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Extracellular enzymatic breakdown precedes absorptive nutrition</text>'
        f'</svg>'
    )


def _build_decomposers_cycle_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Microbial Decomposers in Nutrient Cycling</text>'
        f'<rect x="25" y="50" width="100" height="40" rx="6" fill="#1E293B" stroke="#10B981"/>'
        f'<text x="75" y="75" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Living Plants</text>'
        f'<rect x="255" y="50" width="100" height="40" rx="6" fill="#1E293B" stroke="#38BDF8"/>'
        f'<text x="305" y="75" fill="#38BDF8" font-size="9" font-weight="bold" text-anchor="middle">Living Animals</text>'
        f'<rect x="130" y="115" width="120" height="45" rx="6" fill="#1E293B" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="190" y="135" fill="#F59E0B" font-size="9" font-weight="bold" text-anchor="middle">Dead Organic Wastes</text>'
        f'<text x="190" y="150" fill="#94A3B8" font-size="7" text-anchor="middle">(Detritus / Faeces)</text>'
        f'<rect x="110" y="180" width="160" height="40" rx="6" fill="#1E293B" stroke="#EC4899" stroke-width="2"/>'
        f'<text x="190" y="198" fill="#EC4899" font-size="9" font-weight="bold" text-anchor="middle">Bacteria &amp; Fungi Decomposers</text>'
        f'<text x="190" y="212" fill="#CBD5E1" font-size="7" text-anchor="middle">Mineralise to Nitrates &amp; Phosphates</text>'
        f'<path d="M 75,90 L 135,120" stroke="#64748B" stroke-width="1.5"/>'
        f'<path d="M 305,90 L 245,120" stroke="#64748B" stroke-width="1.5"/>'
        f'<path d="M 190,160 L 190,180" stroke="#64748B" stroke-width="2"/>'
        f'<path d="M 110,200 Q 20,200 40,90" fill="none" stroke="#10B981" stroke-width="2"/>'
        f'<text x="30" y="145" fill="#10B981" font-size="7" transform="rotate(-90 30 145)">Root Absorption</text>'
        f'</svg>'
    )


def _build_nitrogen_cycle_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="200" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Microbial Steps of the Nitrogen Cycle</text>'
        f'<rect x="140" y="40" width="120" height="30" rx="6" fill="#1E293B" stroke="#38BDF8"/>'
        f'<text x="200" y="60" fill="#38BDF8" font-size="9" font-weight="bold" text-anchor="middle">Atmospheric N2 (78%)</text>'
        f'<rect x="20" y="100" width="110" height="40" rx="6" fill="#1E293B" stroke="#10B981"/>'
        f'<text x="75" y="118" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">Rhizobium</text>'
        f'<text x="75" y="132" fill="#94A3B8" font-size="7" text-anchor="middle">Legume Root Nodules</text>'
        f'<rect x="150" y="110" width="100" height="35" rx="6" fill="#1E293B" stroke="#F59E0B"/>'
        f'<text x="200" y="132" fill="#F59E0B" font-size="8" font-weight="bold" text-anchor="middle">Ammonia (NH3 / NH4+)</text>'
        f'<rect x="270" y="110" width="110" height="35" rx="6" fill="#1E293B" stroke="#06B6D4"/>'
        f'<text x="325" y="126" fill="#06B6D4" font-size="8" font-weight="bold" text-anchor="middle">Nitrosomonas</text>'
        f'<text x="325" y="138" fill="#94A3B8" font-size="7" text-anchor="middle">Converts to Nitrites (NO2-)</text>'
        f'<rect x="270" y="170" width="110" height="35" rx="6" fill="#1E293B" stroke="#10B981"/>'
        f'<text x="325" y="186" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">Nitrobacter</text>'
        f'<text x="325" y="198" fill="#94A3B8" font-size="7" text-anchor="middle">Produces Nitrates (NO3-)</text>'
        f'<rect x="20" y="170" width="110" height="35" rx="6" fill="#1E293B" stroke="#EF4444"/>'
        f'<text x="75" y="186" fill="#EF4444" font-size="8" font-weight="bold" text-anchor="middle">Denitrifiers</text>'
        f'<text x="75" y="198" fill="#94A3B8" font-size="7" text-anchor="middle">Returns N2 to air</text>'
        f'<text x="200" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Higher plants absorb nitrogen solely as soluble soil nitrates (NO3-)</text>'
        f'</svg>'
    )


def _build_symbiotic_triad_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">The Symbiotic Triad: Interaction Matrix</text>'
        f'<rect x="20" y="45" width="105" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="72" y="70" fill="#10B981" font-size="10" font-weight="bold" text-anchor="middle">Mutualism</text>'
        f'<text x="72" y="95" fill="#F8FAFC" font-size="14" font-weight="bold" text-anchor="middle">( + / + )</text>'
        f'<text x="72" y="125" fill="#CBD5E1" font-size="8" text-anchor="middle">Both species benefit</text>'
        f'<text x="72" y="150" fill="#94A3B8" font-size="7" text-anchor="middle">e.g. Rhizobium &amp; beans</text>'
        f'<text x="72" y="165" fill="#94A3B8" font-size="7" text-anchor="middle">e.g. Lichen (alga + fungus)</text>'
        f'<rect x="137" y="45" width="105" height="150" rx="8" fill="#1E293B" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="190" y="70" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Commensalism</text>'
        f'<text x="190" y="95" fill="#F8FAFC" font-size="14" font-weight="bold" text-anchor="middle">( + / 0 )</text>'
        f'<text x="190" y="125" fill="#CBD5E1" font-size="8" text-anchor="middle">One benefits; other</text>'
        f'<text x="190" y="138" fill="#CBD5E1" font-size="8" text-anchor="middle">unaffected (neutral)</text>'
        f'<text x="190" y="160" fill="#94A3B8" font-size="7" text-anchor="middle">e.g. harmless skin flora</text>'
        f'<rect x="255" y="45" width="105" height="150" rx="8" fill="#1E293B" stroke="#EF4444" stroke-width="2"/>'
        f'<text x="307" y="70" fill="#EF4444" font-size="10" font-weight="bold" text-anchor="middle">Parasitism</text>'
        f'<text x="307" y="95" fill="#F8FAFC" font-size="14" font-weight="bold" text-anchor="middle">( + / - )</text>'
        f'<text x="307" y="125" fill="#CBD5E1" font-size="8" text-anchor="middle">Parasite benefits;</text>'
        f'<text x="307" y="138" fill="#CBD5E1" font-size="8" text-anchor="middle">host is harmed</text>'
        f'<text x="307" y="160" fill="#94A3B8" font-size="7" text-anchor="middle">e.g. Pathogens (TB, HIV)</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Living together of two or more distinct biological species</text>'
        f'</svg>'
    )


# ---------------------------------------------------------------------------


def _build_lichen_anatomy_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Lichen Composite Cross-Section [Model {seed % 1000}]</text>'
        f'<rect x="40" y="45" width="300" height="25" rx="4" fill="#334155" stroke="#94A3B8"/>'
        f'<text x="190" y="61" fill="#F8FAFC" font-size="8" text-anchor="middle">Upper Cortex (Dense Protective Fungal Hyphae)</text>'
        f'<rect x="40" y="70" width="300" height="35" rx="2" fill="#064E3B" stroke="#10B981"/>'
        f'<circle cx="80" cy="87" r="7" fill="#10B981"/>'
        f'<circle cx="130" cy="87" r="7" fill="#10B981"/>'
        f'<circle cx="180" cy="87" r="7" fill="#10B981"/>'
        f'<circle cx="230" cy="87" r="7" fill="#10B981"/>'
        f'<circle cx="280" cy="87" r="7" fill="#10B981"/>'
        f'<text x="190" y="100" fill="#6EE7B7" font-size="8" text-anchor="middle">Photobiont Layer (Photosynthetic Green Algae / Cyanobacteria)</text>'
        f'<rect x="40" y="105" width="300" height="45" rx="2" fill="#1E293B" stroke="#64748B"/>'
        f'<text x="190" y="130" fill="#CBD5E1" font-size="8" text-anchor="middle">Medulla (Loosely Woven Fungal Hyphae Storing Water/Nutrients)</text>'
        f'<rect x="40" y="150" width="300" height="25" rx="4" fill="#334155" stroke="#94A3B8"/>'
        f'<text x="190" y="166" fill="#F8FAFC" font-size="8" text-anchor="middle">Lower Cortex with Anchoring Rhizines</text>'
        f'<path d="M 100,175 L 90,205 M 190,175 L 190,210 M 280,175 L 290,205" stroke="#D97706" stroke-width="2"/>'
        f'<text x="190" y="235" fill="#38BDF8" font-size="9" text-anchor="middle">Mutualism: fungus provides shelter &amp; minerals; alga provides photosynthetic sugars</text>'
        f'</svg>'
    )


def _build_mycorrhizae_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Mycorrhizal Fungal Association with Plant Roots</text>'
        f'<rect x="40" y="55" width="120" height="130" rx="8" fill="#1E293B" stroke="#64748B" stroke-width="2"/>'
        f'<text x="100" y="80" fill="#94A3B8" font-size="9" font-weight="bold" text-anchor="middle">Non-Mycorrhizal Root</text>'
        f'<rect x="90" y="95" width="20" height="80" fill="#78350F"/>'
        f'<text x="100" y="195" fill="#F87171" font-size="8" text-anchor="middle">Limited Root Surface Area</text>'
        f'<rect x="220" y="55" width="120" height="130" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="280" y="80" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Mycorrhizal Root</text>'
        f'<rect x="270" y="95" width="20" height="80" fill="#78350F"/>'
        f'<path d="M 270,110 Q 230,120 205,100 M 270,140 Q 215,150 195,140 M 290,110 Q 330,120 355,95 M 290,145 Q 340,160 360,145 M 280,175 Q 260,205 240,215 M 280,175 Q 300,205 320,215" stroke="#FDE047" stroke-width="2" fill="none"/>'
        f'<text x="280" y="195" fill="#10B981" font-size="8" text-anchor="middle">Extensive Hyphal Network</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Fungal hyphae increase root surface area 100-fold for phosphate &amp; water uptake</text>'
        f'</svg>'
    )


def _build_gut_microbiome_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Mutualistic Intestinal Microbiome: E. coli &amp; Ruminants</text>'
        f'<rect x="25" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="100" y="68" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Human Large Intestine</text>'
        f'<rect x="75" y="90" width="50" height="20" rx="10" fill="#10B981"/>'
        f'<text x="100" y="103" fill="#F8FAFC" font-size="8" text-anchor="middle">E. coli</text>'
        f'<text x="100" y="130" fill="#F59E0B" font-size="8" text-anchor="middle">Produces Vitamin K</text>'
        f'<text x="100" y="145" fill="#CBD5E1" font-size="7" text-anchor="middle">Essential for prothrombin</text>'
        f'<text x="100" y="157" fill="#CBD5E1" font-size="7" text-anchor="middle">&amp; blood clotting</text>'
        f'<text x="100" y="180" fill="#94A3B8" font-size="7" text-anchor="middle">Gains warmth &amp; undigested food</text>'
        f'<rect x="205" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="280" y="68" fill="#10B981" font-size="10" font-weight="bold" text-anchor="middle">Ruminant Herbivores</text>'
        f'<circle cx="280" cy="105" r="22" fill="#334155" stroke="#FDE047" stroke-width="1.5"/>'
        f'<text x="280" y="108" fill="#FDE047" font-size="8" text-anchor="middle">Rumen Chamber</text>'
        f'<text x="280" y="140" fill="#F59E0B" font-size="8" text-anchor="middle">Bacterial Cellulase</text>'
        f'<text x="280" y="155" fill="#CBD5E1" font-size="7" text-anchor="middle">Ferments cellulose into</text>'
        f'<text x="280" y="167" fill="#CBD5E1" font-size="7" text-anchor="middle">volatile fatty acids</text>'
        f'<text x="280" y="185" fill="#94A3B8" font-size="7" text-anchor="middle">Allows grass nutrition</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Endosymbiotic bacteria synthesize vital vitamins and digest tough plant fibres</text>'
        f'</svg>'
    )


def _build_alcoholic_fermentation_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="200" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Biotechnology: Yeast Alcoholic Fermentation Pathway</text>'
        f'<rect x="20" y="55" width="100" height="40" rx="6" fill="#1E293B" stroke="#F59E0B"/>'
        f'<text x="70" y="75" fill="#F59E0B" font-size="9" font-weight="bold" text-anchor="middle">Glucose (C6H12O6)</text>'
        f'<text x="70" y="88" fill="#94A3B8" font-size="7" text-anchor="middle">Substrate (Grape/Grain)</text>'
        f'<line x1="120" y1="75" x2="165" y2="75" stroke="#CBD5E1" stroke-width="2"/>'
        f'<rect x="165" y="45" width="70" height="60" rx="6" fill="#334155" stroke="#10B981" stroke-width="2"/>'
        f'<text x="200" y="65" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">Anaerobic</text>'
        f'<text x="200" y="78" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">Yeast Enzymes</text>'
        f'<text x="200" y="93" fill="#CBD5E1" font-size="7" text-anchor="middle">(Zymase)</text>'
        f'<line x1="235" y1="75" x2="280" y2="75" stroke="#CBD5E1" stroke-width="2"/>'
        f'<rect x="280" y="45" width="100" height="60" rx="6" fill="#1E293B" stroke="#38BDF8"/>'
        f'<text x="330" y="65" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">2 Ethanol (C2H5OH)</text>'
        f'<text x="330" y="80" fill="#F87171" font-size="8" font-weight="bold" text-anchor="middle">+ 2 CO2 (Gas)</text>'
        f'<text x="330" y="95" fill="#FDE047" font-size="7" text-anchor="middle">+ 2 ATP Energy</text>'
        f'<rect x="20" y="125" width="360" height="85" rx="6" fill="#0F172A" stroke="#334155"/>'
        f'<text x="200" y="145" fill="#F8FAFC" font-size="9" font-weight="bold" text-anchor="middle">Commercial Industrial Applications</text>'
        f'<text x="200" y="165" fill="#CBD5E1" font-size="8" text-anchor="middle">Bread Baking: CO2 gas bubbles expand dough, causing rising; alcohol evaporates during baking</text>'
        f'<text x="200" y="185" fill="#CBD5E1" font-size="8" text-anchor="middle">Brewing &amp; Winemaking: Yeast ferments malt sugars (beer) and grape juice (wine) into alcohol</text>'
        f'<text x="200" y="200" fill="#94A3B8" font-size="7" text-anchor="middle">Requires strict absence of oxygen (anaerobic conditions)</text>'
        f'</svg>'
    )


def _build_lactic_fermentation_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Lactic Acid Bacterial Fermentation: Dairy Processing</text>'
        f'<rect x="25" y="45" width="100" height="50" rx="6" fill="#1E293B" stroke="#38BDF8"/>'
        f'<text x="75" y="65" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">Milk Lactose</text>'
        f'<text x="75" y="80" fill="#94A3B8" font-size="7" text-anchor="middle">Disaccharide Sugar</text>'
        f'<line x1="125" y1="70" x2="165" y2="70" stroke="#CBD5E1" stroke-width="2"/>'
        f'<rect x="165" y="45" width="80" height="50" rx="6" fill="#334155" stroke="#10B981" stroke-width="2"/>'
        f'<text x="205" y="65" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">Lactobacillus</text>'
        f'<text x="205" y="80" fill="#CBD5E1" font-size="7" text-anchor="middle">Bacteria</text>'
        f'<line x1="245" y1="70" x2="285" y2="70" stroke="#CBD5E1" stroke-width="2"/>'
        f'<rect x="285" y="45" width="80" height="50" rx="6" fill="#1E293B" stroke="#F59E0B"/>'
        f'<text x="325" y="65" fill="#F59E0B" font-size="8" font-weight="bold" text-anchor="middle">Lactic Acid</text>'
        f'<text x="325" y="80" fill="#F87171" font-size="7" text-anchor="middle">Lowers pH &lt; 4.5</text>'
        f'<rect x="20" y="115" width="340" height="100" rx="8" fill="#1E293B" stroke="#64748B"/>'
        f'<text x="190" y="135" fill="#FEF3C7" font-size="9" font-weight="bold" text-anchor="middle">Coagulation of Milk Proteins (Casein)</text>'
        f'<text x="190" y="155" fill="#CBD5E1" font-size="8" text-anchor="middle">Curds (Solid Protein Mass) -&gt; Pressed into Cheese</text>'
        f'<text x="190" y="172" fill="#CBD5E1" font-size="8" text-anchor="middle">Whey (Watery Liquid) -&gt; Drained Off</text>'
        f'<text x="190" y="195" fill="#10B981" font-size="8" text-anchor="middle">Traditional Maas / Amasi: sour fermented milk with extended shelf life</text>'
        f'</svg>'
    )


def _build_insulin_recombinant_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 420 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="210" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Recombinant DNA: Human Insulin Synthesis in E. coli</text>'
        f'<circle cx="60" cy="80" r="22" fill="#1E293B" stroke="#EC4899" stroke-width="2"/>'
        f'<text x="60" y="75" fill="#EC4899" font-size="7" font-weight="bold" text-anchor="middle">Plasmid Cut</text>'
        f'<text x="60" y="88" fill="#CBD5E1" font-size="6" text-anchor="middle">by Restriction Enzyme</text>'
        f'<rect x="130" y="60" width="70" height="40" rx="4" fill="#1E293B" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="165" y="78" fill="#F59E0B" font-size="7" font-weight="bold" text-anchor="middle">Human Insulin</text>'
        f'<text x="165" y="90" fill="#CBD5E1" font-size="6" text-anchor="middle">Gene from Pancreas</text>'
        f'<circle cx="270" cy="80" r="25" fill="#1E293B" stroke="#10B981" stroke-width="2.5"/>'
        f'<path d="M 285,63 A 25,25 0 0,1 295,80" stroke="#F59E0B" stroke-width="4" fill="none"/>'
        f'<text x="270" y="78" fill="#10B981" font-size="7" font-weight="bold" text-anchor="middle">Recombinant</text>'
        f'<text x="270" y="90" fill="#F59E0B" font-size="6" text-anchor="middle">Plasmid (Ligase)</text>'
        f'<rect x="330" y="60" width="75" height="40" rx="15" fill="#1E293B" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="367" y="78" fill="#38BDF8" font-size="7" font-weight="bold" text-anchor="middle">Transformed</text>'
        f'<text x="367" y="90" fill="#CBD5E1" font-size="6" text-anchor="middle">E. coli Host</text>'
        f'<rect x="40" y="140" width="340" height="85" rx="6" fill="#0F172A" stroke="#334155"/>'
        f'<text x="210" y="165" fill="#F8FAFC" font-size="9" font-weight="bold" text-anchor="middle">Industrial Fermentation &amp; Harvesting</text>'
        f'<text x="210" y="185" fill="#CBD5E1" font-size="8" text-anchor="middle">Genetically engineered E. coli proliferate in nutrient vats, translating the human gene</text>'
        f'<text x="210" y="202" fill="#10B981" font-size="8" text-anchor="middle">Pure human insulin protein is extracted and purified for diabetic therapy</text>'
        f'</svg>'
    )


def _build_fleming_penicillin_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Alexander Fleming\'s 1928 Penicillin Discovery Plate</text>'
        f'<circle cx="190" cy="130" r="80" fill="#334155" stroke="#94A3B8" stroke-width="3"/>'
        f'<circle cx="190" cy="130" r="76" fill="#475569"/>'
        f'<path d="M 120,80 A 76,76 0 0,0 260,80 A 76,76 0 1,1 120,80" fill="#F59E0B" opacity="0.6"/>'
        f'<circle cx="190" cy="85" r="45" fill="#334155"/>'
        f'<circle cx="190" cy="85" r="16" fill="#047857" stroke="#10B981" stroke-width="2"/>'
        f'<text x="190" y="88" fill="#F8FAFC" font-size="7" font-weight="bold" text-anchor="middle">Penicillium</text>'
        f'<text x="190" y="115" fill="#F8FAFC" font-size="8" text-anchor="middle">Clear Zone of Inhibition (No Bacterial Growth)</text>'
        f'<text x="190" y="175" fill="#FEF3C7" font-size="8" text-anchor="middle">Dense Staphylococcus Bacterial Lawn</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Penicillium mould secretes bactericidal chemical inhibiting cell wall formation</text>'
        f'</svg>'
    )


def _build_antibiotic_mechanisms_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="200" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Mechanisms of Antibiotic Action on Bacterial Targets</text>'
        f'<rect x="20" y="45" width="170" height="75" rx="6" fill="#1E293B" stroke="#047857" stroke-width="2"/>'
        f'<text x="105" y="65" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">1. Cell Wall Synthesis Inhibition</text>'
        f'<text x="105" y="80" fill="#CBD5E1" font-size="7" text-anchor="middle">Beta-lactams (Penicillin, Ampicillin)</text>'
        f'<text x="105" y="95" fill="#94A3B8" font-size="7" text-anchor="middle">Blocks peptidoglycan cross-linking</text>'
        f'<text x="105" y="108" fill="#F87171" font-size="7" text-anchor="middle">Bacteria burst due to osmotic lysis</text>'
        f'<rect x="210" y="45" width="170" height="75" rx="6" fill="#1E293B" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="295" y="65" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">2. Protein Synthesis Inhibition</text>'
        f'<text x="295" y="80" fill="#CBD5E1" font-size="7" text-anchor="middle">Tetracyclines, Streptomycin</text>'
        f'<text x="295" y="95" fill="#94A3B8" font-size="7" text-anchor="middle">Binds prokaryotic 70S ribosomes</text>'
        f'<text x="295" y="108" fill="#38BDF8" font-size="7" text-anchor="middle">Halts bacterial enzyme translation</text>'
        f'<rect x="20" y="130" width="170" height="75" rx="6" fill="#1E293B" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="105" y="150" fill="#F59E0B" font-size="8" font-weight="bold" text-anchor="middle">3. Nucleic Acid Synthesis</text>'
        f'<text x="105" y="165" fill="#CBD5E1" font-size="7" text-anchor="middle">Fluoroquinolones (Ciprofloxacin)</text>'
        f'<text x="105" y="180" fill="#94A3B8" font-size="7" text-anchor="middle">Inhibits DNA gyrase enzyme</text>'
        f'<text x="105" y="193" fill="#F59E0B" font-size="7" text-anchor="middle">Halts chromosome replication</text>'
        f'<rect x="210" y="130" width="170" height="75" rx="6" fill="#1E293B" stroke="#EC4899" stroke-width="2"/>'
        f'<text x="295" y="150" fill="#EC4899" font-size="8" font-weight="bold" text-anchor="middle">4. Membrane Disruption</text>'
        f'<text x="295" y="165" fill="#CBD5E1" font-size="7" text-anchor="middle">Polymyxins</text>'
        f'<text x="295" y="180" fill="#94A3B8" font-size="7" text-anchor="middle">Alters bacterial membrane integrity</text>'
        f'<text x="295" y="193" fill="#EC4899" font-size="7" text-anchor="middle">Causes cytoplasmic leakage</text>'
        f'<text x="200" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Selective toxicity: targets unique prokaryotic structures absent in human cells</text>'
        f'</svg>'
    )


def _build_antibiotic_resistance_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="200" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Natural Selection of Antibiotic Resistance</text>'
        f'<rect x="15" y="45" width="110" height="150" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="70" y="65" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">1. Initial Population</text>'
        f'<circle cx="45" cy="90" r="6" fill="#0284C7"/>'
        f'<circle cx="75" cy="90" r="6" fill="#0284C7"/>'
        f'<circle cx="55" cy="115" r="6" fill="#0284C7"/>'
        f'<circle cx="85" cy="115" r="6" fill="#0284C7"/>'
        f'<circle cx="65" cy="140" r="6" fill="#EF4444"/>'
        f'<text x="70" y="165" fill="#CBD5E1" font-size="7" text-anchor="middle">Mostly sensitive bacteria</text>'
        f'<text x="70" y="180" fill="#EF4444" font-size="7" text-anchor="middle">Rare mutant (resistant)</text>'
        f'<rect x="145" y="45" width="110" height="150" rx="6" fill="#1E293B" stroke="#F59E0B"/>'
        f'<text x="200" y="65" fill="#F59E0B" font-size="8" font-weight="bold" text-anchor="middle">2. Course Stopped Early</text>'
        f'<circle cx="200" cy="115" r="7" fill="#EF4444"/>'
        f'<text x="200" y="150" fill="#CBD5E1" font-size="7" text-anchor="middle">Sensitive killed first</text>'
        f'<text x="200" y="165" fill="#EF4444" font-size="7" text-anchor="middle">Resistant mutant survives</text>'
        f'<text x="200" y="180" fill="#94A3B8" font-size="6" text-anchor="middle">(selection pressure)</text>'
        f'<rect x="275" y="45" width="110" height="150" rx="6" fill="#1E293B" stroke="#EF4444"/>'
        f'<text x="330" y="65" fill="#EF4444" font-size="8" font-weight="bold" text-anchor="middle">3. Resistant Proliferation</text>'
        f'<circle cx="310" cy="95" r="7" fill="#EF4444"/>'
        f'<circle cx="345" cy="95" r="7" fill="#EF4444"/>'
        f'<circle cx="320" cy="120" r="7" fill="#EF4444"/>'
        f'<circle cx="350" cy="120" r="7" fill="#EF4444"/>'
        f'<circle cx="330" cy="145" r="7" fill="#EF4444"/>'
        f'<text x="330" y="170" fill="#EF4444" font-size="7" font-weight="bold" text-anchor="middle">Superbug Strain</text>'
        f'<text x="330" y="185" fill="#CBD5E1" font-size="7" text-anchor="middle">Entire colony resistant</text>'
        f'<text x="200" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Completing antibiotic prescriptions prevents survival and proliferation of resistant strains</text>'
        f'</svg>'
    )


def _build_antivirals_vs_antibiotics_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Antivirals vs Antibiotics: Pharmacological Specificity</text>'
        f'<rect x="20" y="45" width="160" height="150" rx="8" fill="#1E293B" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="100" y="68" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Antibiotics</text>'
        f'<text x="100" y="90" fill="#10B981" font-size="8" font-weight="bold">Target Bacteria Only:</text>'
        f'<text x="100" y="108" fill="#CBD5E1" font-size="7">- Peptidoglycan cell wall</text>'
        f'<text x="100" y="122" fill="#CBD5E1" font-size="7">- 70S bacterial ribosomes</text>'
        f'<text x="100" y="136" fill="#CBD5E1" font-size="7">- Bacterial enzymes</text>'
        f'<text x="100" y="160" fill="#EF4444" font-size="8" font-weight="bold">Ineffective on Viruses:</text>'
        f'<text x="100" y="176" fill="#94A3B8" font-size="7">Viruses lack cell walls &amp; ribosomes</text>'
        f'<rect x="200" y="45" width="160" height="150" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="280" y="68" fill="#F59E0B" font-size="10" font-weight="bold" text-anchor="middle">Antivirals (ARVs)</text>'
        f'<text x="280" y="90" fill="#F59E0B" font-size="8" font-weight="bold">Target Viral Cycles:</text>'
        f'<text x="280" y="108" fill="#CBD5E1" font-size="7">- Receptor docking inhibitors</text>'
        f'<text x="280" y="122" fill="#CBD5E1" font-size="7">- Reverse transcriptase inhibitors</text>'
        f'<text x="280" y="136" fill="#CBD5E1" font-size="7">- Protease viral assembly</text>'
        f'<text x="280" y="160" fill="#CBD5E1" font-size="8" font-weight="bold">High Toxicity Challenge:</text>'
        f'<text x="280" y="176" fill="#94A3B8" font-size="7">Viruses exploit host cell machinery</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Prescribing antibiotics for viral influenza or colds is clinically inappropriate</text>'
        f'</svg>'
    )


def _build_plant_defences_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Plant Immune Defences Against Phytopathogens</text>'
        f'<rect x="25" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="100" y="68" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">1st Line: Physical Barriers</text>'
        f'<rect x="45" y="85" width="110" height="12" fill="#047857"/>'
        f'<text x="100" y="94" fill="#F8FAFC" font-size="7" text-anchor="middle">Waxy Cutin Cuticle</text>'
        f'<rect x="45" y="102" width="110" height="16" fill="#15803D"/>'
        f'<text x="100" y="113" fill="#F8FAFC" font-size="7" text-anchor="middle">Tightly Packed Epidermis</text>'
        f'<text x="100" y="145" fill="#CBD5E1" font-size="7" text-anchor="middle">Suberised bark layer</text>'
        f'<text x="100" y="165" fill="#CBD5E1" font-size="7" text-anchor="middle">Resins &amp; gums seal wounds</text>'
        f'<rect x="205" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="280" y="68" fill="#F59E0B" font-size="9" font-weight="bold" text-anchor="middle">2nd Line: Chemical Defence</text>'
        f'<text x="280" y="95" fill="#FDE047" font-size="8" font-weight="bold">Salicylic Acid Signaling:</text>'
        f'<text x="280" y="115" fill="#CBD5E1" font-size="7">Phloem transport of systemic</text>'
        f'<text x="280" y="127" fill="#CBD5E1" font-size="7">acquired resistance signals</text>'
        f'<text x="280" y="150" fill="#F87171" font-size="8" font-weight="bold">Phytoalexins Production:</text>'
        f'<text x="280" y="168" fill="#CBD5E1" font-size="7">Antimicrobial compounds</text>'
        f'<text x="280" y="180" fill="#CBD5E1" font-size="7">synthesized to kill invaders</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Infected plant tissues warn distant leaves to prime antimicrobial synthesis</text>'
        f'</svg>'
    )


def _build_animal_first_line_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Primary Non-Specific External Barriers (1st Line)</text>'
        f'<rect x="20" y="45" width="75" height="150" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="57" y="65" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">Skin</text>'
        f'<text x="57" y="90" fill="#CBD5E1" font-size="7" text-anchor="middle">Keratinised</text>'
        f'<text x="57" y="103" fill="#CBD5E1" font-size="7" text-anchor="middle">stratified</text>'
        f'<text x="57" y="116" fill="#CBD5E1" font-size="7" text-anchor="middle">squamous</text>'
        f'<text x="57" y="140" fill="#94A3B8" font-size="7" text-anchor="middle">Sebum fatty</text>'
        f'<text x="57" y="153" fill="#94A3B8" font-size="7" text-anchor="middle">acids (pH 5.5)</text>'
        f'<rect x="105" y="45" width="75" height="150" rx="6" fill="#1E293B" stroke="#10B981"/>'
        f'<text x="142" y="65" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">Eyes &amp; Mouth</text>'
        f'<text x="142" y="90" fill="#CBD5E1" font-size="7" text-anchor="middle">Tears &amp; Saliva</text>'
        f'<text x="142" y="115" fill="#FDE047" font-size="7" font-weight="bold" text-anchor="middle">Lysozyme</text>'
        f'<text x="142" y="135" fill="#94A3B8" font-size="7" text-anchor="middle">Enzyme digests</text>'
        f'<text x="142" y="148" fill="#94A3B8" font-size="7" text-anchor="middle">bacterial walls</text>'
        f'<rect x="190" y="45" width="75" height="150" rx="6" fill="#1E293B" stroke="#F59E0B"/>'
        f'<text x="227" y="65" fill="#F59E0B" font-size="8" font-weight="bold" text-anchor="middle">Respiratory</text>'
        f'<text x="227" y="90" fill="#CBD5E1" font-size="7" text-anchor="middle">Goblet cells</text>'
        f'<text x="227" y="103" fill="#CBD5E1" font-size="7" text-anchor="middle">secrete mucus</text>'
        f'<text x="227" y="130" fill="#94A3B8" font-size="7" text-anchor="middle">Ciliated</text>'
        f'<text x="227" y="143" fill="#94A3B8" font-size="7" text-anchor="middle">escalator sweeps</text>'
        f'<text x="227" y="156" fill="#94A3B8" font-size="7" text-anchor="middle">debris upward</text>'
        f'<rect x="275" y="45" width="85" height="150" rx="6" fill="#1E293B" stroke="#EF4444"/>'
        f'<text x="317" y="65" fill="#EF4444" font-size="8" font-weight="bold" text-anchor="middle">Stomach</text>'
        f'<text x="317" y="90" fill="#CBD5E1" font-size="7" text-anchor="middle">Gastric Juice</text>'
        f'<text x="317" y="115" fill="#F87171" font-size="7" font-weight="bold" text-anchor="middle">HCl (pH 1.5-2)</text>'
        f'<text x="317" y="135" fill="#94A3B8" font-size="7" text-anchor="middle">Denatures</text>'
        f'<text x="317" y="148" fill="#94A3B8" font-size="7" text-anchor="middle">pathogen</text>'
        f'<text x="317" y="161" fill="#94A3B8" font-size="7" text-anchor="middle">proteins</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Mechanical and biochemical barriers prevent pathogen penetration into blood</text>'
        f'</svg>'
    )


def _build_phagocytosis_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 420 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="210" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Macrophage Phagocytosis of Pathogenic Bacteria</text>'
        f'<rect x="15" y="45" width="90" height="75" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="60" y="62" fill="#38BDF8" font-size="7" font-weight="bold" text-anchor="middle">1. Chemotaxis</text>'
        f'<circle cx="60" cy="85" r="14" fill="#334155"/>'
        f'<circle cx="85" cy="85" r="3" fill="#EF4444"/>'
        f'<text x="60" y="112" fill="#CBD5E1" font-size="6" text-anchor="middle">Pseudopodia extend</text>'
        f'<rect x="115" y="45" width="90" height="75" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="160" y="62" fill="#38BDF8" font-size="7" font-weight="bold" text-anchor="middle">2. Engulfment</text>'
        f'<path d="M 145,75 C 145,95 175,95 175,75" fill="none" stroke="#38BDF8" stroke-width="2"/>'
        f'<circle cx="160" cy="85" r="3" fill="#EF4444"/>'
        f'<text x="160" y="112" fill="#CBD5E1" font-size="6" text-anchor="middle">Phagosome forms</text>'
        f'<rect x="215" y="45" width="90" height="75" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="260" y="62" fill="#38BDF8" font-size="7" font-weight="bold" text-anchor="middle">3. Lysosome Fusion</text>'
        f'<circle cx="255" cy="85" r="10" fill="#334155" stroke="#F59E0B"/>'
        f'<circle cx="265" cy="85" r="6" fill="#047857"/>'
        f'<text x="260" y="112" fill="#F59E0B" font-size="6" text-anchor="middle">Phagolysosome</text>'
        f'<rect x="315" y="45" width="90" height="75" rx="6" fill="#1E293B" stroke="#10B981"/>'
        f'<text x="360" y="62" fill="#10B981" font-size="7" font-weight="bold" text-anchor="middle">4. Digestion/Lysis</text>'
        f'<circle cx="360" cy="85" r="14" fill="#334155"/>'
        f'<text x="360" y="88" fill="#CBD5E1" font-size="5" text-anchor="middle">Debris</text>'
        f'<text x="360" y="112" fill="#10B981" font-size="6" text-anchor="middle">Exocytosis release</text>'
        f'<rect x="30" y="135" width="360" height="85" rx="6" fill="#0F172A" stroke="#334155"/>'
        f'<text x="210" y="155" fill="#F8FAFC" font-size="9" font-weight="bold" text-anchor="middle">Non-Specific Cellular Immunity (2nd Line)</text>'
        f'<text x="210" y="175" fill="#CBD5E1" font-size="8" text-anchor="middle">Neutrophils and macrophages engulf foreign particles non-specifically</text>'
        f'<text x="210" y="195" fill="#38BDF8" font-size="8" text-anchor="middle">Digestive lysozymes and proteases hydrolyse bacterial components</text>'
        f'</svg>'
    )


def _build_antibody_structure_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Y-Shaped Antibody (Immunoglobulin G) Architecture</text>'
        f'<line x1="190" y1="120" x2="190" y2="200" stroke="#0284C7" stroke-width="6"/>'
        f'<line x1="190" y1="120" x2="130" y2="60" stroke="#0284C7" stroke-width="6"/>'
        f'<line x1="190" y1="120" x2="250" y2="60" stroke="#0284C7" stroke-width="6"/>'
        f'<line x1="120" y1="90" x2="100" y2="70" stroke="#10B981" stroke-width="4"/>'
        f'<line x1="260" y1="90" x2="280" y2="70" stroke="#10B981" stroke-width="4"/>'
        f'<rect x="120" y="48" width="18" height="18" fill="#F59E0B" rx="2"/>'
        f'<rect x="242" y="48" width="18" height="18" fill="#F59E0B" rx="2"/>'
        f'<text x="75" y="45" fill="#F59E0B" font-size="8">Antigen-Binding Site (Fab)</text>'
        f'<text x="75" y="55" fill="#94A3B8" font-size="7">(Variable Hypervariable Region)</text>'
        f'<text x="305" y="90" fill="#10B981" font-size="8">Light Chain</text>'
        f'<text x="210" y="160" fill="#0284C7" font-size="8">Heavy Chain (Fc Constant Region)</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Fab tips lock specifically onto complementary foreign epitopes like lock and key</text>'
        f'</svg>'
    )


def _build_b_cell_clonal_selection_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="200" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">B-Lymphocyte Clonal Selection &amp; Differentiation</text>'
        f'<circle cx="80" cy="80" r="22" fill="#1E293B" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="80" y="78" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">Naive B-Cell</text>'
        f'<text x="80" y="90" fill="#94A3B8" font-size="6" text-anchor="middle">Surface Receptors</text>'
        f'<line x1="110" y1="80" x2="160" y2="80" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="135" y="72" fill="#F59E0B" font-size="7" text-anchor="middle">Antigen Bind</text>'
        f'<circle cx="200" cy="80" r="25" fill="#334155" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="200" y="82" fill="#F59E0B" font-size="8" font-weight="bold" text-anchor="middle">Clonal Proliferation</text>'
        f'<path d="M 225,70 L 280,50" stroke="#10B981" stroke-width="2"/>'
        f'<rect x="280" y="30" width="105" height="40" rx="6" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="332" y="48" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">Plasma Cells</text>'
        f'<text x="332" y="62" fill="#CBD5E1" font-size="6" text-anchor="middle">Secrete ~2000 Ab/second</text>'
        f'<path d="M 225,90 L 280,110" stroke="#38BDF8" stroke-width="2"/>'
        f'<rect x="280" y="95" width="105" height="40" rx="6" fill="#1E293B" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="332" y="112" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">Memory B-Cells</text>'
        f'<text x="332" y="126" fill="#CBD5E1" font-size="6" text-anchor="middle">Persist for decades</text>'
        f'<rect x="20" y="150" width="360" height="75" rx="6" fill="#0F172A" stroke="#334155"/>'
        f'<text x="200" y="172" fill="#F8FAFC" font-size="9" font-weight="bold" text-anchor="middle">Humoral Adaptive Immune Response</text>'
        f'<text x="200" y="192" fill="#CBD5E1" font-size="8" text-anchor="middle">Plasma cells flood circulation with free antibodies to neutralise pathogens</text>'
        f'<text x="200" y="208" fill="#38BDF8" font-size="7" text-anchor="middle">Memory B-cells guarantee immediate heightened response on re-infection</text>'
        f'</svg>'
    )


def _build_t_cell_subsets_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Cell-Mediated Immunity: T-Lymphocyte Subsets</text>'
        f'<rect x="25" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="100" y="68" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">CD4+ Helper T-Cells</text>'
        f'<circle cx="100" cy="110" r="22" fill="#334155" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="100" y="113" fill="#F8FAFC" font-size="8" text-anchor="middle">CD4 Receptor</text>'
        f'<text x="100" y="150" fill="#F59E0B" font-size="8" font-weight="bold" text-anchor="middle">Secrete Cytokines</text>'
        f'<text x="100" y="165" fill="#CBD5E1" font-size="7" text-anchor="middle">Activate B-cells &amp; macrophages</text>'
        f'<text x="100" y="180" fill="#F87171" font-size="7" text-anchor="middle">Target of HIV destruction</text>'
        f'<rect x="205" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#EF4444" stroke-width="2"/>'
        f'<text x="280" y="68" fill="#EF4444" font-size="10" font-weight="bold" text-anchor="middle">CD8+ Cytotoxic T-Cells</text>'
        f'<circle cx="280" cy="110" r="22" fill="#334155" stroke="#EF4444" stroke-width="2"/>'
        f'<text x="280" y="113" fill="#F8FAFC" font-size="8" text-anchor="middle">CD8 Receptor</text>'
        f'<text x="280" y="150" fill="#EF4444" font-size="8" font-weight="bold" text-anchor="middle">Release Perforins</text>'
        f'<text x="280" y="165" fill="#CBD5E1" font-size="7" text-anchor="middle">Puncture virus-infected cells</text>'
        f'<text x="280" y="180" fill="#CBD5E1" font-size="7" text-anchor="middle">Trigger apoptosis in cancerous cells</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">T-cells mature in the thymus and mediate antigen-specific cellular defense</text>'
        f'</svg>'
    )


def _build_vaccine_response_graph_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="200" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Kinetics of Primary vs Secondary Immune Response</text>'
        f'<line x1="50" y1="200" x2="380" y2="200" stroke="#94A3B8" stroke-width="2"/>'
        f'<line x1="50" y1="200" x2="50" y2="40" stroke="#94A3B8" stroke-width="2"/>'
        f'<text x="215" y="225" fill="#CBD5E1" font-size="8" text-anchor="middle">Time Post-Exposure (Days)</text>'
        f'<text x="20" y="120" fill="#CBD5E1" font-size="8" transform="rotate(-90 20 120)" text-anchor="middle">Serum Antibody Titer</text>'
        f'<path d="M 60,200 Q 80,195 90,170 Q 110,135 130,140 Q 160,150 180,185" fill="none" stroke="#F59E0B" stroke-width="2.5"/>'
        f'<text x="120" y="125" fill="#F59E0B" font-size="8" font-weight="bold">Primary Response</text>'
        f'<text x="120" y="135" fill="#94A3B8" font-size="7">(Low titer, slow lag)</text>'
        f'<line x1="60" y1="200" x2="60" y2="185" stroke="#38BDF8" stroke-width="2" stroke-dasharray="2"/>'
        f'<text x="60" y="215" fill="#38BDF8" font-size="7" text-anchor="middle">1st Vaccine</text>'
        f'<line x1="200" y1="200" x2="200" y2="60" stroke="#10B981" stroke-width="2" stroke-dasharray="2"/>'
        f'<text x="200" y="215" fill="#10B981" font-size="7" text-anchor="middle">Booster</text>'
        f'<path d="M 200,185 Q 215,140 230,65 Q 260,50 320,60 Q 360,80 380,110" fill="none" stroke="#10B981" stroke-width="3"/>'
        f'<text x="260" y="42" fill="#10B981" font-size="8" font-weight="bold">Secondary Booster Response</text>'
        f'<text x="260" y="54" fill="#CBD5E1" font-size="7">(Short lag, steep exponential peak, persistent)</text>'
        f'<text x="200" y="242" fill="#94A3B8" font-size="8" text-anchor="middle">Memory B-cells enable rapid antibody production preventing clinical disease</text>'
        f'</svg>'
    )


def _build_immunity_types_grid_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Four Types of Acquired Immunity</text>'
        f'<rect x="25" y="45" width="150" height="75" rx="6" fill="#1E293B" stroke="#0284C7" stroke-width="1.5"/>'
        f'<text x="100" y="62" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">Natural Active</text>'
        f'<text x="100" y="78" fill="#CBD5E1" font-size="7" text-anchor="middle">Infection by live pathogen</text>'
        f'<text x="100" y="92" fill="#94A3B8" font-size="7" text-anchor="middle">Body makes own antibodies</text>'
        f'<text x="100" y="106" fill="#10B981" font-size="7" text-anchor="middle">&amp; memory cells (long-term)</text>'
        f'<rect x="205" y="45" width="150" height="75" rx="6" fill="#1E293B" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="280" y="62" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">Artificial Active</text>'
        f'<text x="280" y="78" fill="#CBD5E1" font-size="7" text-anchor="middle">Vaccine injection</text>'
        f'<text x="280" y="92" fill="#94A3B8" font-size="7" text-anchor="middle">(weakened/dead germ)</text>'
        f'<text x="280" y="106" fill="#10B981" font-size="7" text-anchor="middle">Yields active memory (long)</text>'
        f'<rect x="25" y="130" width="150" height="75" rx="6" fill="#1E293B" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="100" y="148" fill="#F59E0B" font-size="8" font-weight="bold" text-anchor="middle">Natural Passive</text>'
        f'<text x="100" y="164" fill="#CBD5E1" font-size="7" text-anchor="middle">Maternal IgG via placenta</text>'
        f'<text x="100" y="178" fill="#CBD5E1" font-size="7" text-anchor="middle">IgA in colostrum / milk</text>'
        f'<text x="100" y="192" fill="#F87171" font-size="7" text-anchor="middle">No memory (temporary)</text>'
        f'<rect x="205" y="130" width="150" height="75" rx="6" fill="#1E293B" stroke="#EC4899" stroke-width="1.5"/>'
        f'<text x="280" y="148" fill="#EC4899" font-size="8" font-weight="bold" text-anchor="middle">Artificial Passive</text>'
        f'<text x="280" y="164" fill="#CBD5E1" font-size="7" text-anchor="middle">Antivenom / antitoxin serum</text>'
        f'<text x="280" y="178" fill="#94A3B8" font-size="7" text-anchor="middle">Pre-formed donor antibodies</text>'
        f'<text x="280" y="192" fill="#F87171" font-size="7" text-anchor="middle">Immediate, but short-lived</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Active = host synthesises antibodies; Passive = host receives foreign antibodies</text>'
        f'</svg>'
    )


def _build_hiv_pathology_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">HIV Disease Progression &amp; CD4+ T-Cell Depletion</text>'
        f'<line x1="50" y1="200" x2="350" y2="200" stroke="#94A3B8" stroke-width="2"/>'
        f'<line x1="50" y1="200" x2="50" y2="40" stroke="#94A3B8" stroke-width="2"/>'
        f'<text x="200" y="220" fill="#CBD5E1" font-size="8" text-anchor="middle">Years of Untreated Infection</text>'
        f'<text x="20" y="120" fill="#CBD5E1" font-size="8" transform="rotate(-90 20 120)" text-anchor="middle">CD4+ T-Cells / mm³</text>'
        f'<path d="M 50,60 Q 90,80 140,110 Q 220,150 280,180 Q 320,195 350,198" fill="none" stroke="#10B981" stroke-width="3"/>'
        f'<line x1="50" y1="175" x2="350" y2="175" stroke="#EF4444" stroke-width="1.5" stroke-dasharray="3"/>'
        f'<text x="110" y="55" fill="#10B981" font-size="8">Initial CD4 Count (1000 cells/mm³)</text>'
        f'<text x="270" y="165" fill="#EF4444" font-size="8">AIDS Threshold (&lt;200 cells/mm³)</text>'
        f'<rect x="250" y="90" width="115" height="50" rx="4" fill="#1E293B" stroke="#EF4444"/>'
        f'<text x="307" y="105" fill="#EF4444" font-size="7" font-weight="bold" text-anchor="middle">Opportunistic Infections</text>'
        f'<text x="307" y="118" fill="#CBD5E1" font-size="6" text-anchor="middle">- Pulmonary Tuberculosis</text>'
        f'<text x="307" y="128" fill="#CBD5E1" font-size="6" text-anchor="middle">- Severe Candidiasis / Thrush</text>'
        f'<text x="190" y="238" fill="#CBD5E1" font-size="9" text-anchor="middle">Antiretroviral therapy (ARVs) suppresses viral replication and restores CD4 counts</text>'
        f'</svg>'
    )


def _build_tb_pathology_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Mycobacterium tuberculosis &amp; DOTS Strategy</text>'
        f'<rect x="25" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="100" y="68" fill="#F59E0B" font-size="9" font-weight="bold" text-anchor="middle">Pathology &amp; Transmission</text>'
        f'<text x="100" y="90" fill="#CBD5E1" font-size="7" text-anchor="middle">Aerosol droplet spread</text>'
        f'<text x="100" y="103" fill="#CBD5E1" font-size="7" text-anchor="middle">Attacks pulmonary alveoli</text>'
        f'<text x="100" y="125" fill="#EF4444" font-size="7" font-weight="bold" text-anchor="middle">Symptoms:</text>'
        f'<text x="100" y="140" fill="#CBD5E1" font-size="7" text-anchor="middle">Chronic cough &gt; 2 weeks</text>'
        f'<text x="100" y="152" fill="#CBD5E1" font-size="7" text-anchor="middle">Haemoptysis (bloody sputum)</text>'
        f'<text x="100" y="165" fill="#CBD5E1" font-size="7" text-anchor="middle">Night sweats &amp; weight loss</text>'
        f'<rect x="205" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="280" y="68" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">DOTS Management</text>'
        f'<text x="280" y="90" fill="#10B981" font-size="7" font-weight="bold" text-anchor="middle">Directly Observed Treatment</text>'
        f'<text x="280" y="103" fill="#10B981" font-size="7" font-weight="bold" text-anchor="middle">Short-Course</text>'
        f'<text x="280" y="125" fill="#CBD5E1" font-size="7" text-anchor="middle">6-month multi-antibiotic</text>'
        f'<text x="280" y="137" fill="#CBD5E1" font-size="7" text-anchor="middle">course strictly supervised</text>'
        f'<text x="280" y="160" fill="#F87171" font-size="7" text-anchor="middle">Prevents Multi-Drug</text>'
        f'<text x="280" y="172" fill="#F87171" font-size="7" text-anchor="middle">Resistant TB (MDR-TB)</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Incomplete courses select for mutant strains requiring aggressive secondary therapy</text>'
        f'</svg>'
    )


def _build_cholera_pathology_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Vibrio cholerae: Water Contamination &amp; Rehydration</text>'
        f'<rect x="25" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="100" y="68" fill="#38BDF8" font-size="9" font-weight="bold" text-anchor="middle">Pathogenesis</text>'
        f'<text x="100" y="90" fill="#CBD5E1" font-size="7" text-anchor="middle">Faecal-oral transmission</text>'
        f'<text x="100" y="103" fill="#CBD5E1" font-size="7" text-anchor="middle">Unsafe drinking water</text>'
        f'<text x="100" y="125" fill="#F87171" font-size="7" font-weight="bold" text-anchor="middle">Enterotoxin Action:</text>'
        f'<text x="100" y="140" fill="#CBD5E1" font-size="7" text-anchor="middle">Intestinal Cl- secretion</text>'
        f'<text x="100" y="152" fill="#CBD5E1" font-size="7" text-anchor="middle">Profuse watery diarrhoea</text>'
        f'<text x="100" y="165" fill="#CBD5E1" font-size="7" text-anchor="middle">Severe dehydration / shock</text>'
        f'<rect x="205" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="280" y="68" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Life-Saving ORT</text>'
        f'<text x="280" y="90" fill="#10B981" font-size="7" font-weight="bold" text-anchor="middle">Oral Rehydration Therapy</text>'
        f'<text x="280" y="112" fill="#CBD5E1" font-size="7" text-anchor="middle">1 Litre boiled water</text>'
        f'<text x="280" y="125" fill="#CBD5E1" font-size="7" text-anchor="middle">6 teaspoons sugar</text>'
        f'<text x="280" y="138" fill="#CBD5E1" font-size="7" text-anchor="middle">½ teaspoon salt (NaCl)</text>'
        f'<text x="280" y="160" fill="#38BDF8" font-size="7" text-anchor="middle">Sodium-glucose co-transport</text>'
        f'<text x="280" y="172" fill="#38BDF8" font-size="7" text-anchor="middle">pulls water back into blood</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Clean sanitation and boiled water prevent rapid epidemic outbreaks</text>'
        f'</svg>'
    )


def _build_malaria_lifecycle_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 420 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="210" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Plasmodium Life Cycle: Vector &amp; Human Hosts</text>'
        f'<rect x="15" y="45" width="120" height="85" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="75" y="65" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">1. Anopheles Vector</text>'
        f'<text x="75" y="85" fill="#CBD5E1" font-size="7" text-anchor="middle">Female mosquito bites</text>'
        f'<text x="75" y="98" fill="#F59E0B" font-size="7" text-anchor="middle">Injects Sporozoites</text>'
        f'<text x="75" y="110" fill="#CBD5E1" font-size="6" text-anchor="middle">with anticoagulant saliva</text>'
        f'<rect x="150" y="45" width="120" height="85" rx="6" fill="#1E293B" stroke="#10B981"/>'
        f'<text x="210" y="65" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">2. Liver Stage</text>'
        f'<text x="210" y="85" fill="#CBD5E1" font-size="7" text-anchor="middle">Infects hepatocytes</text>'
        f'<text x="210" y="98" fill="#CBD5E1" font-size="7" text-anchor="middle">Asexual schizogony</text>'
        f'<text x="210" y="112" fill="#10B981" font-size="7" text-anchor="middle">Merozoites released</text>'
        f'<rect x="285" y="45" width="120" height="85" rx="6" fill="#1E293B" stroke="#EF4444"/>'
        f'<text x="345" y="65" fill="#EF4444" font-size="8" font-weight="bold" text-anchor="middle">3. Erythrocyte Cycle</text>'
        f'<text x="345" y="85" fill="#CBD5E1" font-size="7" text-anchor="middle">Multiplies inside RBCs</text>'
        f'<text x="345" y="98" fill="#F87171" font-size="7" text-anchor="middle">RBCs burst synchronously</text>'
        f'<text x="345" y="112" fill="#EF4444" font-size="7" font-weight="bold" text-anchor="middle">Cyclic fever &amp; chills</text>'
        f'<rect x="20" y="145" width="380" height="75" rx="6" fill="#0F172A" stroke="#334155"/>'
        f'<text x="210" y="165" fill="#F8FAFC" font-size="9" font-weight="bold" text-anchor="middle">Vector Control &amp; Prophylaxis Strategies</text>'
        f'<text x="210" y="185" fill="#CBD5E1" font-size="8" text-anchor="middle">Insecticide-treated bed nets, draining stagnant water pools, indoor residual spraying</text>'
        f'<text x="210" y="202" fill="#38BDF8" font-size="8" text-anchor="middle">Prophylactic antimalarial medication before visiting endemic regions</text>'
        f'</svg>'
    )


def _build_fungal_diseases_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Pathogenic Fungi: Candida Thrush &amp; Athlete\'s Foot</text>'
        f'<rect x="25" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="100" y="68" fill="#38BDF8" font-size="9" font-weight="bold" text-anchor="middle">Candida albicans (Thrush)</text>'
        f'<text x="100" y="90" fill="#CBD5E1" font-size="7" text-anchor="middle">Dimorphic opportunistic yeast</text>'
        f'<text x="100" y="103" fill="#CBD5E1" font-size="7" text-anchor="middle">Oral cavity &amp; vaginal mucosa</text>'
        f'<text x="100" y="125" fill="#F59E0B" font-size="7" font-weight="bold" text-anchor="middle">Predisposing Factors:</text>'
        f'<text x="100" y="140" fill="#CBD5E1" font-size="7" text-anchor="middle">Prolonged antibiotic therapy</text>'
        f'<text x="100" y="152" fill="#CBD5E1" font-size="7" text-anchor="middle">Immunodeficiency (HIV/AIDS)</text>'
        f'<text x="100" y="165" fill="#CBD5E1" font-size="7" text-anchor="middle">White pseudomembranes</text>'
        f'<rect x="205" y="45" width="150" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="280" y="68" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Tinea pedis (Athlete\'s Foot)</text>'
        f'<text x="280" y="90" fill="#CBD5E1" font-size="7" text-anchor="middle">Dermatophyte mould</text>'
        f'<text x="280" y="103" fill="#CBD5E1" font-size="7" text-anchor="middle">Keratinolytic hyphae</text>'
        f'<text x="280" y="125" fill="#FDE047" font-size="7" font-weight="bold" text-anchor="middle">Favours Moist Warmth:</text>'
        f'<text x="280" y="140" fill="#CBD5E1" font-size="7" text-anchor="middle">Interdigital toe webbing</text>'
        f'<text x="280" y="152" fill="#CBD5E1" font-size="7" text-anchor="middle">Cracked, pruritic skin</text>'
        f'<text x="280" y="165" fill="#CBD5E1" font-size="7" text-anchor="middle">Topical antifungal azoles</text>'
        f'<text x="190" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Treated with specific fungicides; completely immune to antibacterial drugs</text>'
        f'</svg>'
    )


def _build_kirby_bauer_svg(seed: int) -> str:
    r = random.Random(seed)
    r_a = 28 + (seed % 10)
    r_b = 10 + (seed % 5)
    r_c = 36 + (seed % 8)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Kirby-Bauer Antibiotic Sensitivity Assay [Assay {seed % 1000}]</text>'
        f'<circle cx="190" cy="130" r="85" fill="#334155" stroke="#94A3B8" stroke-width="3"/>'
        f'<circle cx="190" cy="130" r="82" fill="#713F12" opacity="0.6"/>'
        f'<circle cx="145" cy="100" r="{r_a}" fill="#1E293B"/>'
        f'<circle cx="145" cy="100" r="10" fill="#CBD5E1" stroke="#0F172A"/>'
        f'<text x="145" y="103" fill="#0F172A" font-size="7" font-weight="bold" text-anchor="middle">AMP</text>'
        f'<circle cx="235" cy="100" r="{r_b}" fill="#1E293B"/>'
        f'<circle cx="235" cy="100" r="10" fill="#CBD5E1" stroke="#0F172A"/>'
        f'<text x="235" y="103" fill="#0F172A" font-size="7" font-weight="bold" text-anchor="middle">PEN</text>'
        f'<circle cx="190" cy="165" r="{r_c}" fill="#1E293B"/>'
        f'<circle cx="190" cy="165" r="10" fill="#CBD5E1" stroke="#0F172A"/>'
        f'<text x="190" y="168" fill="#0F172A" font-size="7" font-weight="bold" text-anchor="middle">TET</text>'
        f'<text x="145" y="70" fill="#38BDF8" font-size="7" text-anchor="middle">Zone: {r_a * 2} mm</text>'
        f'<text x="235" y="70" fill="#F87171" font-size="7" text-anchor="middle">Zone: {r_b * 2} mm</text>'
        f'<text x="190" y="210" fill="#10B981" font-size="7" text-anchor="middle">Zone: {r_c * 2} mm</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Diameter of clear inhibition zone is directly proportional to antibiotic efficacy</text>'
        f'</svg>'
    )


def _build_agar_factors_svg(seed: int) -> str:
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="200" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Investigation: Temperature Influence on Bread Mould Growth</text>'
        f'<rect x="15" y="45" width="85" height="150" rx="6" fill="#1E293B" stroke="#0284C7"/>'
        f'<text x="57" y="65" fill="#38BDF8" font-size="8" font-weight="bold" text-anchor="middle">Container A</text>'
        f'<text x="57" y="80" fill="#94A3B8" font-size="7" text-anchor="middle">Fridge (4°C)</text>'
        f'<rect x="25" y="95" width="65" height="40" fill="#78350F" opacity="0.6"/>'
        f'<circle cx="57" cy="115" r="5" fill="#0F172A"/>'
        f'<text x="57" y="160" fill="#38BDF8" font-size="8" text-anchor="middle">5% Cover</text>'
        f'<text x="57" y="180" fill="#CBD5E1" font-size="6" text-anchor="middle">Enzymes inactive</text>'
        f'<rect x="110" y="45" width="85" height="150" rx="6" fill="#1E293B" stroke="#10B981"/>'
        f'<text x="152" y="65" fill="#10B981" font-size="8" font-weight="bold" text-anchor="middle">Container B</text>'
        f'<text x="152" y="80" fill="#94A3B8" font-size="7" text-anchor="middle">Cupboard (15°C)</text>'
        f'<rect x="120" y="95" width="65" height="40" fill="#78350F" opacity="0.6"/>'
        f'<circle cx="145" cy="115" r="10" fill="#0F172A"/>'
        f'<text x="152" y="160" fill="#10B981" font-size="8" text-anchor="middle">25% Cover</text>'
        f'<text x="152" y="180" fill="#CBD5E1" font-size="6" text-anchor="middle">Slow growth</text>'
        f'<rect x="205" y="45" width="85" height="150" rx="6" fill="#1E293B" stroke="#F59E0B"/>'
        f'<text x="247" y="65" fill="#F59E0B" font-size="8" font-weight="bold" text-anchor="middle">Container C</text>'
        f'<text x="247" y="80" fill="#94A3B8" font-size="7" text-anchor="middle">Room (25°C)</text>'
        f'<rect x="215" y="95" width="65" height="40" fill="#78350F" opacity="0.6"/>'
        f'<circle cx="247" cy="115" r="18" fill="#0F172A"/>'
        f'<text x="247" y="160" fill="#F59E0B" font-size="8" text-anchor="middle">75% Cover</text>'
        f'<text x="247" y="180" fill="#CBD5E1" font-size="6" text-anchor="middle">Optimal warmth</text>'
        f'<rect x="300" y="45" width="85" height="150" rx="6" fill="#1E293B" stroke="#EF4444"/>'
        f'<text x="342" y="65" fill="#EF4444" font-size="8" font-weight="bold" text-anchor="middle">Container D</text>'
        f'<text x="342" y="80" fill="#94A3B8" font-size="7" text-anchor="middle">Windowsill (35°C)</text>'
        f'<rect x="310" y="95" width="65" height="40" fill="#0F172A"/>'
        f'<text x="342" y="160" fill="#EF4444" font-size="8" text-anchor="middle">95% Cover</text>'
        f'<text x="342" y="180" fill="#CBD5E1" font-size="6" text-anchor="middle">Rapid proliferation</text>'
        f'<text x="200" y="230" fill="#CBD5E1" font-size="9" text-anchor="middle">Independent variable: Temperature; Dependent variable: Percentage mould cover</text>'
        f'</svg>'
    )


# ---------------------------------------------------------------------------

"""Grade 10 Life Sciences: Biodiversity and classification (Archetypes 26-50)

Grounding:
  - curriculum_docs_auto/LifeSciences_Gr10/Term 3/02. Biodiversity and classification.md
  - CAPS Life Sciences Grade 10 Term 3: Biodiversity and classification
  - Diagram Policy: VECTOR_2D_OR_GRAPH with publication-grade, seed-varied inline vector SVGs.

Covers:
  26: Kingdom Monera: bacterial cellular morphology (cocci, bacilli, spirilla) [Vector SVG]
  27: Kingdom Monera: bacterial nutrition (photoautotrophs, chemoautotrophs, heterotrophs)
  28: Beneficial bacteria: Rhizobium nitrogen fixation and industrial biotechnology
  29: Pathogenic bacteria: Mycobacterium tuberculosis, Vibrio cholerae and antibiotic action
  30: Kingdom Protista: polyphyletic eukaryotic diversity overview [Vector SVG]
  31: Protist protozoa locomotion: Amoeba (pseudopodia), Paramecium (cilia), Euglena (flagella) [Vector SVG]
  32: Protist algae: autotrophic chloroplasts, aquatic primary productivity and phytoplankton
  33: Kingdom Fungi: vegetative hyphae, subterranean mycelium, chitinous cell walls [Vector SVG]
  34: Fungal nutrition: saprotrophic extracellular enzymatic digestion and absorption
  35: Fungal ecological significance: primary decomposers and organic nutrient recycling
  36: Fungal mutualistic symbioses: mycorrhizae in plant roots and composite lichens
  37: Kingdom Plantae: diagnostic features (cellulose wall, chlorophyll a/b, alternation of generations)
  38: Plant evolution: Bryophytes (non-vascular, dominant gametophyte, flagellated sperm) [Vector SVG]
  39: Plant evolution: Pteridophytes (seedless vascular, independent sporophyte, sori) [Vector SVG]
  40: Plant evolution: Gymnosperms (naked seeds exposed on cone scales, wind pollination) [Vector SVG]
  41: Plant evolution: Angiosperms (flowers, ovaries developing into fruits, double fertilization) [Vector SVG]
  42: Kingdom Animalia: tissue layers (diploblastic vs triploblastic) and symmetry (radial vs bilateral) [Vector SVG]
  43: Invertebrate phyla: Porifera, Cnidaria, Platyhelminthes, Annelida [Vector SVG]
  44: Phylum Arthropoda classes: Insecta, Arachnida, Crustacea, Myriapoda [Vector SVG]
  45: Phylum Chordata hallmarks: notochord, dorsal hollow nerve cord, pharyngeal slits, post-anal tail
  46: Vertebrate classes: Chondrichthyes/Osteichthyes, Amphibia, Reptilia, Aves, Mammalia [Vector SVG]
  47: Phylogenetic trees: reading root common ancestors, nodes, and monophyletic clades [Vector SVG]
  48: Cladogram construction: synapomorphies (shared derived characters) and evolutionary branching [Vector SVG]
  49: Carl Woese's Three-Domain system: Archaea, Bacteria, Eukarya based on 16S/18S rRNA sequences [Vector SVG]
  50: Diagnostic misconception autopsy: fungal autotrophy fallacies and evolutionary progression errors
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List


def _build_bacterial_morphology_svg(seed: int) -> str:
    """Generates an inline vector SVG showing bacterial shapes: cocci, bacilli, spirilla."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Kingdom Monera: Bacterial Morphologies [Variant {seed % 1000}]</text>'
        f'<rect x="25" y="45" width="100" height="150" rx="8" fill="#1E293B" stroke="#0284C7" stroke-width="1.5"/>'
        f'<text x="75" y="68" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Cocci (Spherical)</text>'
        f'<circle cx="60" cy="100" r="10" fill="#0284C7"/>'
        f'<circle cx="80" cy="100" r="10" fill="#0284C7"/>'
        f'<circle cx="70" cy="118" r="10" fill="#0284C7"/>'
        f'<text x="75" y="165" fill="#94A3B8" font-size="8" text-anchor="middle">e.g. *Staphylococcus*</text>'
        f'<rect x="140" y="45" width="100" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="190" y="68" fill="#10B981" font-size="10" font-weight="bold" text-anchor="middle">Bacilli (Rod-shaped)</text>'
        f'<rect x="165" y="95" width="50" height="18" rx="9" fill="#10B981"/>'
        f'<rect x="165" y="120" width="50" height="18" rx="9" fill="#10B981"/>'
        f'<text x="190" y="165" fill="#94A3B8" font-size="8" text-anchor="middle">e.g. *Lactobacillus*</text>'
        f'<rect x="255" y="45" width="100" height="150" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="305" y="68" fill="#F59E0B" font-size="10" font-weight="bold" text-anchor="middle">Spirilla (Spiral)</text>'
        f'<path d="M 285 95 Q 305 105 305 115 T 325 125 T 305 135" fill="none" stroke="#F59E0B" stroke-width="4" stroke-linecap="round"/>'
        f'<text x="305" y="165" fill="#94A3B8" font-size="8" text-anchor="middle">e.g. *Spirillum*</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Unicellular prokaryotes bounded by a peptidoglycan cell wall</text>'
        f'</svg>'
    )


def _build_protist_locomotion_svg(seed: int) -> str:
    """Generates an inline vector SVG showing protist locomotion organelles."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Kingdom Protista: Protozoan Motility Modes</text>'
        f'<rect x="25" y="45" width="100" height="150" rx="8" fill="#1E293B" stroke="#0284C7" stroke-width="1.5"/>'
        f'<text x="75" y="65" fill="#38BDF8" font-size="9" font-weight="bold" text-anchor="middle">*Amoeba*</text>'
        f'<path d="M 50 100 C 35 115 45 140 65 145 C 85 150 95 130 105 135 C 115 120 100 95 85 90 Z" fill="#0284C7" opacity="0.6"/>'
        f'<text x="75" y="170" fill="#94A3B8" font-size="8" text-anchor="middle">Pseudopodia (Amoeboid)</text>'
        f'<rect x="140" y="45" width="100" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="190" y="65" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">*Paramecium*</text>'
        f'<ellipse cx="190" cy="115" rx="20" ry="35" fill="#10B981" opacity="0.6"/>'
        f'<path d="M 165 95 L 160 92 M 165 115 L 158 115 M 165 135 L 160 138 M 215 95 L 220 92 M 215 115 L 222 115 M 215 135 L 220 138" stroke="#FDE047" stroke-width="1.5"/>'
        f'<text x="190" y="170" fill="#94A3B8" font-size="8" text-anchor="middle">Cilia (Coordinated Beat)</text>'
        f'<rect x="255" y="45" width="100" height="150" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="305" y="65" fill="#F59E0B" font-size="9" font-weight="bold" text-anchor="middle">*Euglena*</text>'
        f'<ellipse cx="305" cy="120" rx="16" ry="32" fill="#F59E0B" opacity="0.6"/>'
        f'<path d="M 305 88 Q 320 60 315 45" fill="none" stroke="#FDE047" stroke-width="2"/>'
        f'<text x="305" y="170" fill="#94A3B8" font-size="8" text-anchor="middle">Flagellum (Whiplike)</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Single-celled aquatic eukaryotes utilizing diverse motile structures</text>'
        f'</svg>'
    )


def _build_fungal_structure_svg(seed: int) -> str:
    """Generates an inline vector SVG of fungal hyphae, mycelium, and fruiting body."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Kingdom Fungi: Morphological Architecture</text>'
        f'<path d="M 120 100 C 120 40, 260 40, 260 100 Z" fill="#D97706" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="190" y="80" fill="#FEF3C7" font-size="10" font-weight="bold" text-anchor="middle">Cap (Pileus with Spores)</text>'
        f'<rect x="175" y="100" width="30" height="70" rx="4" fill="#FEF3C7" stroke="#D97706" stroke-width="1.5"/>'
        f'<text x="190" y="140" fill="#78350F" font-size="9" text-anchor="middle">Stipe</text>'
        f'<line x1="40" y1="170" x2="340" y2="170" stroke="#64748B" stroke-width="2"/>'
        f'<text x="60" y="165" fill="#94A3B8" font-size="8">Soil Surface</text>'
        f'<path d="M 175 170 C 160 190, 130 185, 100 205 M 190 170 C 190 200, 180 215, 175 230 M 205 170 C 220 190, 250 195, 290 210" stroke="#FDE047" stroke-width="1.5" fill="none"/>'
        f'<text x="190" y="205" fill="#FDE047" font-size="9" font-weight="bold" text-anchor="middle">Subterranean Mycelium (Hyphae network)</text>'
        f'<text x="190" y="240" fill="#CBD5E1" font-size="8" text-anchor="middle">Cell walls of chitin; absorptive heterotrophy via digestive exoenzymes</text>'
        f'</svg>'
    )


def _build_plant_cladogram_svg(seed: int) -> str:
    """Generates an inline vector SVG representing plant evolutionary innovations."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Plant Evolutionary Transitions [Clade {seed % 1000}]</text>'
        f'<line x1="40" y1="190" x2="340" y2="190" stroke="#64748B" stroke-width="3"/>'
        f'<line x1="80" y1="190" x2="80" y2="80" stroke="#10B981" stroke-width="2"/>'
        f'<text x="80" y="70" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Bryophytes</text>'
        f'<line x1="160" y1="190" x2="160" y2="80" stroke="#10B981" stroke-width="2"/>'
        f'<text x="160" y="70" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Pteridophytes</text>'
        f'<line x1="240" y1="190" x2="240" y2="80" stroke="#10B981" stroke-width="2"/>'
        f'<text x="240" y="70" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Gymnosperms</text>'
        f'<line x1="320" y1="190" x2="320" y2="80" stroke="#10B981" stroke-width="2"/>'
        f'<text x="320" y="70" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Angiosperms</text>'
        f'<circle cx="120" cy="190" r="5" fill="#EF4444"/>'
        f'<text x="120" y="210" fill="#EF4444" font-size="7" text-anchor="middle">Vascular Tissue</text>'
        f'<circle cx="200" cy="190" r="5" fill="#EF4444"/>'
        f'<text x="200" y="210" fill="#EF4444" font-size="7" text-anchor="middle">True Seeds</text>'
        f'<circle cx="280" cy="190" r="5" fill="#EF4444"/>'
        f'<text x="280" y="210" fill="#EF4444" font-size="7" text-anchor="middle">Flowers &amp; Fruit</text>'
        f'<text x="190" y="240" fill="#CBD5E1" font-size="9" text-anchor="middle">Progressive emancipation from reliance on environmental water for fertilization</text>'
        f'</svg>'
    )


def _build_animal_phyla_svg(seed: int) -> str:
    """Generates an inline vector SVG representing invertebrate symmetry and body plan transitions."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Kingdom Animalia: Body Plan Architecture</text>'
        f'<rect x="25" y="45" width="100" height="150" rx="8" fill="#1E293B" stroke="#0284C7" stroke-width="1.5"/>'
        f'<text x="75" y="68" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Porifera</text>'
        f'<ellipse cx="75" cy="115" rx="20" ry="35" fill="#0284C7" opacity="0.5"/>'
        f'<text x="75" y="165" fill="#94A3B8" font-size="8" text-anchor="middle">Asymmetrical / No Tissues</text>'
        f'<rect x="140" y="45" width="100" height="150" rx="8" fill="#1E293B" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="190" y="68" fill="#10B981" font-size="10" font-weight="bold" text-anchor="middle">Cnidaria</text>'
        f'<circle cx="190" cy="115" r="25" fill="#10B981" opacity="0.5"/>'
        f'<line x1="190" y1="85" x2="190" y2="145" stroke="#FDE047" stroke-width="1.5"/>'
        f'<line x1="160" y1="115" x2="220" y2="115" stroke="#FDE047" stroke-width="1.5"/>'
        f'<text x="190" y="165" fill="#94A3B8" font-size="8" text-anchor="middle">Radial Symmetry (Diploblastic)</text>'
        f'<rect x="255" y="45" width="100" height="150" rx="8" fill="#1E293B" stroke="#F59E0B" stroke-width="1.5"/>'
        f'<text x="305" y="68" fill="#F59E0B" font-size="10" font-weight="bold" text-anchor="middle">Bilateria (Arthropoda)</text>'
        f'<ellipse cx="305" cy="115" rx="18" ry="30" fill="#F59E0B" opacity="0.5"/>'
        f'<line x1="305" y1="80" x2="305" y2="150" stroke="#EF4444" stroke-width="2"/>'
        f'<text x="305" y="165" fill="#94A3B8" font-size="8" text-anchor="middle">Bilateral Symmetry (Triploblastic)</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Cephalization and directional movement correlate with bilateral symmetry</text>'
        f'</svg>'
    )


def _build_phylogenetic_tree_svg(seed: int) -> str:
    """Generates an inline vector SVG representing a phylogenetic tree with nodes and clades."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Phylogenetic Tree: Cladistic Nodes [Topology {seed % 1000}]</text>'
        f'<line x1="40" y1="180" x2="100" y2="180" stroke="#94A3B8" stroke-width="2"/>'
        f'<text x="35" y="184" fill="#94A3B8" font-size="8" text-anchor="end">Root Ancestor</text>'
        f'<circle cx="100" cy="180" r="4" fill="#EF4444"/>'
        f'<line x1="100" y1="180" x2="180" y2="120" stroke="#94A3B8" stroke-width="2"/>'
        f'<line x1="100" y1="180" x2="330" y2="180" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="335" y="184" fill="#38BDF8" font-size="9">Taxon C (Outgroup)</text>'
        f'<circle cx="180" cy="120" r="4" fill="#EF4444"/>'
        f'<line x1="180" y1="120" x2="330" y2="70" stroke="#10B981" stroke-width="2"/>'
        f'<text x="335" y="74" fill="#10B981" font-size="9">Taxon A (Sister Taxa)</text>'
        f'<line x1="180" y1="120" x2="330" y2="120" stroke="#10B981" stroke-width="2"/>'
        f'<text x="335" y="124" fill="#10B981" font-size="9">Taxon B (Sister Taxa)</text>'
        f'<text x="180" y="140" fill="#FDE047" font-size="8">Recent Common Ancestor of A &amp; B</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Branch points (nodes) represent speciation events from shared ancestral lineages</text>'
        f'</svg>'
    )


def builder_26_kingdom_monera_bacterial_morphology_cocci_bacilli_spirilla(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_bacterial_morphology_svg(seed)
    shape_target = r.choice(
        [
            ("cocci", "spherical or ovoid bacterial cells occurring singly, in chains (Streptococcus), or in clusters (Staphylococcus)"),
            ("bacilli", "cylindrical, rod-shaped bacterial cells frequently forming chains (e.g. Lactobacillus, Bacillus)"),
            ("spirilla", "rigid, helical or corkscrew-shaped elongated bacterial cells possessing external flagella"),
        ]
    )
    prompt = (
        "Examine the accompanying diagram of bacterial morphologies in Kingdom Monera. "
        f"Which statement correctly describes the cellular geometry and arrangement of **{shape_target[0]}**?"
    )
    correct = f"**{shape_target[0].capitalize()}** are {shape_target[1]}."
    distractors = [
        f"**{shape_target[0].capitalize()}** are giant multicellular marine trees with woody trunks.",
        f"**{shape_target[0].capitalize()}** are non-living mineral crystals that dissolve completely in air.",
        f"**{shape_target[0].capitalize()}** are vertebrate mammals that have warm red blood and hair.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_26",
        "archetype": "26_kingdom_monera_bacterial_morphology_cocci_bacilli_spirilla",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "26_kingdom_monera_bacterial_morphology_cocci_bacilli_spirilla",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "bacterial_shape_classification_error",
            "monera_cellular_nature_confusion",
        ],
        "hints": [
            "Coccus = round/spherical ball.",
            "Bacillus = rod/capsule shape.",
            "Spirillum = spiral corkscrew.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Match shape term {shape_target[0]} to cellular morphology.\n"
            f"Step 2: Confirm: {shape_target[1]}.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify bacterial morphological category.",
            "Step 2: State structural geometry and typical arrangement.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_27_kingdom_monera_bacterial_nutrition_autotrophic_vs_heterotrophic(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Bacteria display immense metabolic diversity in their nutritional strategies. "
        "Which statement accurately contrasts **photoautotrophic**, **chemoautotrophic**, and **heterotrophic** bacteria?"
    )
    correct = (
        "Photoautotrophs synthesize organic molecules using solar energy and photosynthetic pigments (e.g. Cyanobacteria); "
        "chemoautotrophs derive metabolic energy by oxidizing inorganic chemical compounds (e.g. nitrifying bacteria); "
        "while heterotrophs absorb pre-formed organic compounds from living hosts (parasites) or decaying organic detritus (saprotrophs)."
    )
    distractors = [
        "All bacteria obtain energy solely by eating grass and chewing cud like cows.",
        "Photoautotrophs consume other bacteria in pitch-dark subterranean caves, while heterotrophs synthesize organic glucose purely from free oxygen.",
        "Bacteria have no metabolism and require zero chemical energy throughout their existence.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_27",
        "archetype": "27_kingdom_monera_bacterial_nutrition_autotrophic_vs_heterotrophic",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "27_kingdom_monera_bacterial_nutrition_autotrophic_vs_heterotrophic",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "chemoautotrophy_concept_failure",
            "bacterial_heterotrophy_classification_error",
        ],
        "hints": [
            "Photo = light energy. Chemo = chemical oxidation energy.",
            "Hetero = obtains preformed organic carbon from other organisms.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Differentiate energy sources: light (photo-) vs inorganic bonds (chemo-) vs organic substrates (hetero-).\n"
            f"Step 2: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define autotrophy versus heterotrophy in bacteria.",
            "Step 2: Contrast photoautotrophy and chemoautotrophy.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_28_beneficial_bacteria_nitrogen_fixation_and_biotechnology(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    application = r.choice(
        [
            ("Nitrogen fixation by *Rhizobium*", "converting atmospheric nitrogen gas into ammonium ions inside root nodules of legumes to enrich soil fertility"),
            ("Dairy fermentation by *Lactobacillus*", "fermenting lactose sugar into lactic acid to produce yoghurt, maas, and aged cheeses"),
            ("Human gut microbiome (*Escherichia coli*)", "synthesizing essential vitamin K and B-complex vitamins while preventing pathogenic colonization"),
        ]
    )
    prompt = (
        "While bacteria are frequently associated with infectious disease, the majority are non-pathogenic and execute critical ecological and economic roles. "
        f"How does **{application[0]}** directly benefit ecosystems or human health?"
    )
    correct = f"It acts by {application[1]}."
    distractors = [
        "It poisons all farm animals and turns soil into sterile glass.",
        "It destroys human DNA and causes immediate blindness.",
        "It acts as a radioactive bomb that boils groundwater.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_28",
        "archetype": "28_beneficial_bacteria_nitrogen_fixation_and_biotechnology",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "28_beneficial_bacteria_nitrogen_fixation_and_biotechnology",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "bacteria_universally_pathogenic_fallacy",
            "rhizobium_mutualism_misunderstanding",
        ],
        "hints": [
            "Bacteria are indispensable for nutrient recycling, human gut health, and food production.",
            f"Review {application[0]}.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify beneficial role of {application[0]}.\n"
            f"Step 2: Connect to {application[1]}.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify specific beneficial bacterial application.",
            "Step 2: Explain biochemical or ecological mechanism.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_29_pathogenic_bacteria_tuberculosis_cholera_and_antibiotics(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    pathogen = r.choice(
        [
            ("*Mycobacterium tuberculosis*", "infects pulmonary alveoli, forming tubercles and causing chronic hemoptysis (coughing blood), night sweats, and weight loss"),
            ("*Vibrio cholerae*", "colonizes the small intestine, releasing enterotoxins that cause severe profuse watery diarrhea and rapid life-threatening dehydration"),
        ]
    )
    prompt = (
        f"In South African public health, bacterial infections such as **{pathogen[0]}** represent significant medical challenges. "
        "What clinical pathology does this bacterium produce, and why do **antibiotics** successfully kill bacteria without damaging human host cells?"
    )
    correct = (
        f"This bacterium {pathogen[1]}; "
        "antibiotics selectively disrupt biochemical targets unique to prokaryotes (such as peptidoglycan cell wall synthesis or 70S bacterial ribosomes) that human eukaryotic cells do not possess."
    )
    distractors = [
        "This bacterium causes broken leg bones; antibiotics kill bacteria by setting human blood on fire.",
        "This bacterium infects only fingernails; antibiotics are sugar pills that contain no medicine.",
        "Antibiotics destroy both human eukaryotic cells and bacterial cells equally because there are zero structural differences between them.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_29",
        "archetype": "29_pathogenic_bacteria_tuberculosis_cholera_and_antibiotics",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "29_pathogenic_bacteria_tuberculosis_cholera_and_antibiotics",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "antibiotic_selective_toxicity_error",
            "bacterial_pathology_symptomatology_confusion",
        ],
        "hints": [
            "Antibiotics exploit selective toxicity (attacking peptidoglycan or 70S ribosomes).",
            "Human cells have 80S ribosomes and NO peptidoglycan walls.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Match pathology: {pathogen[0]} -> {pathogen[1]}.\n"
            "Step 2: Explain selective toxicity of antibiotics against prokaryotic cell targets.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Describe pathology of target bacterium.",
            "Step 2: Explain biochemical basis of selective antibiotic action.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_30_kingdom_protista_polyphyletic_eukaryotic_diversity_overview(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_protist_locomotion_svg(seed)
    prompt = (
        "Unicellular and simple colonial eukaryotic organisms display considerable metabolic and structural divergence. "
        "In Whittaker's classification taxonomy, which cellular criterion fundamentally unites all members assigned to Kingdom Protista?"
    )
    correct = (
        "Presence of a membrane-enclosed nucleus and linear chromosomes within a predominantly single-cell body plan."
    )
    distractors = [
        "Lack of nuclear envelopes with circular plasmids and murein walls.",
        "Obligate autotrophic synthesis via secondary endosymbiotic plastids.",
        "Complex organ system formation derived from three embryonic germ layers.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_30",
        "archetype": "30_kingdom_protista_polyphyletic_eukaryotic_diversity_overview",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "30_kingdom_protista_polyphyletic_eukaryotic_diversity_overview",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "protista_definition_confusion",
            "protist_tissue_differentiation_error",
        ],
        "hints": [
            "Protists are EUKARYOTES, but they lack true organ tissues.",
            "They are primarily microscopic single cells (algae, protozoa).",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Protista definition: eukaryotic single cells or simple colonies.\n"
            "Step 2: Contrast with Plantae/Animalia/Fungi by lack of complex tissue specialization.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define Kingdom Protista.",
            "Step 2: Contrast against higher multicellular kingdoms.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_31_protist_protozoa_locomotion_amoeba_paramecium_euglena(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_protist_locomotion_svg(seed)
    protozoan = r.choice(
        [
            ("*Amoeba proteus*", "pseudopodia (temporary cytoplasmic projections driven by actin microfilaments and sol-gel streaming)"),
            ("*Paramecium caudatum*", "cilia (thousands of short, synchronized hairlike projections beating in coordinated metachronal waves)"),
            ("*Euglena gracilis*", "flagella (long whip-like undulating protein appendages pulling the cell forward)"),
        ]
    )
    prompt = (
        "Examine the accompanying diagram of protozoan motility. "
        f"Which specialized locomotory organelle is utilized by **{protozoan[0]}** for active movement and prey capture?"
    )
    correct = f"**{protozoan[0]}** moves by means of {protozoan[1]}."
    distractors = [
        f"**{protozoan[0]}** moves by flying with feathered wings through atmospheric air.",
        f"**{protozoan[0]}** moves by rolling on rigid bone wheels.",
        f"**{protozoan[0]}** is completely immotile and permanently cemented inside limestone rock.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_31",
        "archetype": "31_protist_protozoa_locomotion_amoeba_paramecium_euglena",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "31_protist_protozoa_locomotion_amoeba_paramecium_euglena",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "protozoan_locomotion_organelle_confusion",
            "cilia_vs_flagella_distinction_error",
        ],
        "hints": [
            "*Amoeba* = pseudopodia (false feet).",
            "*Paramecium* = cilia (short hairs).",
            "*Euglena* = flagellum (whip).",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Match {protozoan[0]} to its motility organelle: {protozoan[1]}.\n"
            f"Step 2: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify target protozoan taxon.",
            "Step 2: Match to its specific locomotory mechanism.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_32_protist_algae_autotrophic_chloroplasts_and_phytoplankton(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Plant-like protists (unicellular algae, diatoms, and dinoflagellates) form the foundation of aquatic ecosystems as **phytoplankton**. "
        "What critical ecological and geochemical role do phytoplankton perform in the global biosphere?"
    )
    correct = (
        "They carry out approximately 50% of global photosynthetic carbon fixation and generate roughly half of Earth's atmospheric oxygen ($O_2$), "
        "serving as the indispensable base primary producers for all marine and freshwater trophic webs."
    )
    distractors = [
        "They consume all dissolved oxygen in the ocean and convert sea water into boiling methane gas.",
        "They are microscopic parasites that kill all whales within 24 hours.",
        "They produce zero oxygen and exist solely to reflect ultraviolet starlight.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_32",
        "archetype": "32_protist_algae_autotrophic_chloroplasts_and_phytoplankton",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "32_protist_algae_autotrophic_chloroplasts_and_phytoplankton",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "phytoplankton_primary_productivity_underestimation",
            "marine_oxygen_contribution_misconception",
        ],
        "hints": [
            "Every second breath of oxygen humans inhale is generated by marine phytoplankton.",
            "They are the primary producers driving ocean food webs.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Phytoplankton = photosynthetic marine protists (diatoms, dinoflagellates, green algae).\n"
            "Step 2: Produce ~50% of atmospheric oxygen and form the foundation of marine food pyramids.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: State biological nature of phytoplankton.",
            "Step 2: Quantify ecological and geochemical role in carbon/oxygen cycles.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_33_kingdom_fungi_hyphae_mycelium_and_chitinous_cell_walls(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_fungal_structure_svg(seed)
    prompt = (
        "Examine the accompanying diagram of fungal morphology. "
        "Which statement accurately delineates the vegetative body organization and cell wall biochemistry of organisms in Kingdom Fungi?"
    )
    correct = (
        "The vegetative fungal body consists of a subterranean network of microscopic branching tubular filaments called **hyphae** that collectively form a **mycelium**; "
        "their rigid cell walls are composed of **chitin** (a strong nitrogenous polysaccharide), not cellulose."
    )
    distractors = [
        "Fungi are composed of bone osteons surrounded by calcium phosphate cell walls.",
        "Fungal bodies are composed of green photosynthetic leaf blades supported by thick lignified xylem tree trunks.",
        "Fungi have no cell walls and consist of naked fat droplets that dissolve in rain.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_33",
        "archetype": "33_kingdom_fungi_hyphae_mycelium_and_chitinous_cell_walls",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "33_kingdom_fungi_hyphae_mycelium_and_chitinous_cell_walls",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "fungal_cell_wall_cellulose_fallacy",
            "hyphae_vs_mycelium_relationship_error",
        ],
        "hints": [
            "Fungal cell walls = CHITIN (same material as arthropod exoskeletons!).",
            "Hyphae = individual threads. Mycelium = the entire tangled web.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Fungal filaments = hyphae; web = mycelium.\n"
            "Step 2: Cell wall polymer = chitin (distinguishing Fungi from Plantae's cellulose).\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define hyphae and mycelium.",
            "Step 2: State cell wall biochemistry (chitin).",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_34_fungal_nutrition_saprophytic_extracellular_digestion(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_fungal_structure_svg(seed)
    prompt = (
        "Unlike green plants (which photosynthesize) and animals (which ingest food into internal guts), fungi exhibit **absorptive heterotrophy**. "
        "How do saprotrophic fungi digest and assimilate organic nutrients from dead organic substrates?"
    )
    correct = (
        "Hyphae secrete digestive **exoenzymes** directly into the external substrate to break down complex polymers (cellulose, lignin, proteins) into soluble monomers outside the body, "
        "which are subsequently absorbed across the fungal cell wall via facilitated diffusion and active transport."
    )
    distractors = [
        "Fungi swallow solid rotting forest logs whole and grind them mechanically inside thick muscular stomach pouch gizzards.",
        "Fungi produce food using green chloroplasts powered by sunlight like daisies.",
        "Fungi filter nitrogen gas directly out of clouds using flying spores.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_34",
        "archetype": "34_fungal_nutrition_saprophytic_extracellular_digestion",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "34_fungal_nutrition_saprophytic_extracellular_digestion",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "extracellular_digestion_concept_error",
            "fungal_autotrophy_fallacy",
        ],
        "hints": [
            "Extracellular digestion: Digestion occurs OUTSIDE the fungal cell body.",
            "Enzymes are secreted out, nutrients are absorbed in.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Fungi lack mouths/internal guts; they perform extracellular digestion.\n"
            "Step 2: Hyphal tips secrete hydrolytic enzymes; monomers are absorbed through walls.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Explain extracellular digestion mechanism.",
            "Step 2: Trace secretion of exoenzymes and absorption of monomers.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_35_fungal_ecological_role_decomposers_and_nutrient_recycling(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "What ecological catastrophe would transpire across terrestrial biomes if all saprotrophic fungi were suddenly eradicated?"
    )
    correct = (
        "Dead plant matter, fallen trees, and animal carcasses would accumulate indefinitely without decomposing; "
        "essential biogeochemical elements (carbon, nitrogen, phosphorus) would remain permanently locked in dead biomass, starving producers and collapsing food webs."
    )
    distractors = [
        "All forest trees would suddenly turn into solid metallic gold and grow 500 kilometres upward into outer space.",
        "Global temperatures would drop to absolute zero instantly.",
        "Animals would no longer require food and would live forever without eating.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_35",
        "archetype": "35_fungal_ecological_role_decomposers_and_nutrient_recycling",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "35_fungal_ecological_role_decomposers_and_nutrient_recycling",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "decomposer_nutrient_cycling_role_underestimation",
            "biomass_recycling_fallacy",
        ],
        "hints": [
            "Decomposers unlock bound minerals and return carbon to the atmosphere as CO2.",
            "Without them, dead organic matter would pile up miles high.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Fungi are the primary recyclers capable of breaking down recalcitrant lignin and cellulose.\n"
            "Step 2: Eradication terminates mineral mineralization and carbon cycling, causing ecosystem collapse.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: State ecological role of fungi as primary decomposers.",
            "Step 2: Connect decomposition to nutrient regeneration.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_36_fungal_symbioses_mycorrhizae_and_lichens(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    symbiosis = r.choice(
        [
            ("Mycorrhizae", "a mutualism between fungal hyphae and plant roots; fungi enhance water and phosphate uptake while the plant supplies photosynthetic carbohydrates"),
            ("Lichens", "a composite mutualism between a fungal mycobiont (providing structural shelter and moisture) and a photobiont alga/cyanobacterium (supplying photosynthetic sugars)"),
        ]
    )
    prompt = (
        "Fungi engage in intimate mutualistic associations critical to ecological pioneer succession and forestry. "
        f"Which statement correctly details the reciprocal benefits exchanged in **{symbiosis[0]}**?"
    )
    correct = f"**{symbiosis[0]}** is {symbiosis[1]}."
    distractors = [
        f"**{symbiosis[0]}** is a disease where fungi kill plants within five seconds.",
        f"**{symbiosis[0]}** is an association between fungi and plastic bags in landfills.",
        f"**{symbiosis[0]}** is an extinct dinosaur that ate only mushrooms.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_36",
        "archetype": "36_fungal_symbioses_mycorrhizae_and_lichens",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "36_fungal_symbioses_mycorrhizae_and_lichens",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "mycorrhiza_mutualism_confusion",
            "lichen_composite_nature_error",
        ],
        "hints": [
            "Myco = fungus; Rhiza = root (plant-fungus root association).",
            "Lichen = fungus + photosynthetic partner (alga/cyanobacterium).",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify partners and exchanged resources in {symbiosis[0]}.\n"
            f"Step 2: Confirm: {symbiosis[1]}.\n"
            f"Step 3: Select {correct}."
        ),
        "solution_steps": [
            "Step 1: Define target symbiotic association.",
            "Step 2: Detail reciprocal resource exchange.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_37_kingdom_plantae_diagnostic_features_chlorophyll_cellulose(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Organisms classified within **Kingdom Plantae** share fundamental cytological and reproductive traits. "
        "Which combination of features definitively characterizes members of the plant kingdom?"
    )
    correct = (
        "Multicellular eukaryotic autotrophs possessing **chlorophylls a and b** in plastids, rigid **cellulose cell walls**, "
        "storing excess carbohydrates as **starch**, and exhibiting an **alternation of generations** (multicellular haploid gametophyte and diploid sporophyte)."
    )
    distractors = [
        "Unicellular prokaryotic organisms possessing peptidoglycan cell walls and swimming actively with bacterial flagella.",
        "Heterotrophic multicellular organisms with chitin walls that ingest meat into stomachs.",
        "Acellular infectious proteins that reproduce without nucleic acids.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_37",
        "archetype": "37_kingdom_plantae_diagnostic_features_chlorophyll_cellulose",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "37_kingdom_plantae_diagnostic_features_chlorophyll_cellulose",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "plantae_hallmarks_confusion",
            "alternation_of_generations_concept_error",
        ],
        "hints": [
            "Cellulose walls + Chlorophyll a/b + Starch storage + Alternation of generations.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Enumerate diagnostic hallmarks of Plantae.\n"
            "Step 2: Eukaryotic, multicellular, cellulose, autotrophic (chlorophyll a/b), starch, sporic meiosis.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: List diagnostic biochemical and structural features of Plantae.",
            "Step 2: Contrast against Fungi and Protista.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_38_plant_evolution_bryophytes_nonvascular_gametophyte_dominance(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_plant_cladogram_svg(seed)
    prompt = (
        "Examine the plant evolutionary transitions diagram. "
        "Why are **Bryophytes** (mosses, liverworts, hornworts) restricted to damp, shaded habitats and limited to diminutive heights?"
    )
    correct = (
        "They lack true **vascular tissues (xylem and phloem)** for long-distance internal water conduction and structural support; "
        "and their flagellated sperm require an unbroken film of external environmental water to swim to the archegonium for fertilization."
    )
    distractors = [
        "They possess massive lignified oak trunks and deep vascular roots that dissolve immediately if exposed to dry air.",
        "They are carnivorous plants that eat only swimming freshwater sharks.",
        "They reproduce exclusively using flowers pollinated by flying bats at night.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_38",
        "archetype": "38_plant_evolution_bryophytes_nonvascular_gametophyte_dominance",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "38_plant_evolution_bryophytes_nonvascular_gametophyte_dominance",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "bryophyte_vascular_tissue_fallacy",
            "swimming_sperm_water_requirement_confusion",
        ],
        "hints": [
            "No xylem = cannot transport water high against gravity (short stature).",
            "Flagellated sperm = must swim through water drops to fertilize eggs.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Lack of vascular plumbing limits height to diffusion distances.\n"
            "Step 2: Motile sperm require aquatic medium for gametic fusion.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify anatomical constraints of bryophytes.",
            "Step 2: Connect lack of vascular tissue and swimming sperm to ecology.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_39_plant_evolution_pteridophytes_seedless_vascular_xylem_phloem(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_plant_cladogram_svg(seed)
    prompt = (
        "What major evolutionary breakthrough allowed **Pteridophytes** (ferns, clubmosses, horsetails) to attain substantially greater heights than bryophytes, "
        "and what primitive reproductive constraint do ferns still retain?"
    )
    correct = (
        "They evolved true **vascular tissue (lignified xylem and phloem)** providing efficient fluid conduction and structural support; "
        "yet they remain seedless and still depend on external environmental water for flagellated sperm to swim to the egg."
    )
    distractors = [
        "They evolved fleshy edible apples with enclosed seeds, but permanently lost all green photosynthetic chloroplasts.",
        "They produce warm milk for their offspring, but cannot grow roots.",
        "They reproduce exclusively by cloning without any meiosis or spores.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_39",
        "archetype": "39_plant_evolution_pteridophytes_seedless_vascular_xylem_phloem",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "39_plant_evolution_pteridophytes_seedless_vascular_xylem_phloem",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "pteridophyte_seedless_status_error",
            "vascular_evolutionary_significance_confusion",
        ],
        "hints": [
            "Ferns have true vascular tissue (xylem/phloem).",
            "Ferns DO NOT have seeds (they reproduce via spores produced in sori).",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Innovation = vascular tissue with lignified tracheids enabling vertical growth.\n"
            "Step 2: Retention = flagellated sperm requiring moisture for fertilisation.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify evolutionary advancement in pteridophytes.",
            "Step 2: Note primitive reproductive reliance on moisture.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_40_plant_evolution_gymnosperms_naked_seeds_and_cones(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_plant_cladogram_svg(seed)
    prompt = (
        "How did the evolution of **pollen grains** and **seeds** in **Gymnosperms** (conifers, cycads, ginkgoes) completely emancipate plants from reliance on water for sexual reproduction?"
    )
    correct = (
        "Pollen grains transport non-motile male sperm through the air via wind currents directly to the female ovule, eliminating swimming sperm; "
        "and fertilized ovules develop into protected, nutrient-rich **seeds** capable of surviving prolonged desiccation until favourable germination conditions occur."
    )
    distractors = [
        "Gymnosperms swim like fish into ocean depths to lay eggs on coral reefs.",
        "Gymnosperms produce colourful insect-pollinated flowers that attract hovering hummingbirds with sweet floral nectar juice.",
        "Gymnosperms reverted to single cells that reproduce by binary fission.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_40",
        "archetype": "40_plant_evolution_gymnosperms_naked_seeds_and_cones",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "40_plant_evolution_gymnosperms_naked_seeds_and_cones",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "pollen_vs_spore_distinction_error",
            "gymnosperm_seed_habit_adaptive_value_confusion",
        ],
        "hints": [
            "Pollen travels by wind: NO water needed for fertilization!",
            "Seeds protect the plant embryo and provide food reserves.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Pollen replaces flagellated swimming sperm, enabling airborne gamete transfer.\n"
            "Step 2: Seed coats and endosperm provide drought resistance and embryonic nourishment.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Explain evolutionary significance of pollen.",
            "Step 2: Explain adaptive advantage of the seed habit.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_41_plant_evolution_angiosperms_flowers_fruits_and_double_fertilization(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_plant_cladogram_svg(seed)
    prompt = (
        "**Angiosperms** (flowering plants) represent over 90% of all living terrestrial plant species. "
        "Which co-evolutionary innovations underpin the unprecedented evolutionary success and ecological dominance of angiosperms?"
    )
    correct = (
        "**Flowers** that attract specific animal pollinators for high-efficiency targeted pollen transfer; "
        "and **fruits** developed from surrounding ovarian walls that protect developing seeds and facilitate diverse animal, wind, and water dispersal."
    )
    distractors = [
        "The complete loss of vascular roots and leaves, enabling terrestrial flowering plants to float like clouds.",
        "Producing toxic radioactive sap that kills all animal life on Earth.",
        "Relying exclusively on volcanic lava to melt seed coats.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_41",
        "archetype": "41_plant_evolution_angiosperms_flowers_fruits_and_double_fertilization",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "41_plant_evolution_angiosperms_flowers_fruits_and_double_fertilization",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "flower_vs_cone_evolutionary_tradeoff_error",
            "fruit_as_ovary_development_misunderstanding",
        ],
        "hints": [
            "Flower = efficient biotic pollination.",
            "Fruit = seed protection and dispersal vector.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Flowers enable targeted biotic pollination, minimizing wasted pollen.\n"
            "Step 2: Ovarian fruit structures ensure widespread dispersal.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify key derived features of angiosperms.",
            "Step 2: Connect flowers and fruits to ecological dominance.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_42_kingdom_animalia_tissue_differentiation_and_radial_vs_bilateral_symmetry(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_animal_phyla_svg(seed)
    prompt = (
        "Examine the accompanying diagram of animal symmetry and body plans. "
        "Which anatomical trait correlates strongly with the evolution of **bilateral symmetry** in Kingdom Animalia?"
    )
    correct = (
        "**Cephalization** (concentration of sensory organs, neural ganglia, and mouthparts at the anterior head end), "
        "facilitating directional forward locomotion and proactive environmental navigation."
    )
    distractors = [
        "The complete evolutionary loss of central nervous systems and sensory brain tissue.",
        "Total inability to move in any direction whatsoever.",
        "Evolution of radial wheels that spin like wagon axles.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_42",
        "archetype": "42_kingdom_animalia_tissue_differentiation_and_radial_vs_bilateral_symmetry",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "42_kingdom_animalia_tissue_differentiation_and_radial_vs_bilateral_symmetry",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "cephalization_correlation_misconception",
            "bilateral_vs_radial_symmetry_error",
        ],
        "hints": [
            "Bilateral symmetry: animal has a distinct left/right, front/back.",
            "Moving forward requires eyes, ears, and brain at the front (cephalization).",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Bilateral symmetry divides organism into symmetrical left and right halves along a sagittal plane.\n"
            "Step 2: Directly associated with cephalization (head development) and forward locomotion.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Contrast radial and bilateral symmetry.",
            "Step 2: Relate bilateral body plans to cephalization.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_43_invertebrate_phyla_porifera_cnidaria_platyhelminthes_annelida(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_animal_phyla_svg(seed)
    phylum = r.choice(
        [
            ("Porifera (sponges)", "asymmetrical body plan, cellular-level organization lacking true tissues, choanocyte collar cells driving filter feeding through pores"),
            ("Cnidaria (jellyfish, sea anemones)", "radial symmetry, diploblastic tissue organization (ectoderm/endoderm), gastrovascular cavity with single opening, stinging cnidocytes"),
            ("Platyhelminthes (flatworms)", "bilateral symmetry, triploblastic acoelomate (lacking coelom cavity), dorsoventrally flattened body facilitating diffusion"),
            ("Annelida (earthworms, leeches)", "bilateral symmetry, true coelomate body cavity, repeating body segments (metamerism), hydrostatic skeleton"),
        ]
    )
    prompt = (
        f"Which combination of diagnostic traits correctly defines organisms belonging to Phylum **{phylum[0]}**?"
    )
    correct = f"Phylum **{phylum[0]}** is characterized by {phylum[1]}."
    distractors = [
        f"Phylum **{phylum[0]}** is characterized by feathers, hollow bones, and warm-blooded milk production.",
        f"Phylum **{phylum[0]}** is characterized by a single giant eyeball that floats in clouds.",
        f"Phylum **{phylum[0]}** is composed of photosynthetic leaves made of cellulose.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_43",
        "archetype": "43_invertebrate_phyla_porifera_cnidaria_platyhelminthes_annelida",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "43_invertebrate_phyla_porifera_cnidaria_platyhelminthes_annelida",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "invertebrate_phyla_hallmarks_error",
            "acoelomate_vs_coelomate_confusion",
        ],
        "hints": [
            f"Review defining anatomy of {phylum[0]}.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Match {phylum[0]} to its structural characteristics: {phylum[1]}.\n"
            f"Step 2: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify invertebrate phylum.",
            "Step 2: Match to tissue layers, symmetry, and coelom status.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_44_arthropod_classes_insects_arachnids_crustaceans_myriapods(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    arthropod_class = r.choice(
        [
            ("Insecta (insects)", "3 body regions (head, thorax, abdomen), 3 pairs of walking legs (6 legs) on thorax, 1 pair of antennae, frequently wings"),
            ("Arachnida (spiders, scorpions, ticks)", "2 body regions (cephalothorax and abdomen), 4 pairs of walking legs (8 legs), chelicerae, no antennae, no wings"),
            ("Crustacea (crabs, lobsters, woodlice)", "2 body regions, 5 or more pairs of legs, 2 pairs of antennae, exoskeleton hardened with calcium carbonate, largely aquatic with gills"),
            ("Myriapoda (centipedes, millipedes)", "head and multisegmented elongated trunk, numerous pairs of legs (1 pair per segment in chilopods, 2 pairs in diplopods), 1 pair of antennae"),
        ]
    )
    prompt = (
        "Phylum Arthropoda constitutes over 80% of all animal species. "
        f"Which anatomical criteria accurately distinguish members of Class **{arthropod_class[0]}**?"
    )
    correct = f"Class **{arthropod_class[0]}** possesses {arthropod_class[1]}."
    distractors = [
        f"Class **{arthropod_class[0]}** possesses no legs, a soft shell-less body, and breathes with vertebrate lungs.",
        f"Class **{arthropod_class[0]}** possesses a vertebral backbone made of bone with feathers.",
        f"Class **{arthropod_class[0]}** is a non-living mineral rock with no body parts.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_44",
        "archetype": "44_arthropod_classes_insects_arachnids_crustaceans_myriapods",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "44_arthropod_classes_insects_arachnids_crustaceans_myriapods",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "arthropod_class_leg_count_confusion",
            "antennae_presence_absence_error",
        ],
        "hints": [
            "Insects: 3 body parts, 6 legs, 1 pair antennae.",
            "Arachnids: 2 body parts, 8 legs, NO antennae.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Match {arthropod_class[0]} to its tagmata, appendage counts, and antennae presence.\n"
            f"Step 2: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify target arthropod class.",
            "Step 2: State diagnostic body segments, leg counts, and sensory appendages.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_45_chordate_characteristics_notochord_dorsal_nerve_cord_pharyngeal_slits(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "All organisms classified in **Phylum Chordata** (including lancelets, tunicates, and all vertebrates) share four fundamental morphological hallmarks "
        "present at least during some stage of embryonic development. Which row lists these four defining chordate hallmarks?"
    )
    correct = (
        "1. A flexible dorsal rod (**notochord**); 2. A **dorsal hollow nerve cord**; "
        "3. **Pharyngeal slits or pouches**; 4. A **muscular post-anal tail**."
    )
    distractors = [
        "1. Chitinous outer shell; 2. Six jointed legs; 3. Radial tentacles; 4. Green chloroplasts.",
        "1. Calcium shell; 2. Muscular foot; 3. Mantle cavity; 4. Radula scraping tongue.",
        "1. Porous body walls; 2. Choanocyte cells; 3. Osculum chimney; 4. Complete lack of nerves.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_45",
        "archetype": "45_chordate_characteristics_notochord_dorsal_nerve_cord_pharyngeal_slits",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "45_chordate_characteristics_notochord_dorsal_nerve_cord_pharyngeal_slits",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "chordate_hallmarks_error",
            "notochord_vs_vertebral_column_confusion",
        ],
        "hints": [
            "Remember the 4 embryological chordate features:",
            "Notochord, dorsal hollow nerve cord, pharyngeal slits, post-anal tail.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Enumerate the 4 defining chordate characteristics.\n"
            "Step 2: Notochord, dorsal hollow nerve cord, pharyngeal clefts/slits, post-anal muscular tail.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Recall the four diagnostic chordate embryonic characters.",
            "Step 2: Contrast against invertebrate body plans.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_46_vertebrate_classes_fish_amphibians_reptiles_birds_mammals(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    vert_class = r.choice(
        [
            ("Amphibia (frogs, toads)", "ectothermic, moist glandular skin lacking scales, aquatic larval stage with gills, metamorphosis into lung/cutaneous-breathing adults, unshelled gelatinous eggs"),
            ("Reptilia (lizards, snakes, tortoises)", "ectothermic, dry cornified skin covered in epidermal keratin scales preventing desiccation, amniotic leathery-shelled eggs, lungs present from hatching"),
            ("Aves (birds)", "endothermic, body covered in insulating feathers, forelimbs modified into wings, hollow pneumatic bones, hard calcareous-shelled amniotic eggs"),
            ("Mammalia (mammals)", "endothermic, body covered in hair/fur, females possess mammary glands producing milk for nourishment, 3 middle ear ossicles, differentiated heterodont teeth"),
        ]
    )
    prompt = (
        f"Which suite of anatomical and physiological traits correctly diagnoses vertebrate Class **{vert_class[0]}**?"
    )
    correct = f"Class **{vert_class[0]}** is characterized by: {vert_class[1]}."
    distractors = [
        f"Class **{vert_class[0]}** is characterized by: non-living chitinous outer shells, 10 legs, and no heart.",
        f"Class **{vert_class[0]}** is characterized by: single-celled prokaryotic morphology dividing by binary fission.",
        f"Class **{vert_class[0]}** is characterized by: cellulose cell walls and photosynthetic leaves.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_46",
        "archetype": "46_vertebrate_classes_fish_amphibians_reptiles_birds_mammals",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "46_vertebrate_classes_fish_amphibians_reptiles_birds_mammals",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "vertebrate_class_diagnostic_traits_error",
            "amniote_egg_presence_confusion",
        ],
        "hints": [
            f"Review integument, thermoregulation, and reproduction in {vert_class[0]}.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Match {vert_class[0]} to its defining traits: {vert_class[1]}.\n"
            f"Step 2: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify vertebrate class.",
            "Step 2: State diagnostic integumentary, thermoregulatory, and reproductive traits.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_47_phylogenetic_trees_reading_common_ancestors_and_clades(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_phylogenetic_tree_svg(seed)
    prompt = (
        "In modern phylogenetic analysis, genealogical relationships are represented via cladistic branch topologies. "
        "Evaluating the cladogram topology depicting Taxon A, Taxon B, and Taxon C, which statement correctly deduces their relative evolutionary relatedness?"
    )
    correct = (
        "Taxon A and Taxon B share a more recent common ancestor with each other than either shares with Taxon C; "
        "therefore, Taxon A and Taxon B form a monophyletic **sister group** that is more closely related to one another than to Taxon C."
    )
    distractors = [
        "Taxon C evolved into Taxon A yesterday, which proves Taxon B is non-living.",
        "Taxon A is the biological parent of Taxon B and Taxon C.",
        "Phylogenetic trees indicate physical body size of an animal, with higher branches indicating taller adult animals.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_47",
        "archetype": "47_phylogenetic_trees_reading_common_ancestors_and_clades",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "47_phylogenetic_trees_reading_common_ancestors_and_clades",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "phylogenetic_tree_reading_inversion",
            "recent_common_ancestor_principle_error",
        ],
        "hints": [
            "Relatedness is determined by the most recent common ancestor (the closest node).",
            "A and B share a node that C does not share.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify branch points (nodes) representing shared common ancestors.\n"
            "Step 2: A and B connect at a more recent node than the node connecting them to C.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify nodes on phylogenetic tree.",
            "Step 2: Infer evolutionary relatedness from recency of common ancestry.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_48_cladogram_construction_synapomorphies_and_derived_traits(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_plant_cladogram_svg(seed)
    prompt = (
        "In cladistics, biological lineages are grouped into clades using **shared derived characters (synapomorphies)**. "
        "What defines a synapomorphy, and why are ancestral characters (plesiomorphies) insufficient on their own to establish close evolutionary relationships?"
    )
    correct = (
        "A **synapomorphy** is a novel evolutionary trait that arose in the most recent common ancestor of an exclusive clade and was inherited by its descendants; "
        "ancestral traits (e.g. having DNA or being multicellular) are shared by vastly broader groups and cannot resolve specific sister-group branching within the clade."
    )
    distractors = [
        "A synapomorphy is an injury caused by predators during an animal's lifetime.",
        "A synapomorphy is a trait that changes whenever an organism goes to sleep.",
        "Cladograms are generated purely from random computer rounding errors and do not evaluate real morphological or genetic traits at all.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_48",
        "archetype": "48_cladogram_construction_synapomorphies_and_derived_traits",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "48_cladogram_construction_synapomorphies_and_derived_traits",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "synapomorphy_vs_plesiomorphy_confusion",
            "cladistic_grouping_principles_error",
        ],
        "hints": [
            "Syn = shared; Apo = derived/new.",
            "Only shared novelties define new branching clades.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Synapomorphies are evolutionary novelties uniting monophyletic groups.\n"
            "Step 2: Primitive plesiomorphic traits do not distinguish subgroups within a broader taxon.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define shared derived character (synapomorphy).",
            "Step 2: Contrast against shared ancestral character in clade resolution.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_49_three_domain_system_woese_ribosomal_rna_tree_of_life(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In 1990, Carl Woese restructured the tree of life by erecting the **Three-Domain System** (Archaea, Bacteria, Eukarya). "
        "What revolutionary molecular evidence revealed that Archaea are distinct from Bacteria and actually share a closer evolutionary relationship to Eukarya?"
    )
    correct = (
        "Comparative sequencing of small subunit **ribosomal RNA (16S/18S rRNA)** revealed that Archaea possess unique membrane lipids (ether linkages), "
        "distinctive RNA polymerases, and translation machinery that resemble Eukarya far more closely than true Bacteria."
    )
    distractors = [
        "Archaea were discovered to be microscopic feathered vertebrates that inhabit boiling volcanic hot springs.",
        "Archaea possess chloroplasts identical to green oak trees.",
        "Bacteria were proven to be non-living rocks formed by volcanoes.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_49",
        "archetype": "49_three_domain_system_woese_ribosomal_rna_tree_of_life",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "49_three_domain_system_woese_ribosomal_rna_tree_of_life",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "three_domain_evidence_misunderstanding",
            "archaea_phylogenetic_position_error",
        ],
        "hints": [
            "Carl Woese used ribosomal RNA (rRNA) gene sequencing.",
            "Archaea are extremophile prokaryotes whose molecular machinery is sister to Eukarya.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Molecular rRNA phylogenetics showed deep divergence within prokaryotes.\n"
            "Step 2: Archaea split from Bacteria, sharing transcription/translation homologies with Eukarya.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify molecular evidence (rRNA gene sequencing).",
            "Step 2: State evolutionary relationship of Archaea to Bacteria and Eukarya.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_50_diagnostic_misconception_autopsy_five_kingdoms_and_phylogeny(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "During a diagnostic exam debrief, a learner states: 'Fungi are basically primitive green plants that live in the dark, and evolution is a direct ladder with humans at the top.' "
        "What two fundamental biological misconceptions are present in this statement?"
    )
    correct = (
        "1. Fungi are NOT plants; they lack chlorophyll, possess chitin cell walls, and are absorptive heterotrophs more closely related to animals than to plants; "
        "2. Evolution is NOT a linear progressive 'ladder' leading toward a single pinnacle; rather, it is a bush-like branching tree where all extant taxa are equally evolved products of distinct adaptive lineages."
    )
    distractors = [
        "1. Fungi are true green plants; 2. Humans are bacteria.",
        "1. Fungi are non-living minerals; 2. Ladders are used by birds to climb trees.",
        "1. Biological evolution only occurred in ancient geological eras and has permanently stopped; 2. Multicellular fungi possess internal calcium bones.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_50",
        "archetype": "50_diagnostic_misconception_autopsy_five_kingdoms_and_phylogeny",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "50_diagnostic_misconception_autopsy_five_kingdoms_and_phylogeny",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "fungi_as_plants_fallacy",
            "linear_evolutionary_ladder_misconception",
        ],
        "hints": [
            "Fungi = Opisthokonts (closer to animals than plants!). No chloroplasts, chitin walls.",
            "Evolution is a BRANCHING BUSH, not a ladder.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Expose misconception 1: Fungi are heterotrophic opisthokonts with chitin, not degenerate plants.\n"
            "Step 2: Expose misconception 2: Cladogenesis produces branching clades, not a progressive teleological ladder.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Disprove fungal autotrophy/plant affinity.",
            "Step 2: Disprove the linear evolutionary ladder fallacy.",
            f"Step 3: Select {correct}.",
        ],
    }


BUILDERS_26_50: Dict[str, Any] = {
    "26_kingdom_monera_bacterial_morphology_cocci_bacilli_spirilla": builder_26_kingdom_monera_bacterial_morphology_cocci_bacilli_spirilla,
    "27_kingdom_monera_bacterial_nutrition_autotrophic_vs_heterotrophic": builder_27_kingdom_monera_bacterial_nutrition_autotrophic_vs_heterotrophic,
    "28_beneficial_bacteria_nitrogen_fixation_and_biotechnology": builder_28_beneficial_bacteria_nitrogen_fixation_and_biotechnology,
    "29_pathogenic_bacteria_tuberculosis_cholera_and_antibiotics": builder_29_pathogenic_bacteria_tuberculosis_cholera_and_antibiotics,
    "30_kingdom_protista_polyphyletic_eukaryotic_diversity_overview": builder_30_kingdom_protista_polyphyletic_eukaryotic_diversity_overview,
    "31_protist_protozoa_locomotion_amoeba_paramecium_euglena": builder_31_protist_protozoa_locomotion_amoeba_paramecium_euglena,
    "32_protist_algae_autotrophic_chloroplasts_and_phytoplankton": builder_32_protist_algae_autotrophic_chloroplasts_and_phytoplankton,
    "33_kingdom_fungi_hyphae_mycelium_and_chitinous_cell_walls": builder_33_kingdom_fungi_hyphae_mycelium_and_chitinous_cell_walls,
    "34_fungal_nutrition_saprophytic_extracellular_digestion": builder_34_fungal_nutrition_saprophytic_extracellular_digestion,
    "35_fungal_ecological_role_decomposers_and_nutrient_recycling": builder_35_fungal_ecological_role_decomposers_and_nutrient_recycling,
    "36_fungal_symbioses_mycorrhizae_and_lichens": builder_36_fungal_symbioses_mycorrhizae_and_lichens,
    "37_kingdom_plantae_diagnostic_features_chlorophyll_cellulose": builder_37_kingdom_plantae_diagnostic_features_chlorophyll_cellulose,
    "38_plant_evolution_bryophytes_nonvascular_gametophyte_dominance": builder_38_plant_evolution_bryophytes_nonvascular_gametophyte_dominance,
    "39_plant_evolution_pteridophytes_seedless_vascular_xylem_phloem": builder_39_plant_evolution_pteridophytes_seedless_vascular_xylem_phloem,
    "40_plant_evolution_gymnosperms_naked_seeds_and_cones": builder_40_plant_evolution_gymnosperms_naked_seeds_and_cones,
    "41_plant_evolution_angiosperms_flowers_fruits_and_double_fertilization": builder_41_plant_evolution_angiosperms_flowers_fruits_and_double_fertilization,
    "42_kingdom_animalia_tissue_differentiation_and_radial_vs_bilateral_symmetry": builder_42_kingdom_animalia_tissue_differentiation_and_radial_vs_bilateral_symmetry,
    "43_invertebrate_phyla_porifera_cnidaria_platyhelminthes_annelida": builder_43_invertebrate_phyla_porifera_cnidaria_platyhelminthes_annelida,
    "44_arthropod_classes_insects_arachnids_crustaceans_myriapods": builder_44_arthropod_classes_insects_arachnids_crustaceans_myriapods,
    "45_chordate_characteristics_notochord_dorsal_nerve_cord_pharyngeal_slits": builder_45_chordate_characteristics_notochord_dorsal_nerve_cord_pharyngeal_slits,
    "46_vertebrate_classes_fish_amphibians_reptiles_birds_mammals": builder_46_vertebrate_classes_fish_amphibians_reptiles_birds_mammals,
    "47_phylogenetic_trees_reading_common_ancestors_and_clades": builder_47_phylogenetic_trees_reading_common_ancestors_and_clades,
    "48_cladogram_construction_synapomorphies_and_derived_traits": builder_48_cladogram_construction_synapomorphies_and_derived_traits,
    "49_three_domain_system_woese_ribosomal_rna_tree_of_life": builder_49_three_domain_system_woese_ribosomal_rna_tree_of_life,
    "50_diagnostic_misconception_autopsy_five_kingdoms_and_phylogeny": builder_50_diagnostic_misconception_autopsy_five_kingdoms_and_phylogeny,
}

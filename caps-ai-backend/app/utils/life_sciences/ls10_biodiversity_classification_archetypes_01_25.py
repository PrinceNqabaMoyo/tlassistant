"""Grade 10 Life Sciences: Biodiversity and classification (Archetypes 01-25)

Grounding:
  - curriculum_docs_auto/LifeSciences_Gr10/Term 3/02. Biodiversity and classification.md
  - CAPS Life Sciences Grade 10 Term 3: Biodiversity and classification
  - Diagram Policy: VECTOR_2D_OR_GRAPH with publication-grade, seed-varied inline vector SVGs.

Covers:
  01: Definition and 3 hierarchical levels of biodiversity (genetic, species, ecosystem)
  02: South Africa as a global mega-biodiversity hotspot and endemism
  03: Global biodiversity hotspots located in South Africa (Cape Floristic, Succulent Karoo, Maputaland)
  04: Endemism concept, Red Data List criteria and conservation significance
  05: Primary anthropogenic drivers of biodiversity loss in South Africa
  06: Historical foundations of taxonomy: Aristotle's artificial system to Linnaean natural hierarchy
  07: Linnaean taxonomic ranking hierarchy from Domain down to Species [Vector SVG]
  08: Biological species concept, fertile interbreeding and reproductive isolation barriers
  09: Binomial nomenclature conventions, typography, and authority attribution
  10: Etymology, Latin grammatical roots, and taxonomic epithets
  11: Dichotomous key binary branching structure and couplet decision trees [Vector SVG]
  12: Dichotomous key specimen identification: South African invertebrate fauna [Vector SVG]
  13: Dichotomous key specimen identification: native indigenous flora [Vector SVG]
  14: Constructing an unbranched dichotomous key from morphological diagnostic matrix [Vector SVG]
  15: Tabular identification matrix versus branching tree flowcharts [Vector SVG]
  16: Prokaryotic versus eukaryotic cellular architecture foundational contrast [Vector SVG]
  17: Ultrastructure of a typical bacterium: nucleoid, circular DNA plasmids, 70S ribosomes [Vector SVG]
  18: Eukaryotic compartmentalization, endomembrane system, and membrane-bound organelles [Vector SVG]
  19: Historical evolution of classification schemes: Two-Kingdom to Whittaker's Five-Kingdom
  20: Whittaker's Five-Kingdom diagnostic criteria: cell organization, nutrition, cell wall [Vector SVG]
  21: Biological drawing rules: title conventions, horizontal label guidelines, scale bar calculation
  22: Indigenous Knowledge Systems (IKS): traditional botanical taxonomy and medicinal applications
  23: Biopiracy, intellectual property rights, and South African biodiversity stewardship
  24: Ecological field sampling methods: quadrat counts and line transects [Vector SVG]
  25: Diagnostic misconception autopsy: binomial typography errors and taxonomic rank fallacies
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List


def _build_taxonomic_hierarchy_svg(seed: int) -> str:
    """Generates an inline vector SVG representing the Linnaean taxonomic hierarchy pyramid."""
    r = random.Random(seed)
    ranks = ["Domain", "Kingdom", "Phylum", "Class", "Order", "Family", "Genus", "Species"]
    colors = ["#1E293B", "#334155", "#0284C7", "#0369A1", "#0D9488", "#059669", "#D97706", "#DC2626"]
    levels_svg = []
    for i, rank in enumerate(ranks):
        w = 340 - i * 36
        x = 20 + i * 18
        y = 40 + i * 24
        levels_svg.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="20" rx="3" fill="{colors[i]}" stroke="#64748B" stroke-width="1"/>'
            f'<text x="190" y="{y + 14}" fill="#F8FAFC" font-size="10" font-weight="bold" text-anchor="middle">{rank}</text>'
        )
    return (
        f'<svg viewBox="0 0 380 260" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Linnaean Taxonomic Hierarchy [Variant {seed % 1000}]</text>'
        f'{"".join(levels_svg)}'
        f'<path d="M 370 45 L 370 230" stroke="#F59E0B" stroke-width="2" marker-end="url(#arrow)"/>'
        f'<text x="365" y="140" fill="#F59E0B" font-size="8" font-weight="bold" transform="rotate(90 365 140)" text-anchor="middle">Increasing Specificity / Shared Traits</text>'
        f'<text x="190" y="248" fill="#94A3B8" font-size="9" text-anchor="middle">Domain (most inclusive) down to Species (fundamental unit)</text>'
        f'</svg>'
    )


def _build_dichotomous_key_svg(seed: int) -> str:
    """Generates an inline vector SVG representing a branching dichotomous key."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Dichotomous Key: Binary Decision Branching [Tree {seed % 1000}]</text>'
        f'<rect x="130" y="35" width="120" height="24" rx="4" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="190" y="51" fill="#F8FAFC" font-size="9" font-weight="bold" text-anchor="middle">1. Exoskeleton Present?</text>'
        f'<line x1="150" y1="59" x2="80" y2="90" stroke="#94A3B8" stroke-width="1.5"/>'
        f'<line x1="230" y1="59" x2="300" y2="90" stroke="#94A3B8" stroke-width="1.5"/>'
        f'<text x="100" y="75" fill="#38BDF8" font-size="8">Yes</text>'
        f'<text x="275" y="75" fill="#F59E0B" font-size="8">No</text>'
        f'<rect x="20" y="90" width="120" height="24" rx="4" fill="#1E293B" stroke="#0284C7" stroke-width="1.5"/>'
        f'<text x="80" y="106" fill="#F8FAFC" font-size="8" font-weight="bold" text-anchor="middle">2a. 3 Pairs of Legs?</text>'
        f'<rect x="240" y="90" width="120" height="24" rx="4" fill="#1E293B" stroke="#CA8A04" stroke-width="1.5"/>'
        f'<text x="300" y="106" fill="#F8FAFC" font-size="8" font-weight="bold" text-anchor="middle">2b. Segmented Body?</text>'
        f'<line x1="50" y1="114" x2="30" y2="150" stroke="#94A3B8" stroke-width="1.5"/>'
        f'<line x1="110" y1="114" x2="130" y2="150" stroke="#94A3B8" stroke-width="1.5"/>'
        f'<rect x="5" y="150" width="55" height="22" rx="3" fill="#047857"/>'
        f'<text x="32" y="164" fill="#F8FAFC" font-size="8" text-anchor="middle">Insecta</text>'
        f'<rect x="105" y="150" width="55" height="22" rx="3" fill="#047857"/>'
        f'<text x="132" y="164" fill="#F8FAFC" font-size="8" text-anchor="middle">Arachnida</text>'
        f'<line x1="270" y1="114" x2="250" y2="150" stroke="#94A3B8" stroke-width="1.5"/>'
        f'<line x1="330" y1="114" x2="350" y2="150" stroke="#94A3B8" stroke-width="1.5"/>'
        f'<rect x="220" y="150" width="58" height="22" rx="3" fill="#047857"/>'
        f'<text x="249" y="164" fill="#F8FAFC" font-size="8" text-anchor="middle">Annelida</text>'
        f'<rect x="320" y="150" width="58" height="22" rx="3" fill="#047857"/>'
        f'<text x="349" y="164" fill="#F8FAFC" font-size="8" text-anchor="middle">Mollusca</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Couplet pairs offer mutually exclusive binary choices leading to terminal taxa</text>'
        f'</svg>'
    )


def _build_prokaryote_vs_eukaryote_svg(seed: int) -> str:
    """Generates an inline vector SVG contrasting prokaryotic and eukaryotic cytological organization."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Cytological Domains: Prokaryote vs Eukaryote</text>'
        f'<rect x="25" y="45" width="150" height="150" rx="10" fill="#1E293B" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="100" y="65" fill="#38BDF8" font-size="10" font-weight="bold" text-anchor="middle">Prokaryote (Bacteria)</text>'
        f'<path d="M 60 115 Q 100 85 130 115 Q 110 145 70 135 Z" fill="none" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="100" y="120" fill="#F59E0B" font-size="8" text-anchor="middle">Nucleoid (No Envelope)</text>'
        f'<circle cx="65" cy="90" r="5" fill="none" stroke="#EC4899" stroke-width="1.5"/>'
        f'<text x="65" y="80" fill="#EC4899" font-size="7" text-anchor="middle">Plasmid</text>'
        f'<text x="100" y="180" fill="#94A3B8" font-size="8" text-anchor="middle">70S Ribosomes | No Organelles</text>'
        f'<rect x="205" y="45" width="150" height="150" rx="10" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="280" y="65" fill="#10B981" font-size="10" font-weight="bold" text-anchor="middle">Eukaryote (Animal/Plant)</text>'
        f'<circle cx="280" cy="120" r="30" fill="#334155" stroke="#10B981" stroke-width="2"/>'
        f'<circle cx="280" cy="120" r="10" fill="#047857"/>'
        f'<text x="280" y="165" fill="#10B981" font-size="8" text-anchor="middle">Membrane-Bound Nucleus</text>'
        f'<ellipse cx="235" cy="90" rx="12" ry="6" fill="#F59E0B" opacity="0.6"/>'
        f'<text x="280" y="180" fill="#94A3B8" font-size="8" text-anchor="middle">80S Ribosomes | Mitochondria</text>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="9" text-anchor="middle">Fundamental split: presence or absence of a double nuclear membrane</text>'
        f'</svg>'
    )


def _build_five_kingdoms_svg(seed: int) -> str:
    """Generates an inline vector SVG representing Whittaker's five kingdoms."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Whittaker\'s Five-Kingdom Schema</text>'
        f'<rect x="135" y="180" width="110" height="35" rx="6" fill="#1E293B" stroke="#EF4444" stroke-width="2"/>'
        f'<text x="190" y="202" fill="#EF4444" font-size="10" font-weight="bold" text-anchor="middle">Monera (Prokaryotes)</text>'
        f'<rect x="135" y="115" width="110" height="35" rx="6" fill="#1E293B" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="190" y="137" fill="#F59E0B" font-size="10" font-weight="bold" text-anchor="middle">Protista (Single Euk)</text>'
        f'<rect x="25" y="45" width="100" height="40" rx="6" fill="#1E293B" stroke="#10B981" stroke-width="2"/>'
        f'<text x="75" y="65" fill="#10B981" font-size="9" font-weight="bold" text-anchor="middle">Plantae</text>'
        f'<text x="75" y="78" fill="#94A3B8" font-size="7" text-anchor="middle">Autotrophic (Cellulose)</text>'
        f'<rect x="140" y="45" width="100" height="40" rx="6" fill="#1E293B" stroke="#A855F7" stroke-width="2"/>'
        f'<text x="190" y="65" fill="#A855F7" font-size="9" font-weight="bold" text-anchor="middle">Fungi</text>'
        f'<text x="190" y="78" fill="#94A3B8" font-size="7" text-anchor="middle">Saprotrophic (Chitin)</text>'
        f'<rect x="255" y="45" width="100" height="40" rx="6" fill="#1E293B" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="305" y="65" fill="#38BDF8" font-size="9" font-weight="bold" text-anchor="middle">Animalia</text>'
        f'<text x="305" y="78" fill="#94A3B8" font-size="7" text-anchor="middle">Heterotrophic Ingestion</text>'
        f'<line x1="190" y1="180" x2="190" y2="150" stroke="#64748B" stroke-width="1.5"/>'
        f'<line x1="190" y1="115" x2="75" y2="85" stroke="#64748B" stroke-width="1.5"/>'
        f'<line x1="190" y1="115" x2="190" y2="85" stroke="#64748B" stroke-width="1.5"/>'
        f'<line x1="190" y1="115" x2="305" y2="85" stroke="#64748B" stroke-width="1.5"/>'
        f'<text x="190" y="238" fill="#CBD5E1" font-size="9" text-anchor="middle">Classified by: cellular grade, trophic mode, and cell wall chemistry</text>'
        f'</svg>'
    )


def _build_quadrat_sampling_svg(seed: int) -> str:
    """Generates an inline vector SVG representing ecological quadrat sampling."""
    r = random.Random(seed)
    q_x, q_y = r.choice([(60, 60), (120, 80), (180, 50)])
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Biodiversity Quantification: Random Quadrat Sampling</text>'
        f'<rect x="40" y="40" width="300" height="150" rx="6" fill="#1E293B" stroke="#475569" stroke-width="1.5"/>'
        f'<circle cx="80" cy="70" r="4" fill="#10B981"/>'
        f'<circle cx="110" cy="120" r="4" fill="#10B981"/>'
        f'<circle cx="160" cy="90" r="4" fill="#10B981"/>'
        f'<circle cx="220" cy="130" r="4" fill="#10B981"/>'
        f'<circle cx="280" cy="80" r="4" fill="#10B981"/>'
        f'<circle cx="260" cy="150" r="4" fill="#10B981"/>'
        f'<circle cx="70" cy="140" r="4" fill="#10B981"/>'
        f'<rect x="{q_x}" y="{q_y}" width="70" height="70" fill="none" stroke="#EF4444" stroke-width="2.5" stroke-dasharray="4,2"/>'
        f'<text x="{q_x + 35}" y="{q_y + 40}" fill="#EF4444" font-size="10" font-weight="bold" text-anchor="middle">Quadrat 1 m²</text>'
        f'<text x="190" y="215" fill="#CBD5E1" font-size="9" text-anchor="middle">Estimated Population = (Mean count per quadrat) × (Total study area / Quadrat area)</text>'
        f'<text x="190" y="235" fill="#94A3B8" font-size="8" text-anchor="middle">Random coordinate generation eliminates investigator selection bias</text>'
        f'</svg>'
    )


def builder_01_biodiversity_definition_and_three_hierarchical_levels(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Biological diversity (**biodiversity**) constitutes the totality of life on Earth across all spatial scales. "
        "Which statement correctly classifies the **three hierarchical levels** of biodiversity recognized by conservation biologists?"
    )
    correct = (
        "1. Genetic diversity (variation in alleles/genes within a single population); "
        "2. Species diversity (variety and relative abundance of different taxonomic species in an ecological community); "
        "3. Ecosystem diversity (range of biomes, habitats, and ecological processes across geographical landscapes)."
    )
    distractors = [
        "1. Atmospheric diversity; 2. Deep mantle rock diversity; 3. Ocean wave velocity diversity.",
        "1. Human language diversity; 2. Economic currency diversity across nations; 3. Political territory and border diversity.",
        "1. Blood cell counts; 2. Bone marrow volumes; 3. Hair follicles in skin.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_01",
        "archetype": "01_biodiversity_definition_and_three_hierarchical_levels",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "01_biodiversity_definition_and_three_hierarchical_levels",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "biodiversity_levels_confusion",
            "genetic_vs_species_diversity_error",
        ],
        "hints": [
            "Think from the smallest molecular scale (genes) to organisms (species) to landscapes (ecosystems).",
            "These three hierarchical tiers span genetics, community ecology, and landscape macroecology.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Enumerate the three formal tiers of biodiversity: Genetic, Species, and Ecosystem diversity.\n"
            "Step 2: Verify definitions: allele frequency variation (genetic), species richness/evenness (species), habitat mosaics (ecosystem).\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define biodiversity.",
            "Step 2: Identify the three hierarchical tiers.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_02_south_africa_megadiverse_country_and_high_endemism(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "South Africa is internationally ranked as one of the world's 17 **megadiverse countries**, occupying less than 2% of the globe's land surface. "
        "Which empirical statistic highlights South Africa's exceptional botanical and zoological heritage?"
    )
    correct = (
        "South Africa harbours approximately 10% of the world's total vascular plant species and 7% of reptile, bird, and mammal species, "
        "exhibiting an extraordinarily high degree of **endemism** (species occurring nowhere else on Earth)."
    )
    distractors = [
        "South Africa contains zero endemic organisms and relies 100% on species imported from Antarctica.",
        "South Africa has only three living plant species because deserts cover 99% of the country.",
        "South Africa possesses identical flora to the Greenland Arctic tundra.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_02",
        "archetype": "02_south_africa_megadiverse_country_and_high_endemism",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "02_south_africa_megadiverse_country_and_high_endemism",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "megadiverse_definition_misconception",
            "endemism_prevalence_underestimation",
        ],
        "hints": [
            "South Africa has over 20 000 indigenous plant species in a compact geographical area.",
            "Endemic means naturally restricted to a specific geographic locale.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Recall that South Africa contains ~10% of world plant species on ~1% land area.\n"
            "Step 2: Recognize that megadiversity combines high species richness with high endemism.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define megadiverse country status.",
            "Step 2: State South Africa's global floral and faunal proportions.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_03_global_biodiversity_hotspots_in_south_africa(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    hotspot = r.choice(
        [
            ("Cape Floristic Region", "contains an entire distinct floral kingdom with over 9 000 plant species, 69% of which are strictly endemic (e.g. Proteaceae, Ericaceae)"),
            ("Succulent Karoo", "the world's only completely arid biodiversity hotspot, harbouring over 6 300 plant species characterized by extreme dwarf succulent endemism"),
            ("Maputaland-Pondoland-Albany", "a critical subtropical coastal biodiversity corridor boasting rich woody flora, ancient cycads, and high forest endemism"),
        ]
    )
    prompt = (
        "To qualify as a global **biodiversity hotspot**, an ecoregion must contain at least 1 500 endemic vascular plant species and have lost at least 70% of its primary native habitat. "
        f"South Africa encompasses three internationally declared hotspots. Which statement accurately highlights the botanical uniqueness of the **{hotspot[0]}**?"
    )
    correct = f"The **{hotspot[0]}** {hotspot[1]}."
    distractors = [
        f"The **{hotspot[0]}** is an artificial concrete botanical garden built in 2015 with zero wild plants.",
        f"The **{hotspot[0]}** contains only one species of Arctic moss growing on frozen icebergs.",
        f"The **{hotspot[0]}** has zero endemic species and is entirely free of conservation threats.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_03",
        "archetype": "03_global_biodiversity_hotspots_in_south_africa",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "03_global_biodiversity_hotspots_in_south_africa",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "biodiversity_hotspot_criteria_error",
            "south_african_hotspot_geography_confusion",
        ],
        "hints": [
            "Hotspot criteria: high endemism (>=1500 plant endemics) + high threat (>=70% habitat lost).",
            f"Review {hotspot[0]} characteristics.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify {hotspot[0]} as one of South Africa's 3 global hotspots.\n"
            f"Step 2: Match ecological profile: {hotspot[1]}.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define biodiversity hotspot criteria.",
            "Step 2: Match target hotspot to its unique vegetation features.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_04_endemism_concept_and_red_data_list_conservation(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    category = r.choice(["Critically Endangered (CR)", "Endangered (EN)", "Vulnerable (VU)"])
    prompt = (
        "Species characterized by **endemism** are geographically confined to a defined geographic region. "
        f"When an endemic species is classified as **{category}** on the IUCN / SANBI **Red Data List**, what biological status does this signify?"
    )
    correct = (
        f"It indicates that the taxon faces an extremely high risk of extinction in the wild in the immediate future, "
        "due to restricted geographic range, acute habitat fragmentation, small population size, or severe demographic decline."
    )
    distractors = [
        "It indicates that the population has multiplied by ten million and is invading other continents.",
        "It indicates that the species has been converted into a domestic pet animal with zero wild value.",
        "It indicates that the species is completely immortal and needs no ecological protection.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_04",
        "archetype": "04_endemism_concept_and_red_data_list_conservation",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "04_endemism_concept_and_red_data_list_conservation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "red_data_list_category_misconception",
            "endemism_extinction_vulnerability_confusion",
        ],
        "hints": [
            "Endemic species are uniquely vulnerable because losing their localized habitat causes total global extinction.",
            "Red Data List categories (CR, EN, VU) quantify escalating extinction risks in the wild.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Endemic = found exclusively in one defined zone.\n"
            "Step 2: Red Data List tracks extinction probability based on quantitative population and range criteria.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define endemism.",
            "Step 2: Interpret Red Data List extinction risk criteria.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_05_anthropogenic_threats_to_biodiversity_in_south_africa(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    threat = r.choice(
        [
            ("Invasive alien species (e.g. *Acacia cyclops* / rooikrans)", "outcompete indigenous fynbos, dramatically increase wildfire fuel loads, and deplete water tables"),
            ("Habitat destruction from urban expansion and monoculture agriculture", "fragments continuous ecosystems into isolated pockets, preventing gene flow and wildlife dispersal"),
            ("Overexploitation through illegal poaching (e.g. abalone, cycads, rhinos)", "removes reproductive adults faster than natural recruitment rates, collapsing viable breeding populations"),
        ]
    )
    prompt = (
        "Human activities impose severe pressures on South African ecosystems. "
        f"How does the ecological threat of **{threat[0]}** directly undermine biodiversity resilience?"
    )
    correct = f"It {threat[1]}."
    distractors = [
        "It increases native biodiversity by transforming all indigenous animals into birds.",
        "It cools global surface temperatures down to freezing throughout summer.",
        "It has zero ecological impact because natural ecosystems are completely immune to human actions.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_05",
        "archetype": "05_anthropogenic_threats_to_biodiversity_in_south_africa",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "05_anthropogenic_threats_to_biodiversity_in_south_africa",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "invasive_alien_impact_underestimation",
            "habitat_fragmentation_mechanisms_error",
        ],
        "hints": [
            "Analyze the ecological mechanism specified.",
            "Invasive plants outcompete natives for light/water; fragmentation blocks gene flow; poaching collapses demographics.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Identify targeted threat: {threat[0]}.\n"
            f"Step 2: Connect to specific ecological impact: {threat[1]}.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify anthropogenic threat.",
            "Step 2: State ecological consequence on native biodiversity.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_06_history_of_classification_aristotle_to_linnaeus(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In the historical development of taxonomy, early natural philosophers organized organisms using artificial grouping criteria. "
        "How did **Aristotle's** ancient 4th-century BCE classification contrast with the 18th-century system established by **Carolus Linnaeus**?"
    )
    correct = (
        "Aristotle divided animals artificially by habitat (air, land, water dwellers) and blood presence (red-blooded vs non-red-blooded); "
        "whereas Linnaeus introduced a standardized hierarchical framework based on shared structural anatomical homologies and established binomial nomenclature."
    )
    distractors = [
        "Aristotle categorized organisms using electron microscopes and DNA sequencing; Linnaeus used magical star astrology.",
        "Aristotle used the Five-Kingdom scheme; Linnaeus abolished all classification and declared all organisms identical.",
        "Both systems grouped organisms exclusively according to economic monetary market value.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_06",
        "archetype": "06_history_of_classification_aristotle_to_linnaeus",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "06_history_of_classification_aristotle_to_linnaeus",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "aristotle_vs_linnaeus_criteria_confusion",
            "artificial_vs_natural_classification_error",
        ],
        "hints": [
            "Aristotle: Habitat and red blood (artificial system).",
            "Linnaeus: Morphological structural homologies and hierarchical ranks (natural system).",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Aristotle: artificial grouping by habitat (air/land/water).\n"
            "Step 2: Linnaeus: structural anatomical hierarchy and binomial naming.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Contrast artificial and natural classification systems.",
            "Step 2: Match Aristotle and Linnaeus to their taxonomic innovations.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_07_linnaean_taxonomic_hierarchy_ranks_domain_to_species(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_taxonomic_hierarchy_svg(seed)
    prompt = (
        "Examine the accompanying diagram of the modern Linnaean taxonomic hierarchy. "
        "Which sequence lists the mandatory taxonomic ranks in correct descending order from the broadest (most inclusive) to the narrowest (least inclusive) category?"
    )
    correct = "Domain -> Kingdom -> Phylum -> Class -> Order -> Family -> Genus -> Species"
    distractors = [
        "Species -> Genus -> Family -> Order -> Class -> Phylum -> Kingdom -> Domain",
        "Kingdom -> Domain -> Order -> Phylum -> Species -> Family -> Class -> Genus",
        "Phylum -> Class -> Domain -> Genus -> Family -> Order -> Kingdom -> Species",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_07",
        "archetype": "07_linnaean_taxonomic_hierarchy_ranks_domain_to_species",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "07_linnaean_taxonomic_hierarchy_ranks_domain_to_species",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "taxonomic_rank_order_inversion",
            "domain_hierarchy_position_error",
        ],
        "hints": [
            "Mnemonic: 'Dear King Philip Came Over For Good Soup'.",
            "Broadest (Domain) to most specific (Species).",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Recall hierarchy: Domain -> Kingdom -> Phylum -> Class -> Order -> Family -> Genus -> Species.\n"
            f"Step 2: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Recall taxonomic ranking order.",
            "Step 2: Verify descending inclusivity from Domain to Species.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_08_species_biological_definition_and_reproductive_isolation(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    hybrid_example = r.choice(
        [
            ("a horse (*Equus caballus*) and donkey (*Equus asinus*) produce a mule", "mules are sterile and cannot interbreed"),
            ("a lion (*Panthera leo*) and tiger (*Panthera tigris*) produce a liger", "male ligers are sterile and do not form naturally self-sustaining wild populations"),
        ]
    )
    prompt = (
        "According to Ernst Mayr's **biological species concept**, what defines a valid taxonomic species, "
        f"and why does the fact that {hybrid_example[0]} NOT contradict this definition?"
    )
    correct = (
        "A biological species consists of a group of natural populations whose members can interbreed to produce **fertile offspring**; "
        f"hybrids do not invalidate this concept because {hybrid_example[1]}, demonstrating that reproductive isolation barriers keep the parental species distinct."
    )
    distractors = [
        "A biological species is defined purely by external fur or feather color; all organisms with brown fur belong to a single species.",
        "A species is any organism that eats grass; all herbivores are genetically identical.",
        "Species are defined solely by the country in which they are born, regardless of genetics.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_08",
        "archetype": "08_species_biological_definition_and_reproductive_isolation",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "08_species_biological_definition_and_reproductive_isolation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "biological_species_concept_error",
            "hybrid_sterility_relevance_confusion",
        ],
        "hints": [
            "Key word: FERTILE offspring.",
            "If offspring are sterile (like a mule), the parents belong to separate biological species.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: State biological species concept: interbreeding in nature producing viable, fertile offspring.\n"
            f"Step 2: Relate hybrid sterility ({hybrid_example[1]}) to reproductive isolation mechanisms.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: State definition of biological species.",
            "Step 2: Explain role of reproductive isolation and hybrid sterility.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_09_binomial_nomenclature_naming_rules_and_typography(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    organism = r.choice(
        [
            ("African elephant", "*Loxodonta africana*", "Loxodonta africana (underlined if handwritten)"),
            ("Blue crane", "*Anthropoides paradiseus*", "Anthropoides paradiseus (underlined if handwritten)"),
            ("Humans", "*Homo sapiens*", "Homo sapiens (underlined if handwritten)"),
            ("Lion", "*Panthera leo*", "Panthera leo (underlined if handwritten)"),
        ]
    )
    prompt = (
        "Under the international rules of **binomial nomenclature** established by Linnaeus, every described species is assigned a unique two-part scientific name. "
        f"Which of the following demonstrates the strictly correct formatting and capitalization rules for the scientific name of the {organism[0]}?"
    )
    correct = (
        f"**{organism[1]}** (in print: Genus begins with a capital letter, specific epithet is entirely lowercase, and both words are italicized; when handwritten, both words must be separately underlined)."
    )
    distractors = [
        f"{organism[1].upper()} (both words must be written in capital letters without italics).",
        f"{organism[1].replace('*', '').lower()} (both words must begin with lowercase letters and never be italicized).",
        f"Only a single word with no genus name is allowed in modern science.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_09",
        "archetype": "09_binomial_nomenclature_naming_rules_and_typography",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "09_binomial_nomenclature_naming_rules_and_typography",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "binomial_capitalization_error",
            "binomial_handwritten_underlining_omission",
        ],
        "hints": [
            "First word = Genus (Capitalized).",
            "Second word = species epithet (lowercase).",
            "Italicized in typography, or underlined when written by hand.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Check genus capitalization: first letter capitalized.\n"
            "Step 2: Check species epithet: all lowercase.\n"
            "Step 3: Check typography: italics in print, underline in handwriting.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: State rules of binomial nomenclature formatting.",
            "Step 2: Apply rules to example organism.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_10_binomial_nomenclature_linguistic_roots_and_taxa(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Why did Carolus Linnaeus and modern international taxonomic codes mandate the universal use of **Latin and Latinized Greek** for binomial nomenclature?"
    )
    correct = (
        "Latin is a 'dead' language with unchanging grammar and vocabulary, ensuring international universality that avoids linguistic ambiguity, "
        "regional confusion from colloquial common names, and cultural translation bias across global scientists."
    )
    distractors = [
        "Latin words change their meaning every week, making classification unpredictable and exciting.",
        "Scientists are legally forbidden from speaking any language other than Latin in modern laboratories.",
        "Common names such as 'jellyfish' and 'starfish' are scientifically exact because they are true bony fish.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_10",
        "archetype": "10_binomial_nomenclature_linguistic_roots_and_taxa",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "10_binomial_nomenclature_linguistic_roots_and_taxa",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "common_name_ambiguity_fallacy",
            "latin_universality_rationale_confusion",
        ],
        "hints": [
            "Consider why a common name like 'crayfish' is misleading (it is an arthropod, not a fish).",
            "Latin provides a static, universally accepted scientific standard unaffected by local slang.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Common names vary across languages and can be taxonomically misleading (e.g. ringworm is a fungus, jellyfish is a cnidarian).\n"
            "Step 2: Latin provides static, unambiguous global nomenclature.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify limitations of common vernacular names.",
            "Step 2: Explain advantages of Latin as an unchanging international standard.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_11_dichotomous_key_structure_and_binary_branching_logic(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_dichotomous_key_svg(seed)
    prompt = (
        "Examine the accompanying diagram illustrating a dichotomous key. "
        "What is the foundational architectural principle governing the design of a **dichotomous key** in biological identification?"
    )
    correct = (
        "Each stage presents a **couplet** of two mutually exclusive, contrasting morphological statements based on observable physical characteristics; "
        "selecting the statement matching the specimen directs the user either to a terminal taxon identification or to a designated subsequent couplet number."
    )
    distractors = [
        "Each dichotomous step asks 50 unrelated questions simultaneously and requires guessing the organism's preferred dietary food.",
        "The key uses only color photographs of adult animals with no written text.",
        "The key relies on DNA electrophoresis and cannot use visible external anatomy.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_11",
        "archetype": "11_dichotomous_key_structure_and_binary_branching_logic",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "11_dichotomous_key_structure_and_binary_branching_logic",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "dichotomous_couplet_principle_error",
            "observable_morphology_requirement_confusion",
        ],
        "hints": [
            "'Dicho' = divided into two parts.",
            "Each couplet offers a clear binary choice (e.g. 1a vs 1b).",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: 'Dichotomous' means dividing into two branching pathways.\n"
            "Step 2: Couplets use observable morphological features to eliminate alternatives systematically.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define dichotomous key.",
            "Step 2: Explain function of couplet pairs.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_12_dichotomous_key_specimen_identification_invertebrates(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_dichotomous_key_svg(seed)
    specimen = r.choice(
        [
            ("Specimen X: Jointed legs present (6 legs), 3 distinct body parts, 1 pair of antennae", "Insecta (Class of Phylum Arthropoda)"),
            ("Specimen Y: Jointed legs present (8 legs), 2 body parts (cephalothorax and abdomen), antennae absent", "Arachnida (Class of Phylum Arthropoda)"),
            ("Specimen Z: Soft unsegmented body, muscular foot, visceral mass enclosed in a mantle/calcareous shell", "Mollusca (Phylum Mollusca)"),
            ("Specimen W: Cylindrical body composed of repeating ring-like segments (metamerism), no jointed legs", "Annelida (Phylum Annelida)"),
        ]
    )
    prompt = (
        f"A learner examines an unknown invertebrate specimen: **{specimen[0]}**. "
        "Tracing these traits through a standard dichotomous key, what is the correct taxonomic identification?"
    )
    correct = f"The specimen belongs to the **{specimen[1]}**."
    distractors = [
        "The specimen belongs to the Kingdom Plantae.",
        "The specimen is a unicellular bacterium belonging to Monera.",
        "The specimen is a vertebrate mammal belonging to Chordata.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_12",
        "archetype": "12_dichotomous_key_specimen_identification_invertebrates",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "12_dichotomous_key_specimen_identification_invertebrates",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "invertebrate_key_navigation_error",
            "insect_vs_arachnid_leg_count_confusion",
        ],
        "hints": [
            "Count jointed legs: 6 legs (3 pairs) = Insect; 8 legs (4 pairs) = Arachnid.",
            "Segmented rings without legs = Annelid; soft body with shell/mantle = Mollusc.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Match traits in {specimen[0]}.\n"
            f"Step 2: Conclude terminal taxon: {specimen[1]}.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Trace diagnostic characters through dichotomous couplets.",
            "Step 2: Identify terminal invertebrate group.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_13_dichotomous_key_specimen_identification_plants(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    plant = r.choice(
        [
            ("Specimen A: Lacks vascular tissue (xylem/phloem), produces spores in capsules, gametophyte dominant (moss)", "Bryophytes (Bryophyta)"),
            ("Specimen B: Possesses vascular tissue, reproduces via spores on underside of fronds (sori), no seeds (fern)", "Pteridophytes (Pteridophyta)"),
            ("Specimen C: Vascular plants producing naked seeds exposed on female cone scales, needle-like foliage (pine)", "Gymnosperms (Gymnospermae)"),
            ("Specimen D: Vascular plants producing flowers, ovules enclosed within ovaries developing into true fruits (protea)", "Angiosperms (Angiospermae)"),
        ]
    )
    prompt = (
        f"A botanist utilizes a plant dichotomous key to categorize an indigenous botanical specimen: **{plant[0]}**. "
        "Which major plant division does this specimen represent?"
    )
    correct = f"The specimen belongs to the **{plant[1]}**."
    distractors = [
        "The specimen belongs to Kingdom Animalia.",
        "The specimen is a unicellular blue-green cyanobacterium.",
        "The specimen is an aquatic cnidarian jellyfish.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_13",
        "archetype": "13_dichotomous_key_specimen_identification_plants",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "13_dichotomous_key_specimen_identification_plants",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "plant_division_key_error",
            "gymnosperm_vs_angiosperm_seed_enclosure_confusion",
        ],
        "hints": [
            "Vascular tissue absent = Bryophyte.",
            "Vascular with spores = Pteridophyte.",
            "Naked seeds in cones = Gymnosperm; Enclosed seeds in fruits = Angiosperm.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Check diagnostic plant features: {plant[0]}.\n"
            f"Step 2: Match to {plant[1]}.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Assess vascularity and reproductive structures.",
            "Step 2: Assign specimen to plant division.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_14_constructing_a_dichotomous_key_from_phenotypic_traits(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_dichotomous_key_svg(seed)
    prompt = (
        "When constructing an effective dichotomous key to differentiate five unknown animal specimens, "
        "which rule of couplet phrasing must a taxonomist strictly follow?"
    )
    correct = (
        "Each couplet must use qualitative or quantitative observable morphological criteria that are mutually exclusive (e.g. 'Wings present' vs 'Wings absent'), "
        "avoiding ambiguous, subjective, or variable terms like 'large vs small' or 'beautiful vs ugly'."
    )
    distractors = [
        "Couplets must describe what the organism thinks when it looks at humans.",
        "Couplets should have six choices in every question to confuse beginners.",
        "Couplets must use only internal biochemical enzyme assays that require destroying the entire specimen.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_14",
        "archetype": "14_constructing_a_dichotomous_key_from_phenotypic_traits",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "14_constructing_a_dichotomous_key_from_phenotypic_traits",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "subjective_character_usage_error",
            "dichotomous_key_construction_flaw",
        ],
        "hints": [
            "Good couplets are objective and binary (present/absent, specific count).",
            "Avoid relative adjectives like 'big' or 'fast'.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Review rules of key construction: mutually exclusive, objective binary couplets.\n"
            "Step 2: Reject subjective adjectives (e.g. 'large/small').\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: State criteria for reliable dichotomous couplets.",
            "Step 2: Explain why subjective phrasing invalidates identification keys.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_15_identification_matrix_table_vs_branching_flowchart(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_dichotomous_key_svg(seed)
    prompt = (
        "Taxonomic keys can be structured either as a **numerical couplet list** (1a/1b, 2a/2b) or as a **branching flow diagram**. "
        "Which operational advantage does a printed numerical couplet list offer over a graphical branching diagram when cataloguing large biodiversity datasets?"
    )
    correct = (
        "A numerical couplet list is compact, easily printed in field guides, and can accommodate hundreds of species without running out of horizontal page space, "
        "whereas large branching tree diagrams become unwieldy and visually crowded on paper."
    )
    distractors = [
        "Numerical lists only work on computers, while trees can only be drawn on sand.",
        "Branching tree diagrams give incorrect taxonomic results 100% of the time, while numerical lists are always perfect.",
        "There is zero difference; both methods require measuring blood pressure.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_15",
        "archetype": "15_identification_matrix_table_vs_branching_flowchart",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "15_identification_matrix_table_vs_branching_flowchart",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "key_format_tradeoff_confusion",
            "field_guide_usability_misunderstanding",
        ],
        "hints": [
            "Branching diagrams spread wide very quickly.",
            "Numbered couplet lists format linearly down a page in book format.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Compare spatial constraints: branching trees expand exponentially horizontally.\n"
            "Step 2: Linear numbered couplets can scale to hundreds of species in field manuals.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Compare format layouts.",
            "Step 2: Identify practical advantage of numbered couplet lists.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_16_prokaryote_vs_eukaryote_cellular_architecture_comparison(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_prokaryote_vs_eukaryote_svg(seed)
    prompt = (
        "Examine the accompanying diagram contrasting prokaryotic and eukaryotic cytological designs. "
        "Which row correctly pairs four diagnostic structural features distinguishing **prokaryotes** from **eukaryotes**?"
    )
    correct = (
        "Prokaryotes: Lack nuclear membrane (naked circular DNA in nucleoid), lack membrane-bound organelles, contain small 70S ribosomes, divide by binary fission; "
        "Eukaryotes: Possess true double nuclear membrane, possess organelles (mitochondria, ER, Golgi), contain larger 80S ribosomes, divide by mitosis/meiosis."
    )
    distractors = [
        "Prokaryotes: Contain 50 membrane-bound nuclei and mitochondria; Eukaryotes: Lack all DNA and reproduce by spontaneous generation.",
        "Prokaryotes: Multicellular elephants; Eukaryotes: Single-celled bacteria only.",
        "Both cell classes have identical organelles and differ only in whether they taste salty.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_16",
        "archetype": "16_prokaryote_vs_eukaryote_cellular_architecture_comparison",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "16_prokaryote_vs_eukaryote_cellular_architecture_comparison",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "prokaryote_nuclear_membrane_fallacy",
            "ribosome_size_70s_vs_80s_confusion",
        ],
        "hints": [
            "Pro = before; Karyon = nucleus (no true nucleus, nucleoid only).",
            "Eu = true (true membrane-bound nucleus and specialized organelles).",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Check nucleus: Prokaryote = absent nuclear envelope; Eukaryote = present.\n"
            "Step 2: Check organelles: Prokaryote = absent; Eukaryote = present.\n"
            "Step 3: Check ribosomes: Prokaryote = 70S; Eukaryote = 80S.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Contrast prokaryotic and eukaryotic cytological hallmarks.",
            "Step 2: Match nuclear organization, organelles, and ribosomes.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_17_prokaryotic_cell_ultrastructure_nucleoid_plasmids_ribosomes(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_prokaryote_vs_eukaryote_svg(seed)
    prompt = (
        "In typical bacteria (Kingdom Monera), genetic material exists in two distinct forms. "
        "Which statement accurately distinguishes the bacterial **nucleoid** from a **plasmid**?"
    )
    correct = (
        "The **nucleoid** contains the single, large, circular main bacterial chromosome encoding essential metabolic genes; "
        "whereas a **plasmid** is a small, autonomous circular DNA molecule that replicates independently and often carries non-essential accessory genes (such as antibiotic resistance)."
    )
    distractors = [
        "The bacterial nucleoid is a mineralized bone inside the cell; plasmids are lipid droplets stored for winter hibernation.",
        "The nucleoid stores fat; plasmids produce gastric acid for digesting food.",
        "Both are identical to human brain cells and have no connection to genetics.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_17",
        "archetype": "17_prokaryotic_cell_ultrastructure_nucleoid_plasmids_ribosomes",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "17_prokaryotic_cell_ultrastructure_nucleoid_plasmids_ribosomes",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "plasmid_vs_nucleoid_differentiation_error",
            "bacterial_chromosome_structure_confusion",
        ],
        "hints": [
            "Nucleoid = main chromosomal circular DNA carrying essential life genes.",
            "Plasmid = small extra-chromosomal ring often carrying antibiotic resistance genes.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Main chromosome resides in nucleoid region without nuclear membrane.\n"
            "Step 2: Plasmids are extrachromosomal self-replicating circles useful in recombinant DNA technology.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify nucleoid function.",
            "Step 2: Identify plasmid function and genetic characteristics.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_18_eukaryotic_compartmentalization_organelles_and_nucleus(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_prokaryote_vs_eukaryote_svg(seed)
    prompt = (
        "Eukaryotic cells are subdivided into distinct membrane-bound compartments called **organelles**. "
        "What major physiological advantage does internal compartmentalization confer on a eukaryotic cell?"
    )
    correct = (
        "It isolates incompatible biochemical reactions into specialized micro-environments with optimal pH, substrate, and enzyme concentrations, "
        "preventing unwanted cross-reactions and dramatically boosting metabolic efficiency."
    )
    distractors = [
        "It makes the eukaryotic cell completely transparent so that predators cannot see it under water.",
        "It stops the cell from needing any food or oxygen permanently.",
        "It causes the cell to dissolve into pure salt water every night.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_18",
        "archetype": "18_eukaryotic_compartmentalization_organelles_and_nucleus",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "18_eukaryotic_compartmentalization_organelles_and_nucleus",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "compartmentalization_advantage_error",
            "organelle_isolation_misconception",
        ],
        "hints": [
            "Membranes separate digestive enzymes (lysosomes) from protein synthesis (ribosomes).",
            "This division of labor optimizes metabolic reaction rates.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Membrane-bound compartments maintain discrete local chemical environments.\n"
            "Step 2: Prevents hydrolytic damage and optimizes substrate kinetics.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define organellar compartmentalization.",
            "Step 2: Relate to metabolic efficiency and reaction isolation.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_19_two_kingdom_to_five_kingdom_classification_history(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Historically, Linnaeus categorized all living organisms into two kingdoms: Plantae and Animalia. "
        "Why did the development of electron microscopy and molecular biology force scientists to abandon this two-kingdom system?"
    )
    correct = (
        "Microscopy revealed unicellular organisms that possessed combinations of plant and animal traits (like photosynthetic motile *Euglena*), "
        "fungi that were non-photosynthetic heterotrophs with chitin walls, and prokaryotes completely devoid of nuclei, none of which fit into Plantae or Animalia."
    )
    distractors = [
        "Scientists discovered that terrestrial plants and animals had merged into a single hybrid species living only on the Moon.",
        "The two-kingdom system was illegal under Roman law.",
        "All organisms suddenly changed their DNA in 1969 to protest against Linnaeus.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_19",
        "archetype": "19_two_kingdom_to_five_kingdom_classification_history",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "19_two_kingdom_to_five_kingdom_classification_history",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "two_kingdom_breakdown_rationale_error",
            "fungal_non_plant_status_confusion",
        ],
        "hints": [
            "Consider *Euglena* (has chlorophyll but swims with a flagellum).",
            "Consider mushrooms (cannot photosynthesize, yet were originally forced into 'plants').",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Two-kingdom system failed to accommodate bacteria, protists, and fungi.\n"
            "Step 2: Whittaker (1969) resolved this by introducing Monera, Protista, and Fungi alongside Plantae and Animalia.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: State limitations of two-kingdom model.",
            "Step 2: Identify anomalous organisms (protists, fungi, bacteria).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_20_whittaker_five_kingdom_diagnostic_criteria_overview(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_five_kingdoms_svg(seed)
    prompt = (
        "Examine the accompanying diagram of Robert Whittaker's Five-Kingdom classification scheme. "
        "Which **three primary biological criteria** did Whittaker use to partition living organisms into Monera, Protista, Fungi, Plantae, and Animalia?"
    )
    correct = (
        "1. Cellular complexity (prokaryotic vs eukaryotic); "
        "2. Structural organization (unicellular vs multicellular); "
        "3. Mode of nutrition (autotrophic photosynthesis vs absorptive saprotrophy vs ingestive heterotrophy), supported by cell wall biochemistry."
    )
    distractors = [
        "1. Ability to speak human words; 2. Fur color; 3. Number of legs.",
        "1. Geographic country of origin; 2. Ability to swim underwater; 3. Average adult body weight in kilograms.",
        "1. Depth under sea level; 2. Preferred music; 3. Sleeping position.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_20",
        "archetype": "20_whittaker_five_kingdom_diagnostic_criteria_overview",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "20_whittaker_five_kingdom_diagnostic_criteria_overview",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "whittaker_criteria_confusion",
            "nutritional_mode_distinction_error",
        ],
        "hints": [
            "Prokaryote or Eukaryote? (cellular structure).",
            "Single cell or tissue? (cellular organization).",
            "Make food, absorb dead matter, or ingest? (nutrition).",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Whittaker's 3 pillars: cellular type (prokaryote/eukaryote), organizational complexity (unicellular/multicellular), nutritional mode (photoautotroph/saprotroph/heterotroph).\n"
            f"Step 2: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify Whittaker's 5 kingdoms.",
            "Step 2: State three classification criteria.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_21_biological_drawings_conventions_and_scale_line_rules(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In biological science investigations and taxonomic audits, learners must produce scientific diagrams according to strict conventions. "
        "Which of the following adheres to mandatory biological drawing rules?"
    )
    correct = (
        "A clear, underlined heading stating specimen identity and magnification; sharp, unbroken pencil lines with zero artistic shading or stippling; "
        "horizontal, parallel label lines drawn with a ruler that never cross, with labels printed neatly on the right."
    )
    distractors = [
        "Colorful wax crayon shading across the whole page, crossing label lines drawn freehand, and no specimen title.",
        "Labels written inside the cell organelles with fuzzy pencil smudges representing mitochondria.",
        "Using 3D oil paint on cardboard with arrows pointing in random zig-zag diagonals.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_21",
        "archetype": "21_biological_drawings_conventions_and_scale_line_rules",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "21_biological_drawings_conventions_and_scale_line_rules",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "biological_drawing_shading_fallacy",
            "label_line_crossing_rule_error",
        ],
        "hints": [
            "Never shade or sketch in biological drawings.",
            "Label lines must be straight, parallel, drawn with a ruler, and must NEVER cross.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Biological drawing rules: title + scale/magnification, clear single-line outlines, no shading, ruler-drawn non-crossing horizontal label lines.\n"
            f"Step 2: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Review biological diagram conventions.",
            "Step 2: Identify compliant drawing rules.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_22_indigenous_knowledge_systems_traditional_plant_classification(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    iks_plant = r.choice(
        [
            ("*Aloe ferox* (Bitter Aloe)", "traditionally harvested for bitter yellow sap used as an indigenous laxative and wound-healing gel"),
            ("*Hoodia gordonii*", "traditionally utilized by San pastoralists as an appetite and thirst suppressant during long hunting expeditions in the Kalahari"),
            ("*Hypoxis hemerocallidea* (African Potato)", "traditionally prepared by traditional healers as an infusion for immune-boosting and inflammatory ailments"),
            ("*Artemisia afra* (African Wormwood / Lengana)", "widely brewed as a traditional herbal tea for treating respiratory congestion, coughs, and fever"),
        ]
    )
    prompt = (
        "Indigenous Knowledge Systems (IKS) hold centuries of empirical ethnobotanical expertise regarding South Africa's flora. "
        f"Which statement correctly details the traditional medicinal utility of **{iks_plant[0]}**?"
    )
    correct = f"**{iks_plant[0]}** is {iks_plant[1]}."
    distractors = [
        f"**{iks_plant[0]}** was traditionally used as rocket fuel for interstellar space travel.",
        f"**{iks_plant[0]}** is a toxic radioactive stone with zero historical medicinal use.",
        f"**{iks_plant[0]}** was cultivated exclusively to feed domestic polar bears in Antarctica.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_22",
        "archetype": "22_indigenous_knowledge_systems_traditional_plant_classification",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "22_indigenous_knowledge_systems_traditional_plant_classification",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "iks_plant_utility_confusion",
            "ethnobotany_scientific_value_omission",
        ],
        "hints": [
            "South African indigenous plants have recognized pharmacological and historical applications.",
            f"Review traditional use of {iks_plant[0]}.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            f"Step 1: Match {iks_plant[0]} to traditional application: {iks_plant[1]}.\n"
            f"Step 2: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Identify indigenous medicinal plant.",
            "Step 2: Match to documented traditional knowledge application.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_23_biopiracy_and_protection_of_indigenous_botanical_knowledge(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "What is **biopiracy**, and how does South African biodiversity legislation (NEMBA and the Nagoya Protocol) protect indigenous communities?"
    )
    correct = (
        "Biopiracy is the unauthorized commercial patenting and exploitation of biological resources and traditional knowledge by foreign corporations without fair compensation; "
        "benefit-sharing legislation mandates legal agreements ensuring that traditional knowledge holders receive equitable royalties and recognition."
    )
    distractors = [
        "Biopiracy is the lawful donation of free medicine to schools by pharmaceutical companies.",
        "Biopiracy refers to sailing pirate ships to catch mackerel off the Durban coastline.",
        "Biopiracy is a malicious digital computer virus that deletes botanical plant photographs from South African desktop computers.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_23",
        "archetype": "23_biopiracy_and_protection_of_indigenous_botanical_knowledge",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "23_biopiracy_and_protection_of_indigenous_botanical_knowledge",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "biopiracy_definition_misunderstanding",
            "benefit_sharing_framework_error",
        ],
        "hints": [
            "Bio + Piracy = stealing biological IP and heritage.",
            "Benefit-sharing agreements ensure commercial profits flow back to indigenous communities.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Define biopiracy: commercial patenting of indigenous biological knowledge without consent.\n"
            "Step 2: Nagoya Protocol enforces access and benefit-sharing (ABS) compliance.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Define biopiracy.",
            "Step 2: Explain legal mechanisms for equitable benefit sharing.",
            f"Step 3: Choose {correct}.",
        ],
    }


def builder_24_biodiversity_sampling_quadrats_and_transects_fieldwork(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    svg = _build_quadrat_sampling_svg(seed)
    prompt = (
        "Examine the accompanying diagram of an ecological field investigation. "
        "A Life Sciences class wishes to estimate the population size of an endangered fynbos succulent in a 1 000 m² reserve using ten 1 m² random quadrats. "
        "Why is it essential that quadrat locations are determined using a **random number generator** rather than chosen by visual inspection?"
    )
    correct = (
        "Random selection eliminates investigator sampling bias (such as consciously placing quadrats where plants are conspicuously dense or easily accessible), "
        "ensuring that the sample is statistically representative of the entire study area."
    )
    distractors = [
        "Random numbers make the plants grow ten times faster during the experiment.",
        "Choosing sampling quadrats deliberately with human eyes turns succulent plants into poisonous fungi.",
        "Random quadrats are only necessary if it rains during the fieldwork.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_24",
        "archetype": "24_biodiversity_sampling_quadrats_and_transects_fieldwork",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "24_biodiversity_sampling_quadrats_and_transects_fieldwork",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "diagram_spec": {"kind": "inline_svg", "svg": svg, "seed": seed},
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "sampling_bias_elimination_error",
            "quadrat_randomization_rationale_confusion",
        ],
        "hints": [
            "Investigator bias skews density estimates.",
            "Random coordinate grids ensure equal sampling probability across the whole terrain.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Scientific field sampling requires unbiased density estimation.\n"
            "Step 2: Randomization eliminates selection bias toward dense clumps.\n"
            f"Step 3: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Explain ecological sampling methodology.",
            "Step 2: Justify random quadrat placement for statistical validity.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_25_diagnostic_misconception_autopsy_binomial_rules_and_ranks(
    seed: int, mode: str = "practice"
) -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In a debrief discussion, a learner writes: 'The lion belongs to the genus panthera and species Leo.' "
        "What two fundamental typographical and taxonomic errors did this learner commit under the rules of binomial nomenclature?"
    )
    correct = (
        "1. The genus name must be capitalized (*Panthera*, not *panthera*); "
        "2. The specific epithet must be completely lowercase (*leo*, not *Leo*); and the entire scientific name must be italicized in print or underlined by hand."
    )
    distractors = [
        "1. Lions do not have binomial scientific names; 2. The learner should have written 'Fish Leo'.",
        "1. The word must be in French; 2. Both words must be written backwards.",
        "1. The genus must have 50 letters; 2. The species must be a number.",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_biodiv_{seed}_25",
        "archetype": "25_diagnostic_misconception_autopsy_binomial_rules_and_ranks",
        "topic": "Biodiversity and classification",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "subskill": "25_diagnostic_misconception_autopsy_binomial_rules_and_ranks",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": [
            "binomial_capitalization_error",
            "specific_epithet_casing_confusion",
        ],
        "hints": [
            "Genus = Capital letter.",
            "Species = lowercase letter.",
            "Italics or underlining required.",
            "Eliminate options that misplace prokaryotic, eukaryotic, autotrophic, or heterotrophic diagnostic traits across kingdoms.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Identify error 1: genus 'panthera' is not capitalized (must be Panthera).\n"
            "Step 2: Identify error 2: species epithet 'Leo' is capitalized (must be lowercase leo).\n"
            "Step 3: Identify error 3: missing italics/underlining.\n"
            f"Step 4: Confirm {correct}."
        ),
        "solution_steps": [
            "Step 1: Diagnose typographical errors in binomial notation.",
            "Step 2: State correct Linnaean casing and formatting conventions.",
            f"Step 3: Select {correct}.",
        ],
    }


BUILDERS_01_25: Dict[str, Any] = {
    "01_biodiversity_definition_and_three_hierarchical_levels": builder_01_biodiversity_definition_and_three_hierarchical_levels,
    "02_south_africa_megadiverse_country_and_high_endemism": builder_02_south_africa_megadiverse_country_and_high_endemism,
    "03_global_biodiversity_hotspots_in_south_africa": builder_03_global_biodiversity_hotspots_in_south_africa,
    "04_endemism_concept_and_red_data_list_conservation": builder_04_endemism_concept_and_red_data_list_conservation,
    "05_anthropogenic_threats_to_biodiversity_in_south_africa": builder_05_anthropogenic_threats_to_biodiversity_in_south_africa,
    "06_history_of_classification_aristotle_to_linnaeus": builder_06_history_of_classification_aristotle_to_linnaeus,
    "07_linnaean_taxonomic_hierarchy_ranks_domain_to_species": builder_07_linnaean_taxonomic_hierarchy_ranks_domain_to_species,
    "08_species_biological_definition_and_reproductive_isolation": builder_08_species_biological_definition_and_reproductive_isolation,
    "09_binomial_nomenclature_naming_rules_and_typography": builder_09_binomial_nomenclature_naming_rules_and_typography,
    "10_binomial_nomenclature_linguistic_roots_and_taxa": builder_10_binomial_nomenclature_linguistic_roots_and_taxa,
    "11_dichotomous_key_structure_and_binary_branching_logic": builder_11_dichotomous_key_structure_and_binary_branching_logic,
    "12_dichotomous_key_specimen_identification_invertebrates": builder_12_dichotomous_key_specimen_identification_invertebrates,
    "13_dichotomous_key_specimen_identification_plants": builder_13_dichotomous_key_specimen_identification_plants,
    "14_constructing_a_dichotomous_key_from_phenotypic_traits": builder_14_constructing_a_dichotomous_key_from_phenotypic_traits,
    "15_identification_matrix_table_vs_branching_flowchart": builder_15_identification_matrix_table_vs_branching_flowchart,
    "16_prokaryote_vs_eukaryote_cellular_architecture_comparison": builder_16_prokaryote_vs_eukaryote_cellular_architecture_comparison,
    "17_prokaryotic_cell_ultrastructure_nucleoid_plasmids_ribosomes": builder_17_prokaryotic_cell_ultrastructure_nucleoid_plasmids_ribosomes,
    "18_eukaryotic_compartmentalization_organelles_and_nucleus": builder_18_eukaryotic_compartmentalization_organelles_and_nucleus,
    "19_two_kingdom_to_five_kingdom_classification_history": builder_19_two_kingdom_to_five_kingdom_classification_history,
    "20_whittaker_five_kingdom_diagnostic_criteria_overview": builder_20_whittaker_five_kingdom_diagnostic_criteria_overview,
    "21_biological_drawings_conventions_and_scale_line_rules": builder_21_biological_drawings_conventions_and_scale_line_rules,
    "22_indigenous_knowledge_systems_traditional_plant_classification": builder_22_indigenous_knowledge_systems_traditional_plant_classification,
    "23_biopiracy_and_protection_of_indigenous_botanical_knowledge": builder_23_biopiracy_and_protection_of_indigenous_botanical_knowledge,
    "24_biodiversity_sampling_quadrats_and_transects_fieldwork": builder_24_biodiversity_sampling_quadrats_and_transects_fieldwork,
    "25_diagnostic_misconception_autopsy_binomial_rules_and_ranks": builder_25_diagnostic_misconception_autopsy_binomial_rules_and_ranks,
}

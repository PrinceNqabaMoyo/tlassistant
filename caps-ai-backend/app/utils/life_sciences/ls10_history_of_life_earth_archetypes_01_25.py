"""Grade 10 Life Sciences Term 1: History of Life on Earth Archetypes 01 to 25.

Fully aligned with South African National Curriculum Standards:
- Grounded in curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. History of life on earth.md
- Subskills 01-10: Geological Timescale, Geological Clock, Pre-Cambrian to Cenozoic, Living Fossils
- Subskills 11-15: Fossilisation Taphonomy, Moulds/Casts, Trace Fossils, Amber
- Subskills 16-25: Relative Dating, Law of Superposition, Index Fossils, Radiometric Dating (C-14, U-Pb, K-Ar)
- Zero LLM calls, 100% deterministic SymPy/Python logic.
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List, Optional, Tuple


def _build_geological_clock_svg(seed: int, human_minutes: float) -> str:
    """Generates an inline vector SVG representing the 24-hour geological clock analogy."""
    r = random.Random(seed)
    angle = (human_minutes / (24 * 60)) * 360
    hand_angle = 360 - angle
    rad = math.radians(hand_angle - 90)
    hx = 150 + 95 * math.cos(rad)
    hy = 150 + 95 * math.sin(rad)
    return (
        f'<svg viewBox="0 0 300 300" width="100%" height="260" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<circle cx="150" cy="150" r="120" fill="#1E293B" stroke="#38BDF8" stroke-width="3"/>'
        f'<path d="M 150 150 L 150 30 A 120 120 0 1 1 254 210 Z" fill="#334155" opacity="0.6"/>'
        f'<path d="M 150 150 L 254 210 A 120 120 0 0 1 150 270 Z" fill="#0284C7" opacity="0.7"/>'
        f'<path d="M 150 150 L 150 270 A 120 120 0 0 1 46 210 Z" fill="#F59E0B" opacity="0.7"/>'
        f'<path d="M 150 150 L 46 210 A 120 120 0 0 1 150 30 Z" fill="#10B981" opacity="0.7"/>'
        f'<line x1="150" y1="150" x2="{hx:.1f}" y2="{hy:.1f}" stroke="#EF4444" stroke-width="3" stroke-linecap="round"/>'
        f'<circle cx="150" cy="150" r="6" fill="#F8FAFC"/>'
        f'<text x="150" y="24" fill="#F8FAFC" font-size="11" font-weight="bold" text-anchor="middle">24:00 (Present)</text>'
        f'<text x="150" y="290" fill="#94A3B8" font-size="10" text-anchor="middle">12:00 (Noon)</text>'
        f'<text x="280" y="154" fill="#94A3B8" font-size="10" text-anchor="middle">06:00</text>'
        f'<text x="20" y="154" fill="#94A3B8" font-size="10" text-anchor="middle">18:00</text>'
        f'<text x="150" y="180" fill="#F1F5F9" font-size="10" text-anchor="middle" font-style="italic">Geological 24h Clock</text>'
        f'</svg>'
    )


def _build_stratigraphy_svg(seed: int, layers: List[Tuple[str, str, str]]) -> str:
    """Generates an inline vector SVG representing sedimentary rock stratigraphy with index fossils."""
    svg_parts = [
        f'<svg viewBox="0 0 400 240" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>',
        '<text x="200" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Geological Stratigraphic Column</text>',
    ]
    y_start = 35
    h_layer = 45
    for i, (name, fossil, color) in enumerate(layers):
        y = y_start + i * h_layer
        svg_parts.append(
            f'<rect x="40" y="{y}" width="320" height="{h_layer-4}" fill="{color}" rx="4" stroke="#475569" stroke-width="1.5"/>'
            f'<text x="50" y="{y+18}" fill="#F8FAFC" font-size="11" font-weight="bold">{name}</text>'
            f'<text x="50" y="{y+32}" fill="#CBD5E1" font-size="10">Fossil Assemblage: {fossil}</text>'
        )
    svg_parts.append(
        '<line x1="375" y1="35" x2="375" y2="215" stroke="#F59E0B" stroke-width="2" marker-end="url(#arrow)"/>'
        '<text x="385" y="125" fill="#F59E0B" font-size="10" writing-mode="vertical-rl" text-anchor="middle">Increasing Age (Deformation-Free)</text>'
        '</svg>'
    )
    return "".join(svg_parts)


def _build_decay_curve_svg(seed: int, isotope: str, half_life_years: int, hl_points: int) -> str:
    """Generates an inline vector SVG decay curve."""
    return (
        f'<svg viewBox="0 0 360 220" width="100%" height="200" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;"><rect x="2" y="2" width="99%" height="98%" rx="6" fill="none" stroke="{('#0284C7', '#0D9488', '#2563EB', '#4F46E5')[seed % 4]}" stroke-width="1.5" opacity="0.45"/>'
        f'<text x="180" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Radioactive Decay Curve: {isotope}</text>'
        f'<line x1="50" y1="180" x2="330" y2="180" stroke="#64748B" stroke-width="2"/>'
        f'<line x1="50" y1="30" x2="50" y2="180" stroke="#64748B" stroke-width="2"/>'
        f'<path d="M 50 40 Q 120 110, 190 145 T 320 175" fill="none" stroke="#EC4899" stroke-width="3"/>'
        f'<circle cx="50" cy="40" r="4" fill="#F43F5E"/>'
        f'<circle cx="120" cy="110" r="4" fill="#F43F5E"/>'
        f'<circle cx="190" cy="145" r="4" fill="#F43F5E"/>'
        f'<circle cx="260" cy="162" r="4" fill="#F43F5E"/>'
        f'<text x="45" y="45" fill="#F1F5F9" font-size="10" text-anchor="end">100%</text>'
        f'<text x="45" y="115" fill="#F1F5F9" font-size="10" text-anchor="end">50%</text>'
        f'<text x="45" y="150" fill="#F1F5F9" font-size="10" text-anchor="end">25%</text>'
        f'<text x="120" y="195" fill="#94A3B8" font-size="9" text-anchor="middle">1 HL ({half_life_years}y)</text>'
        f'<text x="190" y="195" fill="#94A3B8" font-size="9" text-anchor="middle">2 HL</text>'
        f'<text x="260" y="195" fill="#94A3B8" font-size="9" text-anchor="middle">3 HL</text>'
        f'</svg>'
    )


# ============================================================================
# SUBSKILLS 01 TO 10: GEOLOGICAL TIMESCALE, CLOCK, PRE-CAMBRIAN TO CENOZOIC
# ============================================================================

def builder_01_geological_timescale_hierarchy_units(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In geochronology and the study of Earth's history, geologists partition the 4,6-billion-year history "
        "of the planet into chronological units. What is the correct hierarchy of geological time units arranged from longest to shortest duration?"
    )
    correct = "Eons → Eras → Periods → Epochs"
    distractors = [
        "Periods → Eras → Eons → Epochs",
        "Epochs → Periods → Eras → Eons",
        "Eras → Eons → Epochs → Periods",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_01",
        "archetype": "01_geological_timescale_hierarchy_units",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "01_geological_timescale_hierarchy_units",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["geological_units_hierarchy_error", "eon_era_period_inversion"],
        "hints": [
            "An eon spans roughly a billion years or more (e.g. Phanerozoic).",
            "Eras subdivide eons, periods subdivide eras, and epochs are the finest subdivisions.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify the largest geochronological unit: Eon.\nStep 2: Note descending subdivisions: Era, then Period, then Epoch.\nStep 3: Confirm correct sequence.",
        "solution_steps": [
            "Step 1: State that an Eon is the broadest division (~1 Ga+).",
            "Step 2: Subdivide into Eras, Periods, and Epochs.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_02_geological_clock_24_hour_analogy(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    human_mins = r.choice([1.5, 2.0, 2.5])
    clock_svg = _build_geological_clock_svg(seed, human_mins)
    prompt = (
        f"If the entire 4,600 million-year history of Earth is scaled down to a standard 24-hour clock "
        f"(where 00:00 midnight represents the planet's formation and 24:00 midnight represents the present moment), "
        f"approximately when do anatomically modern humans (*Homo sapiens*) first appear on this 24-hour clock?"
    )
    correct = "During the final 2 minutes before midnight (approximately 23:58:30 to 23:59:00)"
    distractors = [
        "At noon (12:00) during the middle of the day",
        "At 18:00 (6:00 PM) during the early evening",
        "At 06:00 (6:00 AM) in the early morning",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": clock_svg,
        "title": "Geological Clock (24-Hour Analogy)",
        "seed": seed,
    }
    return {
        "id": f"ls10_hist_{seed}_02",
        "archetype": "02_geological_clock_24_hour_analogy",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "02_geological_clock_24_hour_analogy",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["deep_time_human_scale_misconception", "geological_clock_proportions_error"],
        "hints": [
            "Human history represents approximately 200,000 to 2 million years out of 4,600,000,000 years.",
            "Calculating the fraction: (2 / 4600) × 24 × 60 minutes yields less than 1 minute of total time.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": (
            "Step 1: Calculate fraction of Earth's history occupied by hominins:\n"
            "$$\\frac{200{,}000\\text{ years}}{4{,}600{,}000{,}000\\text{ years}} \\approx 0{,}0000435$$\n"
            "Step 2: Multiply by total seconds in 24 hours ($86{,}400\\text{ s}$):\n"
            "$$0{,}0000435 \\times 86{,}400 \\approx 3{,}8\\text{ seconds}$$\n"
            f"Step 3: Confirm that humans occupy less than 2 minutes at the end of the clock: {correct}."
        ),
        "solution_steps": [
            "Step 1: Scale deep time (4.6 Ga) to 24 hours.",
            "Step 2: Calculate the minuscule fraction represented by human existence.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_03_precambrian_hadean_archean_proterozoic(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "During the **Archean Eon** (approximately 4,0 to 2,5 billion years ago), what was the nature of the "
        "Earth's atmosphere, and what crucial biological development initiated the Great Oxidation Event?"
    )
    correct = "The early atmosphere was anoxic (dominated by volcanic nitrogen, CO2, and methane); the evolution of photosynthetic cyanobacteria began releasing free oxygen into the oceans and atmosphere"
    distractors = [
        "The atmosphere was rich in 90% oxygen; primitive dinosaurs consumed oxygen to cool the planet",
        "The atmosphere consisted solely of water vapor; gymnosperms evolved to split water into nitrogen",
        "The atmosphere had an intact ozone layer that prevented all photosynthesis from occurring",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_03",
        "archetype": "03_precambrian_hadean_archean_proterozoic",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "03_precambrian_hadean_archean_proterozoic",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["primordial_atmosphere_oxygen_myth", "great_oxidation_agent_error"],
        "hints": [
            "The primordial Earth had virtually zero free diatomic oxygen (O2) in its volcanic atmosphere.",
            "Prokaryotic cyanobacteria performing oxygenic photosynthesis accumulated oxygen over hundreds of millions of years.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: State that the Archean atmosphere was anoxic.\nStep 2: Identify cyanobacteria as the oxygen-generating organisms.\nStep 3: Confirm correct statement.",
        "solution_steps": [
            "Step 1: Recognize anoxic conditions of the early Earth.",
            "Step 2: Identify cyanobacteria and the Great Oxidation Event.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_04_barberton_stromatolites_cyanobacteria(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    location = r.choice(["Barberton Makhonjwa Mountains in Mpumalanga", "Wondergat in the North West Province"])
    prompt = (
        f"In South Africa, the **{location}** contains some of the oldest preserved fossil evidence of life on Earth, "
        f"dating back over 3,2 to 3,5 billion years. What are these ancient biogenic rock structures called, and how were they formed?"
    )
    correct = "Stromatolites, formed as layered microbial mats of photosynthetic cyanobacteria that trapped and cemented sedimentary mineral grains"
    distractors = [
        "Trilobite carapaces, formed by the molting of marine arthropod exoskeletons",
        "Dinosaur gastroliths, formed by volcanic magma cooling inside reptilian gizzards",
        "Ammonoid spiral shells, formed by calcium carbonate deposition in deep ocean trenches",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_04",
        "archetype": "04_barberton_stromatolites_cyanobacteria",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "04_barberton_stromatolites_cyanobacteria",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["stromatolite_formation_misunderstanding", "barberton_fossil_identification_error"],
        "hints": [
            f"{location} is famous for preserving early Archean microbial mounds.",
            "These laminated fossil structures produced by ancient cyanobacteria are called stromatolites.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify South African Archean fossil structures at {location}.\nStep 2: Recognize stromatolites as cyanobacterial sediment-trapping mats.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Recall the Barberton and Wondergat stromatolites.",
            "Step 2: Describe microbial accretion mechanism.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_05_cambrian_explosion_radiation_body_plans(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "What major evolutionary event occurred approximately 542 to 500 million years ago at the beginning of the "
        "Paleozoic Era, and why is it considered a pivotal milestone in the history of life?"
    )
    correct = "The Cambrian Explosion, marked by the rapid evolutionary diversification of nearly all major animal phyla and the appearance of hard exoskeletons in marine organisms"
    distractors = [
        "The Cretaceous Extinction, which eliminated all marine algae and created terrestrial forests",
        "The Snowball Earth event, which permanently froze all multicellular life into glaciers",
        "The Hominin Radiation, during which bipedal apes migrated across South America",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_05",
        "archetype": "05_cambrian_explosion_radiation_body_plans",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "05_cambrian_explosion_radiation_body_plans",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cambrian_explosion_timing_error", "phyla_radiation_concept_error"],
        "hints": [
            "The Cambrian period marks the sudden proliferation of diverse complex body plans in the fossil record.",
            "Hard shells, eyes, and bilateral symmetry appeared in marine groups like arthropods (trilobites) and chordates.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify the rapid diversification at 542 Ma: Cambrian Explosion.\nStep 2: Note the emergence of modern animal phyla and mineralized exoskeletons.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: Name the Cambrian Explosion.",
            "Step 2: Describe the sudden appearance of major body plans.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_06_paleozoic_era_overview_and_major_milestones(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "During the **Paleozoic Era** (542 to 251 million years ago), what was the chronological progression of vertebrate "
        "and plant life from marine habitats onto terrestrial continents?"
    )
    correct = "Jawless and jawed fish in oceans → early bryophyte and vascular land plants → amphibians colonizing land → early synapsid reptiles"
    distractors = [
        "Dinosaurs on land → birds in skies → fish in oceans → flowering angiosperms",
        "Mammals on land → hominins using fire → marine algae → trilobites",
        "Cycads and conifers → flying pterosaurs → single-celled cyanobacteria → modern humans",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_06",
        "archetype": "06_paleozoic_era_overview_and_major_milestones",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "06_paleozoic_era_overview_and_major_milestones",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["paleozoic_sequence_inversion", "terrestrial_colonization_order_error"],
        "hints": [
            "Vertebrate evolution began with aquatic fish.",
            "Plants first greened the land (~430 Ma), followed by amphibians transitioning from water, then early reptiles.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Trace Paleozoic terrestrial transition: Fish → Land Plants → Amphibians → Reptiles.\nStep 2: Confirm sequence matches evolutionary milestones.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Outline Paleozoic vertebrate lineage.",
            "Step 2: Match aquatic fish to land amphibians and synapsids.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_07_mesozoic_era_age_of_reptiles_dinosaur_dominance(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Why is the **Mesozoic Era** (251 to 65 million years ago), which encompasses the Triassic, Jurassic, "
        "and Cretaceous periods, universally termed the **'Age of Reptiles'**?"
    )
    correct = "Because reptiles, particularly dinosaurs on land, pterosaurs in the air, and ichthyosaurs/plesiosaurs in oceans, were the dominant macroscopic vertebrates"
    distractors = [
        "Because mammals were gigantic and preyed exclusively on primitive crawling lizards",
        "Because modern birds had replaced all amphibians and insects across all continents",
        "Because photosynthetic cyanobacteria were replaced by aquatic single-celled reptiles",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_07",
        "archetype": "07_mesozoic_era_age_of_reptiles_dinosaur_dominance",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "07_mesozoic_era_age_of_reptiles_dinosaur_dominance",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["mesozoic_dominant_class_error", "dinosaur_era_definition_confusion"],
        "hints": [
            "The Mesozoic was dominated by large archosaurian reptiles across terrestrial, aerial, and marine niches.",
            "Mammals existed but remained small, nocturnal, and ecologically subordinate throughout the Mesozoic.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify Mesozoic dominant fauna: dinosaurs, pterosaurs, aquatic reptiles.\nStep 2: Recognize why it earned the moniker 'Age of Reptiles'.\nStep 3: Confirm correct answer.",
        "solution_steps": [
            "Step 1: State the dominant role of reptiles in the Mesozoic.",
            "Step 2: Contrast against small nocturnal mammals of the era.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_08_cenozoic_era_age_of_mammals_and_grasslands(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Following the end-Cretaceous extinction that wiped out non-avian dinosaurs, the **Cenozoic Era** "
        "(65 million years ago to the present) witnessed which profound ecological and evolutionary transformation?"
    )
    correct = "Rapid adaptive radiation of placental and marsupial mammals to fill vacant ecological niches, and the expansion of open grasslands driving the evolution of fast-running grazers and hominins"
    distractors = [
        "Re-emergence of giant amphibians that drove all mammals into complete extinction",
        "Complete global glaciation that eliminated all terrestrial flowering plants",
        "The permanent separation of all continents into isolated 1 km islands with zero mammals",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_08",
        "archetype": "08_cenozoic_era_age_of_mammals_and_grasslands",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "08_cenozoic_era_age_of_mammals_and_grasslands",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cenozoic_mammal_radiation_error", "grassland_coevolution_misunderstanding"],
        "hints": [
            "With dinosaurs gone, surviving small mammals radiated into herbivore, carnivore, and primate niches.",
            "Cooling climates expanded savannas and grasslands, shaping the evolution of running ungulates and bipedal hominins.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Recall the post-dinosaur radiation in the Cenozoic.\nStep 2: Link climate cooling to grassland expansion and mammalian dominance.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: Identify the Cenozoic as the 'Age of Mammals'.",
            "Step 2: Connect ecological niche expansion to grasslands and hominin evolution.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_09_transitional_fossil_archaeopteryx_reptile_bird(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The famous Jurassic fossil **Archaeopteryx** is recognized as a classic **transitional fossil**. "
        "Which combination of anatomical features directly links Archaeopteryx to both ancestral theropod reptiles and modern avian birds?"
    )
    correct = "Reptilian traits: teeth in jaws, long bony tail, and clawed digits on wings; Avian traits: flight feathers and a wishbone (furcula)"
    distractors = [
        "Reptilian traits: large gills and fins; Avian traits: mammary glands and placenta",
        "Reptilian traits: hair and sweat glands; Avian traits: cold-blooded scaly shell",
        "Reptilian traits: exoskeleton of chitin; Avian traits: double-membraned chloroplasts",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_09",
        "archetype": "09_transitional_fossil_archaeopteryx_reptile_bird",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "09_transitional_fossil_archaeopteryx_reptile_bird",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["archaeopteryx_features_inversion", "transitional_fossil_definition_error"],
        "hints": [
            "A transitional fossil exhibits ancestral primitive traits and derived novel traits.",
            "Archaeopteryx has theropod teeth, claws, and a long tail, along with aerodynamic bird feathers.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Define transitional fossil.\nStep 2: Match reptilian teeth/claws/tail with avian feathers/furcula.\nStep 3: Confirm correct answer.",
        "solution_steps": [
            "Step 1: Identify Archaeopteryx as a transitional form.",
            "Step 2: Differentiate reptilian skeleton from avian flight feathers.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_10_coelacanth_living_fossil_lobe_finned_link(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The **Coelacanth (*Latimeria chalumnae*)**, discovered alive off East London in 1938 after being presumed "
        "extinct for 65 million years, is termed a **'living fossil'**. What anatomical feature of its fins provides vital evolutionary insight into the origin of terrestrial tetrapods?"
    )
    correct = "Fleshy, muscular lobe fins supported by internal articulating bones homologous to the limbs of terrestrial amphibians"
    distractors = [
        "Feathered wings that allow the fish to glide for kilometers over coastal sand dunes",
        "Suction cups that allow it to climb up vertical granite cliffs during high tide",
        "Long webbed tentacles resembling octopus arms used to capture flying insects",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_10",
        "archetype": "10_coelacanth_living_fossil_lobe_finned_link",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "10_coelacanth_living_fossil_lobe_finned_link",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["coelacanth_fin_homology_error", "living_fossil_concept_confusion"],
        "hints": [
            "Coelacanths belong to the Sarcopterygii (lobe-finned fish).",
            "Their paired pectoral and pelvic fins possess a central bony axis that directly homologous to early amphibian limb bones.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify Coelacanth as a lobe-finned fish (Sarcopterygii).\nStep 2: Recognize internal bony fin articulation homologous to tetrapod limbs.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: State why Latimeria is a living fossil.",
            "Step 2: Relate lobe fins to tetrapod limb evolution.",
            f"Step 3: Confirm {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 11 TO 15: TAPHONOMY, MOULDS, CASTS, TRACE FOSSILS, AMBER
# ============================================================================

def builder_11_fossilisation_taphonomy_anoxic_sedimentation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Why is fossilisation considered an exceptionally rare natural event in the history of life, "
        "and what essential environmental conditions are required immediately after an organism dies for fossilisation to take place?"
    )
    correct = "Rapid burial beneath fine-grained sediments (mud, silt, volcanic ash) in an anoxic (oxygen-depleted) aquatic environment that halts scavenger activity and bacterial decay"
    distractors = [
        "Exposure to strong ultraviolet sunlight and warm dry winds on an open mountain peak",
        "Immersion in boiling acidic volcanic lava that instantly turns soft organs into diamond",
        "Consumption by predatory scavengers who excrete bone fragments onto dry sand dunes",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_11",
        "archetype": "11_fossilisation_taphonomy_anoxic_sedimentation",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "11_fossilisation_taphonomy_anoxic_sedimentation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["fossilisation_conditions_misconception", "taphonomy_decay_inhibition_error"],
        "hints": [
            "Most dead organisms are scavenged or rot away completely due to aerobic bacteria.",
            "Preservation requires rapid burial and lack of oxygen (anoxia) to prevent decay.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Recognize taphonomic requirements.\nStep 2: Emphasize rapid burial and anoxic prevention of decomposition.\nStep 3: Confirm correct statement.",
        "solution_steps": [
            "Step 1: Identify rarity of fossilisation.",
            "Step 2: State requirements: rapid sediment burial and anoxic slowing of decay.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_12_fossil_types_petrification_permineralisation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In the formation of **petrified wood** and heavy mineralized vertebrate bones, through what geochemical "
        "mechanism does **permineralisation (petrification)** occur?"
    )
    correct = "Mineral-rich groundwater (carrying silica, calcite, or iron compounds) percolates through microscopic pores in the buried tissue, precipitating minerals that turn the cellular structure into stone"
    distractors = [
        "The original wood or bone tissue expands like a sponge and absorbs atmospheric nitrogen gas",
        "Intense pressure from tectonic plates melts the skeleton into liquid magma that freezes into quartz",
        "Soil bacteria synthesize cellulose fibers that replace the bone calcium with organic wax",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_12",
        "archetype": "12_fossil_types_petrification_permineralisation",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "12_fossil_types_petrification_permineralisation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["permineralisation_process_error", "petrification_mechanism_confusion"],
        "hints": [
            "Permineralisation involves dissolved minerals in groundwater.",
            "Minerals precipitate inside the pores of the cellular matrix, turning the specimen into rock.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Define permineralisation / petrification.\nStep 2: Note mineral infiltration into organic pores by percolating groundwater.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: Define permineralisation.",
            "Step 2: Trace mineral precipitation within organic microscopic voids.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_13_fossil_types_mould_and_cast_mechanisms(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "What is the physical and structural distinction between a **mould fossil** and a **cast fossil**?"
    )
    correct = "A mould is an impression or hollow cavity left in the rock after the original shell or bone dissolves away; a cast is formed when secondary sediments or minerals fill that hollow cavity, replicating the external 3D shape"
    distractors = [
        "A mould is a fossil preserved in ice; a cast is a fossil preserved in amber",
        "A mould contains the intact original bone; a cast contains only surface footprints and burrows",
        "A mould is formed by volcanic magma; a cast is formed by fungal decomposition",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_13",
        "archetype": "13_fossil_types_mould_and_cast_mechanisms",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "13_fossil_types_mould_and_cast_mechanisms",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["mould_vs_cast_inversion", "fossil_impression_error"],
        "hints": [
            "Think of baking: the baking tin is the mould (hollow cavity), and the baked cake is the cast (3D replica).",
            "When a buried shell dissolves, it leaves a hollow mould; minerals filling it form a cast.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Differentiate mould (cavity) from cast (replica).\nStep 2: Relate to dissolution of original organism and mineral in-filling.\nStep 3: Confirm correct answer.",
        "solution_steps": [
            "Step 1: Define mould as the hollow impression.",
            "Step 2: Define cast as the mineral-filled positive replica.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_14_fossil_types_trace_fossils_ichnology(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    fossil_type = r.choice([
        ("fossilized dinosaur trackways (footprints)", "locomotion speed, gait, stride length, and herd behavior"),
        ("coprolites (fossilized fecal matter)", "dietary composition, prey species consumed, and digestive physiology"),
        ("fossilized invertebrate worm burrows and boreholes", "feeding strategies, substrate depth, and benthic burrowing dynamics"),
    ])
    prompt = (
        f"In paleontology, **{fossil_type[0]}** represent **trace fossils (ichnofossils)** rather than body fossils. "
        f"What invaluable biological evidence do trace fossils provide that skeletal body fossils cannot reveal?"
    )
    correct = f"Direct evidence of ancient animal activity, behavior, and living interactions ({fossil_type[1]}) without requiring preserved anatomical remains"
    distractors = [
        "The exact nucleotide sequence of the animal's nuclear DNA",
        "The complete coloration and eye color of the ancient organism",
        "Proof that the organism had already evolved warm-blooded mammalian fur and sweat glands",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_14",
        "archetype": "14_fossil_types_trace_fossils_ichnology",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "14_fossil_types_trace_fossils_ichnology",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["trace_fossil_concept_error", "body_vs_trace_fossil_confusion"],
        "hints": [
            f"Trace fossils record animal activity ({fossil_type[0]}).",
            "They reveal how organisms lived, walked, fed, and interacted with their environment.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Define trace fossils as evidence of activity.\nStep 2: Note behavioral insights ({fossil_type[1]}).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Distinguish trace fossils from body fossils.",
            "Step 2: Connect trace fossils to behavioral paleoecology.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_15_fossil_types_amber_and_freeze_preservation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    specimen = r.choice([
        ("an intact Cretaceous insect trapped in hardened tree resin (amber)", "desiccation and chemical terpene sealing, preserving ultra-fine antennae and delicate wing veins in 3D"),
        ("a woolly mammoth calf entombed in Arctic Siberian permafrost", "constant sub-zero freezing, halting microbial enzymatic action and preserving muscle tissue, skin, and stomach contents"),
    ])
    prompt = (
        f"In exceptional taphonomic circumstances such as **{specimen[0]}**, soft tissues survive over vast epochs. "
        f"What preservation mechanism explains why decay was prevented in this specimen?"
    )
    correct = f"Complete isolation from air and decomposers through {specimen[1]}"
    distractors = [
        "High-temperature metamorphism converting all proteins into limestone rock",
        "Submersion in deep oceanic boiling sulfur vents that dissolve all bacteria",
        "Rapid petrification by iron pyrite replacing all organic carbon with metal",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_15",
        "archetype": "15_fossil_types_amber_and_freeze_preservation",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "15_fossil_types_amber_and_freeze_preservation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["amber_preservation_mechanism_error", "freezing_preservation_concept_error"],
        "hints": [
            f"Consider {specimen[0]}.",
            "Resin and permafrost physically seal the organism away from atmospheric oxygen and bacterial action.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify exceptional taphonomic mode ({specimen[0]}).\nStep 2: Note complete inhibition of decay via {specimen[1]}.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Recognize amber or freeze preservation.",
            "Step 2: Explain preservation of soft delicate tissue.",
            f"Step 3: Confirm {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 16 TO 25: RELATIVE & RADIOMETRIC DATING (C-14, U-Pb, K-Ar)
# ============================================================================

def builder_16_relative_dating_law_of_superposition(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    layers = [
        ("Stratum 1 (Top Layer)", "Recent Cenozoic Gastropods", "#334155"),
        ("Stratum 2 (Upper Middle)", "Late Cretaceous Ammonites", "#1E293B"),
        ("Stratum 3 (Lower Middle)", "Jurassic Theropod Footprints", "#0F172A"),
        ("Stratum 4 (Basal Layer)", "Permian Glossopteris Leaves", "#0284C7"),
    ]
    strat_svg = _build_stratigraphy_svg(seed, layers)
    prompt = (
        "In an undisturbed sequence of sedimentary rock layers depicted in the geological cross-section, "
        "according to the fundamental **Law of Superposition**, which stratum contains the oldest fossils, and why?"
    )
    correct = "Stratum 4 (the bottom layer), because older sediment layers are deposited first and subsequent younger layers accumulate sequentially above them"
    distractors = [
        "Stratum 1 (the top layer), because sunlight and wind cause deeper rocks to dissolve faster",
        "All four strata are of identical age because rocks only form during global flood events",
        "Stratum 2, because Cretaceous fossils are always denser and sink through older layers",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": strat_svg,
        "title": "Sedimentary Rock Stratigraphy (Law of Superposition)",
        "seed": seed,
    }
    return {
        "id": f"ls10_hist_{seed}_16",
        "archetype": "16_relative_dating_law_of_superposition",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "16_relative_dating_law_of_superposition",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["superposition_inversion_error", "sedimentary_layering_misunderstanding"],
        "hints": [
            "The Law of Superposition states that in undeformed sedimentary rocks, each layer is older than the one above it.",
            "The lowest stratum was deposited earliest, making its contents the oldest.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Apply Steno's Law of Superposition.\nStep 2: The bottom layer (Stratum 4) is the oldest sedimentary horizon.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the Law of Superposition.",
            "Step 2: Identify the lowest layer as the oldest.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_17_relative_dating_index_fossils_biostratigraphy(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    fossil_example = r.choice([
        ("Trilobites (e.g. Paradoxides)", "Cambrian marine strata worldwide"),
        ("Ammonites (e.g. Asteroceras)", "Mesozoic marine sedimentary beds"),
        ("Glossopteris leaf impressions", "Late Paleozoic coal deposits across southern continents"),
    ])
    prompt = (
        f"Paleontologists frequently use **index fossils (guide fossils)**, such as **{fossil_example[0]}**, "
        f"to correlate rock layers across distant geographic regions. What three vital characteristics make a fossil ideal for use as an index fossil?"
    )
    correct = "It was geographically widespread, had an easily recognizable morphology, and existed for a short, well-defined geological time span"
    distractors = [
        "It was extremely rare, existed in only one isolated cave, and lived for over 2 billion years",
        "It was soft-bodied without shells, had microscopic dimensions, and evolved no distinct features",
        "It lived exclusively in volcanic magma and contained zero radioactive isotopes",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_17",
        "archetype": "17_relative_dating_index_fossils_biostratigraphy",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "17_relative_dating_index_fossils_biostratigraphy",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["index_fossil_criteria_error", "biostratigraphic_correlation_confusion"],
        "hints": [
            "To pinpoint a specific slice of time across the globe, an organism must be abundant, widespread, and short-lived in deep time.",
            "If an organism lived for 500 million years, finding it cannot narrow down a specific period.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: State the three criteria for an index fossil: widespread, recognizable, short stratigraphic range.\nStep 2: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Define index fossil.",
            "Step 2: State requirements: wide geographic distribution, distinctive form, brief temporal existence.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_18_relative_dating_igneous_cross_cutting_intrusion(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In a geological exposure, a vertical igneous rock intrusion (such as a basaltic volcanic dike) "
        "cuts completely through three horizontal sedimentary layers containing fossils. According to the **Law of Cross-Cutting Relationships**, "
        "what is the relative age of the igneous dike compared to the sedimentary strata?"
    )
    correct = "The igneous dike is younger than all three sedimentary layers it cuts through, because the rock layers had to already exist before the intrusion could fracture and penetrate them"
    distractors = [
        "The igneous dike is older than all sedimentary layers because volcanic rocks always form the Earth's original crust",
        "The sedimentary layers and the igneous dike must be exactly the same age down to the second",
        "The middle sedimentary layer is younger than the dike, but the top layer is older",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_18",
        "archetype": "18_relative_dating_igneous_cross_cutting_intrusion",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "18_relative_dating_igneous_cross_cutting_intrusion",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cross_cutting_relationship_error", "intrusion_relative_dating_confusion"],
        "hints": [
            "A feature that cuts through another feature must be younger than the feature it disrupts.",
            "The sedimentary layers had to be deposited, compacted, and hardened before molten magma could intrude across them.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Apply the Law of Cross-Cutting Relationships.\nStep 2: An intrusion is younger than the rock strata it breaches.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the Law of Cross-Cutting Relationships.",
            "Step 2: Conclude the penetrating dike is younger than the host strata.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_19_radiometric_dating_half_life_exponential_decay(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    isotope_data = r.choice([
        ("Carbon-14 (C-14)", 5730, "Nitrogen-14 (N-14)"),
        ("Potassium-40 (K-40)", 1300000000, "Argon-40 (Ar-40)"),
        ("Uranium-235 (U-235)", 704000000, "Lead-207 (Pb-207)"),
    ])
    iso, hl, daughter = isotope_data
    decay_svg = _build_decay_curve_svg(seed, iso, hl, 3)
    prompt = (
        f"In radiometric geochronology using the unstable radioactive isotope **{iso}**, "
        f"what is the scientific definition of **half-life**, and what happens to the remaining parent isotope after two consecutive half-lives have elapsed?"
    )
    correct = f"Half-life is the time required for half (50%) of the radioactive parent nuclei in a sample to decay into stable daughter product ({daughter}); after two half-lives, 25% of the parent remains"
    distractors = [
        f"Half-life is the time required for all 100% of the sample to disappear; after two half-lives, zero atoms remain",
        f"Half-life is the time it takes for an atom to gain two neutrons; after two half-lives, 75% of the parent remains",
        f"Half-life is the depth in meters where rock temperature doubles; after two half-lives, 50% remains",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": decay_svg,
        "title": "Radioactive Decay Curve",
        "seed": seed,
    }
    return {
        "id": f"ls10_hist_{seed}_19",
        "archetype": "19_radiometric_dating_half_life_exponential_decay",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "19_radiometric_dating_half_life_exponential_decay",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["half_life_definition_error", "exponential_decay_miscalculation"],
        "hints": [
            "During each half-life, the remaining amount of parent isotope is halved: 100% → 50% → 25% → 12.5%.",
            f"After 1 half-life: 50% remains. After 2 half-lives: 25% remains.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Half-life definition: time to decay 50% of parent isotope.\nStep 2: Half-life progression: 100% × (1/2)^2 = 25% parent remaining.\nStep 3: Daughter product {daughter} accounts for 75%.\nStep 4: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Define half-life in terms of 50% radioactive decay.",
            "Step 2: Calculate 25% parent fraction remaining after two half-lives.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_20_radiocarbon_dating_c14_decay_calculations(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    hl_count = r.choice([2, 3, 4])
    pct_remaining = 100.0 / (2 ** hl_count)
    fossil_age = hl_count * 5730
    specimen = r.choice(["ancient charcoal from a Stone Age campfire hearth", "fossilized bone from an extinct giant ground sloth", "woven linen fabric from an early archaeological burial site"])
    prompt = (
        f"A paleontological specimen of **{specimen}** is analyzed using radiocarbon dating. Laboratory mass spectrometry "
        f"reveals that the ratio of Carbon-14 to Carbon-12 is exactly **{pct_remaining}\\%** of the equilibrium level found in living organisms. "
        f"Given that the half-life of Carbon-14 is **5,730 years**, calculate the approximate age of this fossil specimen."
    )
    correct = f"Age = {fossil_age:,} years (corresponding to {hl_count} elapsed half-lives)".replace(",", " ")
    distractor_1 = f"Age = {(hl_count - 1) * 5730:,} years ({hl_count - 1} half-lives)".replace(",", " ")
    distractor_2 = f"Age = {(hl_count + 1) * 5730:,} years".replace(",", " ")
    distractor_3 = f"Age = {round(5730 / hl_count):,} years".replace(",", " ")
    options = [correct, distractor_1, distractor_2, distractor_3]
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_20",
        "archetype": "20_radiocarbon_dating_c14_decay_calculations",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "20_radiocarbon_dating_c14_decay_calculations",
        "modality": "mathematics",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["radiocarbon_calculation_error", "half_life_multiplier_confusion"],
        "hints": [
            f"Trace the halving of Carbon-14: 100% → 50% (1 HL) → 25% (2 HL) → 12.5% (3 HL) → 6.25% (4 HL).",
            f"{pct_remaining}% remaining represents exactly {hl_count} half-lives.",
            f"Multiply: {hl_count} × 5,730 years = {fossil_age:,} years.".replace(",", " "),
        ],
        "marks": 3,
        "worked_solution": (
            f"Step 1: Determine number of half-lives ($n$):\n"
            f"$$\\left(\\frac{{1}}{{2}}\\right)^n = \\frac{{{pct_remaining}}}{{100}} = \\frac{{1}}{{{2**hl_count}}} \\implies n = {hl_count}$$\n"
            f"Step 2: Multiply by C-14 half-life:\n"
            f"$$\\text{{Age}} = {hl_count} \\times 5730\\text{{ years}} = {fossil_age}\\text{{ years}}$$\n"
            f"Step 3: Confirm {correct}."
        ).replace(",", " "),
        "solution_steps": [
            f"Step 1: Relate {pct_remaining}% remaining to {hl_count} half-lives.",
            f"Step 2: Calculate {hl_count} × 5,730 years.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_21_uranium_lead_dating_deep_time_chronology(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Why do geologists rely on **Uranium-Lead (U-Pb) dating** rather than Carbon-14 dating to determine "
        "the age of early Precambrian rocks (such as the 3,5-billion-year-old Barberton greenstone belt)?"
    )
    correct = "Because Uranium isotopes (such as U-238 and U-235) have half-lives of hundreds of millions to billions of years, whereas Carbon-14 decays to undetectable levels within ~50 000 years"
    distractors = [
        "Because Uranium is an organic compound that living cyanobacteria synthesized directly in their cell walls",
        "Because Carbon-14 does not decay in rocks that are older than 1 000 years",
        "Because Uranium-Lead dating can only be performed on fossilized dinosaur eggs",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_21",
        "archetype": "21_uranium_lead_dating_deep_time_chronology",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "21_uranium_lead_dating_deep_time_chronology",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["radiometric_range_suitability_error", "u_pb_vs_c14_lifespan_confusion"],
        "hints": [
            "Carbon-14 has a short half-life of 5,730 years, making it useless for dating rocks millions or billions of years old.",
            "Uranium isotopes have half-lives of 704 million years (U-235) and 4.5 billion years (U-238), perfect for deep time.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Compare half-lives: C-14 (~5.7 ka) vs U-238 (~4.5 Ga).\nStep 2: Deep time dating requires long half-lives to retain measurable parent isotopes.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: State the temporal limitation of C-14 (~50,000 years).",
            "Step 2: Identify U-Pb long half-life for dating billion-year-old Archean rocks.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_22_potassium_argon_dating_volcanic_ash_layers(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In paleoanthropology, how is **Potassium-Argon (K-Ar) dating** utilized to determine the age of ancient hominin "
        "fossils (such as Australopithecus specimens discovered in East Africa's Olduvai Gorge) when the fossil bones themselves cannot be radiometrically dated directly?"
    )
    correct = "By dating volcanic ash layers (tuffs) situated immediately below and above the fossil-bearing sedimentary stratum, establishing precise maximum and minimum bounding age brackets"
    distractors = [
        "By measuring the rate at which hominin bones absorbed liquid potassium from river drinking water",
        "By calculating how much argon gas is trapped inside the fossilized tooth enamel of the hominin",
        "By grinding up the hominin skull and burning it in a high-temperature coal furnace",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_22",
        "archetype": "22_potassium_argon_dating_volcanic_ash_layers",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "22_potassium_argon_dating_volcanic_ash_layers",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["k_ar_bracketing_misunderstanding", "fossil_direct_dating_fallacy"],
        "hints": [
            "Sedimentary fossil bones cannot usually be dated directly by K-Ar.",
            "Scientists date igneous volcanic ash layers (tuffs) that bracket the sedimentary horizon, establishing a chronological sandwich.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Understand that K-Ar dates volcanic minerals (tuffs).\nStep 2: Use volcanic tuff horizons above and below to bracket the fossil age.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Recognize that sedimentary fossil material lacks radioactive volcanic argon traps.",
            "Step 2: Explain geological bracketing using upper and lower volcanic ash layers.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_23_carbon_dating_limitations_beyond_50000_years(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Why is it scientifically impossible to date a **dinosaur bone** from the Cretaceous period "
        "(e.g. 68 million years old) using **radiocarbon (Carbon-14) dating**?"
    )
    correct = "Because after approximately 50 000 to 60 000 years (~10 half-lives of C-14), the remaining Carbon-14 has decayed to infinitesimally small, undetectable levels indistinguishable from background noise"
    distractors = [
        "Because dinosaurs were reptiles that never incorporated carbon into their skeletons",
        "Because Carbon-14 only works on living marine fish and cannot date land organisms",
        "Because the Cretaceous asteroid impact neutralized all radioactive carbon across the globe",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_23",
        "archetype": "23_carbon_dating_limitations_beyond_50000_years",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "23_carbon_dating_limitations_beyond_50000_years",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["dinosaur_carbon_dating_myth", "c14_effective_range_limit_error"],
        "hints": [
            "Carbon-14 has an effective temporal dating ceiling of approximately 50,000 to 60,000 years.",
            "After 10 half-lives, only (1/2)^10 ≈ 0.1% of C-14 remains; for a 68-million-year-old dinosaur, zero measurable C-14 survives.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Note that 68 Ma is >1000 times the limit of radiocarbon dating.\nStep 2: C-14 drops below detection threshold after ~10 half-lives (~57 ka).\nStep 3: Confirm correct explanation.",
        "solution_steps": [
            "Step 1: State the temporal ceiling of radiocarbon dating (~50 ka).",
            "Step 2: Explain exponential exhaustion of detectable parent C-14 atoms.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_24_sedimentary_rock_stratigraphy_correlation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    layers = [
        ("Outcrop Horizon Alpha", "Ammonoid Spiral Shells", "#1E293B"),
        ("Outcrop Horizon Beta", "Therapsid Dicynodont Skulls", "#334155"),
        ("Outcrop Horizon Gamma", "Glossopteris Seed-Fern Flora", "#0284C7"),
        ("Outcrop Horizon Delta", "Trilobite Carapaces", "#0F172A"),
    ]
    strat_svg = _build_stratigraphy_svg(seed, layers)
    prompt = (
        "When field geologists discover the identical fossil assemblage of **Glossopteris flora** in Outcrop Horizon Gamma "
        "across two sedimentary basins located 600 km apart in South Africa, what conclusion do they deduce through biostratigraphic correlation?"
    )
    correct = "The two separated rock horizons were deposited during the exact same geological time period under similar paleoclimatic conditions"
    distractors = [
        "The two basins were formed by the same volcanic eruption on the same afternoon",
        "The fossils in one basin must be 1 billion years older than the fossils in the other",
        "Glossopteris trees were capable of running across mountain ranges to escape predators",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": strat_svg,
        "title": "Sedimentary Rock Stratigraphy Correlation",
        "seed": seed,
    }
    return {
        "id": f"ls10_hist_{seed}_24",
        "archetype": "24_sedimentary_rock_stratigraphy_correlation",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "24_sedimentary_rock_stratigraphy_correlation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["biostratigraphic_correlation_misunderstanding", "index_bed_synchrony_error"],
        "hints": [
            "Fossil assemblages act as chronological timestamps across geographic space.",
            "Matching index fossil zones indicates synchronous deposition in the same geological era.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Apply principles of biostratigraphy.\nStep 2: Identical fossil flora proves contemporaneity of separated strata.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify biostratigraphic correlation.",
            "Step 2: Conclude synchronous temporal deposition across basins.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_25_deductive_reasoning_in_paleontology(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "How do evolutionary paleontologists use **deductive reasoning** to reconstruct ancient paleoenvironments "
        "and extinct organismal lifeways from incomplete fossil specimens?"
    )
    correct = "By combining known uniformitarian physical laws, functional comparative anatomy of modern living relatives, and sedimentological evidence to deduce the extinct organism's lifestyle and habitat"
    distractors = [
        "By guessing artistic shapes without reference to physical anatomy or sedimentary rock data",
        "By assuming that all ancient animals had the exact same behavioral patterns as modern domesticated dogs",
        "By believing that ancient organisms violated all physical and biochemical laws of thermodynamics",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_25",
        "archetype": "25_deductive_reasoning_in_paleontology",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "25_deductive_reasoning_in_paleontology",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["deductive_reasoning_paleo_error", "uniformitarianism_misunderstanding"],
        "hints": [
            "Paleontologists integrate multiple independent lines of evidence (sediment types, tooth shapes, limb structures).",
            "Applying the principle that physical and physiological laws operate consistently allows deductions about past environments.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Define deductive reasoning in paleontology.\nStep 2: Combine functional anatomy, sedimentology, and uniformitarian principles.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: State the role of deductive reasoning.",
            "Step 2: Connect comparative anatomy and environmental facies.",
            f"Step 3: Confirm {correct}.",
        ],
    }


BUILDERS: Dict[str, Any] = {
    "01_geological_timescale_hierarchy_units": builder_01_geological_timescale_hierarchy_units,
    "02_geological_clock_24_hour_analogy": builder_02_geological_clock_24_hour_analogy,
    "03_precambrian_hadean_archean_proterozoic": builder_03_precambrian_hadean_archean_proterozoic,
    "04_barberton_stromatolites_cyanobacteria": builder_04_barberton_stromatolites_cyanobacteria,
    "05_cambrian_explosion_radiation_body_plans": builder_05_cambrian_explosion_radiation_body_plans,
    "06_paleozoic_era_overview_and_major_milestones": builder_06_paleozoic_era_overview_and_major_milestones,
    "07_mesozoic_era_age_of_reptiles_dinosaur_dominance": builder_07_mesozoic_era_age_of_reptiles_dinosaur_dominance,
    "08_cenozoic_era_age_of_mammals_and_grasslands": builder_08_cenozoic_era_age_of_mammals_and_grasslands,
    "09_transitional_fossil_archaeopteryx_reptile_bird": builder_09_transitional_fossil_archaeopteryx_reptile_bird,
    "10_coelacanth_living_fossil_lobe_finned_link": builder_10_coelacanth_living_fossil_lobe_finned_link,
    "11_fossilisation_taphonomy_anoxic_sedimentation": builder_11_fossilisation_taphonomy_anoxic_sedimentation,
    "12_fossil_types_petrification_permineralisation": builder_12_fossil_types_petrification_permineralisation,
    "13_fossil_types_mould_and_cast_mechanisms": builder_13_fossil_types_mould_and_cast_mechanisms,
    "14_fossil_types_trace_fossils_ichnology": builder_14_fossil_types_trace_fossils_ichnology,
    "15_fossil_types_amber_and_freeze_preservation": builder_15_fossil_types_amber_and_freeze_preservation,
    "16_relative_dating_law_of_superposition": builder_16_relative_dating_law_of_superposition,
    "17_relative_dating_index_fossils_biostratigraphy": builder_17_relative_dating_index_fossils_biostratigraphy,
    "18_relative_dating_igneous_cross_cutting_intrusion": builder_18_relative_dating_igneous_cross_cutting_intrusion,
    "19_radiometric_dating_half_life_exponential_decay": builder_19_radiometric_dating_half_life_exponential_decay,
    "20_radiocarbon_dating_c14_decay_calculations": builder_20_radiocarbon_dating_c14_decay_calculations,
    "21_uranium_lead_dating_deep_time_chronology": builder_21_uranium_lead_dating_deep_time_chronology,
    "22_potassium_argon_dating_volcanic_ash_layers": builder_22_potassium_argon_dating_volcanic_ash_layers,
    "23_carbon_dating_limitations_beyond_50000_years": builder_23_carbon_dating_limitations_beyond_50000_years,
    "24_sedimentary_rock_stratigraphy_correlation": builder_24_sedimentary_rock_stratigraphy_correlation,
    "25_deductive_reasoning_in_paleontology": builder_25_deductive_reasoning_in_paleontology,
}

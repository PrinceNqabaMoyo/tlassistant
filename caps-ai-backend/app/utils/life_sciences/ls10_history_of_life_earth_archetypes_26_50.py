"""Grade 10 Life Sciences Term 1: History of Life on Earth Archetypes 26 to 50.

Fully aligned with South African National Curriculum Standards:
- Grounded in curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. History of life on earth.md
- Subskills 26-32: Continental Drift, Plate Tectonics, Biogeography (Glossopteris, Mesosaurus, Lystrosaurus, Dwyka Tillite)
- Subskills 33-41: The Big Five Mass Extinctions, K-Pg Asteroid/Deccan Volcanism, Iridium Layer, 6th Anthropocene Extinction
- Subskills 42-48: South African Fossil Heritage (Cradle of Humankind, Karoo Therapsids, West Coast Fossil Park, SAHRA Legislation)
- Subskills 49-50: Capstone Geochronology Synthesis & Diagnostic Misconception Autopsy
- Zero LLM calls, 100% deterministic SymPy/Python logic.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


def _build_gondwana_svg(seed: int, highlight: str = "Glossopteris") -> str:
    """Generates an inline vector SVG representing the Gondwana supercontinent configuration with seed variation."""
    accent = ["#10B981", "#38BDF8", "#F59E0B"][seed % 3]
    return (
        f'<svg viewBox="0 0 400 240" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="200" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Southern Supercontinent: Gondwanaland (~200 Ma)</text>'
        f'<path d="M 120 70 Q 150 50, 180 70 Q 210 110, 190 160 Q 150 180, 120 140 Z" fill="#334155" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="155" y="120" fill="#F8FAFC" font-size="11" font-weight="bold" text-anchor="middle">Africa</text>'
        f'<path d="M 60 80 Q 90 70, 110 90 Q 110 150, 80 180 Q 50 160, 60 110 Z" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="80" y="130" fill="#F8FAFC" font-size="10" text-anchor="middle">S. America</text>'
        f'<path d="M 210 100 Q 240 90, 260 120 Q 240 140, 215 130 Z" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="235" y="115" fill="#F8FAFC" font-size="9" text-anchor="middle">India</text>'
        f'<path d="M 160 185 Q 220 180, 260 205 Q 210 230, 150 215 Z" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="210" y="205" fill="#F8FAFC" font-size="10" text-anchor="middle">Antarctica</text>'
        f'<path d="M 270 140 Q 320 130, 330 170 Q 290 190, 270 160 Z" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="295" y="160" fill="#F8FAFC" font-size="9" text-anchor="middle">Australia</text>'
        f'<path d="M 75 140 Q 140 155, 230 170" fill="none" stroke="{accent}" stroke-width="4" stroke-dasharray="4,3"/>'
        f'<text x="200" y="234" fill="{accent}" font-size="10" text-anchor="middle">Continuous Distribution Zone: {highlight} (Map #{seed % 500})</text>'
        f'</svg>'
    )


def _build_extinction_svg(seed: int, highlight_extinction: str = "Permian-Triassic") -> str:
    """Generates an inline vector SVG timeline graph showing the Big Five mass extinctions with seed variation."""
    trace_color = ["#F59E0B", "#38BDF8", "#EC4899"][seed % 3]
    return (
        f'<svg viewBox="0 0 420 220" width="100%" height="200" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="210" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Phanerozoic Marine Biodiversity &amp; Mass Extinctions #{seed % 1000}</text>'
        f'<line x1="45" y1="180" x2="390" y2="180" stroke="#64748B" stroke-width="1.5"/>'
        f'<line x1="45" y1="35" x2="45" y2="180" stroke="#64748B" stroke-width="1.5"/>'
        f'<path d="M 50 160 L 90 90 L 115 135 L 150 85 L 180 140 L 210 70 L 235 170 L 280 90 L 305 130 L 350 50 L 365 110 L 385 45" fill="none" stroke="{trace_color}" stroke-width="2.5"/>'
        f'<circle cx="115" cy="135" r="4" fill="#EF4444"/>'
        f'<circle cx="180" cy="140" r="4" fill="#EF4444"/>'
        f'<circle cx="235" cy="170" r="5" fill="#DC2626"/>'
        f'<circle cx="305" cy="130" r="4" fill="#EF4444"/>'
        f'<circle cx="365" cy="110" r="4" fill="#EF4444"/>'
        f'<text x="115" y="152" fill="#CBD5E1" font-size="8" text-anchor="middle">1. Ordovician</text>'
        f'<text x="180" y="158" fill="#CBD5E1" font-size="8" text-anchor="middle">2. Devonian</text>'
        f'<text x="235" y="195" fill="#EF4444" font-size="9" font-weight="bold" text-anchor="middle">3. P-Tr (96%)</text>'
        f'<text x="305" y="148" fill="#CBD5E1" font-size="8" text-anchor="middle">4. Triassic</text>'
        f'<text x="365" y="128" fill="#CBD5E1" font-size="8" text-anchor="middle">5. K-Pg</text>'
        f'<text x="40" y="45" fill="#94A3B8" font-size="9" text-anchor="end">High</text>'
        f'<text x="40" y="175" fill="#94A3B8" font-size="9" text-anchor="end">Low</text>'
        f'</svg>'
    )


# ============================================================================
# SUBSKILLS 26 TO 32: CONTINENTAL DRIFT, PLATE TECTONICS, BIOGEOGRAPHY
# ============================================================================

def builder_26_continental_drift_hypothesis_alfred_wegener(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In 1912, German meteorologist and geophysicist **Alfred Wegener** formulated the hypothesis of "
        "**Continental Drift**. What was the fundamental premise of Wegener's hypothesis regarding Earth's landmasses?"
    )
    correct = "All modern continents were once joined together into a single primordial supercontinent named Pangea, which subsequently broke apart and drifted across Earth's surface"
    distractors = [
        "The continents have remained fixed in their exact current geographic positions since Earth's formation",
        "The continents are hollow hollowed-out pumice structures floating over oceanic boiling oil",
        "The continents periodically submerge completely under water every 10 000 years and reform elsewhere",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_26",
        "archetype": "26_continental_drift_hypothesis_alfred_wegener",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "26_continental_drift_hypothesis_alfred_wegener",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["wegener_hypothesis_misunderstanding", "continental_fixity_myth"],
        "hints": [
            "Wegener noticed the coastline fit between South America and Africa.",
            "He proposed that a giant supercontinent (Pangea) fragmented over deep time.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: State Wegener's Continental Drift hypothesis.\nStep 2: Note the concept of Pangea breaking up into modern continents.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: Name Alfred Wegener and the Pangea supercontinent.",
            "Step 2: Describe continental fragmentation and migration.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_27_plate_tectonics_lithosphere_convection_currents(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Although Wegener could not initially identify the driving mechanism for continental movement, modern "
        "**Plate Tectonics** theory provides the physical explanation. What forces drive the motion of tectonic plates?"
    )
    correct = "Thermal convection currents circulating in the semi-fluid mantle (asthenosphere), dragging the rigid lithospheric plates above them via seafloor spreading and subduction"
    distractors = [
        "Gravitational pull from the moon dragging oceanic waters across mountain tops",
        "Centrifugal winds blowing constantly against the eastern borders of continents",
        "Solar flares heating the earth's surface until continents slide down gravity slopes",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_27",
        "archetype": "27_plate_tectonics_lithosphere_convection_currents",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "27_plate_tectonics_lithosphere_convection_currents",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["plate_tectonics_mechanism_error", "mantle_convection_misunderstanding"],
        "hints": [
            "Earth's interior heat generates slow convection cells in the mantle.",
            "These thermal currents carry the brittle crustal plates of the lithosphere.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify mantle convection as the physical motor of plate tectonics.\nStep 2: Relate convection currents to lithospheric plate displacement.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the driving motor of plate tectonics.",
            "Step 2: Identify thermal convection in the asthenosphere.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_28_biogeographic_fossil_evidence_glossopteris(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    gondwana_svg = _build_gondwana_svg(seed, "Glossopteris Flora")
    prompt = (
        "Fossils of the extinct Permian seed-fern **Glossopteris** are found across South Africa, South America, "
        "India, Australia, and Antarctica. Why does this specific biogeographic fossil distribution provide compelling evidence for continental drift?"
    )
    correct = "Because Glossopteris produced large, heavy seeds that could not be dispersed by wind or survive immersion in saltwater oceans, proving these landmasses were once directly connected in Gondwana"
    distractors = [
        "Because Glossopteris was a marine kelp that floated across thousands of kilometers of deep oceans",
        "Because early humans planted Glossopteris trees along modern trade routes 2 000 years ago",
        "Because birds carried the seeds across the modern Atlantic Ocean during seasonal migrations",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": gondwana_svg,
        "title": "Gondwana Supercontinent Map",
        "seed": seed,
    }
    return {
        "id": f"ls10_hist_{seed}_28",
        "archetype": "28_biogeographic_fossil_evidence_glossopteris",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "28_biogeographic_fossil_evidence_glossopteris",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["glossopteris_seed_dispersal_error", "biogeographic_continental_drift_misunderstanding"],
        "hints": [
            "Glossopteris had heavy seeds that could not fly or float across wide oceans.",
            "Finding identical fossils across five separated continents proves they were contiguous in Gondwanaland.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Analyze seed dispersal constraints of Glossopteris.\nStep 2: Heavy seeds preclude trans-oceanic drift; implies terrestrial contiguity of Gondwana.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify Glossopteris distribution across southern continents.",
            "Step 2: Explain why ocean crossing is biologically impossible without contiguous land.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_29_biogeographic_fossil_evidence_mesosaurus(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The small aquatic reptile **Mesosaurus** is found in Early Permian shale beds exclusively in the "
        "Karoo basin of South Africa and the Paraná basin of eastern Brazil. Why does Mesosaurus provide conclusive proof that Africa and South America were once joined?"
    )
    correct = "Mesosaurus was a freshwater and coastal estuarine reptile that lacked physiological salt-excreting adaptations to cross thousands of kilometers of open saline Atlantic Ocean"
    distractors = [
        "Mesosaurus was a terrestrial bird that nested exclusively on ice glaciers",
        "Mesosaurus was an airborne flying reptile that migrated between continents daily",
        "Mesosaurus fossils are made of pure gold that only forms under modern ocean floors",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_29",
        "archetype": "29_biogeographic_fossil_evidence_mesosaurus",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "29_biogeographic_fossil_evidence_mesosaurus",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["mesosaurus_freshwater_habitat_error", "transoceanic_swimming_fallacy"],
        "hints": [
            "Mesosaurus was a small freshwater reptile, not an open-ocean pelagic swimmer.",
            "It could not have survived swimming across the saline Atlantic Ocean.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Mesosaurus as a freshwater reptile.\nStep 2: Precludes Atlantic crossing; requires joined freshwater lakes across Africa and South America.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State Mesosaurus habitat (freshwater/estuarine).",
            "Step 2: Deduce that Africa and South America shared contiguous basins.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_30_biogeographic_fossil_evidence_lystrosaurus(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Skeletal fossils of the Early Triassic mammal-like reptile **Lystrosaurus** have been unearthed in "
        "the Karoo of South Africa, India, China, and the Transantarctic Mountains of Antarctica. Why was the discovery of Lystrosaurus in Antarctica a landmark triumph for continental drift?"
    )
    correct = "Because Lystrosaurus was a heavily built, terrestrial herbivore incapable of swimming; its presence in frozen Antarctica proves Antarctica was once connected to Africa and enjoyed a warm, hospitable climate"
    distractors = [
        "Because Lystrosaurus had thick fur that allowed it to swim through freezing Antarctic blizzards",
        "Because it proved that dinosaurs originated in space and crash-landed at the South Pole",
        "Because Lystrosaurus could hibernate for 200 million years inside floating icebergs",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_30",
        "archetype": "30_biogeographic_fossil_evidence_lystrosaurus",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "30_biogeographic_fossil_evidence_lystrosaurus",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["lystrosaurus_antarctic_discovery_error", "terrestrial_fossil_contiguity_confusion"],
        "hints": [
            "Lystrosaurus was a strictly land-dwelling animal, incapable of long-distance swimming.",
            "Finding it in Antarctica proved that Antarctica was once physically joined to Africa and India in a warmer climatic zone.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Lystrosaurus as a terrestrial dicynodont.\nStep 2: Finding it in Antarctica confirms Gondwanan continental continuity.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Recognize Lystrosaurus as a terrestrial herbivore.",
            "Step 2: Relate Antarctic fossils to Gondwana paleogeography.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_31_glacial_sediment_striation_gondwana_evidence(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In South Africa, the **Dwyka Group** contains extensive glacial tillite deposits and bedrock marked by "
        "deep glacial striations (scratches). When geologists align these striations across South America, Africa, India, and Australia, what does the pattern demonstrate?"
    )
    correct = "The striations radiate outward from a single unified polar ice cap center, matching perfectly only when the southern continents are reassembled into Gondwana"
    distractors = [
        "The scratches were carved by ancient hominins digging for coal with bronze axes",
        "The marks were formed by meteorites skipping across the Sahara desert",
        "The striations prove that the equator was once located at the North Pole",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_31",
        "archetype": "31_glacial_sediment_striation_gondwana_evidence",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "31_glacial_sediment_striation_gondwana_evidence",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["glacial_striation_gondwana_error", "dwyka_tillite_origin_confusion"],
        "hints": [
            "Glaciers carve parallel grooves (striations) in bedrock as they advance.",
            "When continents are joined into Gondwana, the scratches form a coherent radiating pattern from a central South Pole glacier.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Recall Dwyka glacial tillite in South Africa.\nStep 2: Reassembling Gondwana aligns glacial flow directions radially from a single ice sheet.\nStep 3: Confirm correct response.",
        "solution_steps": [
            "Step 1: Identify glacial striations and tillite.",
            "Step 2: Relate radial flow lines to a single unified Gondwanan ice cap.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_32_pangea_breakup_three_phase_chronology(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "During the fragmentation of the supercontinent **Pangea**, what was the initial major rifting event "
        "that occurred approximately 175 to 180 million years ago during the Jurassic period?"
    )
    correct = "Pangea split into two giant supercontinents: Laurasia in the northern hemisphere and Gondwanaland in the southern hemisphere, separated by the Tethys Sea"
    distractors = [
        "Africa immediately collided with Antarctica to form the Himalayas",
        "All continents fragmented into 50 tiny islands that drifted to the South Pole",
        "South America joined with Australia while Europe sank below the mantle",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_32",
        "archetype": "32_pangea_breakup_three_phase_chronology",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "32_pangea_breakup_three_phase_chronology",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["pangea_breakup_sequence_error", "laurasia_gondwana_split_confusion"],
        "hints": [
            "The first phase of Pangea's breakup divided it into a northern and a southern landmass.",
            "Northern landmass = Laurasia; Southern landmass = Gondwanaland (or Gondwana).",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify Phase 1 of Pangea breakup (~175 Ma).\nStep 2: Division into Laurasia (north) and Gondwana (south).\nStep 3: Confirm correct statement.",
        "solution_steps": [
            "Step 1: Name the initial rifting of Pangea.",
            "Step 2: Identify Laurasia and Gondwana.",
            f"Step 3: Confirm {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 33 TO 41: THE BIG FIVE MASS EXTINCTIONS & ANTHROPOCENE
# ============================================================================

def builder_33_mass_extinction_definition_and_ecological_impact(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    ext_svg = _build_extinction_svg(seed)
    prompt = (
        "In macroevolutionary biology, what defines a **mass extinction event**, and what crucial evolutionary "
        "opportunity does it create for surviving taxonomic groups?"
    )
    correct = "A catastrophic, geologically rapid collapse where over 50% to 75% of existing species are eliminated globally, followed by explosive adaptive radiation as survivors diversify into newly vacated ecological niches"
    distractors = [
        "A slow process where only one single bird species goes extinct per century with zero ecological change",
        "A seasonal event where trees lose their leaves every winter across the temperate zones",
        "A permanent end to all evolution where no new species can ever arise again",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": ext_svg,
        "title": "Mass Extinction Graph",
        "seed": seed,
    }
    return {
        "id": f"ls10_hist_{seed}_33",
        "archetype": "33_mass_extinction_definition_and_ecological_impact",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "33_mass_extinction_definition_and_ecological_impact",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["mass_extinction_definition_error", "adaptive_radiation_connection_misunderstanding"],
        "hints": [
            "Mass extinctions eliminate large percentages of global biodiversity across multiple ecosystems.",
            "Surviving lineages experience rapid adaptive radiation into unoccupied ecological niches (e.g. mammals after dinosaurs).",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Define mass extinction (>50-75% species loss in brief geological interval).\nStep 2: Relate vacant niches to subsequent adaptive radiation.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State criteria of a mass extinction event.",
            "Step 2: Connect niche vacancy to adaptive radiation.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_34_big_five_ordovician_silurian_glaciation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The **Ordovician-Silurian extinction** (approximately 440 to 450 million years ago) was the first of the "
        "'Big Five' mass extinctions. What paleoclimatic event triggered this massive marine collapse that eliminated over 50% of animal genera?"
    )
    correct = "Intense global glaciation as Gondwana drifted over the South Pole, causing plunging global temperatures and massive sea level drops that drained shallow epicontinental seas"
    distractors = [
        "A massive meteorite impact in the center of South Africa that burned all terrestrial forests",
        "The sudden appearance of carnivorous mammals that consumed all trilobites",
        "Intense volcanic acid rain that completely neutralized the salinity of global oceans",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_34",
        "archetype": "34_big_five_ordovician_silurian_glaciation",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "34_big_five_ordovician_silurian_glaciation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["ordovician_extinction_trigger_error", "glaciation_sea_level_drop_confusion"],
        "hints": [
            "Life was predominantly marine during the Ordovician.",
            "Gondwana drifted over the South Pole, locking water into ice sheets and destroying shallow shelf habitats.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Ordovician-Silurian extinction (~445 Ma).\nStep 2: Primary trigger: Gondwanan glaciation, global cooling, and regression of shallow seas.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Name the first of the Big Five extinctions.",
            "Step 2: Relate polar glaciation to marine habitat loss.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_35_big_five_late_devonian_ocean_anoxia(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The **Late Devonian mass extinction** (approximately 375 to 360 million years ago) spanned a protracted "
        "series of extinction pulses that severely impacted marine reef ecosystems. What environmental condition in ancient seas was the primary driver of this crisis?"
    )
    correct = "Widespread marine anoxia (severe oxygen depletion in oceans) and global cooling, causing the catastrophic collapse of coral-stromatoporoid barrier reef systems"
    distractors = [
        "A sudden spike in atmospheric oxygen that caused all fish to spontaneously ignite",
        "The rapid evolution of flowering angiosperms that poisoned all freshwater rivers",
        "A giant lunar collision that stripped the Earth of its entire atmosphere",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_35",
        "archetype": "35_big_five_late_devonian_ocean_anoxia",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "35_big_five_late_devonian_ocean_anoxia",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["devonian_anoxia_error", "reef_system_collapse_confusion"],
        "hints": [
            "The Late Devonian extinction disproportionately devastated tropical shallow-water marine life.",
            "Eutrophication from early land plant soils and oceanic stagnation caused severe widespread anoxia.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Recall Late Devonian extinction (~375 Ma).\nStep 2: Note marine anoxia and collapse of stromatoporoid/coral reefs.\nStep 3: Confirm correct answer.",
        "solution_steps": [
            "Step 1: Identify Devonian extinction characteristics.",
            "Step 2: Connect oceanic oxygen starvation (anoxia) to marine reef loss.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_36_big_five_permian_triassic_the_great_dying(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The **Permian-Triassic extinction** (~252 million years ago), nicknamed **'The Great Dying'**, was the single "
        "most catastrophic extinction event in Earth's history. What proportion of species vanished, and what was the leading primary geological cause?"
    )
    correct = "Approximately 96% of marine species and 70% of terrestrial vertebrate species perished, triggered by massive flood basalt eruptions in the Siberian Traps releasing immense quantities of greenhouse gases and sulfur"
    distractors = [
        "Exactly 10% of species vanished, caused by a localized sandstorm in northern Africa",
        "All terrestrial plant species vanished while all animal species survived completely unaffected",
        "Half of the ocean evaporated due to a nearby supernova explosion",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_36",
        "archetype": "36_big_five_permian_triassic_the_great_dying",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "36_big_five_permian_triassic_the_great_dying",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["permian_severity_underestimation", "siberian_traps_mechanism_error"],
        "hints": [
            "The Permian-Triassic event was the largest extinction ever: ~96% of marine species died.",
            "Massive volcanic flood basalts in Siberia erupted millions of cubic kilometers of lava and toxic gases.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify 'The Great Dying' at 252 Ma.\nStep 2: Quantify: ~96% marine and 70% terrestrial loss.\nStep 3: Link to Siberian Traps volcanism, runaway warming, and ocean acidification.\nStep 4: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the unparalleled magnitude of the Permian-Triassic extinction.",
            "Step 2: Identify the Siberian Traps volcanic trigger.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_37_big_five_triassic_jurassic_central_atlantic_magma(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "At the close of the Triassic period (~201 million years ago), the **Triassic-Jurassic mass extinction** "
        "eliminated most large non-dinosaur archosaurs and primitive therapsids. What ecological consequence did this event have for the surviving dinosaurs?"
    )
    correct = "It eliminated their major terrestrial reptilian competitors, clearing ecological space and allowing dinosaurs to ascend to global dominance throughout the Jurassic"
    distractors = [
        "It caused dinosaurs to shrink into microscopic insects living in tree bark",
        "It wiped out all dinosaurs immediately, leaving mammals as the sole vertebrates",
        "It forced all dinosaurs into the ocean where they evolved into whale-like creatures",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_37",
        "archetype": "37_big_five_triassic_jurassic_central_atlantic_magma",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "37_big_five_triassic_jurassic_central_atlantic_magma",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["triassic_jurassic_consequence_error", "dinosaur_ascendancy_misunderstanding"],
        "hints": [
            "Before the end-Triassic, dinosaurs competed with large pseudosuchians and therapsids.",
            "The extinction wiped out their competitors, paving the way for the dinosaur radiation of the Jurassic.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify end-Triassic extinction (~201 Ma).\nStep 2: Note elimination of pseudosuchian competitors.\nStep 3: Confirm dinosaur ecological release: {correct}.",
        "solution_steps": [
            "Step 1: Relate the end-Triassic extinction to competitor removal.",
            "Step 2: Explain subsequent dinosaur evolutionary radiation.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_38_big_five_cretaceous_paleogene_k_pg_asteroid(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Approximately 66 million years ago, the **Cretaceous-Paleogene (K-Pg) mass extinction** terminated the reign "
        "of the non-avian dinosaurs. According to the Alvarez asteroid impact hypothesis, what catastrophic environmental consequences followed the bolide impact at Chicxulub?"
    )
    correct = "Global wildfire soot and pulverized rock dust blocked solar radiation, creating prolonged darkness and 'impact winter' that collapsed photosynthetic food webs on land and in oceans"
    distractors = [
        "A sudden 500-degree spike in air temperature that melted the entire crust into liquid glass",
        "The complete draining of all freshwater rivers into deep underground caverns",
        "A massive invasion of poisonous alien fungi from outer space that ate dinosaur scales",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_38",
        "archetype": "38_big_five_cretaceous_paleogene_k_pg_asteroid",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "38_big_five_cretaceous_paleogene_k_pg_asteroid",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["k_pg_asteroid_mechanism_error", "impact_winter_collapse_confusion"],
        "hints": [
            "A ~10 km asteroid struck the Yucatán Peninsula (Chicxulub).",
            "The collision injected vast clouds of dust and sulfur into the stratosphere, shutting down photosynthesis and plunging Earth into an impact winter.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify K-Pg bolide impact at Chicxulub (~66 Ma).\nStep 2: Describe aerosol blockage of sunlight, impact winter, and photosynthetic food chain collapse.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the Chicxulub impact event.",
            "Step 2: Explain impact winter and collapse of primary productivity.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_39_k_pg_deccan_traps_flood_volcanism_theory(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In addition to the Chicxulub impact, many geoscientists emphasize the role of the **Deccan Traps** "
        "in India during the end-Cretaceous crisis. What was the contribution of this massive flood basalt volcanism?"
    )
    correct = "Episodic eruption of over 1 million cubic kilometers of basaltic lava released huge volumes of carbon dioxide and sulfur dioxide, destabilizing the global climate and stressing ecosystems prior to the bolide impact"
    distractors = [
        "The volcanoes generated giant magnetic waves that reversed Earth's gravity for 100 years",
        "The lava covered all of South America and Australia with a 50 km thick blanket of solid gold",
        "The volcanic smoke selectively poisoned only male dinosaurs while sparing females",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_39",
        "archetype": "39_k_pg_deccan_traps_flood_volcanism_theory",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "39_k_pg_deccan_traps_flood_volcanism_theory",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["deccan_traps_contribution_error", "multiple_cause_extinction_misunderstanding"],
        "hints": [
            "The Deccan Traps in western India erupted over hundreds of thousands of years across the K-Pg boundary.",
            "Massive outgassing of CO2 and SO2 caused climate oscillations and ocean acidification.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify Deccan Traps volcanism in India.\nStep 2: Trace greenhouse and sulfur emissions to ecological pre-stress.\nStep 3: Confirm correct statement.",
        "solution_steps": [
            "Step 1: Recall Deccan Traps volcanic activity.",
            "Step 2: Relate volcanic degassing to climatic disruption.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_40_iridium_anomaly_evidence_k_pg_boundary(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "What geochemical evidence discovered by Walter and Luis Alvarez in rock layers worldwide at the "
        "exact 66-million-year-old **K-Pg boundary** provided decisive proof of an extraterrestrial asteroid impact?"
    )
    correct = "A distinct thin global clay layer enriched with anomalous concentrations of the heavy element Iridium (rare in Earth's crust but abundant in asteroids) along with shocked quartz and microtektites"
    distractors = [
        "A thick layer of plastic bottles and synthetic rubber tires dated to 66 million years ago",
        "A global stratum containing pure liquid mercury that crystallized into thermometer tubes",
        "A layer of fossilized modern human footprint tracks traversing the dinosaur bones",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_40",
        "archetype": "40_iridium_anomaly_evidence_k_pg_boundary",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "40_iridium_anomaly_evidence_k_pg_boundary",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["iridium_anomaly_error", "extraterrestrial_marker_confusion"],
        "hints": [
            "Iridium is normally locked away deep in Earth's metallic core, making it very scarce in crustal rocks.",
            "Asteroids and meteorites are rich in iridium, leaving a global spike in boundary sediments.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: State the Alvarez Iridium anomaly.\nStep 2: High iridium concentration in K-Pg clay layer indicates extraterrestrial asteroid source.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify Iridium as an asteroid marker.",
            "Step 2: Explain its anomalous presence at the K-Pg boundary.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_41_ongoing_sixth_anthropocene_mass_extinction(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Many conservation biologists state that Earth is currently experiencing an **ongoing 'Sixth Mass Extinction'** "
        "(the Holocene/Anthropocene extinction). How does this modern extinction crisis fundamentally differ from all previous five mass extinctions?"
    )
    correct = "It is driven primarily by the anthropogenic activities of a single species (Homo sapiens)—through habitat destruction, overexploitation, pollution, climate change, and invasive species—rather than natural geological catastrophes"
    distractors = [
        "It is caused by the moon drifting 100 000 km closer to the Earth's oceans",
        "It affects only microscopic bacteria while leaving all wild vertebrate populations completely unaffected",
        "It is occurring at a rate 1 000 times slower than normal natural background extinction rates",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_41",
        "archetype": "41_ongoing_sixth_anthropocene_mass_extinction",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "41_ongoing_sixth_anthropocene_mass_extinction",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["sixth_extinction_anthropogenic_error", "extinction_rate_comparison_misunderstanding"],
        "hints": [
            "Previous extinctions were triggered by asteroid impacts, volcanism, or natural ice ages.",
            "The current crisis is caused by human activity (habitat destruction, poaching, pollution, global warming).",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Define the Sixth Mass Extinction.\nStep 2: Contrast anthropogenic causes against natural abiotic drivers of the Big Five.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify the Holocene/Anthropocene extinction crisis.",
            "Step 2: Contrast human agency against prehistoric geological triggers.",
            f"Step 3: Confirm {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 42 TO 48: SOUTH AFRICAN FOSSIL HERITAGE & TOURISM
# ============================================================================

def builder_42_cradle_of_humankind_sterkfontein_swartkrans(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    fossil_find = r.choice([
        ("Mrs Ples (Sts 5)", "an exceptionally well-preserved adult skull of Australopithecus africanus discovered by Robert Broom in 1947"),
        ("Little Foot (StW 573)", "a virtually complete, 3,67-million-year-old fossilized skeleton of Australopithecus discovered by Ron Clarke"),
    ])
    prompt = (
        f"The **Cradle of Humankind** World Heritage Site (encompassing Sterkfontein, Swartkrans, and Kromdraai in Gauteng) "
        f"is internationally acclaimed for hominin discoveries such as **{fossil_find[0]}**. What is the scientific significance of {fossil_find[0]}?"
    )
    correct = f"It represents {fossil_find[1]}, providing critical evidence of early hominin bipedalism and brain evolution in Africa"
    distractors = [
        "It proves that modern humans lived alongside living Tyrannosaurus rex in Gauteng caves",
        "It is the fossilized skeleton of a giant marine mammal that lived in freshwater rivers",
        "It is a modern iron statue carved by Victorian explorers during the gold rush",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_42",
        "archetype": "42_cradle_of_humankind_sterkfontein_swartkrans",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "42_cradle_of_humankind_sterkfontein_swartkrans",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cradle_of_humankind_fossil_error", "mrs_ples_little_foot_confusion"],
        "hints": [
            f"Sterkfontein Caves yielded {fossil_find[0]}.",
            "These Australopithecus fossils confirmed Africa as the evolutionary cradle of early hominins.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify {fossil_find[0]} from Sterkfontein Caves.\nStep 2: Note its classification as Australopithecus and proof of early bipedalism.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the location and importance of the Cradle of Humankind.",
            f"Step 2: Relate {fossil_find[0]} to hominin evolutionary history.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_43_australopithecus_sediba_and_homo_naledi(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    discovery = r.choice([
        ("Australopithecus sediba (discovered at Malapa in 2008 by Lee Berger)", "a mosaic of primitive australopithecine body proportions and derived human-like hand and pelvic features adapted for tool handling"),
        ("Homo naledi (discovered in the Rising Star Cave system in 2013)", "a primitive small-brained hominin species exhibiting human-like curved fingers, modern foot anatomy, and intentional chamber deposition"),
    ])
    prompt = (
        f"In recent South African paleoanthropological history, the discovery of **{discovery[0]}** in the Cradle of Humankind "
        f"captivated scientists worldwide. What unique anatomical mosaic does this hominin species exhibit?"
    )
    correct = f"It exhibits {discovery[1]}, offering profound insights into the morphological transition toward the genus Homo"
    distractors = [
        "It possesses large wings for gliding and a long prehensile reptilian tail",
        "It had an enormous cranial vault volume four times larger than any modern living human today",
        "It had four legs with hooves and lacked any vertebral column",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_43",
        "archetype": "43_australopithecus_sediba_and_homo_naledi",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "43_australopithecus_sediba_and_homo_naledi",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["sediba_naledi_anatomical_error", "mosaic_evolution_concept_confusion"],
        "hints": [
            f"Consider {discovery[0]}.",
            "Mosaic evolution means different anatomical traits evolve at different rates in the same organism.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify {discovery[0]}.\nStep 2: Recognize mosaic traits ({discovery[1]}).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the significance of recent Cradle of Humankind discoveries.",
            "Step 2: Explain mosaic evolution in early hominins.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_44_karoo_supergroup_therapsid_transitional_succession(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The **Karoo Supergroup** in South Africa contains the richest and most complete geological record in the world "
        "documenting the evolutionary transition from reptiles to mammals. What morphological changes in the fossil therapsids (such as Thrinaxodon and Lystrosaurus) document this transition?"
    )
    correct = "Evolution of differentiated teeth (incisors, canines, molars), development of a secondary bony palate enabling breathing while chewing, and repositioning of limbs beneath the body"
    distractors = [
        "Loss of all limbs and transformation into gigantic marine jellyfish",
        "Conversion of bony vertebrae into hollow chitinous tubes like terrestrial insects",
        "Replacement of the skull with a soft photosynthetic sponge mantle",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_44",
        "archetype": "44_karoo_supergroup_therapsid_transitional_succession",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "44_karoo_supergroup_therapsid_transitional_succession",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["karoo_therapsid_transition_error", "mammalian_trait_evolution_confusion"],
        "hints": [
            "Karoo therapsids are mammal-like reptiles.",
            "They show clear evolutionary steps toward mammals: specialized heterodont teeth, secondary palate, and upright limb posture.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Karoo therapsids as the transitional lineage to mammals.\nStep 2: Key traits: differentiated heterodont teeth, secondary palate, upright stance.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Recall the importance of the Karoo Supergroup fossil record.",
            "Step 2: Trace mammalian anatomical innovations in therapsids.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_45_west_coast_fossil_park_langebaanweg(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The **West Coast Fossil Park** near Langebaanweg in the Western Cape preserves an extraordinary 5-million-year-old "
        "Pliocene fossil assemblage. What extinct fauna documented at this site indicate that the Western Cape climate was once sub-tropical and heavily wooded rather than Mediterranean fynbos?"
    )
    correct = "Fossils of short-necked giraffes (Sivatherium), four-tusked gomphothere elephants, African bears (Agriotherium), and sabre-toothed felids"
    distractors = [
        "Fossils of Arctic polar bears, emperor penguins, and walruses living in snow dunes",
        "Fossils of giant trilobites, ammonites, and primitive jawless sea lampreys",
        "Fossils of domesticated cattle, sheep, and modern agricultural wheat fields",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_45",
        "archetype": "45_west_coast_fossil_park_langebaanweg",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "45_west_coast_fossil_park_langebaanweg",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["west_coast_fossil_park_fauna_error", "pliocene_climate_reconstruction_confusion"],
        "hints": [
            "Langebaanweg was a river delta 5 million years ago.",
            "It holds remarkable extinct megafauna: short-necked giraffes (Sivatherium), sabre-tooth cats, and bears.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify the Pliocene fauna of West Coast Fossil Park (Langebaanweg).\nStep 2: Note presence of Sivatherium, Agriotherium, and sabre-toothed cats reflecting wooded subtropical conditions.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Locate West Coast Fossil Park.",
            "Step 2: Connect extinct fauna to ancient subtropical paleoenvironment.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_46_klasies_river_caves_anatomically_modern_humans(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The **Klasies River Caves** situated along the Tsitsikamma coast in the Eastern Cape contain Middle Stone Age "
        "deposits dating to approximately 120 000 to 75 000 years ago. What vital evidence for human cultural and behavioral modernity is documented here?"
    )
    correct = "Fossil remains of early anatomically modern Homo sapiens, intentional shellfish gathering and marine food exploitation, controlled fire hearths, and delicate stone bladelet technology"
    distractors = [
        "Evidence that hominins rode on the backs of extinct pterosaurs to hunt fish",
        "Fossilized steam locomotives and coal-fired electric power generators",
        "Hieroglyphic writing carved onto mammoth tusks describing space travel",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_46",
        "archetype": "46_klasies_river_caves_anatomically_modern_humans",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "46_klasies_river_caves_anatomically_modern_humans",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["klasies_river_significance_error", "behavioral_modernity_evidence_confusion"],
        "hints": [
            "Klasies River Caves provide evidence of early Homo sapiens living along South Africa's southern coast.",
            "They show modern foraging behavior (shellfish harvesting) and advanced stone toolcraft.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Klasies River Caves Middle Stone Age site.\nStep 2: Recognize evidence of anatomically modern humans exploiting coastal resources with fire and blades.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the importance of Klasies River Caves.",
            "Step 2: Relate marine shellfish exploitation and hearths to human behavioral evolution.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_47_fossil_tourism_economic_empowerment_maropeng(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "How does **fossil tourism (paleotourism)**—centered around national heritage sites like the Maropeng Visitor "
        "Centre and Karoo National Park—provide sustainable socio-economic development to local South African communities?"
    )
    correct = "By creating sustainable employment in eco-tourism, hospitality, interpretive museum guiding, transport, and artisanal curio enterprises, while funding ongoing scientific conservation"
    distractors = [
        "By allowing tourists to legally dig up and sell rare dinosaur fossils to foreign private collectors",
        "By converting all ancient fossil caves into commercial coal mines and fracking operations",
        "By replacing all local agriculture with nuclear missile testing ranges",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_47",
        "archetype": "47_fossil_tourism_economic_empowerment_maropeng",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "47_fossil_tourism_economic_empowerment_maropeng",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["fossil_tourism_socioeconomic_error", "paleotourism_benefits_confusion"],
        "hints": [
            "Fossil tourism connects local communities with heritage resources.",
            "It generates jobs in guiding, accommodation, and crafts while raising public awareness for conservation.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Evaluate the socio-economic impacts of paleotourism.\nStep 2: Emphasize job creation (guiding, hospitality) and heritage preservation.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify fossil tourism at Maropeng and Karoo sites.",
            "Step 2: Explain local economic empowerment and conservation funding.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_48_south_african_heritage_protection_legislation_sahra(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Under the **National Heritage Resources Act (Act No. 25 of 1999)** and regulations enforced by the "
        "South African Heritage Resources Agency (SAHRA), what legal protection is accorded to all paleontological fossils found within South Africa?"
    )
    correct = "All fossils are state-protected national heritage assets; it is strictly illegal to collect, excavate, damage, trade, or export any fossil without an official permit from SAHRA"
    distractors = [
        "Fossils belong entirely to the landowner who may crush or sell them for gravel without restriction",
        "Anyone who finds a fossil on public land is legally required to throw it back into the sea",
        "Fossils can be freely exported and sold on international online auctions without government oversight",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_48",
        "archetype": "48_south_african_heritage_protection_legislation_sahra",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "48_south_african_heritage_protection_legislation_sahra",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["sahra_legislation_error", "fossil_ownership_misconception"],
        "hints": [
            "In South Africa, fossils are classified as national heritage resources.",
            "Unauthorized excavation, collection, or export of fossils is a criminal offense under the National Heritage Resources Act.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Review SAHRA legislation.\nStep 2: Fossils are protected national assets requiring official permits for excavation or export.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the National Heritage Resources Act regarding fossils.",
            "Step 2: Explain permit requirements and prohibition of illegal trade.",
            f"Step 3: Confirm {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 49 TO 50: CAPSTONE SYNTHESIS & DIAGNOSTIC AUTOPSY
# ============================================================================

def builder_49_capstone_history_of_life_geological_synthesis(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    ext_svg = _build_extinction_svg(seed)
    prompt = (
        "A multi-disciplinary geological expedition in the southern hemisphere correlates an outcrop containing "
        "a deep coal bed with **Glossopteris**, followed immediately by an ash layer dated via Uranium-Lead to **252 million years**, "
        "and an abrupt loss of 95% of fossil taxa. What comprehensive paleogeographic and evolutionary narrative does this rock sequence document?"
    )
    correct = "The late Paleozoic Gondwana swamp ecosystem abruptly terminated by the catastrophic Permian-Triassic mass extinction (The Great Dying), clearing ecological space for early Mesozoic archosaurs and therapsids"
    distractors = [
        "The extinction of non-avian dinosaurs by the Chicxulub asteroid impact at the close of the Cretaceous",
        "The sudden evolution of modern hominins during an Arctic ice age event 50 000 years ago",
        "The colonization of land by photosynthetic cyanobacteria during the early Archean eon",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": ext_svg,
        "title": "Mass Extinction Graph",
        "seed": seed,
    }
    return {
        "id": f"ls10_hist_{seed}_49",
        "archetype": "49_capstone_history_of_life_geological_synthesis",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "49_capstone_history_of_life_geological_synthesis",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["capstone_geochronology_synthesis_error", "permian_triassic_boundary_confusion"],
        "hints": [
            "Glossopteris + 252 Ma date + 95% species loss points directly to the Permian-Triassic boundary.",
            "This marks the end of the Paleozoic Era and the onset of the Mesozoic Era.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 3,
        "worked_solution": f"Step 1: Integrate date (252 Ma) and index fossil (Glossopteris).\nStep 2: Identify Permian-Triassic mass extinction boundary.\nStep 3: Connect to Mesozoic faunal succession.\nStep 4: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Synthesize radiometric age (252 Ma) with fossil record (Glossopteris).",
            "Step 2: Identify 'The Great Dying' at the Permian-Triassic boundary.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_50_diagnostic_autopsy_evolutionary_history_misconceptions(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In an exam debrief analyzing widespread student misconceptions regarding Earth's history, a frequent error is: "
        "*'Early modern humans and cavemen actively hunted and lived alongside living Tyrannosaurus rex and other giant dinosaurs.'* "
        "What is the scientifically rigorous diagnostic correction that completely resolves this cognitive error?"
    )
    correct = "Correction: Non-avian dinosaurs became completely extinct 66 million years ago at the end of the Cretaceous period, whereas anatomically modern humans (*Homo sapiens*) evolved only ~200 000 years ago in the late Cenozoic era, separating the two groups by over 65 million years of evolutionary time"
    distractors = [
        "Correction: Dinosaurs and humans coexisted peacefully on Pangea until humans migrated to the moon",
        "Correction: Early humans hunted non-avian dinosaurs using stone spears until all species evolved into domestic chickens",
        "Correction: Dinosaurs were wiped out only 10 000 years ago during the Roman Empire",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_hist_{seed}_50",
        "archetype": "50_diagnostic_autopsy_evolutionary_history_misconceptions",
        "topic": "History of life on earth",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 1,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "subskill": "50_diagnostic_autopsy_evolutionary_history_misconceptions",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["human_dinosaur_coexistence_myth", "geological_timescale_gap_error"],
        "hints": [
            "Dinosaurs vanished 66 million years ago (end-Cretaceous).",
            "Anatomically modern humans appeared ~200,000 years ago (0.2 Ma).",
            "A vast chasm of ~65.8 million years separates non-avian dinosaurs and humans.",
            "Eliminate choices that invert geological eras, radiometric/relative dating principles, or fossil transitional sequences.",
        ],
        "marks": 3,
        "worked_solution": f"Step 1: Quantify the chronological gap: Dinosaurs died out at 66 Ma; Homo sapiens evolved at ~0.2 Ma.\nStep 2: Gap exceeds 65 million years, making coexistence impossible.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Articulate the cognitive repair: 65-million-year gap between dinosaurs and humans.",
            "Step 2: Reaffirm temporal milestones: K-Pg extinction (66 Ma) vs Homo sapiens (~200 ka).",
            f"Step 3: Conclude {correct}.",
        ],
    }


BUILDERS: Dict[str, Any] = {
    "26_continental_drift_hypothesis_alfred_wegener": builder_26_continental_drift_hypothesis_alfred_wegener,
    "27_plate_tectonics_lithosphere_convection_currents": builder_27_plate_tectonics_lithosphere_convection_currents,
    "28_biogeographic_fossil_evidence_glossopteris": builder_28_biogeographic_fossil_evidence_glossopteris,
    "29_biogeographic_fossil_evidence_mesosaurus": builder_29_biogeographic_fossil_evidence_mesosaurus,
    "30_biogeographic_fossil_evidence_lystrosaurus": builder_30_biogeographic_fossil_evidence_lystrosaurus,
    "31_glacial_sediment_striation_gondwana_evidence": builder_31_glacial_sediment_striation_gondwana_evidence,
    "32_pangea_breakup_three_phase_chronology": builder_32_pangea_breakup_three_phase_chronology,
    "33_mass_extinction_definition_and_ecological_impact": builder_33_mass_extinction_definition_and_ecological_impact,
    "34_big_five_ordovician_silurian_glaciation": builder_34_big_five_ordovician_silurian_glaciation,
    "35_big_five_late_devonian_ocean_anoxia": builder_35_big_five_late_devonian_ocean_anoxia,
    "36_big_five_permian_triassic_the_great_dying": builder_36_big_five_permian_triassic_the_great_dying,
    "37_big_five_triassic_jurassic_central_atlantic_magma": builder_37_big_five_triassic_jurassic_central_atlantic_magma,
    "38_big_five_cretaceous_paleogene_k_pg_asteroid": builder_38_big_five_cretaceous_paleogene_k_pg_asteroid,
    "39_k_pg_deccan_traps_flood_volcanism_theory": builder_39_k_pg_deccan_traps_flood_volcanism_theory,
    "40_iridium_anomaly_evidence_k_pg_boundary": builder_40_iridium_anomaly_evidence_k_pg_boundary,
    "41_ongoing_sixth_anthropocene_mass_extinction": builder_41_ongoing_sixth_anthropocene_mass_extinction,
    "42_cradle_of_humankind_sterkfontein_swartkrans": builder_42_cradle_of_humankind_sterkfontein_swartkrans,
    "43_australopithecus_sediba_and_homo_naledi": builder_43_australopithecus_sediba_and_homo_naledi,
    "44_karoo_supergroup_therapsid_transitional_succession": builder_44_karoo_supergroup_therapsid_transitional_succession,
    "45_west_coast_fossil_park_langebaanweg": builder_45_west_coast_fossil_park_langebaanweg,
    "46_klasies_river_caves_anatomically_modern_humans": builder_46_klasies_river_caves_anatomically_modern_humans,
    "47_fossil_tourism_economic_empowerment_maropeng": builder_47_fossil_tourism_economic_empowerment_maropeng,
    "48_south_african_heritage_protection_legislation_sahra": builder_48_south_african_heritage_protection_legislation_sahra,
    "49_capstone_history_of_life_geological_synthesis": builder_49_capstone_history_of_life_geological_synthesis,
    "50_diagnostic_autopsy_evolutionary_history_misconceptions": builder_50_diagnostic_autopsy_evolutionary_history_misconceptions,
}

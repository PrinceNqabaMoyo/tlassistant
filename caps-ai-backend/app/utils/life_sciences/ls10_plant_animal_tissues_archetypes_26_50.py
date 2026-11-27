"""Grade 10 Life Sciences Term 2: Animal Tissues & Applications Archetypes 26 to 50.

Fully aligned with South African National Curriculum Standards:
- Grounded in curriculum_docs_auto/LifeSciences_Gr10/Term 2/02. Plant and animal tissues.md
- Subskills 26-31: Epithelial Tissues (Squamous, Cuboidal, Columnar, Ciliated, Stratified)
- Subskills 32-38: Connective Tissues (Areolar, Adipose, Dense Regular, Cartilage, Compact Bone Haversian System, Blood)
- Subskills 39-42: Muscle Tissues (Skeletal Striated, Smooth Visceral, Cardiac Intercalated Discs, Comparative Matrix)
- Subskills 43-45: Nervous Tissue (Multipolar Neuron, Myelin Sheath / Saltatory Conduction, Reflex Arc)
- Subskills 46-48: Applications & Biotechnology (Stem Cells, Tissue Culture / Cloning Ethics, Indigenous Medicinal Plants)
- Subskills 49-50: Capstone Histology Rider & Diagnostic Misconception Autopsy
- Zero LLM calls, 100% deterministic SymPy/Python logic.
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List, Optional, Tuple


def _build_ciliated_epithelium_svg(seed: int) -> str:
    """Generates an inline vector SVG representing ciliated columnar epithelium with goblet cells."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 240" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="190" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Ciliated Columnar Epithelium [Seed {seed % 1000}]</text>'
        # Cilia hair layer at top
        f'<line x1="40" y1="50" x2="340" y2="50" stroke="#38BDF8" stroke-width="1.5" stroke-dasharray="2,3"/>'
        f'<path d="M 45 42 L 50 50 M 65 40 L 70 50 M 85 41 L 90 50 M 105 40 L 110 50 M 125 42 L 130 50 M 145 40 L 150 50 '
        f'M 235 41 L 240 50 M 255 40 L 260 50 M 275 42 L 280 50 M 295 40 L 300 50 M 315 41 L 320 50 M 335 40 L 340 50" '
        f'stroke="#38BDF8" stroke-width="2.5" stroke-linecap="round"/>'
        # Columnar Cells
        f'<rect x="40" y="50" width="45" height="120" fill="#1E293B" stroke="#475569" stroke-width="1.5"/>'
        f'<rect x="85" y="50" width="45" height="120" fill="#1E293B" stroke="#475569" stroke-width="1.5"/>'
        f'<rect x="130" y="50" width="45" height="120" fill="#1E293B" stroke="#475569" stroke-width="1.5"/>'
        # Goblet Cell (mucus secreting)
        f'<path d="M 175 50 Q 165 110, 185 170 L 205 170 Q 225 110, 215 50 Z" fill="#0284C7" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<text x="195" y="90" fill="#F0F9FF" font-size="9" text-anchor="middle">Mucus</text>'
        f'<text x="195" y="105" fill="#F0F9FF" font-size="9" text-anchor="middle">Goblet</text>'
        # More Columnar Cells
        f'<rect x="220" y="50" width="45" height="120" fill="#1E293B" stroke="#475569" stroke-width="1.5"/>'
        f'<rect x="265" y="50" width="45" height="120" fill="#1E293B" stroke="#475569" stroke-width="1.5"/>'
        f'<rect x="310" y="50" width="35" height="120" fill="#1E293B" stroke="#475569" stroke-width="1.5"/>'
        # Oval Basal Nuclei
        f'<ellipse cx="62" cy="140" rx="9" ry="14" fill="#F59E0B"/>'
        f'<ellipse cx="107" cy="140" rx="9" ry="14" fill="#F59E0B"/>'
        f'<ellipse cx="152" cy="140" rx="9" ry="14" fill="#F59E0B"/>'
        f'<ellipse cx="195" cy="155" rx="7" ry="10" fill="#F59E0B"/>'
        f'<ellipse cx="242" cy="140" rx="9" ry="14" fill="#F59E0B"/>'
        f'<ellipse cx="287" cy="140" rx="9" ry="14" fill="#F59E0B"/>'
        f'<ellipse cx="327" cy="140" rx="7" ry="14" fill="#F59E0B"/>'
        # Basement Membrane
        f'<rect x="35" y="170" width="315" height="10" fill="#64748B" rx="2"/>'
        f'<text x="190" y="200" fill="#94A3B8" font-size="10" text-anchor="middle">Basement Membrane (Acellular Collagen)</text>'
        f'<text x="190" y="222" fill="#E2E8F0" font-size="10" text-anchor="middle">Trachea / Oviduct Mucociliary Escalator</text>'
        f'</svg>'
    )


def _build_haversian_system_svg(seed: int) -> str:
    """Generates an inline vector SVG representing a compact bone osteon (Haversian system)."""
    r = random.Random(seed)
    cx, cy = 190, 125
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Compact Bone: Osteon / Haversian System [Seed {seed % 1000}]</text>'
        # Concentric Lamellae rings
        f'<circle cx="{cx}" cy="{cy}" r="95" fill="none" stroke="#475569" stroke-width="2"/>'
        f'<circle cx="{cx}" cy="{cy}" r="70" fill="none" stroke="#64748B" stroke-width="2"/>'
        f'<circle cx="{cx}" cy="{cy}" r="45" fill="none" stroke="#94A3B8" stroke-width="2"/>'
        # Central Haversian Canal
        f'<circle cx="{cx}" cy="{cy}" r="22" fill="#1E293B" stroke="#EF4444" stroke-width="2.5"/>'
        f'<circle cx="{cx-5}" cy="{cy-4}" r="5" fill="#EF4444"/>'  # Arteriole
        f'<circle cx="{cx+6}" cy="{cy-4}" r="5" fill="#3B82F6"/>'  # Venule
        f'<circle cx="{cx}" cy="{cy+7}" r="4" fill="#FACC15"/>'    # Nerve
        # Osteocytes in Lacunae with Canaliculi
        f'<ellipse cx="{cx-45}" cy="{cy}" rx="5" ry="3" fill="#10B981"/><line x1="{cx-45}" y1="{cy}" x2="{cx-22}" y2="{cy}" stroke="#34D399" stroke-dasharray="1,2"/>'
        f'<ellipse cx="{cx+45}" cy="{cy}" rx="5" ry="3" fill="#10B981"/><line x1="{cx+45}" y1="{cy}" x2="{cx+22}" y2="{cy}" stroke="#34D399" stroke-dasharray="1,2"/>'
        f'<ellipse cx="{cx}" cy="{cy-45}" rx="3" ry="5" fill="#10B981"/><line x1="{cx}" y1="{cy-45}" x2="{cx}" y2="{cy-22}" stroke="#34D399" stroke-dasharray="1,2"/>'
        f'<ellipse cx="{cx}" cy="{cy+45}" rx="3" ry="5" fill="#10B981"/><line x1="{cx}" y1="{cy+45}" x2="{cx}" y2="{cy+22}" stroke="#34D399" stroke-dasharray="1,2"/>'
        f'<ellipse cx="{cx-70}" cy="{cy}" rx="6" ry="4" fill="#10B981"/>'
        f'<ellipse cx="{cx+70}" cy="{cy}" rx="6" ry="4" fill="#10B981"/>'
        # Labels
        f'<text x="{cx}" y="240" fill="#CBD5E1" font-size="10" text-anchor="middle">Central Canal → Lamellae → Lacunae (Osteocytes) → Canaliculi</text>'
        f'</svg>'
    )


def _build_neuron_svg(seed: int) -> str:
    """Generates an inline vector SVG representing a multipolar motor neuron."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 400 220" width="100%" height="200" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="200" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Multipolar Neuron Structure [Seed {seed % 1000}]</text>'
        # Dendrites branching from Soma
        f'<path d="M 50 70 L 80 110 M 40 110 L 80 110 M 50 150 L 80 110 M 70 60 L 85 90 M 70 160 L 85 130" stroke="#38BDF8" stroke-width="2.5" stroke-linecap="round"/>'
        # Cell Body (Soma)
        f'<circle cx="100" cy="110" r="24" fill="#0284C7" stroke="#38BDF8" stroke-width="2"/>'
        f'<circle cx="100" cy="110" r="9" fill="#FACC15"/>'
        # Axon Hillock & Axon
        f'<line x1="124" y1="110" x2="340" y2="110" stroke="#E2E8F0" stroke-width="3"/>'
        # Myelin Sheaths (Schwann Cells) with Nodes of Ranvier
        f'<rect x="140" y="98" width="38" height="24" rx="5" fill="#16A34A" stroke="#22C55E" stroke-width="1.5"/>'
        f'<rect x="188" y="98" width="38" height="24" rx="5" fill="#16A34A" stroke="#22C55E" stroke-width="1.5"/>'
        f'<rect x="236" y="98" width="38" height="24" rx="5" fill="#16A34A" stroke="#22C55E" stroke-width="1.5"/>'
        f'<rect x="284" y="98" width="38" height="24" rx="5" fill="#16A34A" stroke="#22C55E" stroke-width="1.5"/>'
        # Node of Ranvier indicator
        f'<text x="183" y="85" fill="#F59E0B" font-size="9" text-anchor="middle">Node</text>'
        # Axon Terminals
        f'<path d="M 340 110 L 375 85 M 340 110 L 380 110 M 340 110 L 375 135" stroke="#38BDF8" stroke-width="2.5" stroke-linecap="round"/>'
        # Labels
        f'<text x="100" y="150" fill="#CBD5E1" font-size="9" text-anchor="middle">Soma</text>'
        f'<text x="210" y="145" fill="#CBD5E1" font-size="9" text-anchor="middle">Myelinated Axon (Saltatory Conduction)</text>'
        f'<text x="365" y="160" fill="#CBD5E1" font-size="9" text-anchor="middle">Terminals</text>'
        f'</svg>'
    )


def _build_muscle_types_svg(seed: int) -> str:
    """Generates an inline vector SVG comparing Skeletal, Smooth, and Cardiac muscle histology."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 390 240" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="195" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Comparative Muscle Histology [Seed {seed % 1000}]</text>'
        # 1. Skeletal Muscle (striated, multinucleate, peripheral)
        f'<rect x="30" y="38" width="330" height="45" fill="#1E293B" stroke="#64748B" stroke-width="1.5" rx="3"/>'
        f'<line x1="70" y1="38" x2="70" y2="83" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="2,2"/>'
        f'<line x1="110" y1="38" x2="110" y2="83" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="2,2"/>'
        f'<line x1="150" y1="38" x2="150" y2="83" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="2,2"/>'
        f'<circle cx="85" cy="44" r="4" fill="#F59E0B"/><circle cx="210" cy="44" r="4" fill="#F59E0B"/><circle cx="310" cy="77" r="4" fill="#F59E0B"/>'
        f'<text x="40" y="65" fill="#F8FAFC" font-size="10" font-weight="bold">Skeletal (Striated, Voluntary)</text>'
        # 2. Smooth Muscle (spindle shaped, uninucleate, central)
        f'<path d="M 30 115 Q 195 95, 360 115 Q 195 135, 30 115 Z" fill="#166534" stroke="#22C55E" stroke-width="1.5"/>'
        f'<ellipse cx="195" cy="115" rx="12" ry="5" fill="#F59E0B"/>'
        f'<text x="40" y="118" fill="#DCFCE7" font-size="10" font-weight="bold">Smooth (Spindle, Involuntary)</text>'
        # 3. Cardiac Muscle (branching, intercalated discs)
        f'<path d="M 30 155 L 210 155 L 360 145 M 210 155 L 360 175 L 360 195 L 30 195 Z" fill="#991B1B" stroke="#EF4444" stroke-width="1.5"/>'
        f'<line x1="180" y1="155" x2="180" y2="195" stroke="#FACC15" stroke-width="3"/>'
        f'<line x1="280" y1="145" x2="280" y2="175" stroke="#FACC15" stroke-width="3"/>'
        f'<circle cx="110" cy="175" r="5" fill="#F59E0B"/><circle cx="240" cy="165" r="5" fill="#F59E0B"/>'
        f'<text x="40" y="180" fill="#FEE2E2" font-size="10" font-weight="bold">Cardiac (Branching, Intercalated Discs)</text>'
        f'<text x="195" y="228" fill="#CBD5E1" font-size="10" text-anchor="middle">Gold line = Intercalated Disc (Gap Junctions)</text>'
        f'</svg>'
    )


# ============================================================================
# SUBSKILLS 26 TO 31: EPITHELIAL TISSUES
# ============================================================================

def builder_26_animal_tissue_four_primary_classes(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In animal histology, all body tissues are organized into four primary basic tissue classes. "
        "Which option correctly lists these four fundamental classes alongside their principal physiological roles?"
    )
    correct = "Epithelial (covering, protection, absorption); Connective (support, binding, transport); Muscle (contraction, movement); Nervous (impulse transmission, coordination)"
    distractors = [
        "Parenchyma (packaging); Collenchyma (flexible support); Sclerenchyma (rigid wood); Epidermis (cuticle)",
        "Adipose (fat); Cartilage (joints); Bone (skeleton); Blood (oxygen) — all four are epithelial tissues",
        "Sensory, motor, interneuron, and glial — representing the four separate systems of organs",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_26",
        "archetype": "26_animal_tissue_four_primary_classes",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "26_animal_tissue_four_primary_classes",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["four_animal_tissue_classes_error", "plant_vs_animal_tissue_confusion"],
        "hints": [
            "Remember: Epithelial, Connective, Muscle, Nervous.",
            "Parenchyma and collenchyma are plant tissues, not animal tissues.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Enumerate the four animal tissue classes.\nStep 2: Relate each to its primary role: Epithelial (boundary/protection), Connective (matrix/support), Muscle (movement), Nervous (signaling).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify four animal tissue classes.",
            "Step 2: Match each class with primary physiological function.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_27_epithelial_simple_squamous_diffusion_barrier(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    location = r.choice(["alveoli of mammalian lungs", "capillary walls (endothelium)", "Bowman's capsule inner layer in kidneys"])
    prompt = (
        f"In the {location}, rapid passive diffusion of gases or filtration of fluids is essential. "
        f"Why is **simple squamous epithelium** uniquely suited to serve this physiological requirement?"
    )
    correct = "It consists of a single delicate layer of flattened, scale-like cells with disc-shaped central nuclei resting on a basement membrane, minimizing diffusion distance"
    distractors = [
        "It consists of multiple stacked layers of keratinised dead cells that resist heavy physical friction and abrasion",
        "It consists of tall columnar cells packed with mucus-secreting vesicles that trap foreign particles",
        "It contains dense arrays of contractile actin and myosin filaments that pump blood forward",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_27",
        "archetype": "27_epithelial_simple_squamous_diffusion_barrier",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "27_epithelial_simple_squamous_diffusion_barrier",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["simple_squamous_diffusion_adaptation_error", "squamous_vs_stratified_confusion"],
        "hints": [
            "'Simple' = 1 layer. 'Squamous' = flat like floor tiles.",
            "A single ultra-thin cell layer creates a minimal diffusion distance according to Fick's Law.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify tissue at {location} (simple squamous).\nStep 2: Relate single-layer flattened morphology to minimal diffusion barrier.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Describe simple squamous histology.",
            "Step 2: Connect thin barrier to rapid gas exchange and filtration.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_28_epithelial_stratified_squamous_abrasion_protection(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    site = r.choice(["skin epidermis", "lining of the esophagus and oral cavity"])
    prompt = (
        f"The {site} is subjected to constant mechanical wear, friction, and potential pathogen invasion. "
        f"How does **stratified squamous epithelium** protect underlying vulnerable tissues from these abrasive stresses?"
    )
    correct = "It consists of multiple cellular strata (layers); new basal cells divide continuously by mitosis, pushing older cells towards the surface where they flatten and slough off without compromising the barrier"
    distractors = [
        "It consists of a single layer of cells with open holes that allow abrasive sand grains to pass harmlessly into blood vessels",
        "It contains calcium phosphate crystals that transform into solid stone when scratched by abrasive food",
        "It secretes concentrated stomach acid directly onto the skin surface to burn off external bacteria",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_28",
        "archetype": "28_epithelial_stratified_squamous_abrasion_protection",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "28_epithelial_stratified_squamous_abrasion_protection",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["stratified_squamous_layering_error", "abrasion_resistance_mechanism_misunderstanding"],
        "hints": [
            "'Stratified' means multi-layered.",
            "Multiple layers allow surface cells to rub off while active basal stem cells continuously regenerate the epithelium.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify stratified squamous structure (multi-layered).\nStep 2: Explain continuous replacement from basal layer resisting abrasion.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Define stratified epithelium.",
            "Step 2: Explain role in friction and mechanical protection.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_29_epithelial_simple_cuboidal_secretion_absorption(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    organ = r.choice(["kidney nephron tubules", "thyroid gland follicles and salivary gland ducts"])
    prompt = (
        f"In the {organ}, epithelial cells are responsible for active secretion and selective reabsorption. "
        f"Which histological characteristics distinguish **simple cuboidal epithelium** in these functional sites?"
    )
    correct = "A single layer of cube-shaped cells with approximately equal height and width, featuring large, centrally positioned spherical nuclei and abundant mitochondria"
    distractors = [
        "Dead flattened scales without nuclei that are continuously shed into urine",
        "Giant branched spindle cells with hundreds of nuclei that conduct electric action potentials",
        "Inverted pyramid cells that lack cell membranes and share a continuous multinucleated cytoplasm",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_29",
        "archetype": "29_epithelial_simple_cuboidal_secretion_absorption",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "29_epithelial_simple_cuboidal_secretion_absorption",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cuboidal_epithelium_histology_error", "kidney_tubule_epithelium_confusion"],
        "hints": [
            "Cuboidal cells look like cubes (height = width).",
            "They feature a round, centrally placed nucleus.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify simple cuboidal histology (single layer, cube shape, central round nucleus).\nStep 2: Note roles in secretion and reabsorption.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify simple cuboidal cell morphology.",
            "Step 2: Match to kidney tubules / glandular ducts.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_30_epithelial_simple_columnar_microvilli_goblet_cells(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The inner mucosal lining of the mammalian small intestine is composed of **simple columnar epithelium**. "
        "Which two key cellular specializations enhance its dual functions of nutrient absorption and tissue protection?"
    )
    correct = "Apical **microvilli** (brush border) that exponentially expand absorptive surface area, interspersed with mucus-secreting **goblet cells** that lubricate and protect the intestinal wall"
    distractors = [
        "Lignified secondary walls that prevent chemical digestion, interspersed with open stomatal pores for oxygen intake",
        "Keratinised horny scales that prevent all water movement, interspersed with sensory cones for detecting light",
        "Intercalated gap discs that pump digested food directly into the central spinal cord",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_30",
        "archetype": "30_epithelial_simple_columnar_microvilli_goblet_cells",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "30_epithelial_simple_columnar_microvilli_goblet_cells",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["columnar_microvilli_goblet_error", "microvilli_vs_cilia_confusion"],
        "hints": [
            "Columnar cells are taller than they are wide, with oval nuclei located near the base.",
            "Microvilli increase surface area for nutrient absorption; goblet cells secrete mucus.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify simple columnar specializations (microvilli, goblet cells).\nStep 2: Relate microvilli to absorption and goblet cells to mucus secretion.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Describe simple columnar epithelium features.",
            "Step 2: Differentiate microvilli (absorption) from goblet cells (mucus).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_31_epithelial_ciliated_columnar_mucociliary_escalator(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    cil_svg = _build_ciliated_epithelium_svg(seed)
    prompt = (
        "Observe the histological diagram of **ciliated columnar epithelium** with interspersed mucus-secreting goblet cells. "
        "In the human respiratory tract (trachea and bronchi), how does this specialized tissue protect the lungs against airborne pollutants?"
    )
    correct = "Goblet cells trap inhaled dust and pathogens in sticky mucus, while coordinated rhythmic beating of apical cilia sweeps the mucus upwards towards the pharynx (the mucociliary escalator) to be swallowed or expectorated"
    distractors = [
        "The cilia puncture inhaled bacterial cells directly using sharp silica needles, killing them instantly",
        "The cilia absorb gaseous oxygen and pump it directly into the esophagus for stomach respiration",
        "The goblet cells secrete gastric acid to dissolve solid dust particles into carbon dioxide gas",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": cil_svg,
        "title": "Ciliated Columnar Epithelium",
        "seed": seed,
    }
    return {
        "id": f"ls10_tiss_{seed}_31",
        "archetype": "31_epithelial_ciliated_columnar_mucociliary_escalator",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "31_epithelial_ciliated_columnar_mucociliary_escalator",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["mucociliary_escalator_mechanism_error", "cilia_vs_flagella_in_respiratory_confusion"],
        "hints": [
            "Cilia beat in a synchronized, wave-like motion.",
            "They push mucus upwards away from the fragile lungs towards the throat (mucociliary escalator).",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Note cilia on apical border and goblet cells secreting mucus.\nStep 2: Explain coordinated upward wave-beating clearing trapped debris.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify ciliated columnar epithelium in the diagram.",
            "Step 2: Describe the mucociliary escalator mechanism.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 32 TO 38: CONNECTIVE TISSUES
# ============================================================================

def builder_32_connective_tissue_areolar_loose_matrix(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Areolar (loose) connective tissue** is the most widespread packaging connective tissue in vertebrates. "
        "Which histological components make up its extracellular matrix, and what is its primary anatomical role?"
    )
    correct = "It consists of a loose meshwork of collagen fibres (tensile strength) and elastin fibres (elasticity) in a semi-fluid ground substance containing fibroblasts, binding skin to underlying muscles and cushioning internal organs"
    distractors = [
        "It consists of densely packed parallel bone lamellae containing mineralised calcium crystals",
        "It consists of pure liquid blood plasma without any protein fibres or living cells",
        "It consists of solid keratin plates that prevent any nutrient diffusion into epithelial layers",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_32",
        "archetype": "32_connective_tissue_areolar_loose_matrix",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "32_connective_tissue_areolar_loose_matrix",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["areolar_tissue_components_error", "loose_connective_tissue_role_confusion"],
        "hints": [
            "Areolar tissue has 'loose' open architecture with both white collagen fibres and yellow elastic fibres.",
            "It functions as the universal packing material and soft bed under epithelia.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify areolar connective tissue components (fibroblasts, collagen, elastin, gel matrix).\nStep 2: State packaging/binding function.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: List matrix components of areolar tissue.",
            "Step 2: Explain binding and cushioning role.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_33_connective_tissue_adipose_fat_storage_insulation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Adipose tissue** is a specialized connective tissue dominated by adipocytes (fat cells). "
        "How is the internal cytology of a mature adipocyte adapted for its threefold functions of energy storage, thermal insulation, and mechanical protection?"
    )
    correct = "Each adipocyte contains a massive central triglyceride lipid droplet that pushes the cytoplasm and nucleus into a thin peripheral rim, providing concentrated calorie storage, poor thermal conductivity, and shock-absorbing cushioning"
    distractors = [
        "Each cell contains thousands of mineral crystals that conduct electrical currents to keep organs warm",
        "Each cell is filled with water under high pressure that dissolves fat and releases it as sweat",
        "Each cell contains digestive enzymes that consume surrounding muscle fibres when fasting",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_33",
        "archetype": "33_connective_tissue_adipose_fat_storage_insulation",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "33_connective_tissue_adipose_fat_storage_insulation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["adipocyte_cytology_error", "adipose_insulation_shock_absorption_misunderstanding"],
        "hints": [
            "Under the microscope, adipose tissue resembles a honeycomb of 'signet-ring' cells.",
            "The large fat droplet displaces the nucleus to the cell periphery.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Describe adipocyte morphology (large central fat vacuole, peripheral nucleus).\nStep 2: Relate lipid droplet to energy storage, thermal insulation, and mechanical cushioning around kidneys/eyes.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify adipocyte structure.",
            "Step 2: Relate cytology to energy storage and insulation.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_34_connective_tissue_dense_regular_tendons_vs_ligaments(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    target = r.choice(["tendons", "ligaments"])
    prompt = (
        f"In the vertebrate musculoskeletal system, dense regular fibrous connective tissue forms both tendons and ligaments. "
        f"What is the precise anatomical connection and functional elasticity distinction of **{target}**?"
    )
    if target == "tendons":
        correct = "Tendons attach skeletal muscle to bone; they consist of densely packed parallel bundles of non-elastic collagen fibres providing immense tensile strength to transmit muscle pull without stretching"
        distractors = [
            "Tendons attach bone to bone; they consist of elastic fibres that stretch extensively to allow dislocated joints to bend backwards",
            "Tendons attach skin to blood vessels; they contract involuntarily like cardiac muscle to circulate lymph",
            "Tendons attach teeth to the tongue; they secrete calcium salts to rebuild enamel during chewing",
        ]
    else:
        correct = "Ligaments attach bone to bone at synovial joints; they contain a mixture of tough collagen fibres and elastic fibres, providing joint stability while allowing controlled flexibility and preventing dislocation"
        distractors = [
            "Ligaments attach muscle to bone; they are completely non-elastic and snap if subjected to any mechanical tension",
            "Ligaments connect lungs to the rib cage; they are hollow tubes that transport air during inhalation",
            "Ligaments connect nerve cells to the retina; they refract light onto the optic disc",
        ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_34",
        "archetype": "34_connective_tissue_dense_regular_tendons_vs_ligaments",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "34_connective_tissue_dense_regular_tendons_vs_ligaments",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["tendon_vs_ligament_connection_inversion", "tendon_inelastic_vs_ligament_elastic_confusion"],
        "hints": [
            "Remember: Tendon = Muscle to Bone (M-T-B), non-elastic collagen.",
            "Remember: Ligament = Bone to Bone (B-L-B), contains elastic fibres.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify target ({target}).\nStep 2: State connecting partners (muscle-to-bone vs bone-to-bone).\nStep 3: State fibre composition (inelastic collagen vs elastic fibres). Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify connection made by {target}.",
            "Step 2: Contrast tendon inelasticity with ligament elasticity.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_35_connective_tissue_hyaline_elastic_fibrocartilage(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    cart_type = r.choice(["Hyaline cartilage", "Elastic cartilage", "Fibrocartilage"])
    if cart_type == "Hyaline cartilage":
        desc = "glassy, pearly-white semi-transparent matrix with fine collagen fibrils; found at articulating ends of long bones, C-shaped tracheal rings, and embryonic skeleton"
    elif cart_type == "Elastic cartilage":
        desc = "dense network of yellow elastic fibres providing high flexibility and resilience; found in external ear pinna and epiglottis"
    else:
        desc = "dense alternating bundles of thick collagen fibres resisting extreme compression and shear forces; found in intervertebral discs and pubic symphysis"
    
    prompt = (
        f"Cartilage consists of specialized cells called **chondrocytes** embedded within small fluid-filled cavities termed **lacunae**. "
        f"Which major type of cartilage is characterized by a **'{desc}'**?"
    )
    correct = cart_type
    distractors = [c for c in ["Hyaline cartilage", "Elastic cartilage", "Fibrocartilage", "Compact bone"] if c != cart_type][:3]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_35",
        "archetype": "35_connective_tissue_hyaline_elastic_fibrocartilage",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "35_connective_tissue_hyaline_elastic_fibrocartilage",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cartilage_types_distinction_error", "chondrocyte_lacunae_identification_error"],
        "hints": [
            "Chondrocytes live in small cavities called lacunae within an avascular matrix.",
            "Distinguish between a glassy smooth matrix, a yellow flexible-fibre matrix, and a dense shock-absorbing collagen matrix.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Match matrix characteristics and anatomical locations to cartilage type.\nStep 2: Confirm {cart_type}.\nStep 3: Select {correct}.",
        "solution_steps": [
            "Step 1: Identify chondrocytes in lacunae.",
            f"Step 2: Match descriptive features to {cart_type}.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_36_connective_tissue_compact_bone_haversian_system(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    bone_svg = _build_haversian_system_svg(seed)
    prompt = (
        "Observe the histological diagram of **compact bone** showing a single **osteon (Haversian system)**. "
        "What is the central canal called, what structures does it contain, and how do mature bone cells (**osteocytes**) "
        "communicate through the mineralised calcium phosphate matrix?"
    )
    correct = "The **Haversian canal** carries blood vessels (arterioles, venules) and nerves; osteocytes housed in **lacunae** extend fine cytoplasmic processes through tiny radiating micro-canals called **canaliculi**"
    distractors = [
        "The canal is an open air vent called the stoma; bone cells have no nuclei and communicate by swimming through liquid acid",
        "The canal is filled with solid cartilage that expands to produce new teeth; osteocytes communicate via neurotransmitters across synovial joints",
        "The canal is a phloem sieve tube transporting sucrose; osteocytes communicate through tracheid bordered pits",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": bone_svg,
        "title": "Compact Bone Haversian System",
        "seed": seed,
    }
    return {
        "id": f"ls10_tiss_{seed}_36",
        "archetype": "36_connective_tissue_compact_bone_haversian_system",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "36_connective_tissue_compact_bone_haversian_system",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["haversian_system_anatomy_error", "canaliculi_communication_misunderstanding"],
        "hints": [
            "In compact bone, concentric rings of bone matrix are lamellae.",
            "The Haversian canal contains blood vessels and nerves; canaliculi connect osteocytes in lacunae.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Haversian canal contents (blood vessels, nerves).\nStep 2: Identify osteocytes in lacunae.\nStep 3: Identify canaliculi as cytoplasmic communication canals. Confirm {correct}.",
        "solution_steps": [
            "Step 1: State Haversian system components in compact bone.",
            "Step 2: Explain role of canaliculi in nutrient diffusion through mineral matrix.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_37_connective_tissue_blood_erythrocytes_and_oxygen(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Blood is classified as a fluid connective tissue consisting of formed elements suspended in liquid plasma. "
        "Which set of structural specializations uniquely characterizes mature mammalian **erythrocytes (red blood cells)** "
        "to optimize oxygen gas transport?"
    )
    correct = "Biconcave disc morphology maximizing surface-area-to-volume ratio, enucleated (lacking nucleus and mitochondria) to pack maximum **haemoglobin**, and flexible cell membrane to squeeze through narrow capillaries"
    distractors = [
        "Giant spherical cells containing massive central vacuoles filled with liquid nitrogen to keep blood cool",
        "Multinucleated cylindrical fibres with striations that contract rhythmically to pump plasma forward",
        "Amoeboid phagocytic cells containing large lobed nuclei that digest bacteria using lysosomal enzymes",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_37",
        "archetype": "37_connective_tissue_blood_erythrocytes_and_oxygen",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "37_connective_tissue_blood_erythrocytes_and_oxygen",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["erythrocyte_adaptations_error", "red_blood_cell_enucleation_misunderstanding"],
        "hints": [
            "Mammalian RBCs lose their nucleus during maturation so more haemoglobin fits inside.",
            "Their biconcave disc shape increases surface area for rapid oxygen diffusion.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify erythrocyte morphology (biconcave disc).\nStep 2: Note absence of nucleus/mitochondria in mature mammalian RBCs.\nStep 3: Relate to haemoglobin packing and capillary flexibility. Confirm {correct}.",
        "solution_steps": [
            "Step 1: List adaptations of red blood cells.",
            "Step 2: Relate biconcave shape and enucleation to oxygen transport efficiency.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_38_connective_tissue_blood_leukocytes_and_platelets(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    component = r.choice(["leukocytes (white blood cells)", "thrombocytes (platelets)"])
    if component == "leukocytes (white blood cells)":
        prompt = (
            "Within blood tissue, **leukocytes (white blood cells)** such as phagocytes and lymphocytes are nucleated formed elements. "
            "What is their primary physiological role in the human body?"
        )
        correct = "Immune defense: phagocytes engulf and digest invading pathogens by phagocytosis, while lymphocytes synthesize specific antibodies to neutralize antigens"
        distractors = [
            "Gas exchange: binding molecular oxygen to iron atoms for delivery to active brain cells",
            "Nutrient transport: dissolving dietary starch and lipid droplets directly into urine",
            "Thermoregulation: freezing excess sweat on the skin to prevent fever",
        ]
    else:
        prompt = (
            "Within blood tissue, **thrombocytes (platelets)** are non-nucleated, membrane-bound cytoplasmic fragments derived from megakaryocytes. "
            "What essential biological function do platelets perform following vascular injury?"
        )
        correct = "Hemostasis and blood clotting: they adhere to exposed collagen, aggregate to form a temporary platelet plug, and release clotting factors that convert soluble fibrinogen into insoluble fibrin mesh"
        distractors = [
            "Engulfing red blood cells to reduce the viscosity of arterial blood during exercise",
            "Secreting digestive hydrochloric acid into the bloodstream to dissolve foreign proteins",
            "Synthesizing new nerve cells to regenerate damaged spinal cord tracts",
        ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_38",
        "archetype": "38_connective_tissue_blood_leukocytes_and_platelets",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "38_connective_tissue_blood_leukocytes_and_platelets",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["blood_formed_elements_function_error", "platelet_clotting_cascade_misunderstanding"],
        "hints": [
            f"Consider the specific role of {component} in the circulatory system.",
            "Leukocytes defend against disease; platelets trigger blood clotting to stop hemorrhage.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify target blood component ({component}).\nStep 2: Relate to immunity (leukocytes) or hemostasis/clotting (platelets).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Describe the function of {component}.",
            "Step 2: Explain biological mechanism (immune phagocytosis/antibodies or fibrin clot formation).",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 39 TO 42: MUSCLE TISSUES
# ============================================================================

def builder_39_muscle_tissue_skeletal_voluntary_striated(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Skeletal muscle tissue** is attached to bones across joints and powers locomotion. "
        "Which set of microscopic features and physiological control characteristics accurately defines skeletal muscle?"
    )
    correct = "Long, unbranched cylindrical fibres with prominent transverse alternating dark and light striations, multiple peripheral nuclei per fibre (syncytium), and under conscious **voluntary** control"
    distractors = [
        "Spindle-shaped cells with a single central oval nucleus, completely devoid of striations, and under involuntary autonomic control",
        "Short branching cells with intercalated gap discs, a single central nucleus, and rhythmically self-generating involuntary contractions",
        "Non-contractile hollow dead tubes reinforced with spiral lignin rings attached to bones",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_39",
        "archetype": "39_muscle_tissue_skeletal_voluntary_striated",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "39_muscle_tissue_skeletal_voluntary_striated",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["skeletal_muscle_histology_error", "voluntary_vs_involuntary_muscle_confusion"],
        "hints": [
            "Skeletal muscle fibres are multinucleated because many embryonic cells fuse during development.",
            "Their nuclei are situated at the cell periphery just beneath the sarcolemma, and striations are very distinct.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify skeletal muscle histology (cylindrical, striated, multinucleate peripheral).\nStep 2: Identify nervous control (voluntary, somatic nervous system).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Describe skeletal muscle fibre structure.",
            "Step 2: Contrast voluntary control with involuntary autonomic muscle.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_40_muscle_tissue_smooth_involuntary_visceral(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    organ = r.choice(["walls of the digestive tract (stomach and intestines)", "walls of arteries and veins", "urinary bladder and uterus"])
    prompt = (
        f"In the {organ}, slow, rhythmic, sustained contractions occur without conscious awareness. "
        f"Which histological characteristics define **smooth (visceral) muscle tissue** in these internal organs?"
    )
    correct = "Fusiform (spindle-shaped) elongated cells tapering at both ends, containing a single centrally located oval nucleus, lacking microscopic striations, and under **involuntary** autonomic control"
    distractors = [
        "Giant branching cylindrical cells with hundreds of intercalated discs and conscious voluntary control",
        "Rigid non-living tubes surrounded by waxy cutin that resist stomach acid",
        "Multi-layered squamous cells that slough off into the digestive tract during peristalsis",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_40",
        "archetype": "40_muscle_tissue_smooth_involuntary_visceral",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "40_muscle_tissue_smooth_involuntary_visceral",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["smooth_muscle_characteristics_error", "visceral_involuntary_muscle_confusion"],
        "hints": [
            "Smooth muscle cells are spindle-shaped (fusiform) — fat in the middle, pointed at ends.",
            "They are called 'smooth' precisely because they lack the transverse striations of skeletal muscle.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify smooth muscle location ({organ}).\nStep 2: Identify spindle morphology, single central nucleus, lack of striations, involuntary control.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Describe smooth muscle cytology (fusiform, unstriated, uninucleate).",
            "Step 2: Note involuntary autonomic innervation producing peristalsis.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_41_muscle_tissue_cardiac_intercalated_discs(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Cardiac muscle tissue** forms the thick muscular wall (myocardium) of the heart. "
        "Which unique histological feature consists of specialized junctional complexes linking adjacent cardiac myocytes, "
        "and what is its critical physiological function?"
    )
    correct = "**Intercalated discs**, containing gap junctions (nexus) that permit rapid ionic electrical coupling between cells, allowing the entire myocardium to contract synchronously as a functional syncytium"
    distractors = [
        "**Haversian canals**, allowing blood vessels to feed cartilage directly without passing through the aorta",
        "**Nodes of Ranvier**, which produce conscious voluntary twitches of the heart chambers when thinking about exercise",
        "**Caspar strip deposits**, which prevent sodium ions from entering the ventricles to prevent heartbeats",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_41",
        "archetype": "41_muscle_tissue_cardiac_intercalated_discs",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "41_muscle_tissue_cardiac_intercalated_discs",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["intercalated_discs_function_error", "cardiac_syncytium_misunderstanding"],
        "hints": [
            "Intercalated discs appear as dark transverse lines across branching cardiac fibres.",
            "They contain gap junctions that allow electrical depolarization waves to spread instantly from cell to cell.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify unique cardiac structure (intercalated discs).\nStep 2: Explain role of gap junctions in electrical coupling and synchronous contraction.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Name intercalated discs as diagnostic of cardiac muscle.",
            "Step 2: Explain functional syncytium and coordinated heartbeat.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_42_muscle_tissue_three_types_comparative_matrix(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    musc_svg = _build_muscle_types_svg(seed)
    prompt = (
        "Observe the histological comparison of the three muscle tissue types. "
        "Which row in the comparative matrix correctly distinguishes **skeletal**, **smooth**, and **cardiac** muscle?"
    )
    correct = "Skeletal: Striated, multinucleated peripheral, voluntary; Smooth: Non-striated, uninucleated central spindle, involuntary; Cardiac: Faintly striated, uninucleated branching, intercalated discs, involuntary"
    distractors = [
        "Skeletal: Non-striated, involuntary, branches; Smooth: Striated, voluntary, multinucleated; Cardiac: Non-striated, voluntary, dead hollow tubes",
        "Skeletal: Striated, voluntary; Smooth: Striated, involuntary; Cardiac: Non-striated, voluntary with intercalated discs",
        "All three muscle types are completely identical in histology and only differ in their blood supply",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": musc_svg,
        "title": "Comparative Muscle Histology",
        "seed": seed,
    }
    return {
        "id": f"ls10_tiss_{seed}_42",
        "archetype": "42_muscle_tissue_three_types_comparative_matrix",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "42_muscle_tissue_three_types_comparative_matrix",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["muscle_comparison_matrix_error", "striation_and_nucleation_confusion"],
        "hints": [
            "Skeletal: Cylindrical, striated, multinucleated, voluntary.",
            "Smooth: Spindle, unstriated, single central nucleus, involuntary.",
            "Cardiac: Branching, striated, intercalated discs, single nucleus, involuntary.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Check striation: skeletal (yes), smooth (no), cardiac (yes).\nStep 2: Check nucleation: skeletal (multi peripheral), smooth (single central), cardiac (single central).\nStep 3: Check branching/discs: cardiac (yes).\nStep 4: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Compare striation patterns across muscle types.",
            "Step 2: Compare nuclei number and cellular branching.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 43 TO 45: NERVOUS TISSUE
# ============================================================================

def builder_43_nervous_tissue_multipolar_neuron_structure(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    neur_svg = _build_neuron_svg(seed)
    prompt = (
        "Observe the anatomical diagram of a typical **multipolar motor neuron**. "
        "Which part of the neuron receives incoming nerve impulses and conducts them **towards** the cell body (soma), "
        "and which elongated part conducts impulses **away** from the cell body toward effectors?"
    )
    correct = "**Dendrites** conduct impulses towards the soma; the **axon** conducts impulses away from the soma towards target effectors (muscles or glands)"
    distractors = [
        "The **axon** conducts impulses towards the soma; **dendrites** conduct impulses away towards muscles",
        "The **myelin sheath** conducts impulses towards the soma; the **nucleus** conducts impulses away through the bloodstream",
        "The **synapse** conducts impulses towards the soma; the **Nissl body** conducts impulses away into cerebrospinal fluid",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": neur_svg,
        "title": "Multipolar Neuron Structure",
        "seed": seed,
    }
    return {
        "id": f"ls10_tiss_{seed}_43",
        "archetype": "43_nervous_tissue_multipolar_neuron_structure",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "43_nervous_tissue_multipolar_neuron_structure",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["dendrite_vs_axon_direction_inversion", "neuron_signal_direction_error"],
        "hints": [
            "Remember: Dendrites = Deliver impulses IN towards the cell body.",
            "Axon = Away from the cell body (A for Axon, A for Away).",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify dendrites as sensory receptor processes conducting afferently to soma.\nStep 2: Identify axon conducting efferently away from soma.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the directional flow of action potentials across a neuron.",
            "Step 2: Identify dendrites (towards soma) and axon (away from soma).",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_44_nervous_tissue_myelin_sheath_and_saltatory_conduction(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Many vertebrate axons are enveloped by a lipid-rich **myelin sheath** formed by Schwann cells, "
        "interrupted at regular intervals by unmyelinated gaps called **Nodes of Ranvier**. "
        "How does this structural arrangement dramatically accelerate the velocity of nerve impulse transmission?"
    )
    correct = "Myelin acts as an electrical insulator; action potentials cannot depolarize insulated regions and instead 'jump' rapidly from one uninsulated Node of Ranvier to the next via **saltatory conduction**"
    distractors = [
        "Myelin heats the axon to 100 °C, turning the electricity into boiling steam that rushes forward",
        "The Nodes of Ranvier contain microscopic cilia that physically push sodium ions along the outside of the nerve",
        "Myelin dissolves the axon membrane so electricity flows through open intercellular air spaces like a spark",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_44",
        "archetype": "44_nervous_tissue_myelin_sheath_and_saltatory_conduction",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "44_nervous_tissue_myelin_sheath_and_saltatory_conduction",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["saltatory_conduction_mechanism_error", "myelin_insulation_role_misunderstanding"],
        "hints": [
            "'Saltatory' comes from Latin saltare (to leap or jump).",
            "Action potentials leap from node to node, increasing conduction speed up to 100 m/s compared to unmyelinated fibres.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify myelin as electrical insulator.\nStep 2: Identify Nodes of Ranvier as uninsulated sites of depolarization.\nStep 3: Define saltatory conduction (jumping from node to node). Confirm {correct}.",
        "solution_steps": [
            "Step 1: Explain the insulating properties of the myelin sheath.",
            "Step 2: Describe saltatory conduction at Nodes of Ranvier.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_45_nervous_tissue_sensory_motor_interneuron_pathway(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In a spinal reflex arc (such as rapidly pulling your hand away from a hot stove), "
        "what is the precise sequential pathway taken by the nerve impulse across the three functional classes of neurons?"
    )
    correct = "Sensory receptor → **Sensory (afferent) neuron** → **Interneuron (connector neuron)** in spinal cord grey matter → **Motor (efferent) neuron** → Effector muscle"
    distractors = [
        "Effector muscle → Motor neuron → Sensory neuron → Interneuron → Receptor",
        "Motor neuron → Interneuron → Sensory neuron → Brain cortex → Effector",
        "Interneuron → Effector → Sensory neuron → Motor neuron → Spinal cord",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_45",
        "archetype": "45_nervous_tissue_sensory_motor_interneuron_pathway",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "45_nervous_tissue_sensory_motor_interneuron_pathway",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["reflex_arc_pathway_inversion", "sensory_vs_motor_order_error"],
        "hints": [
            "Sensory (Afferent) brings impulses IN from receptors.",
            "Interneuron connects sensory to motor inside the CNS.",
            "Motor (Efferent) takes impulses OUT to effectors (muscles/glands).",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Trace stimulus detection at receptor.\nStep 2: Follow afferent pathway (sensory neuron) into spinal cord.\nStep 3: Cross synapse to interneuron, then to motor neuron, reaching effector muscle. Confirm {correct}.",
        "solution_steps": [
            "Step 1: Order the three functional neuron types.",
            "Step 2: Confirm sequence: Receptor -> Sensory -> Interneuron -> Motor -> Effector.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 46 TO 48: BIOTECHNOLOGY & INDIGENOUS KNOWLEDGE
# ============================================================================

def builder_46_stem_cells_embryonic_vs_adult_differentiation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Modern biomedical research heavily focuses on **stem cells** for regenerative tissue repair. "
        "What is the biological definition of a stem cell, and how do **embryonic stem cells** differ in potency from **adult (somatic) stem cells**?"
    )
    correct = "Stem cells are undifferentiated cells capable of self-renewal; embryonic stem cells are **pluripotent** (can differentiate into virtually any cell type in the body), whereas adult stem cells are **multipotent** (restricted to generating cell types of their specific tissue of origin)"
    distractors = [
        "Stem cells are dead lignified cells extracted from fossil amber that can synthesize dinosaur blood",
        "Embryonic stem cells can only divide once and die, whereas adult stem cells divide infinitely into woody plant cells",
        "Stem cells are specialized nerve cells that only produce insulin in the pancreas",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_46",
        "archetype": "46_stem_cells_embryonic_vs_adult_differentiation",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "46_stem_cells_embryonic_vs_adult_differentiation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["stem_cell_potency_error", "embryonic_vs_adult_stem_cell_confusion"],
        "hints": [
            "Pluripotent (pluri = many) = can form all cell lineages of the adult body.",
            "Multipotent = limited to a specific lineage (e.g. bone marrow haematopoietic stem cells make blood cells only).",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Define stem cells (undifferentiated, self-renewing).\nStep 2: Contrast embryonic stem cell pluripotency with adult stem cell multipotency.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Define stem cell biological properties.",
            "Step 2: Contrast embryonic pluripotency with adult multipotency.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_47_biotechnology_tissue_culture_and_cloning_ethics(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    tech = r.choice(["plant tissue culture (micropropagation)", "therapeutic cloning vs reproductive cloning"])
    if "micropropagation" in tech:
        prompt = (
            "In commercial agriculture and conservation, **plant tissue culture (micropropagation)** is widely practiced. "
            "What fundamental cellular characteristic of plant cells makes micropropagation from a tiny explant possible?"
        )
        correct = "**Totipotency**: the genetic ability of an individual differentiated plant cell to revert to an embryonic meristematic state and regenerate a complete, fertile clone of the entire plant"
        distractors = [
            "**Lignification**: the ability of dead xylem vessels to spontaneously produce fertile flowers",
            "**Transpiration**: the pulling of soil water so strongly that new seeds are sucked into existence",
            "**Denaturation**: the permanent heat inactivation of plant enzymes to prevent bacterial decay",
        ]
    else:
        prompt = (
            "In biotechnology, a sharp ethical and medical distinction is made between **therapeutic cloning** and **reproductive cloning**. "
            "What is the objective of **therapeutic cloning**?"
        )
        correct = "To clone human blastocyst embryos solely to harvest patient-matched pluripotent stem cells to regenerate damaged tissues (e.g. spinal cords, cardiac muscle) without causing immune rejection"
        distractors = [
            "To gestate cloned embryos in surrogate mothers to birth genetically identical human babies for military armies",
            "To cross human genes with maize crops to create walking photosynthetic livestock",
            "To resurrect extinct mammoths using radioactive uranium in nuclear reactors",
        ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_47",
        "archetype": "47_biotechnology_tissue_culture_and_cloning_ethics",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "47_biotechnology_tissue_culture_and_cloning_ethics",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["plant_totipotency_concept_error", "therapeutic_vs_reproductive_cloning_confusion"],
        "hints": [
            "Plant cells are totipotent — any living parenchyma cell can regenerate a whole plant under sterile nutrient agar conditions.",
            "Therapeutic cloning produces patient-matched cells for healing; it does NOT produce cloned babies.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify biotechnology topic ({tech}).\nStep 2: Relate to cellular totipotency or therapeutic tissue regeneration.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Define totipotency or therapeutic cloning.",
            "Step 2: Explain biomedical application and ethical context.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_48_indigenous_knowledge_medicinal_plants_tissues(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    plant_pair = r.choice([
        ("*Aloe ferox* (Bitter Aloe)", "bitter yellowish aloin sap from parenchyma/pericyclic tubules beneath leaf epidermis", "potent purgative, wound-healing, and skin dermatological treatments"),
        ("*Artemisia afra* (African wormwood / Umhlonyane)", "volatile aromatic essential oils extracted from glandular leaf trichomes", "respiratory ailments, fever reduction, coughs, and colds"),
        ("*Sutherlandia frutescens* (Cancer bush / Kankerbos)", "canavanine, pinitol, and GABA compounds synthesized in leaf chlorenchyma", "immune-boosting tonic, combating chronic muscle wasting, and internal cleansing"),
    ])
    plant_name, tissue_part, medical_use = plant_pair
    prompt = (
        f"In South African Indigenous Knowledge Systems (IKS), traditional herbal practitioners have utilized native flora for centuries. "
        f"Which plant tissue source and therapeutic application are scientifically associated with **{plant_name}**?"
    )
    correct = f"Extracts derived from {tissue_part}, traditionally employed for {medical_use}"
    distractors = [
        "Ground dead wood from deep taproot sclerenchyma, used exclusively as a synthetic plastic replacement",
        "Pollen grains harvested from subterranean fungi, used to coat copper telephone cables",
        "Boiled bark from non-native pine trees, used to color petroleum fuels",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_48",
        "archetype": "48_indigenous_knowledge_medicinal_plants_tissues",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "48_indigenous_knowledge_medicinal_plants_tissues",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["indigenous_medicinal_plants_tissue_error", "south_african_flora_pharmacology_confusion"],
        "hints": [
            "South Africa has extraordinary floral biodiversity with documented medicinal applications.",
            f"{plant_name} is renowned for {medical_use}.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify indigenous plant ({plant_name}).\nStep 2: Identify specific anatomical tissue harvest ({tissue_part}).\nStep 3: Confirm pharmacological application ({medical_use}). Conclude {correct}.",
        "solution_steps": [
            f"Step 1: Identify South African medicinal plant {plant_name}.",
            "Step 2: Link tissue source to documented traditional medicinal efficacy.",
            f"Step 3: Confirm {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 49 TO 50: CAPSTONE HISTOLOGY & DIAGNOSTIC AUTOPSY
# ============================================================================

def builder_49_capstone_tissue_histology_identification_rider(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    scenario = r.choice([
        ("Specimen A shows non-living hollow tubes with spiral lignin thickenings; Specimen B shows living cylindrical multinucleated fibres with peripheral nuclei and dark/light bands",
         "Specimen A is **xylem tissue** (plant vascular water conduit); Specimen B is **skeletal muscle tissue** (animal striated contractile tissue)"),
        ("Specimen A shows living cells with unevenly thickened corners of cellulose/pectin beneath petiole epidermis; Specimen B shows concentric lamellae around a central canal containing blood vessels",
         "Specimen A is **collenchyma tissue** (plant flexible support); Specimen B is **compact bone tissue** (animal mineralised skeletal matrix)"),
        ("Specimen A shows biconcave enucleated discs packed with haemoglobin; Specimen B shows elongated living tubes with perforated transverse end plates (sieve plates) and companion cells",
         "Specimen A is **erythrocytes / red blood cells** (animal fluid connective tissue); Specimen B is **phloem sieve tubes** (plant vascular translocating tissue)"),
    ])
    clue, correct = scenario
    prompt = (
        f"A histology laboratory receives two unknown prepared microscope slides labeled Specimen A and Specimen B.\n"
        f"**Observations**:\n"
        f"• {clue}.\n\n"
        f"Which definitive histological identification correctly classifies Specimen A and Specimen B across plant and animal kingdoms?"
    )
    distractors = [
        "Specimen A is human liver epithelium; Specimen B is marine algae chloroplast suspension",
        "Both specimens are identical plant meristems from onion root tips at different mitotic phases",
        "Specimen A is fungal hyphae; Specimen B is viral protein capsid coats",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_49",
        "archetype": "49_capstone_tissue_histology_identification_rider",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "49_capstone_tissue_histology_identification_rider",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["capstone_histology_synthesis_error", "plant_vs_animal_cross_classification_error"],
        "hints": [
            "Deconstruct the diagnostic clues for Specimen A and Specimen B independently.",
            "Match lignin or sieve plates to plant vascular tissues; match multinucleate striations or bone lamellae to animal tissues.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Analyze Specimen A clues -> deduce plant tissue.\nStep 2: Analyze Specimen B clues -> deduce animal tissue.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify diagnostic cellular features for both specimens.",
            "Step 2: Distinguish plant histology from animal histology.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_50_diagnostic_misconception_autopsy_tissues(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In a national Life Sciences diagnostic autopsy, examiners identified the top four most pervasive learner misconceptions "
        "concerning plant and animal tissues. Which statement successfully repairs one of these critical misconceptions with scientific accuracy?"
    )
    correct = "Mature xylem vessels and mature sclerenchyma cells are completely non-living (dead) at functional maturity because secondary lignification prevents nutrient diffusion, whereas phloem sieve tube elements, collenchyma, and parenchyma are living tissues"
    distractors = [
        "Tendons connect bone to bone at joints, while ligaments connect muscle to bone and are highly elastic",
        "Cardiac muscle fibres are under conscious voluntary control, allowing people to deliberately stop and restart their heart at will",
        "Simple squamous epithelium consists of hundreds of stacked layers of thick cells designed to block oxygen diffusion in the lungs",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_50",
        "archetype": "50_diagnostic_misconception_autopsy_tissues",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "50_diagnostic_misconception_autopsy_tissues",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["tissue_diagnostic_autopsy_repair", "living_vs_dead_plant_tissue_misconception", "tendon_vs_ligament_confusion"],
        "hints": [
            "Review the classic misconceptions: Tendon = Muscle to Bone (not bone to bone!).",
            "Cardiac muscle is involuntary (not voluntary!).",
            "Simple squamous is 1 layer (not hundreds!).",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Evaluate each statement for common learner misconceptions.\nStep 2: Disprove inverted tendon/ligament, voluntary heart, and multi-layered squamous statements.\nStep 3: Validate living vs dead plant tissues rule. Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify prevalent tissue misconceptions.",
            "Step 2: Repair living/dead status of xylem/sclerenchyma vs phloem/collenchyma/parenchyma.",
            f"Step 3: Conclude {correct}.",
        ],
    }


# ============================================================================
# EXPORT DICTIONARY
# ============================================================================

BUILDERS_26_50 = {
    "26_animal_tissue_four_primary_classes": builder_26_animal_tissue_four_primary_classes,
    "27_epithelial_simple_squamous_diffusion_barrier": builder_27_epithelial_simple_squamous_diffusion_barrier,
    "28_epithelial_stratified_squamous_abrasion_protection": builder_28_epithelial_stratified_squamous_abrasion_protection,
    "29_epithelial_simple_cuboidal_secretion_absorption": builder_29_epithelial_simple_cuboidal_secretion_absorption,
    "30_epithelial_simple_columnar_microvilli_goblet_cells": builder_30_epithelial_simple_columnar_microvilli_goblet_cells,
    "31_epithelial_ciliated_columnar_mucociliary_escalator": builder_31_epithelial_ciliated_columnar_mucociliary_escalator,
    "32_connective_tissue_areolar_loose_matrix": builder_32_connective_tissue_areolar_loose_matrix,
    "33_connective_tissue_adipose_fat_storage_insulation": builder_33_connective_tissue_adipose_fat_storage_insulation,
    "34_connective_tissue_dense_regular_tendons_vs_ligaments": builder_34_connective_tissue_dense_regular_tendons_vs_ligaments,
    "35_connective_tissue_hyaline_elastic_fibrocartilage": builder_35_connective_tissue_hyaline_elastic_fibrocartilage,
    "36_connective_tissue_compact_bone_haversian_system": builder_36_connective_tissue_compact_bone_haversian_system,
    "37_connective_tissue_blood_erythrocytes_and_oxygen": builder_37_connective_tissue_blood_erythrocytes_and_oxygen,
    "38_connective_tissue_blood_leukocytes_and_platelets": builder_38_connective_tissue_blood_leukocytes_and_platelets,
    "39_muscle_tissue_skeletal_voluntary_striated": builder_39_muscle_tissue_skeletal_voluntary_striated,
    "40_muscle_tissue_smooth_involuntary_visceral": builder_40_muscle_tissue_smooth_involuntary_visceral,
    "41_muscle_tissue_cardiac_intercalated_discs": builder_41_muscle_tissue_cardiac_intercalated_discs,
    "42_muscle_tissue_three_types_comparative_matrix": builder_42_muscle_tissue_three_types_comparative_matrix,
    "43_nervous_tissue_multipolar_neuron_structure": builder_43_nervous_tissue_multipolar_neuron_structure,
    "44_nervous_tissue_myelin_sheath_and_saltatory_conduction": builder_44_nervous_tissue_myelin_sheath_and_saltatory_conduction,
    "45_nervous_tissue_sensory_motor_interneuron_pathway": builder_45_nervous_tissue_sensory_motor_interneuron_pathway,
    "46_stem_cells_embryonic_vs_adult_differentiation": builder_46_stem_cells_embryonic_vs_adult_differentiation,
    "47_biotechnology_tissue_culture_and_cloning_ethics": builder_47_biotechnology_tissue_culture_and_cloning_ethics,
    "48_indigenous_knowledge_medicinal_plants_tissues": builder_48_indigenous_knowledge_medicinal_plants_tissues,
    "49_capstone_tissue_histology_identification_rider": builder_49_capstone_tissue_histology_identification_rider,
    "50_diagnostic_misconception_autopsy_tissues": builder_50_diagnostic_misconception_autopsy_tissues,
}

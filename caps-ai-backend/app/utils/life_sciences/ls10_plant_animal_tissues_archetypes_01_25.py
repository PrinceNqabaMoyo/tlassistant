"""Grade 10 Life Sciences Term 2: Plant Tissues Archetypes 01 to 25.

Fully aligned with South African National Curriculum Standards:
- Grounded in curriculum_docs_auto/LifeSciences_Gr10/Term 2/02. Plant and animal tissues.md
- Subskills 01-04: Meristematic Tissues (Apical vs Lateral Cambium, Structural Adaptations)
- Subskills 05-07: Epidermal Tissues (Cuticle, Guard Cells/Stomata, Trichomes, Root Hairs)
- Subskills 08-10: Ground Tissues - Parenchyma (Structure, Chlorenchyma, Aerenchyma, Storage)
- Subskills 11-12: Ground Tissues - Collenchyma (Corner Wall Thickenings, Flexible Mechanical Support)
- Subskills 13-14: Ground Tissues - Sclerenchyma (Lignified Secondary Walls, Fibres vs Sclereids)
- Subskills 15-17: Vascular Tissues - Xylem (Vessels, Tracheids, Lignin Patterns Annular/Spiral/Pitted)
- Subskills 18-20: Vascular Tissues - Phloem (Sieve Tubes, Sieve Plates, Companion Cells, Comparison)
- Subskills 21-25: Anatomy Cross-Sections (Dicot Stem, Dicot Root, Ground Matrix, Leaf Anatomy, Water Pathway)
- Zero LLM calls, 100% deterministic SymPy/Python logic.
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List, Optional, Tuple


def _build_stoma_svg(seed: int, state: str) -> str:
    """Generates an inline vector SVG representing open vs closed guard cells / stomatal pore."""
    r = random.Random(seed)
    accent = "#38BDF8" if state == "open" else "#94A3B8"
    pore_rx = 18 if state == "open" else 4
    pore_ry = 55 if state == "open" else 55
    pore_fill = "#0F172A" if state == "open" else "#334155"
    stoma_label = f"Stomatal Pore ({state.upper()}) [Seed {seed % 1000}]"
    turgor_text = "High Turgor Pressure (Turgid)" if state == "open" else "Low Turgor Pressure (Flaccid)"
    
    return (
        f'<svg viewBox="0 0 360 240" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="180" y="22" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">{stoma_label}</text>'
        # Left Guard Cell
        f'<path d="M 170 45 C 105 50, 105 190, 170 195 C 150 160, 150 80, 170 45 Z" fill="#16A34A" stroke="#22C55E" stroke-width="2.5"/>'
        # Right Guard Cell
        f'<path d="M 190 45 C 255 50, 255 190, 190 195 C 210 160, 210 80, 190 45 Z" fill="#16A34A" stroke="#22C55E" stroke-width="2.5"/>'
        # Inner thick walls
        f'<path d="M 170 50 C 152 85, 152 155, 170 190" fill="none" stroke="#15803D" stroke-width="5"/>'
        f'<path d="M 190 50 C 208 85, 208 155, 190 190" fill="none" stroke="#15803D" stroke-width="5"/>'
        # Stomatal Pore
        f'<ellipse cx="180" cy="120" rx="{pore_rx}" ry="{pore_ry}" fill="{pore_fill}" stroke="{accent}" stroke-width="1.5"/>'
        # Chloroplasts in guard cells
        f'<circle cx="130" cy="95" r="5" fill="#4ADE80"/><circle cx="125" cy="135" r="5" fill="#4ADE80"/>'
        f'<circle cx="230" cy="95" r="5" fill="#4ADE80"/><circle cx="235" cy="135" r="5" fill="#4ADE80"/>'
        # Nuclei
        f'<circle cx="128" cy="115" r="7" fill="#FACC15"/><circle cx="232" cy="115" r="7" fill="#FACC15"/>'
        # Text annotations
        f'<text x="180" y="220" fill="#E2E8F0" font-size="11" text-anchor="middle">{turgor_text}</text>'
        f'</svg>'
    )


def _build_stem_cross_section_svg(seed: int) -> str:
    """Generates an inline vector SVG representing a dicot stem cross-section with vascular bundles in a ring."""
    r = random.Random(seed)
    bundles = 8
    cx, cy, r_ring = 180, 130, 75
    bundle_elements = []
    
    for i in range(bundles):
        angle = (2 * math.pi / bundles) * i
        bx = cx + r_ring * math.cos(angle)
        by = cy + r_ring * math.sin(angle)
        # Inner wedge xylem, outer phloem
        bundle_elements.append(
            f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="14" ry="9" transform="rotate({math.degrees(angle):.1f} {bx:.1f} {by:.1f})" '
            f'fill="#0284C7" stroke="#38BDF8" stroke-width="1.5"/>'
        )
    
    return (
        f'<svg viewBox="0 0 360 260" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="180" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Dicot Stem Cross-Section (Vascular Ring) [Seed {seed % 1000}]</text>'
        # Outer Epidermis & Cortex
        f'<circle cx="{cx}" cy="{cy}" r="110" fill="#1E293B" stroke="#64748B" stroke-width="3"/>'
        f'<circle cx="{cx}" cy="{cy}" r="96" fill="#334155" stroke="#475569" stroke-dasharray="3,3"/>'
        # Pith / Medulla
        f'<circle cx="{cx}" cy="{cy}" r="50" fill="#0F172A" stroke="#64748B" stroke-width="1.5"/>'
        # Vascular Bundles
        f'{"".join(bundle_elements)}'
        # Labels
        f'<text x="{cx}" y="{cy+4}" fill="#94A3B8" font-size="10" text-anchor="middle">Central Pith</text>'
        f'<text x="{cx}" y="248" fill="#CBD5E1" font-size="10" text-anchor="middle">Epidermis → Cortex → Ring of Vascular Bundles → Pith</text>'
        f'</svg>'
    )


def _build_root_cross_section_svg(seed: int) -> str:
    """Generates an inline vector SVG representing a dicot root cross-section with X-shaped xylem."""
    r = random.Random(seed)
    cx, cy = 180, 130
    return (
        f'<svg viewBox="0 0 360 260" width="100%" height="240" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="180" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Dicot Root Stele Cross-Section [Seed {seed % 1000}]</text>'
        # Epidermis & Root hairs
        f'<circle cx="{cx}" cy="{cy}" r="110" fill="#1E293B" stroke="#64748B" stroke-width="2"/>'
        # Endodermis ring
        f'<circle cx="{cx}" cy="{cy}" r="50" fill="#0F172A" stroke="#F59E0B" stroke-width="2.5"/>'
        # Xylem X-shape arms in the centre
        f'<rect x="{cx-7}" y="{cy-38}" width="14" height="76" rx="3" fill="#0284C7" stroke="#38BDF8" stroke-width="1.5"/>'
        f'<rect x="{cx-38}" y="{cy-7}" width="76" height="14" rx="3" fill="#0284C7" stroke="#38BDF8" stroke-width="1.5"/>'
        # Phloem bundles between xylem arms
        f'<circle cx="{cx-20}" cy="{cy-20}" r="9" fill="#10B981" stroke="#34D399" stroke-width="1"/>'
        f'<circle cx="{cx+20}" cy="{cy-20}" r="9" fill="#10B981" stroke="#34D399" stroke-width="1"/>'
        f'<circle cx="{cx-20}" cy="{cy+20}" r="9" fill="#10B981" stroke="#34D399" stroke-width="1"/>'
        f'<circle cx="{cx+20}" cy="{cy+20}" r="9" fill="#10B981" stroke="#34D399" stroke-width="1"/>'
        # Labels
        f'<text x="{cx}" y="248" fill="#CBD5E1" font-size="10" text-anchor="middle">Cruciform (X-Shaped) Xylem with Alternating Phloem</text>'
        f'</svg>'
    )


def _build_leaf_cross_section_svg(seed: int) -> str:
    """Generates an inline vector SVG representing a leaf cross-section showing mesophyll layers."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 380 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="190" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Dorsiventral Leaf Anatomy [Seed {seed % 1000}]</text>'
        # Waxy Cuticle & Upper Epidermis
        f'<rect x="30" y="32" width="320" height="8" fill="#38BDF8" opacity="0.6"/>'
        f'<rect x="30" y="40" width="320" height="24" fill="#334155" stroke="#64748B" stroke-width="1.5"/>'
        f'<text x="190" y="56" fill="#F8FAFC" font-size="10" text-anchor="middle">Upper Epidermis (Cuticle covered)</text>'
        # Palisade Mesophyll
        f'<rect x="30" y="66" width="320" height="55" fill="#15803D" stroke="#22C55E" stroke-width="1.5"/>'
        f'<text x="190" y="98" fill="#DCFCE7" font-size="11" font-weight="bold" text-anchor="middle">Palisade Mesophyll (Dense Chloroplasts)</text>'
        # Spongy Mesophyll with Air Spaces & Vein
        f'<rect x="30" y="123" width="320" height="60" fill="#166534" stroke="#15803D" stroke-width="1.5"/>'
        f'<circle cx="190" cy="153" r="22" fill="#0284C7" stroke="#38BDF8" stroke-width="2"/>'
        f'<text x="190" y="156" fill="#F0F9FF" font-size="9" text-anchor="middle">Vascular Bundle</text>'
        f'<circle cx="80" cy="150" r="10" fill="#0F172A" opacity="0.5"/><circle cx="300" cy="150" r="10" fill="#0F172A" opacity="0.5"/>'
        # Lower Epidermis & Guard cells / Stoma
        f'<rect x="30" y="185" width="130" height="24" fill="#334155" stroke="#64748B" stroke-width="1.5"/>'
        f'<rect x="220" y="185" width="130" height="24" fill="#334155" stroke="#64748B" stroke-width="1.5"/>'
        f'<ellipse cx="175" cy="197" rx="8" ry="10" fill="#16A34A" stroke="#22C55E"/>'
        f'<ellipse cx="205" cy="197" rx="8" ry="10" fill="#16A34A" stroke="#22C55E"/>'
        f'<text x="190" y="235" fill="#CBD5E1" font-size="10" text-anchor="middle">Lower Epidermis with Stomatal Pore & Guard Cells</text>'
        f'</svg>'
    )


# ============================================================================
# SUBSKILLS 01 TO 04: MERISTEMATIC TISSUES
# ============================================================================

def builder_01_plant_tissue_classification_meristematic_vs_permanent(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In plant histology, all plant tissues are fundamentally categorized into two main groups: "
        "**meristematic tissues** and **permanent tissues**. What is the key biological distinction between these two categories?"
    )
    correct = "Meristematic tissues consist of actively dividing, undifferentiated cells capable of mitosis, whereas permanent tissues consist of specialized, differentiated cells that have generally lost the ability to divide"
    distractors = [
        "Meristematic tissues are only found in dead woody bark, whereas permanent tissues are only found in soft leaves",
        "Meristematic tissues contain lignified cell walls with no cytoplasm, whereas permanent tissues have no cell walls",
        "Meristematic tissues transport water upwards, whereas permanent tissues transport glucose downwards",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_01",
        "archetype": "01_plant_tissue_classification_meristematic_vs_permanent",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "01_plant_tissue_classification_meristematic_vs_permanent",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["meristematic_vs_permanent_confusion", "cellular_differentiation_misunderstanding"],
        "hints": [
            "Think about which tissue is responsible for generating new cells through mitotic cell division.",
            "Permanent tissues arise from meristems once cells specialize (differentiate) for specific physiological roles.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Define meristematic tissue (actively dividing embryonic cells).\nStep 2: Define permanent tissue (differentiated, non-dividing mature cells).\nStep 3: Confirm distinction.",
        "solution_steps": [
            "Step 1: Identify meristematic cells as undifferentiated and dividing.",
            "Step 2: Contrast with permanent cells as specialized and non-dividing.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_02_apical_meristem_shoot_and_root_tip_growth(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    tip_type = r.choice(["shoot apex (terminal bud)", "root tip (behind root cap)"])
    prompt = (
        f"Where is **apical meristematic tissue** located when situated at the {tip_type}, "
        f"and what specific type of growth does it produce in the plant body?"
    )
    correct = "It is located at the growing terminal tips of roots and shoots, resulting in primary growth that increases the length or height of the plant"
    distractors = [
        "It is located exclusively in the bark of mature trees, resulting in secondary growth that increases stem girth",
        "It is located inside xylem vessels, resulting in the secretion of latex and resins",
        "It is located inside the seed coat, resulting in immediate anaerobic fermentation",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_02",
        "archetype": "02_apical_meristem_shoot_and_root_tip_growth",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "02_apical_meristem_shoot_and_root_tip_growth",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["apical_vs_lateral_meristem_confusion", "primary_growth_length_misunderstanding"],
        "hints": [
            "'Apical' comes from apex (tip or peak).",
            "Growth in length (vertical elongation) is known as primary growth.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Locate apical meristem at root/shoot apices.\nStep 2: Identify primary growth (elongation in length).\nStep 3: Confirm correct answer.",
        "solution_steps": [
            "Step 1: Identify apical meristem location at growth tips.",
            "Step 2: Connect apical meristem activity to primary growth in length.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_03_lateral_meristem_vascular_and_cork_cambium(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    meristem_name = r.choice(["vascular cambium", "cork cambium (phellogen)"])
    prompt = (
        f"In woody perennial dicotyledonous plants, **lateral meristems** such as the **{meristem_name}** "
        f"are responsible for which essential developmental process?"
    )
    correct = "Secondary growth, which causes the plant stem and root to increase in thickness, diameter, and girth over successive growing seasons"
    distractors = [
        "Primary elongation, which causes roots to penetrate deeper into underground bedrock",
        "Photoperiodic flowering induction, causing dormant flower buds to produce nectar",
        "Direct absorption of atmospheric nitrogen gas through stomatal pores",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_03",
        "archetype": "03_lateral_meristem_vascular_and_cork_cambium",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "03_lateral_meristem_vascular_and_cork_cambium",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["lateral_cambium_function_error", "secondary_growth_girth_confusion"],
        "hints": [
            "Lateral meristems run parallel to the long axis of stems and roots.",
            "Vascular cambium produces secondary xylem (wood) and secondary phloem, increasing stem girth.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify lateral meristems (vascular cambium, cork cambium).\nStep 2: Relate lateral meristem activity to secondary thickening (girth increase).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the role of lateral meristems in woody plants.",
            "Step 2: Contrast secondary growth in thickness with primary growth in length.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_04_meristematic_cell_adaptations_cytoplasm_nucleus(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "When examined under an electron microscope, which set of cytological characteristics correctly describes "
        "the structural adaptations of **meristematic cells** that facilitate rapid and continuous mitotic division?"
    )
    correct = "Small isodiametric cells with thin primary cellulose walls, dense cytoplasm, a disproportionately large nucleus, and small or absent vacuoles"
    distractors = [
        "Large elongated dead cells with heavily lignified secondary walls, perforated end plates, and completely hollow lumina",
        "Spindle-shaped cells containing massive central vacuoles that occupy 95% of cell volume and lack genetic nuclei",
        "Irregular cells with thick suberin deposits that prevent any intake of water or exchange of nutrients",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_04",
        "archetype": "04_meristematic_cell_adaptations_cytoplasm_nucleus",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "04_meristematic_cell_adaptations_cytoplasm_nucleus",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["meristem_cytological_features_error", "vacuole_presence_in_meristem_confusion"],
        "hints": [
            "Actively dividing cells must replicate DNA and divide quickly without thick rigid walls hindering mitosis.",
            "Large vacuoles provide turgor and rigidity to mature cells, which would impede rapid cell division.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Recall meristematic cell cytology (thin walls, dense cytoplasm, large nucleus).\nStep 2: Note small/absent vacuoles facilitating mitotic cell cleavage.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: List key cytological features of meristematic cells.",
            "Step 2: Explain why dense cytoplasm and thin walls assist rapid division.",
            f"Step 3: Conclude {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 05 TO 07: EPIDERMAL TISSUES
# ============================================================================

def builder_05_epidermis_waxy_cuticle_and_protection(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The **epidermis** forms the outermost protective boundary layer of leaves, young stems, and roots. "
        "What is the biochemical composition and primary physiological function of the **cuticle** secreted on the outer surface of leaf epidermal cells?"
    )
    correct = "It is a non-cellular layer composed of waxy cutin that acts as a waterproof barrier to prevent excessive transpirational water loss and protect against fungal pathogens"
    distractors = [
        "It is a living layer of cellulose fibres designed to absorb liquid rainfall directly into phloem sieve tubes",
        "It is a crystalline layer of calcium carbonate designed to attract insect pollinators by reflecting ultraviolet sunlight",
        "It is an enzyme-secreting layer that digests airborne dust particles into nitrates for cellular protein synthesis",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_05",
        "archetype": "05_epidermis_waxy_cuticle_and_protection",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "05_epidermis_waxy_cuticle_and_protection",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cuticle_composition_error", "epidermis_cuticle_waterproofing_misunderstanding"],
        "hints": [
            "Cutin is a hydrophobic (water-repelling) lipid polymer.",
            "Plants on land face the constant risk of desiccation (drying out).",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify cuticle as waxy cutin layer on epidermis.\nStep 2: Explain waterproofing role reducing cuticular transpiration.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the biochemical nature of the cuticle (waxy cutin).",
            "Step 2: Relate cuticle to water loss reduction and pathogen protection.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_06_epidermal_guard_cells_and_stomatal_mechanism(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    state = r.choice(["open", "closed"])
    stoma_svg = _build_stoma_svg(seed, state)
    prompt = (
        f"Observe the diagram of the epidermal stomatal apparatus showing the pore in the **{state}** state. "
        f"How do specialized **guard cells** differ from ordinary epidermal cells, and what causes the stomatal pore to {state}?"
    )
    if state == "open":
        correct = "Guard cells uniquely contain chloroplasts and have unevenly thickened walls (thick inner, thin outer); when water enters by osmosis, they become turgid, bowing outwards and pulling the pore open"
        distractors = [
            "Guard cells lack nuclei and when dehydrated they swell due to starch accumulation, forcing the pore open",
            "Guard cells are non-living dead cells that open when heated by direct sunlight through thermal expansion",
            "Guard cells absorb carbon dioxide gas until they burst, leaving an open hole in the epidermis",
        ]
    else:
        correct = "Guard cells lose water by osmosis during water stress or darkness, causing them to become flaccid; their inner thick walls straighten together, closing the stomatal pore to conserve water"
        distractors = [
            "Guard cells pump out all their cytoplasm into the xylem vessels, causing the cell walls to collapse permanently",
            "Guard cells divide mitotically to produce hundreds of daughter cells that physically plug the pore",
            "Guard cells secrete sticky lignin that seals the pore permanently, converting the leaf into bark",
        ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": stoma_svg,
        "title": f"Stomatal Apparatus ({state.title()})",
        "seed": seed,
    }
    return {
        "id": f"ls10_tiss_{seed}_06",
        "archetype": "06_epidermal_guard_cells_and_stomatal_mechanism",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "06_epidermal_guard_cells_and_stomatal_mechanism",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["guard_cell_turgor_mechanism_error", "stomatal_opening_closing_inversion"],
        "hints": [
            "Notice that unlike ordinary epidermal cells, guard cells contain photosynthetic chloroplasts.",
            "Turgid (water-filled) guard cells curve outwards because their inner walls facing the pore are thicker and less elastic.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify guard cell adaptations (chloroplasts, asymmetric wall thickening).\nStep 2: Relate turgor pressure changes to pore state ({state}).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Contrast guard cells with typical epidermal cells.",
            "Step 2: Detail osmotic water movement and cell wall bowing.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_07_epidermal_trichomes_and_root_hairs(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    structure = r.choice(["trichomes (leaf hairs)", "root hairs"])
    if structure == "trichomes (leaf hairs)":
        prompt = (
            "Certain plant leaves possess abundant microscopic epidermal projections termed **trichomes** (leaf hairs). "
            "What physiological advantages do trichomes provide to xerophytic (dry-adapted) plants?"
        )
        correct = "They trap a boundary layer of humid air close to the stomata, reducing the water vapour concentration gradient to limit transpiration, and deter insect herbivores"
        distractors = [
            "They absorb gaseous carbon monoxide directly from industrial smoke to synthesize sucrose",
            "They anchor the leaf firmly into surrounding soil so that heavy winds cannot blow the branches away",
            "They function as miniature magnifying glasses to ignite dry grass and clear competitive undergrowth",
        ]
    else:
        prompt = (
            "In plant roots, the epidermal cells in the zone of maturation form elongated lateral extensions known as **root hairs**. "
            "How does the structural specialization of root hairs facilitate their primary physiological function?"
        )
        correct = "They vastly increase the absorptive surface area of the root epidermis in intimate contact with soil water films, accelerating osmosis and mineral ion uptake"
        distractors = [
            "They secrete thick impermeable lignin that protects root cells from absorbing harmful mineral salts",
            "They provide mechanical propulsion to push root tips through compressed rock strata",
            "They photosynthesise underground sugars in the complete absence of sunlight",
        ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_07",
        "archetype": "07_epidermal_trichomes_and_root_hairs",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "07_epidermal_trichomes_and_root_hairs",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["epidermal_outgrowths_function_error", "root_hair_surface_area_misunderstanding"],
        "hints": [
            f"Consider where {structure} are located and what environmental challenge they address.",
            "Root hairs maximize surface area for absorption; leaf trichomes reduce water loss and protect against grazing.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify structure ({structure}).\nStep 2: Relate structure to surface area / microclimate adaptation.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: State the function of {structure}.",
            "Step 2: Explain structural adaptation (surface area expansion or boundary layer trapping).",
            f"Step 3: Conclude {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 08 TO 10: GROUND TISSUES - PARENCHYMA
# ============================================================================

def builder_08_parenchyma_structure_and_thin_cell_walls(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Parenchyma** is the most abundant and versatile ground tissue in plants. "
        "Which set of histological features uniquely distinguishes unspecialized parenchyma cells when viewed in transverse section?"
    )
    correct = "Living isodiametric (spherical or polyhedral) cells with thin primary cellulose cell walls, large central vacuoles, and prominent intercellular air spaces"
    distractors = [
        "Dead elongated cells with uniformly lignified secondary walls, no living protoplast, and zero intercellular spaces",
        "Living cells with unevenly thickened primary walls concentrated specifically at the corners of adjoining cells",
        "Hollow tubal conduits with missing cross walls and spirally reinforced lignin bands",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_08",
        "archetype": "08_parenchyma_structure_and_thin_cell_walls",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "08_parenchyma_structure_and_thin_cell_walls",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["parenchyma_histology_error", "intercellular_air_spaces_misunderstanding"],
        "hints": [
            "Parenchyma cells are unspecialized, living packaging cells.",
            "They possess thin primary walls (cellulose only, no lignin) and distinct gaps (intercellular air spaces) between cells.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify parenchyma characteristics (living, thin cellulose walls, large vacuole).\nStep 2: Note presence of intercellular air spaces for gas exchange.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Describe parenchyma cell morphology.",
            "Step 2: Contrast with collenchyma (corner thickenings) and sclerenchyma (lignified walls).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_09_parenchyma_modifications_chlorenchyma_photosynthesis(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "When parenchyma tissue contains abundant **chloroplasts** and is actively specialized for **photosynthesis**, "
        "what specific botanical term is applied to this tissue, and where is it predominantly located?"
    )
    correct = "**Chlorenchyma**, predominantly located in the mesophyll layers (palisade and spongy) of leaves and in the outer cortex of green herbaceous stems"
    distractors = [
        "**Aerenchyma**, predominantly located inside submerged anchor roots to store heavy minerals",
        "**Sclerenchyma**, predominantly located in the hard shells of nuts and fruit stones",
        "**Collenchyma**, predominantly located inside the vascular cambium to generate secondary wood",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_09",
        "archetype": "09_parenchyma_modifications_chlorenchyma_photosynthesis",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "09_parenchyma_modifications_chlorenchyma_photosynthesis",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["chlorenchyma_definition_error", "collenchyma_vs_chlorenchyma_confusion"],
        "hints": [
            "Notice the prefix 'chlor-' relates to chlorophyll / chloroplasts.",
            "Do not confuse chlorenchyma (photosynthetic parenchyma) with collenchyma (support tissue with corner thickenings).",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify chloroplast-containing parenchyma as chlorenchyma.\nStep 2: Locate chlorenchyma in leaf mesophyll (palisade and spongy).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Name the modified parenchyma tissue (chlorenchyma).",
            "Step 2: Identify its primary function (photosynthesis) and anatomical location.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_10_parenchyma_modifications_aerenchyma_and_storage(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    variant = r.choice(["aerenchyma in aquatic plants", "storage parenchyma in tubers"])
    if "aerenchyma" in variant:
        prompt = (
            "Hydrophytes (aquatic plants like water lilies) possess a specialized modification of parenchyma known as **aerenchyma**. "
            "What is the structural specialization of aerenchyma and how does it benefit aquatic plants?"
        )
        correct = "It features enlarged, interconnected air-filled cavities that provide positive buoyancy to keep photosynthetic leaves afloat and facilitate internal gas exchange"
        distractors = [
            "It consists of solid rock-like stone cells that anchor the plant to muddy riverbeds against flash floods",
            "It is completely devoid of cell walls, allowing water to flow unobstructed through the cytoplasm",
            "It secretes stinging acids to kill herbivorous fish and aquatic snails",
        ]
    else:
        prompt = (
            "In plant storage organs such as potato tubers (*Solanum tuberosum*) and cassava roots, parenchyma cells are modified for nutrient storage. "
            "Which intracellular organelles and biochemical polymers dominate these **storage parenchyma** cells?"
        )
        correct = "They are packed with **leucoplasts (amyloplasts)** that store insoluble **starch granules** as an energy reserve for dormancy and regrowth"
        distractors = [
            "They are packed with chloroplasts synthesizing gaseous oxygen stored under high pressure",
            "They are filled with concentrated hydrochloric acid to digest surrounding soil minerals directly",
            "They contain haemoglobin molecules that transport animal hormones throughout the vascular system",
        ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_10",
        "archetype": "10_parenchyma_modifications_aerenchyma_and_storage",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "10_parenchyma_modifications_aerenchyma_and_storage",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["aerenchyma_function_error", "storage_parenchyma_starch_misunderstanding"],
        "hints": [
            "Aerenchyma has large air spaces (aer = air) aiding buoyancy and oxygen diffusion in submerged organs.",
            "Storage parenchyma houses leucoplasts/amyloplasts filled with starch.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify parenchyma modification ({variant}).\nStep 2: Relate structural modification to physiological adaptation.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify the parenchyma specialization.",
            "Step 2: Explain structural adaptation (air chambers or amyloplast starch storage).",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 11 TO 12: GROUND TISSUES - COLLENCHYMA
# ============================================================================

def builder_11_collenchyma_uneven_corner_wall_thickenings(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "When studying plant histology under a compound light microscope, a learner observes living cells "
        "with primary cell walls that are **unevenly thickened**, with dense cellulose and pectin deposits concentrated "
        "specifically at the **corners (junctions)** where adjacent cells meet. Which tissue is being observed?"
    )
    correct = "**Collenchyma tissue**"
    distractors = [
        "**Sclerenchyma tissue**",
        "**Xylem vessels**",
        "**Meristematic tissue**",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_11",
        "archetype": "11_collenchyma_uneven_corner_wall_thickenings",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "11_collenchyma_uneven_corner_wall_thickenings",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["collenchyma_corner_thickenings_error", "collenchyma_vs_sclerenchyma_confusion"],
        "hints": [
            "Notice that the cells are living and the wall thickening is uneven and restricted to corners.",
            "Sclerenchyma has uniformly thick, lignified secondary walls and is dead at maturity.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": "Step 1: Identify diagnostic feature: uneven corner primary wall thickenings.\nStep 2: Confirm living protoplast with cellulose/pectin.\nStep 3: Identify tissue as collenchyma.",
        "solution_steps": [
            "Step 1: Note uneven corner wall thickenings.",
            "Step 2: Rule out sclerenchyma (uniform lignified walls) and parenchyma (thin walls).",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_12_collenchyma_flexible_mechanical_support(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    example = r.choice(["celery stalk petioles (*Apium graveolens*)", "young growing herbaceous stems and leaf petioles"])
    prompt = (
        f"In {example}, strings of collenchyma run longitudinally beneath the epidermis. "
        f"Why is collenchyma uniquely adapted to provide **flexible mechanical support** without restricting plant growth?"
    )
    correct = "Because collenchyma cells remain living with non-lignified, plastic primary walls that can bend with wind stress without snapping and can elongate as the organ grows"
    distractors = [
        "Because collenchyma cells are completely rigid dead tubes filled with solid calcium metal",
        "Because collenchyma cells secrete digestive enzymes that dissolve nearby insect larvae",
        "Because collenchyma cells have no cell walls, allowing them to stretch infinitely like rubber bands",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_12",
        "archetype": "12_collenchyma_flexible_mechanical_support",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "12_collenchyma_flexible_mechanical_support",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["collenchyma_flexibility_mechanism_error", "lignin_presence_in_collenchyma_myth"],
        "hints": [
            "Unlike sclerenchyma, collenchyma contains NO lignin; its walls are cellulose and pectin.",
            "This gives collenchyma tensile strength combined with elasticity and elongation capability.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Recall collenchyma cell wall properties (living, unlignified, plastic).\nStep 2: Relate to flexible support in elongating organs.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Explain why collenchyma provides flexible mechanical support.",
            "Step 2: Highlight absence of rigid lignin and retention of living protoplast.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 13 TO 14: GROUND TISSUES - SCLERENCHYMA
# ============================================================================

def builder_13_sclerenchyma_lignified_secondary_walls(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Sclerenchyma** is the principal rigid mechanical supporting tissue of mature plant organs. "
        "What two diagnostic histological criteria definitively distinguish mature sclerenchyma cells from parenchyma and collenchyma?"
    )
    correct = "They possess uniformly thickened, heavily lignified secondary cell walls and are non-living (dead) at functional maturity, lacking cytoplasm, nucleus, or organelles"
    distractors = [
        "They have thin unlignified primary walls and contain hundreds of active photosynthetic chloroplasts",
        "They have living amoeboid nuclei that crawl between adjacent vascular bundles",
        "They have elastic pectin walls that dissolve during rainstorms to release water into the air",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_13",
        "archetype": "13_sclerenchyma_lignified_secondary_walls",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "13_sclerenchyma_lignified_secondary_walls",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["sclerenchyma_lignin_dead_criteria_error", "sclerenchyma_living_state_misconception"],
        "hints": [
            "Lignin is an impermeable, rigid polymer that encases the secondary wall.",
            "Once lignification is complete, nutrients cannot diffuse into the cell, leading to programmed cell death.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify sclerenchyma wall composition (lignin in secondary wall).\nStep 2: Note functional state at maturity (dead, hollow lumen).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the chemical composition of sclerenchyma secondary walls (lignin).",
            "Step 2: Confirm that mature sclerenchyma cells are dead.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_14_sclerenchyma_fibres_vs_sclereids_stone_cells(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    type_choice = r.choice(["sclerenchyma fibres", "sclereids (stone cells)"])
    if type_choice == "sclerenchyma fibres":
        prompt = (
            "Sclerenchyma exists in two distinct cellular forms: **fibres** and **sclereids**. "
            "Which morphological description accurately characterizes **sclerenchyma fibres** as found in flax, hemp, and vascular bundle caps?"
        )
        correct = "Long, slender, tapering cells occurring in overlapping bundles with narrow lumina and high tensile strength"
        distractors = [
            "Short, roughly isodiametric or branched cells that give gritty texture to pear fruit flesh",
            "Broad disc-shaped living cells with thousands of cilia beating to circulate sap",
            "Spherical thin-walled cells specialized for storing dissolved starch grains",
        ]
    else:
        prompt = (
            "When eating a ripe pear (*Pyrus communis*), one experiences a gritty mouthfeel caused by clusters of **sclereids (stone cells)**. "
            "How do sclereids differ structurally from sclerenchyma fibres?"
        )
        correct = "Sclereids are short, roughly isodiametric or irregularly branched cells with extremely thick, heavily pitted lignified walls, whereas fibres are long, slender, and tapering"
        distractors = [
            "Sclereids are thin-walled photosynthetic cells, whereas fibres are completely hollow water tubes",
            "Sclereids are actively dividing embryonic cells, whereas fibres are dead bark cells",
            "Sclereids contain contractile muscle filaments, whereas fibres contain nerve axons",
        ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_14",
        "archetype": "14_sclerenchyma_fibres_vs_sclereids_stone_cells",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "14_sclerenchyma_fibres_vs_sclereids_stone_cells",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["fibres_vs_sclereids_morphology_error", "stone_cells_pear_identification_misconception"],
        "hints": [
            "Fibres are elongated and provide tensile strength (used in textiles like linen).",
            "Sclereids (stone cells) are short, stout, and provide hardness (in nut shells and pear flesh).",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify target sclerenchyma type ({type_choice}).\nStep 2: Describe morphology (fibres = elongated tapering; sclereids = isodiametric stone cells).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Contrast fibre morphology with sclereid morphology.",
            "Step 2: Connect sclereids to pear gritty texture and nut shells.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 15 TO 17: VASCULAR TISSUES - XYLEM
# ============================================================================

def builder_15_xylem_vessel_elements_structure_and_perforations(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In angiosperms (flowering plants), **xylem vessels** provide an exceptionally efficient pathway for water conduction. "
        "Which developmental and structural adaptations allow xylem vessel elements to transport water with minimal hydraulic resistance?"
    )
    correct = "Individual vessel elements align end-to-end; their transverse end walls dissolve to form continuous open perforated tubes, and their protoplasts die, leaving a hollow non-living lumen"
    distractors = [
        "Vessel elements remain living with dense cytoplasm and actively pump water molecules using ATP ion pumps across every cell boundary",
        "Vessel elements are completely flexible non-lignified balloons that expand and contract rhythmically like human veins",
        "Vessel elements contain sieve plates with companion cells regulating cytoplasmic streaming",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_15",
        "archetype": "15_xylem_vessel_elements_structure_and_perforations",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "15_xylem_vessel_elements_structure_and_perforations",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["xylem_vessel_end_wall_dissolution_error", "xylem_living_state_misunderstanding"],
        "hints": [
            "Think about a plumbing pipe: cross walls would obstruct rapid water flow.",
            "End walls perforate or dissolve completely, creating uninterrupted pipelines.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify xylem vessel formation (end-to-end alignment).\nStep 2: Note end wall dissolution and loss of living protoplast.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Explain vessel element maturation.",
            "Step 2: Highlight end-wall breakdown and hollow dead lumen.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_16_xylem_tracheids_tapering_ends_and_pits(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In addition to vessels, xylem tissue contains **tracheids**. "
        "How do tracheids differ structurally from vessel elements, and how does water move between adjacent tracheids?"
    )
    correct = "Tracheids are elongated cells with tapering, closed overlapping end walls; water moves laterally between adjacent tracheids through bordered pits in their lignified secondary walls"
    distractors = [
        "Tracheids have completely dissolved end walls forming wide hollow barrels, and contain living companion cells",
        "Tracheids are spherical living cells that store starch in the central pith",
        "Tracheids transport organic sucrose downwards using ATP pumps",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_16",
        "archetype": "16_xylem_tracheids_tapering_ends_and_pits",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "16_xylem_tracheids_tapering_ends_and_pits",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["tracheids_vs_vessels_structure_error", "pit_lateral_water_transfer_misunderstanding"],
        "hints": [
            "Tracheids have closed, tapering ends (they are the sole water conduits in gymnosperms like pines).",
            "Water must pass laterally through pit pairs where the secondary wall is absent.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Contrast tracheids (tapering, closed ends) with vessels (open perforated ends).\nStep 2: Identify bordered pits as lateral conduction routes.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Describe tracheid morphology (tapering overlapping ends).",
            "Step 2: Explain role of pits in lateral water movement.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_17_xylem_lignin_patterns_annular_spiral_pitted(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    pattern = r.choice(["annular (ring-like)", "spiral (helical)", "pitted / reticulate"])
    prompt = (
        f"Under high magnification, xylem vessels exhibit distinctive secondary wall thickening patterns, including **{pattern}** deposits of lignin. "
        f"What is the crucial physiological importance of these lignified thickenings during active daytime transpiration?"
    )
    correct = "They provide immense mechanical rigidity that prevents the hollow xylem vessels from collapsing inward (imploding) under the extreme negative pressure (suction tension) of the transpiration stream"
    distractors = [
        "They prevent water from freezing inside the stem during sub-zero winter nights by generating chemical heat",
        "They attract subterranean earthworms to aerate the soil around the taproot",
        "They convert excess water into glucose through reverse photosynthesis",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_17",
        "archetype": "17_xylem_lignin_patterns_annular_spiral_pitted",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "17_xylem_lignin_patterns_annular_spiral_pitted",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["xylem_lignin_patterns_function_error", "implosion_prevention_tension_misunderstanding"],
        "hints": [
            "Transpiration pulls water upward under massive negative hydrostatic pressure (suction).",
            "Just like a reinforced vacuum hose, xylem walls need rigid lignin rings/spirals so they do not collapse inward.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Recognize lignin deposition patterns (annular, spiral, pitted).\nStep 2: Connect lignin rigidity to resisting inward collapse under transpirational pull.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify the role of lignin wall patterns.",
            "Step 2: Relate to negative tension in transpiration stream.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 18 TO 20: VASCULAR TISSUES - PHLOEM
# ============================================================================

def builder_18_phloem_sieve_tube_elements_and_sieve_plates(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "**Phloem tissue** conducts manufactured organic food (sucrose and amino acids) throughout the plant via translocation. "
        "Which set of structural characteristics accurately describes mature **sieve tube elements**?"
    )
    correct = "Living elongated cells with thin cellulose walls, lacking a nucleus and vacuole at functional maturity, and separated by transverse end walls perforated with pores called **sieve plates**"
    distractors = [
        "Dead hollow tubes with heavily lignified walls and completely dissolved end walls with zero pores",
        "Immobile spherical stone cells that secrete waxy cutin into the vascular cambium",
        "Dividing embryonic cells with dense cytoplasm and disproportionately large nuclei",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_18",
        "archetype": "18_phloem_sieve_tube_elements_and_sieve_plates",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "18_phloem_sieve_tube_elements_and_sieve_plates",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["sieve_tube_living_state_misunderstanding", "sieve_plate_perforations_error"],
        "hints": [
            "Unlike xylem vessels, sieve tube elements are LIVING cells, but they discard their nucleus/vacuole to reduce resistance to sap flow.",
            "Their end walls have sieve plates resembling fine strainers with cytoplasmic strands running through.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify sieve tube features (living, enucleated at maturity, thin walls).\nStep 2: Identify perforated end walls as sieve plates.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State sieve tube element cellular adaptations.",
            "Step 2: Contrast with xylem vessels (dead vs living).",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_19_phloem_companion_cells_and_plasmodesmata(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Because mature sieve tube elements lack a nucleus, ribosomes, and large vacuoles, they depend entirely on adjacent **companion cells**. "
        "How do companion cells maintain the viability of sieve tubes, and by what structural channels are they connected?"
    )
    correct = "Companion cells possess a prominent nucleus, abundant mitochondria, and dense cytoplasm, providing metabolic support and active loading of sucrose via microscopic cytoplasmic channels called **plasmodesmata**"
    distractors = [
        "Companion cells are dead lignified shields connected by open bordered pits that pump water into xylem",
        "Companion cells digest damaged sieve tube elements through phagocytosis and replace them with bark",
        "Companion cells secrete toxic poisons through cuticular pores to protect phloem sap from aphids",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_19",
        "archetype": "19_phloem_companion_cells_and_plasmodesmata",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "19_phloem_companion_cells_and_plasmodesmata",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["companion_cell_function_error", "plasmodesmata_connection_misunderstanding"],
        "hints": [
            "Companion cells act as the 'life-support system' and 'metabolic engine' for enucleated sieve tubes.",
            "Plasmodesmata are microscopic cytoplasmic bridges linking plant cell protoplasts.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Recognize companion cell structure (prominent nucleus, mitochondria, dense cytoplasm).\nStep 2: Identify plasmodesmata as cytoplasmic bridges.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Describe companion cell metabolic role.",
            "Step 2: Identify plasmodesmata channels for sucrose loading.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_20_xylem_vs_phloem_structural_functional_comparison(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Which row in the comparative matrix correctly summarizes the fundamental differences between **xylem** and **phloem** tissues?"
    )
    correct = "Xylem: Non-living at maturity, transports water & minerals unidirectionally (upwards), cell walls heavily lignified; Phloem: Living at maturity, translocates dissolved sucrose bidirectionally (sources to sinks), cell walls cellulosic"
    distractors = [
        "Xylem: Living cells with thin walls, transports sugars downwards; Phloem: Dead tubes with lignified walls, transports water upwards",
        "Xylem: Transports hormones bidirectionally, contains companion cells; Phloem: Transports air bubbles, contains bordered pits",
        "Xylem: Found only in flower petals, non-vascular; Phloem: Found only in root tips, meristematic",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_20",
        "archetype": "20_xylem_vs_phloem_structural_functional_comparison",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "20_xylem_vs_phloem_structural_functional_comparison",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["xylem_phloem_translocation_direction_error", "xylem_phloem_living_dead_confusion"],
        "hints": [
            "Xylem = Water + Minerals, unidirectional (soil -> leaves), dead & lignified.",
            "Phloem = Sucrose + Amino acids, bidirectional (source -> sink), living & non-lignified.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Contrast conducting substance (water vs sucrose).\nStep 2: Contrast direction (unidirectional up vs bidirectional source-to-sink).\nStep 3: Contrast living status (dead vs living). Confirm {correct}.",
        "solution_steps": [
            "Step 1: Compare xylem and phloem transport cargo and direction.",
            "Step 2: Compare cell wall chemistry and living status.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 21 TO 25: ANATOMY CROSS-SECTIONS & INTEGRATION
# ============================================================================

def builder_21_dicot_stem_cross_section_vascular_bundle_layout(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    stem_svg = _build_stem_cross_section_svg(seed)
    prompt = (
        "Observe the transverse section (cross-section) of a typical herbaceous **dicotyledonous stem**. "
        "What is the characteristic spatial arrangement of the vascular bundles, and how are xylem and phloem oriented within each bundle?"
    )
    correct = "Vascular bundles are arranged in a distinct concentric ring around a central pith; within each bundle, xylem faces the inside (centre), phloem faces the outside, with vascular cambium between them"
    distractors = [
        "Vascular bundles are scattered randomly throughout the entire ground tissue without any ring organization, with xylem facing the outside",
        "Vascular bundles form a single solid central core with no pith, and phloem completely surrounds the outer epidermis",
        "Xylem and phloem alternate in separate standalone radiating arms with no cambium present",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": stem_svg,
        "title": "Dicot Stem Cross-Section",
        "seed": seed,
    }
    return {
        "id": f"ls10_tiss_{seed}_21",
        "archetype": "21_dicot_stem_cross_section_vascular_bundle_layout",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "21_dicot_stem_cross_section_vascular_bundle_layout",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["dicot_stem_ring_arrangement_error", "xylem_internal_phloem_external_inversion"],
        "hints": [
            "In dicot stems, vascular bundles form a tidy circle (ring) enclosing a central pith.",
            "Within each bundle: Xylem = Internal (X-In), Phloem = External (Ph-Out), with Cambium sandwiched in between.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify dicot stem ring pattern.\nStep 2: Note xylem orientation towards the inside and phloem towards the outside.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State bundle arrangement in dicot stems (ring pattern).",
            "Step 2: Orient xylem (internal) and phloem (external) with cambium.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_22_dicot_root_cross_section_central_stele_xylem_cross(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    root_svg = _build_root_cross_section_svg(seed)
    prompt = (
        "Observe the transverse section through the central stele (vascular cylinder) of a young **dicotyledonous root**. "
        "What diagnostic morphological pattern does the primary xylem form in the centre, and where are the phloem strands located?"
    )
    correct = "The primary xylem forms a central solid cross or star shape (cruciform arrangement with 3 to 5 radiating arms), with phloem patches located in the bays between the xylem arms"
    distractors = [
        "The primary xylem forms a hollow ring surrounding a massive soft parenchyma pith, with phloem scattered in the epidermis",
        "Xylem and phloem are arranged in concentric rings of alternating single-celled layers with no star pattern",
        "Phloem forms a solid square in the centre and xylem is restricted exclusively to the outer root hairs",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": root_svg,
        "title": "Dicot Root Stele Cross-Section",
        "seed": seed,
    }
    return {
        "id": f"ls10_tiss_{seed}_22",
        "archetype": "22_dicot_root_cross_section_central_stele_xylem_cross",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "22_dicot_root_cross_section_central_stele_xylem_cross",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["dicot_root_stele_x_shape_error", "root_vs_stem_stele_confusion"],
        "hints": [
            "In a dicot root, there is NO central pith; xylem forms an X or star in the very centre.",
            "Phloem bundles nestle in the indentations between the radiating arms of xylem.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify dicot root stele features (no central pith).\nStep 2: Note cruciform (X-shaped) central xylem core.\nStep 3: Confirm phloem strands in bays between xylem arms. Conclude {correct}.",
        "solution_steps": [
            "Step 1: Identify the diagnostic X-shaped xylem in dicot root.",
            "Step 2: Note phloem placement alternating with xylem arms.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_23_plant_ground_tissue_comparative_identification(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    mystery = r.choice([
        ("Parenchyma", "thin, uniform primary cellulose walls, large central vacuole, intercellular spaces, living protoplast"),
        ("Collenchyma", "unevenly thickened primary cellulose/pectin walls concentrated at cell corners, living protoplast, no intercellular spaces"),
        ("Sclerenchyma", "uniformly thickened heavily lignified secondary cell walls, dead at maturity, empty narrow lumen"),
    ])
    tissue_name, desc = mystery
    prompt = (
        f"A botanist prepares an unstained thin section of plant tissue and notes the following microscopic features:\n"
        f"**'{desc}'**.\n\n"
        f"Based on these diagnostic histological characteristics, which ground tissue is present?"
    )
    correct = tissue_name
    distractors = [t for t in ["Parenchyma", "Collenchyma", "Sclerenchyma", "Xylem vessels"] if t != tissue_name][:3]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_23",
        "archetype": "23_plant_ground_tissue_comparative_identification",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "23_plant_ground_tissue_comparative_identification",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["ground_tissue_comparative_identification_error", "cell_wall_thickening_distinction_failure"],
        "hints": [
            "Check cell wall thickness and uniformity: thin primary, corner-thickened, or uniformly lignified secondary walls.",
            "Check whether the cells retain a living protoplast or are dead and hollow at functional maturity.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Analyze diagnostic features: {desc}.\nStep 2: Match to ground tissue characteristics.\nStep 3: Conclude {correct}.",
        "solution_steps": [
            "Step 1: Match wall thickening and living status.",
            f"Step 2: Conclude {correct}.",
            f"Step 3: Confirm {correct}.",
        ],
    }


def builder_24_leaf_cross_section_tissue_integration_photosynthesis(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    leaf_svg = _build_leaf_cross_section_svg(seed)
    prompt = (
        "Observe the transverse section of a dorsiventral dicotyledonous leaf. "
        "Which tissue layer is positioned directly beneath the upper epidermis, features columnar cells tightly packed "
        "with the highest concentration of chloroplasts, and is the primary site of photosynthesis?"
    )
    correct = "**Palisade mesophyll (palisade parenchyma)**"
    distractors = [
        "**Spongy mesophyll** with irregular cells and vast air spaces",
        "**Lower epidermis** with stomatal pores and trichomes",
        "**Vascular bundle sheath** with sclerenchyma fibres",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": leaf_svg,
        "title": "Dorsiventral Leaf Anatomy",
        "seed": seed,
    }
    return {
        "id": f"ls10_tiss_{seed}_24",
        "archetype": "24_leaf_cross_section_tissue_integration_photosynthesis",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "24_leaf_cross_section_tissue_integration_photosynthesis",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["palisade_vs_spongy_mesophyll_confusion", "leaf_tissue_zonation_error"],
        "hints": [
            "Palisade cells are elongated columns oriented perpendicular to the upper surface to maximize light capture.",
            "Spongy mesophyll lies below palisade cells and features air spaces for gas diffusion.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Locate tissue beneath upper epidermis.\nStep 2: Identify columnar cell shape and high chloroplast density.\nStep 3: Conclude palisade mesophyll. Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify palisade mesophyll as the main photosynthetic layer.",
            "Step 2: Contrast with spongy mesophyll (gas exchange).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_25_plant_tissue_water_transport_pathway_soil_to_leaf(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In the integrated plant body, water absorbed from soil solution travels across several distinct root tissues "
        "before entering the xylem vessels. What is the correct anatomical sequence of tissues traversed by a water molecule?"
    )
    correct = "Root hair (Epidermis) → Root Cortex (Parenchyma) → Endodermis (Casparian strip) → Pericycle → Xylem vessels"
    distractors = [
        "Xylem vessels → Endodermis → Root Cortex → Root hair → Stem Pith",
        "Phloem sieve tubes → Epidermis → Palisade mesophyll → Collenchyma",
        "Cork cambium → Medullary rays → Guard cells → Companion cells",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_tiss_{seed}_25",
        "archetype": "25_plant_tissue_water_transport_pathway_soil_to_leaf",
        "topic": "Plant and animal tissues",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "25_plant_tissue_water_transport_pathway_soil_to_leaf",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["water_pathway_sequence_inversion", "endodermis_casparian_strip_order_error"],
        "hints": [
            "Water enters through root hairs on the epidermis, crosses the cortex parenchyma, meets the endodermal gatekeeper, crosses pericycle, and enters xylem.",
            "Remember: Epidermis -> Cortex -> Endodermis -> Pericycle -> Xylem.",
            "Match the tissue's cell wall thickness, living/dead status, and structural adaptation to its physiological role to rule out distractors.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Trace water entry from soil into root hair.\nStep 2: Move centripetally through cortex parenchyma.\nStep 3: Cross endodermis (via symplast past Casparian strip) and pericycle into xylem vessels. Confirm {correct}.",
        "solution_steps": [
            "Step 1: List root tissue layers from exterior to vascular core.",
            "Step 2: Confirm sequence: Epidermis -> Cortex -> Endodermis -> Pericycle -> Xylem.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# EXPORT DICTIONARY
# ============================================================================

BUILDERS_01_25 = {
    "01_plant_tissue_classification_meristematic_vs_permanent": builder_01_plant_tissue_classification_meristematic_vs_permanent,
    "02_apical_meristem_shoot_and_root_tip_growth": builder_02_apical_meristem_shoot_and_root_tip_growth,
    "03_lateral_meristem_vascular_and_cork_cambium": builder_03_lateral_meristem_vascular_and_cork_cambium,
    "04_meristematic_cell_adaptations_cytoplasm_nucleus": builder_04_meristematic_cell_adaptations_cytoplasm_nucleus,
    "05_epidermis_waxy_cuticle_and_protection": builder_05_epidermis_waxy_cuticle_and_protection,
    "06_epidermal_guard_cells_and_stomatal_mechanism": builder_06_epidermal_guard_cells_and_stomatal_mechanism,
    "07_epidermal_trichomes_and_root_hairs": builder_07_epidermal_trichomes_and_root_hairs,
    "08_parenchyma_structure_and_thin_cell_walls": builder_08_parenchyma_structure_and_thin_cell_walls,
    "09_parenchyma_modifications_chlorenchyma_photosynthesis": builder_09_parenchyma_modifications_chlorenchyma_photosynthesis,
    "10_parenchyma_modifications_aerenchyma_and_storage": builder_10_parenchyma_modifications_aerenchyma_and_storage,
    "11_collenchyma_uneven_corner_wall_thickenings": builder_11_collenchyma_uneven_corner_wall_thickenings,
    "12_collenchyma_flexible_mechanical_support": builder_12_collenchyma_flexible_mechanical_support,
    "13_sclerenchyma_lignified_secondary_walls": builder_13_sclerenchyma_lignified_secondary_walls,
    "14_sclerenchyma_fibres_vs_sclereids_stone_cells": builder_14_sclerenchyma_fibres_vs_sclereids_stone_cells,
    "15_xylem_vessel_elements_structure_and_perforations": builder_15_xylem_vessel_elements_structure_and_perforations,
    "16_xylem_tracheids_tapering_ends_and_pits": builder_16_xylem_tracheids_tapering_ends_and_pits,
    "17_xylem_lignin_patterns_annular_spiral_pitted": builder_17_xylem_lignin_patterns_annular_spiral_pitted,
    "18_phloem_sieve_tube_elements_and_sieve_plates": builder_18_phloem_sieve_tube_elements_and_sieve_plates,
    "19_phloem_companion_cells_and_plasmodesmata": builder_19_phloem_companion_cells_and_plasmodesmata,
    "20_xylem_vs_phloem_structural_functional_comparison": builder_20_xylem_vs_phloem_structural_functional_comparison,
    "21_dicot_stem_cross_section_vascular_bundle_layout": builder_21_dicot_stem_cross_section_vascular_bundle_layout,
    "22_dicot_root_cross_section_central_stele_xylem_cross": builder_22_dicot_root_cross_section_central_stele_xylem_cross,
    "23_plant_ground_tissue_comparative_identification": builder_23_plant_ground_tissue_comparative_identification,
    "24_leaf_cross_section_tissue_integration_photosynthesis": builder_24_leaf_cross_section_tissue_integration_photosynthesis,
    "25_plant_tissue_water_transport_pathway_soil_to_leaf": builder_25_plant_tissue_water_transport_pathway_soil_to_leaf,
}

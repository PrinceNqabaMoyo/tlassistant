"""Grade 11 Life Sciences: Animal Nutrition Question Generator.

Fully aligned with South African National Curriculum Standards:
- Grade 11 Term 2 Topic: Animal Nutrition
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Vector 2D / Graph diagram specs (inline SVG diagrams with seed variation) and curated plates.
- Zero LLM calls, 100% deterministic SymPy/Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_animal_nutrition_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls11_animal_nutrition_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "villus": "23_intestinal_villus_histological_structure_and_epithelial_layers",
    "villus_and_macroscopic_anatomy": "23_intestinal_villus_histological_structure_and_epithelial_layers",
    "intestinal_villus": "23_intestinal_villus_histological_structure_and_epithelial_layers",
    "digestive": "10_stomach_anatomy_cardiac_and_pyloric_sphincter_gating",
    "digestive_system": "10_stomach_anatomy_cardiac_and_pyloric_sphincter_gating",
    "human_digestive_system": "10_stomach_anatomy_cardiac_and_pyloric_sphincter_gating",
    "dentition": "02_herbivore_dentition_diastema_horny_pad_ridged_molars",
    "dentition_dietary_adaptations": "02_herbivore_dentition_diastema_horny_pad_ridged_molars",
    "chemical_digestion_enzymes": "16_pancreatic_enzymes_amylase_trypsin_lipase_hydrolysis",
    "villus_absorption_mechanisms": "26_villus_lacteal_lymphatic_absorption_of_fatty_acids_and_glycerol",
    "homeostatic_glucose_control": "38_insulin_secretion_cellular_glucose_uptake_and_glycogenesis_loop",
}


def _resolve_subskill(subskill: Optional[str], seed: int) -> str:
    if not subskill or subskill in ("mixed", "auto", "compound", "all"):
        return ORDERED_SUBSKILLS[seed % len(ORDERED_SUBSKILLS)]

    if subskill in BUILDERS:
        return subskill

    if subskill in LEGACY_ALIASES:
        return LEGACY_ALIASES[subskill]

    s_clean = subskill.strip().lower()
    for k in ORDERED_SUBSKILLS:
        if s_clean == k.lower():
            return k
    for k in ORDERED_SUBSKILLS:
        if s_clean in k.lower():
            return k

    # Numerical matching (e.g. "1" or "01")
    if s_clean.isdigit():
        num = int(s_clean)
        if 1 <= num <= len(ORDERED_SUBSKILLS):
            return ORDERED_SUBSKILLS[num - 1]

    return ORDERED_SUBSKILLS[seed % len(ORDERED_SUBSKILLS)]


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Central entry point complying with the 6-pillar contract."""
    r = random.Random(seed)
    actual_seed = seed if seed is not None else r.randint(1, 1_000_000_000)

    chosen_subskill = _resolve_subskill(subskill, actual_seed)
    builder_fn = BUILDERS[chosen_subskill]

    question = builder_fn(actual_seed, mode=mode)
    question["difficulty"] = difficulty
    return question


def generate_batch(
    count: int = 10,
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    r = random.Random(seed)
    base_seed = seed if seed is not None else r.randint(1, 1_000_000_000)
    return [
        generate(subskill=subskill, difficulty=difficulty, mode=mode, seed=base_seed + i, **kwargs)
        for i in range(count)
    ]

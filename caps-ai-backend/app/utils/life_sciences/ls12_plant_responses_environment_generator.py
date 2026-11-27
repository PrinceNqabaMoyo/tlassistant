"""Grade 12 Life Sciences Term 2 Topic 4: Plant responses to the environment Generator.

Orchestrates 50 distinct semantic subskills across:
- General phytohormone concepts, synthesis, and transport
- Auxin actions, apical dominance, decapitation, and agar block experiments
- Auxin sensitivity curves in roots vs shoots
- Phototropism mechanics, unilateral light, and differential elongation
- Classical coleoptile investigations: Darwin & Darwin (1880), Boysen-Jensen (1913), Went (1928)
- Geotropism mechanics: root vs shoot responses, statolith amyloplasts, horizontal seedling curvature
- Clinostat investigations (rotating vs stationary controls), root cap excision
- Experimental design, variables, validity, and evolutionary significance
- Commercial applications: synthetic auxins (2,4-D), rooting powders, parthenocarpy, fruit thinning
- Plant tissue culture / micropropagation (auxin:cytokinin ratio)
- Gibberellins: synthesis, seed germination (aleurone layer, alpha-amylase activation), bolting, dwarfism reversal, viticulture
- Abscisic acid (ABA): stress hormone, drought root signaling, guard cell ion efflux, stomatal closure, seed dormancy, ABA:GA antagonism
- Plant defence mechanisms: chemical (tannins, alkaloids, terpenes, phytoalexins) and mechanical (thorns, spines, prickles, trichomes, raphides, cuticle)

Strictly complies with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls12_plant_responses_environment_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.life_sciences.ls12_plant_responses_environment_archetypes_26_50 import (
    BUILDERS_26_50,
    SUBSKILLS_26_50,
)

BUILDERS: Dict[str, Any] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(SUBSKILLS)
ARCHETYPES: List[str] = list(SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {
    f"subskill_{i+1}": name for i, name in enumerate(SUBSKILLS)
}
LEGACY_ALIASES["elementary_auxin_roles"] = SUBSKILLS[1]
LEGACY_ALIASES["elementary_apical_dominance"] = SUBSKILLS[2]
LEGACY_ALIASES["elementary_phototropism"] = SUBSKILLS[6]
LEGACY_ALIASES["elementary_geotropism"] = SUBSKILLS[15]
LEGACY_ALIASES["elementary_gibberellins"] = SUBSKILLS[31]
LEGACY_ALIASES["elementary_abscisic_acid"] = SUBSKILLS[37]
LEGACY_ALIASES["elementary_plant_defences"] = SUBSKILLS[43]


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    mode: str = "practice",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generates a validated Grade 12 Life Sciences 'Plant responses to the environment' question."""
    if seed is None:
        seed = random.randint(100, 999999)

    if subskill is not None and subskill in LEGACY_ALIASES:
        subskill = LEGACY_ALIASES[subskill]

    if subskill is None or subskill not in BUILDERS:
        rng = random.Random(seed)
        subskill = rng.choice(SUBSKILLS)

    builder_func = BUILDERS[subskill]
    return builder_func(seed=seed, mode=mode)


def generate_batch(
    seed: int,
    count: int = 50,
    mode: str = "practice",
) -> List[Dict[str, Any]]:
    """Generates a batch of questions covering the full spectrum of subskills."""
    results: List[Dict[str, Any]] = []
    rng = random.Random(seed)
    for i in range(count):
        subskill = SUBSKILLS[i % len(SUBSKILLS)]
        item_seed = rng.randint(100, 999999)
        results.append(generate(seed=item_seed, subskill=subskill, mode=mode))
    return results

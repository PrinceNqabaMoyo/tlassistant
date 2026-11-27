"""Grade 12 Life Sciences Term 3 Topic: Evolution by natural selection Generator.

Orchestrates 50 distinct semantic subskills across:
- Scientific definitions: Biological evolution, micro vs macroevolution, hypothesis vs theory vs law
- Sources of genetic variation: Meiosis, mutations, random fertilisation, outbreeding
- Jean-Baptiste Lamarck's Theory: Law of use and disuse, inheritance of acquired characteristics, modern genetic rejection
- Evidence for evolution:
  * Fossil record and sedimentary rock stratigraphy
  * Transitional fossils (Archaeopteryx reptile-bird link, Tiktaalik fish-tetrapod transition)
  * Comparative anatomy: Homologous structures (pentadactyl limb), divergent evolution, adaptive radiation
  * Analogous structures and convergent evolution
  * Vestigial structures (coccyx, appendix, plica semilunaris)
  * Biogeography (continental drift, flightless ratites)
  * Molecular genetics (DNA hybridization, cytochrome c amino acid homology)
- Charles Darwin's Theory of Natural Selection:
  * Overproduction, struggle for existence, phenotypic variation, differential survival, allele frequency shifts
  * Classic and contemporary examples:
    - Giraffe neck length (Darwin vs Lamarck comparison)
    - Peppered moth (Biston betularia) industrial melanism
    - Antibiotic resistance in bacteria (MRSA, MDR-TB)
    - Pesticide/DDT resistance in insects
    - Galapagos finch beak morphometrics (Geospiza fortis)
  * Types of natural selection: Stabilizing, directional, disruptive
  * Evolutionary fitness and adaptation
- Punctuated Equilibrium (Niles Eldredge and Stephen Jay Gould):
  * Definition and contrast with Darwinian phyletic gradualism
  * Explanation for transitional fossil scarcity in sedimentary strata
  * Environmental triggers for punctuated shifts
  * Phylogenetic tree (phylogram) interpretation
- Speciation and Mechanisms of Reproductive Isolation:
  * Biological species concept (Ernst Mayr) and limitations
  * Allopatric speciation sequential stages:
    1. Geographic barrier formation
    2. Cessation of gene flow
    3. Independent mutations and divergent selective pressures
    4. Emergence of intrinsic reproductive isolation
  * Case studies: Galapagos tortoise shell morphs, Baobab trees Gondwana vicariance, adaptive radiation
  * Pre-zygotic isolating mechanisms: Temporal, behavioural, ecological/habitat, mechanical, gametic
  * Post-zygotic isolating mechanisms: Hybrid inviability, hybrid breakdown, hybrid sterility (mule karyotype 2n=63)
- Artificial Selection (Selective Breeding):
  * Definition and contrast with natural selection
  * Canine domestication and dog breeds (Canis lupus familiaris)
  * Agricultural crops: Brassica oleracea divergence into cabbage, broccoli, cauliflower, kale, kohlrabi
  * Cereal grains: Wild teosinte to modern cultivated maize (Zea mays)
  * Inbreeding depression and genetic vulnerability in monocultures

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls12_evolution_natural_selection_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.life_sciences.ls12_evolution_natural_selection_archetypes_26_50 import (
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
LEGACY_ALIASES["elementary_evolution_definition"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_lamarckism"] = SUBSKILLS[3]
LEGACY_ALIASES["elementary_fossil_evidence"] = SUBSKILLS[6]
LEGACY_ALIASES["elementary_homologous_structures"] = SUBSKILLS[9]
LEGACY_ALIASES["elementary_darwin_natural_selection"] = SUBSKILLS[15]
LEGACY_ALIASES["elementary_contemporary_selection"] = SUBSKILLS[19]
LEGACY_ALIASES["elementary_punctuated_equilibrium"] = SUBSKILLS[25]
LEGACY_ALIASES["elementary_allopatric_speciation"] = SUBSKILLS[31]
LEGACY_ALIASES["elementary_reproductive_isolation"] = SUBSKILLS[38]
LEGACY_ALIASES["elementary_artificial_selection"] = SUBSKILLS[45]


def _resolve_subskill(subskill: Optional[str], seed: int) -> str:
    """Resolves subskill string or aliases into a canonical registered subskill key."""
    if subskill is not None and subskill in LEGACY_ALIASES:
        return LEGACY_ALIASES[subskill]
    if subskill is not None and subskill in BUILDERS:
        return subskill
    r = random.Random(seed)
    return r.choice(SUBSKILLS)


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
        results.append(generate(subskill=subskill, seed=item_seed, mode=mode))
    return results

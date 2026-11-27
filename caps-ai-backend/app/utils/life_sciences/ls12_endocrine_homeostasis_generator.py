"""Grade 12 Life Sciences Term 2 Topic 5: The human endocrine system and homeostasis Generator.

Orchestrates 50 distinct semantic subskills across:
- Endocrine vs Exocrine glands, hormone receptor concepts, and nervous comparison
- Curated Anatomical Master Plate: 'endocrine_system' (14 subskills across 7 anchors:
  hypothalamus, pituitary_gland, thyroid_gland, adrenal_glands, pancreas, ovaries, testes)
- Negative feedback principles and homeostatic control models
- Thyroxin-TSH negative feedback loop, disorders (goitre, hypothyroidism, hyperthyroidism)
- Blood glucose regulation (insulin, glucagon, glycogenesis vs glycogenolysis, diabetes mellitus)
- Thermoregulation (vasodilation, sweating, vasoconstriction, erector pili goosebumps, shivering)
- Osmoregulation (hypothalamic osmoreceptors, ADH, water reabsorption, diabetes insipidus, diuretics)
- Salt homeostasis (adrenal cortex aldosterone secretion, sodium reabsorption in kidney nephrons)
- Carbon dioxide & blood pH regulation (chemoreceptors, medulla oblongata, hyperventilation)
- Integrated multi-system homeostatic response during strenuous athletics

Strictly complies with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls12_endocrine_homeostasis_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.life_sciences.ls12_endocrine_homeostasis_archetypes_26_50 import (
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
LEGACY_ALIASES["elementary_endocrine_glands"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_pituitary_roles"] = SUBSKILLS[5]
LEGACY_ALIASES["elementary_thyroxin_feedback"] = SUBSKILLS[19]
LEGACY_ALIASES["elementary_blood_glucose"] = SUBSKILLS[26]
LEGACY_ALIASES["elementary_thermoregulation"] = SUBSKILLS[31]
LEGACY_ALIASES["elementary_osmoregulation"] = SUBSKILLS[38]
LEGACY_ALIASES["elementary_carbon_dioxide"] = SUBSKILLS[45]


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    mode: str = "practice",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generates a validated Grade 12 Life Sciences 'The human endocrine system and homeostasis' question."""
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

# --- AUTO-2 Critical Topic Pedagogy (MCQ Shuffle + [M]/[A] Memo + SimuLearn Steps) ---
from app.utils._sa_context_entropy import shuffle_mcq_options as _auto2_shuffle_mcq, enrich_stepped_memo_and_simulearn as _auto2_enrich_memo

def _auto2_wrap_pedagogy(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None:
            for _a in args:
                if isinstance(_a, int) and not isinstance(_a, bool):
                    _seed = _a
                    break
        _eff_seed = _seed if _seed is not None else 101
        _res = _orig_fn(*args, **kwargs)
        def _apply(_q, _idx=0):
            if isinstance(_q, dict):
                _auto2_shuffle_mcq(_q, _eff_seed + _idx)
                _auto2_enrich_memo(_q)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _i, _q in enumerate(_res['questions']):
                    _apply(_q, _i)
            else:
                _apply(_res, 0)
        elif isinstance(_res, list):
            for _i, _q in enumerate(_res):
                _apply(_q, _i)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = getattr(_orig_fn, '_wrapped_func', _orig_fn)
    return _wrapped
generate = _auto2_wrap_pedagogy(generate)
generate_batch = _auto2_wrap_pedagogy(generate_batch)

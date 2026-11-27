"""Grade 7 EMS — Inequality and Poverty: 50-Archetype Deterministic Generator.
100% Aligned with South African National Curriculum Standards (Term 3: The Economy).
Grounded strictly in curriculum_docs_auto/EMS_Gr7/Term 4/02. Inequality and poverty.md.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .term3_inequality_and_poverty_archetypes_01_25 import BUILDERS_01_25
from .term3_inequality_and_poverty_archetypes_26_50 import BUILDERS_26_50

TOPIC_ID = "grade7_ems"
SUBTOPIC_ID = "term3_inequality_and_poverty"
TOPIC_NAME = "Inequality and poverty"
CURRICULUM_REFERENCE = "Term 3 > The Economy: Inequality and Poverty"

ARCHETYPE_BUILDERS: Dict[str, Any] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

ORDERED_SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)

LEGACY_ALIAS_MAP: Dict[str, str] = {
    "poverty_causes_mcq": "08_apartheid_structural_exclusion_causes",
    "service_delivery_mcq": "22_rural_tax_base_and_service_delivery_cost",
    "education_poverty_mcq": "14_consequences_of_poor_quality_education",
    "urban_rural_mcq": "21_urbanization_and_rural_poverty_stats_bar_graph",
    "job_creation_essay": "31_job_longevity_and_security_for_poverty_reduction",
    "education_inequality_essay": "10_twelve_year_generation_education_lag",
    "concepts": "01_socio_economic_imbalances_definition",
    "discussion": "50_integrated_anti_poverty_strategy_synthesis",
}

DISPATCH_TABLE: Dict[str, Any] = {
    **ARCHETYPE_BUILDERS,
    **{alias: ARCHETYPE_BUILDERS[target] for alias, target in LEGACY_ALIAS_MAP.items()},
}


def get_subskills() -> List[str]:
    """Return the ordered list of 50 semantic subskill identifiers."""
    return list(ORDERED_SUBSKILLS)


def _resolve_builder(subskill: Optional[str]) -> Optional[Any]:
    if not subskill:
        return None
    raw = str(subskill).strip()
    if raw in DISPATCH_TABLE:
        return DISPATCH_TABLE[raw]
    lowered = raw.lower()
    if lowered in DISPATCH_TABLE:
        return DISPATCH_TABLE[lowered]
    if lowered.startswith("elementary_"):
        stripped = lowered[len("elementary_"):]
        if stripped in DISPATCH_TABLE:
            return DISPATCH_TABLE[stripped]
        lowered = stripped
    if lowered in ("compound", "all", "mixed", "auto", "default", "none", "general"):
        return None
    for key, builder in ARCHETYPE_BUILDERS.items():
        if lowered in key.lower():
            return builder
    return None


def _apply_mode_meta(q: Dict[str, Any], difficulty: str, mode: str) -> Dict[str, Any]:
    out = dict(q)
    out.setdefault("difficulty", difficulty or "medium")
    out.setdefault("mode", mode or "compound")
    out.setdefault("curriculum_reference", CURRICULUM_REFERENCE)
    return out


def generate_question(
    subskill: Optional[str] = None,
    difficulty: str = "medium",
    mode: str = "scaffold",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generate a single question dictionary for the requested subskill or random archetype."""
    rng = random.Random(seed)
    builder = _resolve_builder(subskill)
    if builder is None:
        chosen_key = rng.choice(ORDERED_SUBSKILLS)
        builder = ARCHETYPE_BUILDERS[chosen_key]
    q = builder(rng)
    return _apply_mode_meta(q, difficulty, mode)


def generate(
    subskill: Optional[str] = None,
    difficulty: str = "medium",
    count: int = 1,
    mode: str = "scaffold",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Generate `count` deterministic questions for the requested subskill or across all 50 archetypes."""
    rng = random.Random(seed)
    total = max(1, int(count or 1))
    resolved = _resolve_builder(subskill)

    results: List[Dict[str, Any]] = []
    if resolved is not None:
        for _ in range(total):
            q = resolved(rng)
            results.append(_apply_mode_meta(q, difficulty, mode))
        return results

    start_idx = rng.randrange(len(ORDERED_SUBSKILLS))
    for idx in range(total):
        key = ORDERED_SUBSKILLS[(start_idx + idx) % len(ORDERED_SUBSKILLS)]
        q = ARCHETYPE_BUILDERS[key](rng)
        results.append(_apply_mode_meta(q, difficulty, mode))
    return results

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['16_sa_key_skills_shortage_sectors_bar_chart', '21_urbanization_and_rural_poverty_stats_bar_graph'])
_AUTO1_DOMAIN = 'Economic and Management Sciences'
_AUTO1_ENTROPY_WIRED = True

def _auto1_wrap_gen(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None and args and isinstance(args[0], int):
            _seed = args[0]
        _res = _orig_fn(*args, **kwargs)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _idx, _q in enumerate(_res['questions']):
                    if isinstance(_q, dict) and str(_q.get('subskill') or _q.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                        _auto1_apply_sa_ctx(_q, (_seed if _seed is not None else 101) + _idx, _AUTO1_DOMAIN)
            elif str(_res.get('subskill') or _res.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                _auto1_apply_sa_ctx(_res, _seed if _seed is not None else 101, _AUTO1_DOMAIN)
        elif isinstance(_res, list):
            for _idx, _q in enumerate(_res):
                if isinstance(_q, dict) and str(_q.get('subskill') or _q.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                    _auto1_apply_sa_ctx(_q, (_seed if _seed is not None else 101) + _idx, _AUTO1_DOMAIN)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = _orig_fn
    return _wrapped
generate = _auto1_wrap_gen(generate)
generate_question = _auto1_wrap_gen(generate_question)

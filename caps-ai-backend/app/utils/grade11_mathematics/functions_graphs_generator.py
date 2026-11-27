"""Grade 11 Mathematics — Functions and Graphs.
Central 50-Archetype Generator adhering to the 6-Pillar Generator Contract.
Grounded in South African National Curriculum Standards for Grade 11 Mathematics (Term 2).

Subskills:
  01–25: Parabola (vertex & standard form, turning points, axis of symmetry, intercepts, domain, range,
         finding equations with inline_svg) and Hyperbola (asymptotes, axes of symmetry, intercepts,
         finding equations with inline_svg).
  26–50: Exponential functions (asymptotes, intercepts, domain, range, growth vs decay, finding equations with inline_svg),
         Trigonometric graphs (amplitude, period, range, vertical shift, phase shift, finding equations with inline_svg),
         and Advanced Graph Interpretations (f(x) > 0, f(x).g(x) <= 0, f(x) >= g(x), vertical lengths, max distances).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_mathematics.functions_graphs_archetypes_01_25 import (
    ARCHETYPES_01_25,
)
from app.utils.grade11_mathematics.functions_graphs_archetypes_26_50 import (
    ARCHETYPES_26_50,
)

TOPIC = "Functions and graphs"
TOPIC_ID = "grade11_math_functions"

# Combine 50 semantic subskills
ARCHETYPES: Dict[str, Any] = {
    **ARCHETYPES_01_25,
    **ARCHETYPES_26_50,
}

SUBSKILLS = list(ARCHETYPES.keys())
ORDERED_SUBSKILLS = list(SUBSKILLS)
AVAILABLE_SUBSKILLS = list(SUBSKILLS)

# Backward-compatible legacy builder shims
def _legacy_hyperbola(r: random.Random, **kwargs: Any) -> Dict[str, Any]:
    return ARCHETYPES["20_hyperbola_equation_from_asymptotes_and_point"](r)

def _legacy_parabola(r: random.Random, **kwargs: Any) -> Dict[str, Any]:
    return ARCHETYPES["07_parabola_equation_from_turning_point_and_point"](r)

def _legacy_exponential(r: random.Random, **kwargs: Any) -> Dict[str, Any]:
    return ARCHETYPES["30_exponential_equation_from_asymptote_and_point"](r)

LEGACY_BUILDERS: Dict[str, Any] = {
    "hyperbola_features": _legacy_hyperbola,
    "parabola_features": _legacy_parabola,
    "exponential_features": _legacy_exponential,
    "compound": _legacy_parabola,
}

BUILDERS: Dict[str, Any] = {
    **ARCHETYPES,
}


def get_subskills() -> List[str]:
    """Return the list of all 50 semantic subskills."""
    return list(SUBSKILLS)


def generate_question(
    subskill: Optional[str] = None,
    seed: Optional[int] = None,
    difficulty: str = "medium",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generate a single deterministic question for a subskill."""
    r = random.Random(seed if seed is not None else 42)
    target = subskill or r.choice(SUBSKILLS)

    builder = BUILDERS.get(target) or LEGACY_BUILDERS.get(target)
    if not builder:
        builder = ARCHETYPES.get(r.choice(SUBSKILLS))

    try:
        q = builder(r)
    except TypeError:
        q = builder(r, difficulty=difficulty)

    if seed is not None:
        q["seed"] = seed
    return q


def generate(
    subskill: Optional[str] = None,
    difficulty: str = "medium",
    count: int = 1,
    seed: Optional[int] = None,
    mode: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Primary generator interface required by central generator registry and validation suite."""
    base_seed = 42 if seed is None else int(seed)
    chosen_target = subskill or mode

    questions = []
    for i in range(max(1, count)):
        curr_seed = base_seed * 1000 + i
        r = random.Random(curr_seed)

        target = chosen_target
        if not target or target not in BUILDERS:
            target = SUBSKILLS[i % len(SUBSKILLS)]

        builder = BUILDERS.get(target) or LEGACY_BUILDERS.get(target)
        if not builder:
            builder = ARCHETYPES.get(SUBSKILLS[0])

        try:
            q = builder(r)
        except TypeError:
            q = builder(r, difficulty=difficulty)

        q["seed"] = curr_seed
        questions.append(q)

    return {"questions": questions}

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['21_parabola_hyperbola_intersection', '43_graph_interpretation_f_greater_than_zero', '44_graph_interpretation_f_times_g_nonpositive', '45_graph_interpretation_f_greater_than_g', '47_graph_interpretation_maximum_vertical_distance'])
_AUTO1_DOMAIN = 'Technical Mathematics'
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

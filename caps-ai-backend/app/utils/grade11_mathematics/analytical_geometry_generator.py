"""Grade 11 Mathematics — Analytical Geometry.
Central 50-Archetype Generator adhering to the 6-Pillar Generator Contract.
Grounded in South African National Curriculum Standards for Grade 11 Mathematics (Term 2).

Subskills:
  01–25: Distance formula (lengths, missing coordinates, equilateral/isosceles classification),
         Midpoint formula (midpoints, endpoints, collinearity),
         Gradient formula (slopes, horizontal/vertical lines, parallel lines, perpendicular lines, collinear points),
         Equation of straight line (gradient-point, two-point, intercepts),
         Angle of inclination (acute, obtuse, between two lines),
         Triangle properties (right-angled, isosceles, median, altitude).
  26–50: Perpendicular bisectors,
         Quadrilateral coordinate proofs & properties (parallelogram diagonals & 4th vertex,
         rhombus perpendicular diagonals & equal sides, rectangle equal diagonals & right angles, square, trapezium, kite),
         Coordinate areas (triangles, parallelograms),
         Points of intersection, axis intercepts, distance from origin,
         Midpoint theorem coordinate verification, centroid, reflections across axes and y=x,
         and comprehensive multi-step analytical quadrilateral analysis.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_mathematics.analytical_geometry_archetypes_01_25 import (
    ARCHETYPES_01_25,
)
from app.utils.grade11_mathematics.analytical_geometry_archetypes_26_50 import (
    ARCHETYPES_26_50,
)

TOPIC = "Analytical geometry"
TOPIC_ID = "grade11_math_analytical_geometry"

# Combine 50 semantic subskills
ARCHETYPES: Dict[str, Any] = {
    **ARCHETYPES_01_25,
    **ARCHETYPES_26_50,
}

SUBSKILLS = list(ARCHETYPES.keys())
ORDERED_SUBSKILLS = list(SUBSKILLS)
AVAILABLE_SUBSKILLS = list(SUBSKILLS)

# Backward-compatible legacy builder shims
LEGACY_BUILDERS: Dict[str, Any] = {
    "distance_between_points": ARCHETYPES.get("01_distance_between_two_points_direct", next(iter(ARCHETYPES.values()))),
    "midpoint": ARCHETYPES.get("03_midpoint_of_line_segment", next(iter(ARCHETYPES.values()))),
    "gradient_two_points": ARCHETYPES.get("05_gradient_between_two_points", next(iter(ARCHETYPES.values()))),
    "equation_line_two_points": ARCHETYPES.get("13_equation_straight_line_two_points", next(iter(ARCHETYPES.values()))),
    "parallel_or_perpendicular": ARCHETYPES.get("15_equation_perpendicular_line_through_point", next(iter(ARCHETYPES.values()))),
    "compound": ARCHETYPES.get("01_distance_between_two_points_direct", next(iter(ARCHETYPES.values()))),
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


def generate_questions(
    subskill: Optional[str] = None,
    difficulty: str = "medium",
    count: int = 1,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Legacy helper returning a flat list of questions for backward compatibility."""
    res = generate(subskill=subskill, difficulty=difficulty, count=count, seed=seed, **kwargs)
    return res.get("questions", [])

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['02_distance_formula_missing_coordinate', '10_collinear_points_find_unknown_coordinate', '23_proving_equilateral_triangle_distance', '29_rhombus_perpendicular_diagonals_proof', '30_rhombus_equal_adjacent_sides', '31_rectangle_equal_diagonals_proof', '32_rectangle_right_angle_vertex_proof', '33_square_coordinate_proof', '34_trapezium_one_pair_parallel_sides', '35_kite_coordinate_properties', '46_angle_of_inclination_horizontal_line'])
_AUTO1_DOMAIN = 'Mathematics'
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
generate_questions = _auto1_wrap_gen(generate_questions)

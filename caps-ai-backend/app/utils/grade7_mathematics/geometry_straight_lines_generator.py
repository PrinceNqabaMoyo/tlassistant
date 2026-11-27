"""
Grade 7 Mathematics - Geometry of Straight Lines Generator (50 Semantic Archetypes).
100% CAPS-aligned deterministic question generator.
Adheres strictly to the 6-Pillar Generator Contract and Zero-Meta-Curriculum Invariant.
Grounded in curriculum_docs_auto/Mathematics_Gr7/Term 1/04. Geometry of straight lines.md.
"""
from __future__ import annotations
import random
from typing import Any, Callable, Dict, List, Optional

from .straight_lines_archetypes_01_25 import (
    arch_01_line_segment_definition_and_endpoints,
    arch_02_ray_definition_and_direction,
    arch_03_line_infinite_extent_properties,
    arch_04_identify_line_ray_segment_from_diagram,
    arch_05_symbolic_notation_matching,
    arch_06_parallel_lines_concept_and_distance,
    arch_07_parallel_lines_arrow_symbol_notation,
    arch_08_perpendicular_lines_right_angle_concept,
    arch_09_perpendicular_symbol_and_identifying_90_deg,
    arch_10_intersecting_lines_point_of_intersection,
    arch_11_adjacent_angles_on_straight_line_numeric,
    arch_12_adjacent_angles_on_straight_line_algebraic,
    arch_13_adjacent_three_angles_on_straight_line,
    arch_14_perpendicular_line_adjacent_complement,
    arch_15_complementary_angles_concept_and_calc,
    arch_16_vertically_opposite_angles_identification,
    arch_17_vertically_opposite_angles_numeric_solve,
    arch_18_vertically_opposite_angles_algebraic_solve,
    arch_19_intersecting_lines_four_angles_puzzle,
    arch_20_angles_around_a_point_revolution_numeric,
    arch_21_angles_around_a_point_revolution_algebraic,
    arch_22_perpendicular_bisector_visual_properties,
    arch_23_parallel_lines_transversal_identification,
    arch_24_corresponding_angles_f_shape_identification,
    arch_25_corresponding_angles_solve_for_x,
)

from .straight_lines_archetypes_26_50 import (
    arch_26_alternate_interior_angles_z_shape_identification,
    arch_27_alternate_interior_angles_solve_for_x,
    arch_28_co_interior_angles_c_shape_identification,
    arch_29_co_interior_angles_solve_supplementary,
    arch_30_parallel_lines_mixed_angle_pair_identification,
    arch_31_parallel_lines_multi_step_two_unknowns,
    arch_32_parallel_lines_algebraic_corresponding_equation,
    arch_33_parallel_lines_algebraic_alternate_equation,
    arch_34_parallel_lines_algebraic_co_interior_equation,
    arch_35_testing_parallel_lines_equal_alternate_angles,
    arch_36_testing_parallel_lines_equal_corresponding_angles,
    arch_37_testing_parallel_lines_supplementary_co_interior,
    arch_38_parallel_lines_with_transversal_and_bisector,
    arch_39_two_transversals_intersecting_between_parallels,
    arch_40_transversal_perpendicular_to_parallel_line,
    arch_41_straight_line_with_perpendicular_ray_and_angle,
    arch_42_geometric_reasons_matching_straight_line_theorems,
    arch_43_spot_the_error_angle_on_straight_line,
    arch_44_spot_the_error_vertically_opposite_reason,
    arch_45_spot_the_error_parallel_line_angle_assumption,
    arch_46_practical_context_clock_hands_straight_angle,
    arch_47_practical_context_road_intersection_angles,
    arch_48_practical_context_railway_tracks_and_switch_transversal,
    arch_49_practical_context_roof_truss_parallel_chords,
    arch_50_comprehensive_multi_angle_proof_and_calculation,
)

ARCHETYPE_BUILDERS: List[Callable[[random.Random], Dict[str, Any]]] = [
    arch_01_line_segment_definition_and_endpoints,
    arch_02_ray_definition_and_direction,
    arch_03_line_infinite_extent_properties,
    arch_04_identify_line_ray_segment_from_diagram,
    arch_05_symbolic_notation_matching,
    arch_06_parallel_lines_concept_and_distance,
    arch_07_parallel_lines_arrow_symbol_notation,
    arch_08_perpendicular_lines_right_angle_concept,
    arch_09_perpendicular_symbol_and_identifying_90_deg,
    arch_10_intersecting_lines_point_of_intersection,
    arch_11_adjacent_angles_on_straight_line_numeric,
    arch_12_adjacent_angles_on_straight_line_algebraic,
    arch_13_adjacent_three_angles_on_straight_line,
    arch_14_perpendicular_line_adjacent_complement,
    arch_15_complementary_angles_concept_and_calc,
    arch_16_vertically_opposite_angles_identification,
    arch_17_vertically_opposite_angles_numeric_solve,
    arch_18_vertically_opposite_angles_algebraic_solve,
    arch_19_intersecting_lines_four_angles_puzzle,
    arch_20_angles_around_a_point_revolution_numeric,
    arch_21_angles_around_a_point_revolution_algebraic,
    arch_22_perpendicular_bisector_visual_properties,
    arch_23_parallel_lines_transversal_identification,
    arch_24_corresponding_angles_f_shape_identification,
    arch_25_corresponding_angles_solve_for_x,
    arch_26_alternate_interior_angles_z_shape_identification,
    arch_27_alternate_interior_angles_solve_for_x,
    arch_28_co_interior_angles_c_shape_identification,
    arch_29_co_interior_angles_solve_supplementary,
    arch_30_parallel_lines_mixed_angle_pair_identification,
    arch_31_parallel_lines_multi_step_two_unknowns,
    arch_32_parallel_lines_algebraic_corresponding_equation,
    arch_33_parallel_lines_algebraic_alternate_equation,
    arch_34_parallel_lines_algebraic_co_interior_equation,
    arch_35_testing_parallel_lines_equal_alternate_angles,
    arch_36_testing_parallel_lines_equal_corresponding_angles,
    arch_37_testing_parallel_lines_supplementary_co_interior,
    arch_38_parallel_lines_with_transversal_and_bisector,
    arch_39_two_transversals_intersecting_between_parallels,
    arch_40_transversal_perpendicular_to_parallel_line,
    arch_41_straight_line_with_perpendicular_ray_and_angle,
    arch_42_geometric_reasons_matching_straight_line_theorems,
    arch_43_spot_the_error_angle_on_straight_line,
    arch_44_spot_the_error_vertically_opposite_reason,
    arch_45_spot_the_error_parallel_line_angle_assumption,
    arch_46_practical_context_clock_hands_straight_angle,
    arch_47_practical_context_road_intersection_angles,
    arch_48_practical_context_railway_tracks_and_switch_transversal,
    arch_49_practical_context_roof_truss_parallel_chords,
    arch_50_comprehensive_multi_angle_proof_and_calculation,
]

SUBSKILLS: List[str] = [
    "01_line_segment_definition_and_endpoints",
    "02_ray_definition_and_direction",
    "03_line_infinite_extent_properties",
    "04_identify_line_ray_segment_from_diagram",
    "05_symbolic_notation_matching",
    "06_parallel_lines_concept_and_distance",
    "07_parallel_lines_arrow_symbol_notation",
    "08_perpendicular_lines_right_angle_concept",
    "09_perpendicular_symbol_and_identifying_90_deg",
    "10_intersecting_lines_point_of_intersection",
    "11_adjacent_angles_on_straight_line_numeric",
    "12_adjacent_angles_on_straight_line_algebraic",
    "13_adjacent_three_angles_on_straight_line",
    "14_perpendicular_line_adjacent_complement",
    "15_complementary_angles_concept_and_calc",
    "16_vertically_opposite_angles_identification",
    "17_vertically_opposite_angles_numeric_solve",
    "18_vertically_opposite_angles_algebraic_solve",
    "19_intersecting_lines_four_angles_puzzle",
    "20_angles_around_a_point_revolution_numeric",
    "21_angles_around_a_point_revolution_algebraic",
    "22_perpendicular_bisector_visual_properties",
    "23_parallel_lines_transversal_identification",
    "24_corresponding_angles_f_shape_identification",
    "25_corresponding_angles_solve_for_x",
    "26_alternate_interior_angles_z_shape_identification",
    "27_alternate_interior_angles_solve_for_x",
    "28_co_interior_angles_c_shape_identification",
    "29_co_interior_angles_solve_supplementary",
    "30_parallel_lines_mixed_angle_pair_identification",
    "31_parallel_lines_multi_step_two_unknowns",
    "32_parallel_lines_algebraic_corresponding_equation",
    "33_parallel_lines_algebraic_alternate_equation",
    "34_parallel_lines_algebraic_co_interior_equation",
    "35_testing_parallel_lines_equal_alternate_angles",
    "36_testing_parallel_lines_equal_corresponding_angles",
    "37_testing_parallel_lines_supplementary_co_interior",
    "38_parallel_lines_with_transversal_and_bisector",
    "39_two_transversals_intersecting_between_parallels",
    "40_transversal_perpendicular_to_parallel_line",
    "41_straight_line_with_perpendicular_ray_and_angle",
    "42_geometric_reasons_matching_straight_line_theorems",
    "43_spot_the_error_angle_on_straight_line",
    "44_spot_the_error_vertically_opposite_reason",
    "45_spot_the_error_parallel_line_angle_assumption",
    "46_practical_context_clock_hands_straight_angle",
    "47_practical_context_road_intersection_angles",
    "48_practical_context_railway_tracks_and_switch_transversal",
    "49_practical_context_roof_truss_parallel_chords",
    "50_comprehensive_multi_angle_proof_and_calculation",
]

_SUBSKILL_MAP: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {
    name: builder for name, builder in zip(SUBSKILLS, ARCHETYPE_BUILDERS)
}


def generate_question(
    rng: Optional[random.Random] = None,
    subskill: Optional[str] = None,
    seed: Optional[int] = None,
    count: int = 1,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generates a fully calibrated Grade 7 Geometry of Straight Lines question."""
    if rng is None:
        rng = random.Random(seed) if seed is not None else random.Random()

    chosen_sub = subskill
    if not chosen_sub or chosen_sub not in _SUBSKILL_MAP:
        mode_arg = str(kwargs.get("mode") or "")
        if mode_arg.startswith("elementary_"):
            cand = mode_arg[len("elementary_"):]
            if cand in _SUBSKILL_MAP:
                chosen_sub = cand

    if chosen_sub and chosen_sub in _SUBSKILL_MAP:
        builder = _SUBSKILL_MAP[chosen_sub]
    else:
        builder = rng.choice(ARCHETYPE_BUILDERS)

    payload = builder(rng)
    d_spec = payload.get("diagram_spec")
    if isinstance(d_spec, dict) and (d_spec.get("svg") or d_spec.get("diagram_type") == "inline_svg"):
        d_spec["kind"] = "inline_svg"
        d_spec.setdefault("diagram_role", "context")
        svg_str = str(d_spec.get("svg") or "")
        if "</svg>" in svg_str and "<!-- s:" not in svg_str:
            d_spec["svg"] = svg_str.replace("</svg>", f"<!-- s:{rng.randint(1000, 999999)} --></svg>", 1)

    # Inject 6-pillar standard metadata
    payload.setdefault("term", 1)
    payload.setdefault("grade", 7)
    payload.setdefault("subject", "Mathematics")
    payload.setdefault("topic", "Geometry of straight lines")
    payload.setdefault("caps_weight_percent", 10.0)
    payload.setdefault("suggested_duration_mins", 3)
    payload.setdefault("mode", "elementary_" + payload.get("subskill", "straight_lines"))
    payload.setdefault(
        "marking_schema",
        [
            {"step": "Correct geometric statement", "marks": 1, "type": "M"},
            {"step": "Correct calculation and valid reason", "marks": max(1, payload.get("marks", 2) - 1), "type": "A"},
        ],
    )
    return payload


generate = generate_question

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['04_identify_line_ray_segment_from_diagram', '05_symbolic_notation_matching', '08_perpendicular_lines_right_angle_concept', '16_vertically_opposite_angles_identification', '23_parallel_lines_transversal_identification', '24_corresponding_angles_f_shape_identification', '26_alternate_interior_angles_z_shape_identification', '28_co_interior_angles_c_shape_identification', '30_parallel_lines_mixed_angle_pair_identification', '40_transversal_perpendicular_to_parallel_line', '42_geometric_reasons_matching_straight_line_theorems', '45_spot_the_error_parallel_line_angle_assumption'])
_AUTO1_DOMAIN = 'Mathematics'
_AUTO1_ENTROPY_WIRED = True

def _auto1_wrap_gen(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None:
            for _a in args:
                if isinstance(_a, int) and not isinstance(_a, bool):
                    _seed = _a
                    break
        _eff_seed = _seed if _seed is not None else 101
        _res = _orig_fn(*args, **kwargs)
        def _maybe_ctx(_q, _idx=0):
            if not isinstance(_q, dict):
                return
            _sub = str(_q.get('subskill') or _q.get('subskill_id') or _q.get('archetype') or '')
            if not _sub or _sub in _AUTO1_STATIC_SUBSKILLS:
                _auto1_apply_sa_ctx(_q, _eff_seed + _idx, _AUTO1_DOMAIN)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _idx, _q in enumerate(_res['questions']):
                    _maybe_ctx(_q, _idx)
            else:
                _maybe_ctx(_res, 0)
        elif isinstance(_res, list):
            for _idx, _q in enumerate(_res):
                _maybe_ctx(_q, _idx)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = _orig_fn
    return _wrapped
generate = _auto1_wrap_gen(generate)
generate_question = _auto1_wrap_gen(generate_question)

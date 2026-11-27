"""Grade 8 Mathematics — Geometry of 3D Objects Generator.
Grounded strictly in:
  curriculum_docs_auto/Mathematics_Gr8/Term 3/02. Geometry of 3D objects.md

Expanded to 50 distinct semantic archetypes covering:
  - Polyhedra classification vs curved solids (cylinders, spheres, cones).
  - Prisms: triangular, rectangular/cuboid, cube, pentagonal, hexagonal, octagonal, general n-gon formulas.
  - Pyramids: tetrahedron, square, rectangular, pentagonal, hexagonal, general n-gon formulas, apex, prism vs pyramid.
  - Euler's formula: F + V - E = 2, verification, solving for F, V, or E, applicability, algebraic proofs.
  - Platonic solids: definition, regular tetrahedron, cube, octahedron, dodecahedron, icosahedron, why only 5, duals, real-world.
  - Nets of 3D objects: Latin cross, T-cross, invalid nets, opposite faces, triangular prism, square pyramid, cylinder/cone, truncated polyhedra.

Strictly zero-LLM, deterministic execution, 100% CAPS compliant.
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from .geometry_3d_objects_archetypes_01_25 import (
    arch_01_classify_polyhedron_vs_curved_solids,
    arch_02_identify_faces_vertices_edges_definitions,
    arch_03_triangular_prism_properties_faces_vertices_edges,
    arch_04_rectangular_prism_cuboid_faces_vertices_edges,
    arch_05_cube_properties_all_faces_congruent_squares,
    arch_06_pentagonal_prism_faces_vertices_edges,
    arch_07_hexagonal_prism_faces_vertices_edges,
    arch_08_octagonal_prism_faces_vertices_edges,
    arch_09_general_prism_algebraic_formulas_n_gon,
    arch_10_prism_cross_section_parallel_to_base,
    arch_11_triangular_pyramid_tetrahedron_faces_vertices_edges,
    arch_12_square_based_pyramid_faces_vertices_edges,
    arch_13_rectangular_pyramid_faces_vertices_edges,
    arch_14_pentagonal_pyramid_faces_vertices_edges,
    arch_15_hexagonal_pyramid_faces_vertices_edges,
    arch_16_general_pyramid_algebraic_formulas_n_gon,
    arch_17_apex_of_pyramid_definition_and_properties,
    arch_18_compare_prism_vs_pyramid_properties,
    arch_19_right_pyramid_vs_oblique_pyramid_concept,
    arch_20_pyramid_cross_section_parallel_to_base,
    arch_21_eulers_formula_statement_and_variables,
    arch_22_eulers_formula_verify_cube_and_cuboid,
    arch_23_eulers_formula_verify_triangular_prism,
    arch_24_eulers_formula_verify_square_pyramid,
    arch_25_eulers_formula_find_faces_given_vertices_and_edges,
)
from .geometry_3d_objects_archetypes_26_50 import (
    arch_26_eulers_formula_find_vertices_given_faces_and_edges,
    arch_27_eulers_formula_find_edges_given_faces_and_vertices,
    arch_28_eulers_formula_non_polyhedra_inapplicability,
    arch_29_eulers_formula_algebraic_proof_n_gon_prism,
    arch_30_eulers_formula_algebraic_proof_n_gon_pyramid,
    arch_31_platonic_solids_definition_and_criteria,
    arch_32_platonic_solid_regular_tetrahedron,
    arch_33_platonic_solid_cube_hexahedron,
    arch_34_platonic_solid_regular_octahedron,
    arch_35_platonic_solid_regular_dodecahedron,
    arch_36_platonic_solid_regular_icosahedron,
    arch_37_platonic_solids_why_only_five_exist,
    arch_38_platonic_solids_dual_polyhedra_pairs,
    arch_39_platonic_solids_euler_verification_table,
    arch_40_platonic_solids_real_world_examples,
    arch_41_valid_cube_net_latin_cross_svg,
    arch_42_valid_cube_net_t_cross_pattern_svg,
    arch_43_invalid_cube_net_overlapping_faces_svg,
    arch_44_cube_net_opposite_faces_identification,
    arch_45_net_of_triangular_prism_identification_svg,
    arch_46_net_of_square_pyramid_identification_svg,
    arch_47_net_of_cylinder_components,
    arch_48_net_of_cone_components,
    arch_49_truncated_polyhedra_cutting_corners_of_cube,
    arch_50_3d_spatial_reasoning_packaging_box_construction,
)

ARCHETYPE_MAP: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {
    "01_classify_polyhedron_vs_curved_solids": arch_01_classify_polyhedron_vs_curved_solids,
    "02_identify_faces_vertices_edges_definitions": arch_02_identify_faces_vertices_edges_definitions,
    "03_triangular_prism_properties_faces_vertices_edges": arch_03_triangular_prism_properties_faces_vertices_edges,
    "04_rectangular_prism_cuboid_faces_vertices_edges": arch_04_rectangular_prism_cuboid_faces_vertices_edges,
    "05_cube_properties_all_faces_congruent_squares": arch_05_cube_properties_all_faces_congruent_squares,
    "06_pentagonal_prism_faces_vertices_edges": arch_06_pentagonal_prism_faces_vertices_edges,
    "07_hexagonal_prism_faces_vertices_edges": arch_07_hexagonal_prism_faces_vertices_edges,
    "08_octagonal_prism_faces_vertices_edges": arch_08_octagonal_prism_faces_vertices_edges,
    "09_general_prism_algebraic_formulas_n_gon": arch_09_general_prism_algebraic_formulas_n_gon,
    "10_prism_cross_section_parallel_to_base": arch_10_prism_cross_section_parallel_to_base,
    "11_triangular_pyramid_tetrahedron_faces_vertices_edges": arch_11_triangular_pyramid_tetrahedron_faces_vertices_edges,
    "12_square_based_pyramid_faces_vertices_edges": arch_12_square_based_pyramid_faces_vertices_edges,
    "13_rectangular_pyramid_faces_vertices_edges": arch_13_rectangular_pyramid_faces_vertices_edges,
    "14_pentagonal_pyramid_faces_vertices_edges": arch_14_pentagonal_pyramid_faces_vertices_edges,
    "15_hexagonal_pyramid_faces_vertices_edges": arch_15_hexagonal_pyramid_faces_vertices_edges,
    "16_general_pyramid_algebraic_formulas_n_gon": arch_16_general_pyramid_algebraic_formulas_n_gon,
    "17_apex_of_pyramid_definition_and_properties": arch_17_apex_of_pyramid_definition_and_properties,
    "18_compare_prism_vs_pyramid_properties": arch_18_compare_prism_vs_pyramid_properties,
    "19_right_pyramid_vs_oblique_pyramid_concept": arch_19_right_pyramid_vs_oblique_pyramid_concept,
    "20_pyramid_cross_section_parallel_to_base": arch_20_pyramid_cross_section_parallel_to_base,
    "21_eulers_formula_statement_and_variables": arch_21_eulers_formula_statement_and_variables,
    "22_eulers_formula_verify_cube_and_cuboid": arch_22_eulers_formula_verify_cube_and_cuboid,
    "23_eulers_formula_verify_triangular_prism": arch_23_eulers_formula_verify_triangular_prism,
    "24_eulers_formula_verify_square_pyramid": arch_24_eulers_formula_verify_square_pyramid,
    "25_eulers_formula_find_faces_given_vertices_and_edges": arch_25_eulers_formula_find_faces_given_vertices_and_edges,
    "26_eulers_formula_find_vertices_given_faces_and_edges": arch_26_eulers_formula_find_vertices_given_faces_and_edges,
    "27_eulers_formula_find_edges_given_faces_and_vertices": arch_27_eulers_formula_find_edges_given_faces_and_vertices,
    "28_eulers_formula_non_polyhedra_inapplicability": arch_28_eulers_formula_non_polyhedra_inapplicability,
    "29_eulers_formula_algebraic_proof_n_gon_prism": arch_29_eulers_formula_algebraic_proof_n_gon_prism,
    "30_eulers_formula_algebraic_proof_n_gon_pyramid": arch_30_eulers_formula_algebraic_proof_n_gon_pyramid,
    "31_platonic_solids_definition_and_criteria": arch_31_platonic_solids_definition_and_criteria,
    "32_platonic_solid_regular_tetrahedron": arch_32_platonic_solid_regular_tetrahedron,
    "33_platonic_solid_cube_hexahedron": arch_33_platonic_solid_cube_hexahedron,
    "34_platonic_solid_regular_octahedron": arch_34_platonic_solid_regular_octahedron,
    "35_platonic_solid_regular_dodecahedron": arch_35_platonic_solid_regular_dodecahedron,
    "36_platonic_solid_regular_icosahedron": arch_36_platonic_solid_regular_icosahedron,
    "37_platonic_solids_why_only_five_exist": arch_37_platonic_solids_why_only_five_exist,
    "38_platonic_solids_dual_polyhedra_pairs": arch_38_platonic_solids_dual_polyhedra_pairs,
    "39_platonic_solids_euler_verification_table": arch_39_platonic_solids_euler_verification_table,
    "40_platonic_solids_real_world_examples": arch_40_platonic_solids_real_world_examples,
    "41_valid_cube_net_latin_cross_svg": arch_41_valid_cube_net_latin_cross_svg,
    "42_valid_cube_net_t_cross_pattern_svg": arch_42_valid_cube_net_t_cross_pattern_svg,
    "43_invalid_cube_net_overlapping_faces_svg": arch_43_invalid_cube_net_overlapping_faces_svg,
    "44_cube_net_opposite_faces_identification": arch_44_cube_net_opposite_faces_identification,
    "45_net_of_triangular_prism_identification_svg": arch_45_net_of_triangular_prism_identification_svg,
    "46_net_of_square_pyramid_identification_svg": arch_46_net_of_square_pyramid_identification_svg,
    "47_net_of_cylinder_components": arch_47_net_of_cylinder_components,
    "48_net_of_cone_components": arch_48_net_of_cone_components,
    "49_truncated_polyhedra_cutting_corners_of_cube": arch_49_truncated_polyhedra_cutting_corners_of_cube,
    "50_3d_spatial_reasoning_packaging_box_construction": arch_50_3d_spatial_reasoning_packaging_box_construction,
}

from app.utils.grade7_mathematics.geometric_nets_3d_svg import (
    draw_gr7_blender_solid_svg,
    harden_gr7_net_svg,
)

SUBSKILLS: List[str] = list(ARCHETYPE_MAP.keys())

_GR8_GEOM3D_BLENDER_SOLIDS: Dict[str, tuple[str, str]] = {
    "01_classify_polyhedron_vs_curved_solids": ("cube", "Polyhedra vs Curved 3D Solids"),
    "03_triangular_prism_properties_faces_vertices_edges": ("triangular_prism", "Triangular Prism — Faces, Vertices & Edges"),
    "04_rectangular_prism_cuboid_faces_vertices_edges": ("rectangular_prism", "Rectangular Prism (Cuboid) Properties"),
    "05_cube_properties_all_faces_congruent_squares": ("cube", "Regular Hexahedron (Cube) Properties"),
    "06_pentagonal_prism_faces_vertices_edges": ("pentagonal_prism", "Right Pentagonal Prism Properties"),
    "07_hexagonal_prism_faces_vertices_edges": ("hexagonal_prism", "Right Hexagonal Prism Properties"),
    "08_octagonal_prism_faces_vertices_edges": ("hexagonal_prism", "Polygonal Right Prism Structural Model"),
    "10_prism_cross_section_parallel_to_base": ("triangular_prism", "Uniform Cross-Section Parallel to Prism Base"),
    "11_triangular_pyramid_tetrahedron_faces_vertices_edges": ("tetrahedron", "Triangular Pyramid (Tetrahedron)"),
    "12_square_based_pyramid_faces_vertices_edges": ("square_pyramid", "Right Square-Based Pyramid"),
    "13_rectangular_pyramid_faces_vertices_edges": ("square_pyramid", "Rectangular-Based Pyramid"),
    "14_pentagonal_pyramid_faces_vertices_edges": ("pentagonal_pyramid", "Right Pentagonal Pyramid"),
    "15_hexagonal_pyramid_faces_vertices_edges": ("hexagonal_pyramid", "Right Hexagonal Pyramid"),
    "17_apex_of_pyramid_definition_and_properties": ("square_pyramid", "Pyramid Apex & Lateral Triangular Faces"),
    "18_compare_prism_vs_pyramid_properties": ("triangular_prism", "Comparing Prisms and Pyramids"),
    "19_right_pyramid_vs_oblique_pyramid_concept": ("square_pyramid", "Right Pyramid Perpendicular Altitude"),
    "20_pyramid_cross_section_parallel_to_base": ("square_pyramid", "Cross-Section Parallel to Pyramid Base"),
    "22_eulers_formula_verify_cube_and_cuboid": ("cube", "Euler's Formula Verification — Cube/Cuboid"),
    "23_eulers_formula_verify_triangular_prism": ("triangular_prism", "Euler's Formula Verification — Triangular Prism"),
    "24_eulers_formula_verify_square_pyramid": ("square_pyramid", "Euler's Formula Verification — Square Pyramid"),
    "28_eulers_formula_non_polyhedra_inapplicability": ("cylinder", "Curved Non-Polyhedron Solid"),
    "32_platonic_solid_regular_tetrahedron": ("tetrahedron", "Platonic Solid — Regular Tetrahedron"),
    "33_platonic_solid_cube_hexahedron": ("cube", "Platonic Solid — Regular Hexahedron"),
    "34_platonic_solid_regular_octahedron": ("octahedron", "Platonic Solid — Regular Octahedron"),
    "35_platonic_solid_regular_dodecahedron": ("dodecahedron", "Platonic Solid — Regular Dodecahedron"),
    "36_platonic_solid_regular_icosahedron": ("icosahedron", "Platonic Solid — Regular Icosahedron"),
    "38_platonic_solids_dual_polyhedra_pairs": ("octahedron", "Dual Platonic Polyhedra Symmetry"),
    "40_platonic_solids_real_world_examples": ("icosahedron", "Symmetrical Convex Polyhedron"),
    "47_net_of_cylinder_components": ("cylinder", "Right Circular Cylinder Components"),
    "48_net_of_cone_components": ("cone", "Right Circular Cone Components"),
    "49_truncated_polyhedra_cutting_corners_of_cube": ("cube", "Vertex Truncation of a Cube"),
    "50_3d_spatial_reasoning_packaging_box_construction": ("rectangular_prism", "3D Packaging Box Spatial Assembly"),
}


def generate_grade8_geometry_of_3d_objects_question(
    seed: Optional[int] = None,
    difficulty: str = "medium",
    mode: str = "compound",
    subskill: Optional[str] = None,
    count: int = 1,
    **kwargs: Any,
) -> Dict[str, Any]:
    import re as _re
    eff_seed = seed if seed is not None else random.randint(1, 1_000_000_000)
    rng = random.Random(eff_seed)

    target_subskill = subskill
    if not target_subskill or target_subskill not in ARCHETYPE_MAP:
        if mode and mode.startswith("elementary_"):
            candidate = mode[len("elementary_"):]
            if candidate in ARCHETYPE_MAP:
                target_subskill = candidate
            else:
                for k in ARCHETYPE_MAP:
                    if candidate in k:
                        target_subskill = k
                        break

    if not target_subskill or target_subskill not in ARCHETYPE_MAP:
        target_subskill = rng.choice(SUBSKILLS)

    generator_fn = ARCHETYPE_MAP[target_subskill]
    q_data = generator_fn(rng)

    q_data["subject"] = "mathematics"
    q_data["grade"] = "grade-8"
    q_data["topic"] = "Geometry of 3D objects"
    q_data["term"] = 3
    q_data["caps_weight_percent"] = 9
    q_data["suggested_duration_mins"] = 3
    q_data["difficulty"] = difficulty
    q_data["mode"] = mode
    q_data["subskill"] = target_subskill

    p_txt = str(q_data.get("prompt") or q_data.get("question") or "")
    w_txt = str(q_data.get("worked_solution") or "")
    ans_txt = str(q_data.get("correct_answer") or "").strip()

    if q_data.get("diagram_spec") and isinstance(q_data["diagram_spec"], dict):
        q_data["diagram_spec"] = harden_gr7_net_svg(q_data["diagram_spec"], eff_seed, p_txt + " " + w_txt, ans_txt)
    elif target_subskill in _GR8_GEOM3D_BLENDER_SOLIDS:
        solid_id, hdr = _GR8_GEOM3D_BLENDER_SOLIDS[target_subskill]
        words = [w for w in _re.findall(r"\b([A-Za-z]{4,14})\b", p_txt) if w.lower() not in {"state", "name", "what", "which", "explain", "determine", "classify"}]
        bind_tok = words[0] if words else "Polyhedron"
        if ans_txt and bind_tok.lower() == ans_txt.lower():
            bind_tok = "3D Solid"
        q_data["diagram_spec"] = draw_gr7_blender_solid_svg(
            solid_type=solid_id,
            seed=eff_seed,
            header_label=hdr,
            footer_label=f"3D Reference ({bind_tok})",
            ans_to_mask=ans_txt,
        )

    if "marking_schema" not in q_data:
        m = q_data.get("marks", 2)
        q_data["marking_schema"] = {
            "total_marks": m,
            "marking_points": [
                {"id": "mp_1", "desc": "Identification of 3D solid properties or formula setup", "marks": 1, "editable": True},
                {"id": "mp_2", "desc": "Accurate calculation or property deduction", "marks": m - 1, "editable": True},
            ],
            "deductions": [{"rule": "incorrect_reason_or_count", "penalty": 1}],
            "carry_forward_rule": "consequential_accuracy",
        }

    return q_data


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    difficulty: str = "medium",
    mode: str = "compound",
    count: int = 1,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    eff_base = seed if seed is not None else random.randint(1, 1_000_000_000)
    r = random.Random(eff_base)
    total = max(1, int(count or 1))
    if subskill and subskill in ARCHETYPE_MAP:
        return [
            generate_grade8_geometry_of_3d_objects_question(
                seed=eff_base + i * 97,
                difficulty=difficulty,
                mode=mode,
                subskill=subskill,
            )
            for i in range(total)
        ]
    return [
        generate_grade8_geometry_of_3d_objects_question(
            seed=r.randint(1, 1_000_000_000),
            difficulty=difficulty,
            mode=mode,
            subskill=SUBSKILLS[(r.randint(0, len(SUBSKILLS) - 1) + i) % len(SUBSKILLS)],
        )
        for i in range(total)
    ]


generate_grade8_3d_objects_question = generate_grade8_geometry_of_3d_objects_question

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_classify_polyhedron_vs_curved_solids', '02_identify_faces_vertices_edges_definitions', '03_triangular_prism_properties_faces_vertices_edges', '04_rectangular_prism_cuboid_faces_vertices_edges', '05_cube_properties_all_faces_congruent_squares', '06_pentagonal_prism_faces_vertices_edges', '07_hexagonal_prism_faces_vertices_edges', '08_octagonal_prism_faces_vertices_edges', '09_general_prism_algebraic_formulas_n_gon', '11_triangular_pyramid_tetrahedron_faces_vertices_edges', '12_square_based_pyramid_faces_vertices_edges', '13_rectangular_pyramid_faces_vertices_edges', '14_pentagonal_pyramid_faces_vertices_edges', '15_hexagonal_pyramid_faces_vertices_edges', '16_general_pyramid_algebraic_formulas_n_gon', '17_apex_of_pyramid_definition_and_properties', '18_compare_prism_vs_pyramid_properties', '19_right_pyramid_vs_oblique_pyramid_concept', '21_eulers_formula_statement_and_variables', '22_eulers_formula_verify_cube_and_cuboid', '23_eulers_formula_verify_triangular_prism', '24_eulers_formula_verify_square_pyramid', '29_eulers_formula_algebraic_proof_n_gon_prism', '30_eulers_formula_algebraic_proof_n_gon_pyramid', '31_platonic_solids_definition_and_criteria', '32_platonic_solid_regular_tetrahedron', '33_platonic_solid_cube_hexahedron', '34_platonic_solid_regular_octahedron', '35_platonic_solid_regular_dodecahedron', '36_platonic_solid_regular_icosahedron', '37_platonic_solids_why_only_five_exist', '38_platonic_solids_dual_polyhedra_pairs', '40_platonic_solids_real_world_examples', '43_invalid_cube_net_overlapping_faces_svg', '44_cube_net_opposite_faces_identification', '48_net_of_cone_components', '49_truncated_polyhedra_cutting_corners_of_cube'])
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
generate_grade8_3d_objects_question = _auto1_wrap_gen(generate_grade8_3d_objects_question)
generate_grade8_geometry_of_3d_objects_question = _auto1_wrap_gen(generate_grade8_geometry_of_3d_objects_question)

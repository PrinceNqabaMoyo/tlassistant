"""Grade 7 Mathematics - Geometry of 3D Objects & Geometric Nets Generator (50 Semantic Archetypes).
Grounded in CAPS: curriculum_docs_auto/Mathematics_Gr7/Term 3/02. Geometry of 3D objects.md
Focus: Polyhedra vs curved solids, prisms vs pyramids, Platonic solids, properties (F, V, E), Euler's formula, general n-gon formulas, valid/invalid nets with SVGs, surface area from nets, and diagnostic autopsy.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .geometric_nets_3d_archetypes_01_25 import (
    arch_01_classify_polyhedron_vs_curved_solid,
    arch_02_classify_prism_vs_pyramid_distinction,
    arch_03_cube_net,
    arch_04_rectangular_prism_faces_vertices_edges,
    arch_05_triangular_prism_faces_vertices_edges,
    arch_06_square_pyramid_faces_vertices_edges,
    arch_07_tetrahedron_faces_vertices_edges,
    arch_08_pentagonal_prism_faces_vertices_edges,
    arch_09_hexagonal_prism_faces_vertices_edges,
    arch_10_pentagonal_pyramid_faces_vertices_edges,
    arch_11_hexagonal_pyramid_faces_vertices_edges,
    arch_12_octahedron_platonic_solid_properties,
    arch_13_dodecahedron_platonic_solid_properties,
    arch_14_icosahedron_platonic_solid_properties,
    arch_15_cylinder_properties_curved_surfaces,
    arch_16_cone_properties_curved_surfaces,
    arch_17_sphere_properties_curved_surfaces,
    arch_18_eulers_formula_calculation,
    arch_19_eulers_formula_verify_triangular_prism,
    arch_20_eulers_formula_verify_square_pyramid,
    arch_21_eulers_formula_find_edges,
    arch_22_eulers_formula_find_vertices,
    arch_23_eulers_formula_find_faces,
    arch_24_eulers_formula_applicability_check,
    arch_25_general_prism_formula_for_n_gon,
)
from .geometric_nets_3d_archetypes_26_50 import (
    arch_26_general_pyramid_formula_for_n_gon,
    arch_27_valid_cube_net_latin_cross_svg,
    arch_28_valid_cube_net_step_pattern_svg,
    arch_29_invalid_cube_net_overlapping_faces_svg,
    arch_30_invalid_cube_net_five_in_a_row_svg,
    arch_31_opposite_faces_in_cube_net,
    arch_32_net_of_rectangular_prism_matching,
    arch_33_net_of_triangular_prism_matching,
    arch_34_net_of_square_pyramid_matching,
    arch_35_net_of_tetrahedron_matching,
    arch_36_cylinder_net_surface_area,
    arch_37_net_of_cone_matching,
    arch_38_surface_area_from_net,
    arch_39_surface_area_from_net_square_pyramid,
    arch_40_surface_area_from_net_cylinder_numeric,
    arch_41_platonic_solids_definition,
    arch_42_identifying_3d_object_from_face_description,
    arch_43_identifying_3d_object_from_two_hexagonal_bases,
    arch_44_common_misconception_confusing_vertex_and_apex,
    arch_45_common_misconception_counting_cylinder_as_polyhedron,
    arch_46_common_misconception_cube_net_six_squares_assumption,
    arch_47_right_prism_vs_oblique_prism_concept,
    arch_48_cross_sections_of_3d_solids,
    arch_49_building_3d_nets_tabs_and_assembly,
    arch_50_geometric_net_identification,
)

ARCHETYPE_BUILDERS = {
    "01_classify_polyhedron_vs_curved_solid": arch_01_classify_polyhedron_vs_curved_solid,
    "02_classify_prism_vs_pyramid_distinction": arch_02_classify_prism_vs_pyramid_distinction,
    "03_cube_net": arch_03_cube_net,
    "04_rectangular_prism_faces_vertices_edges": arch_04_rectangular_prism_faces_vertices_edges,
    "05_triangular_prism_faces_vertices_edges": arch_05_triangular_prism_faces_vertices_edges,
    "06_square_pyramid_faces_vertices_edges": arch_06_square_pyramid_faces_vertices_edges,
    "07_tetrahedron_faces_vertices_edges": arch_07_tetrahedron_faces_vertices_edges,
    "08_pentagonal_prism_faces_vertices_edges": arch_08_pentagonal_prism_faces_vertices_edges,
    "09_hexagonal_prism_faces_vertices_edges": arch_09_hexagonal_prism_faces_vertices_edges,
    "10_pentagonal_pyramid_faces_vertices_edges": arch_10_pentagonal_pyramid_faces_vertices_edges,
    "11_hexagonal_pyramid_faces_vertices_edges": arch_11_hexagonal_pyramid_faces_vertices_edges,
    "12_octahedron_platonic_solid_properties": arch_12_octahedron_platonic_solid_properties,
    "13_dodecahedron_platonic_solid_properties": arch_13_dodecahedron_platonic_solid_properties,
    "14_icosahedron_platonic_solid_properties": arch_14_icosahedron_platonic_solid_properties,
    "15_cylinder_properties_curved_surfaces": arch_15_cylinder_properties_curved_surfaces,
    "16_cone_properties_curved_surfaces": arch_16_cone_properties_curved_surfaces,
    "17_sphere_properties_curved_surfaces": arch_17_sphere_properties_curved_surfaces,
    "18_eulers_formula_calculation": arch_18_eulers_formula_calculation,
    "19_eulers_formula_verify_triangular_prism": arch_19_eulers_formula_verify_triangular_prism,
    "20_eulers_formula_verify_square_pyramid": arch_20_eulers_formula_verify_square_pyramid,
    "21_eulers_formula_find_edges": arch_21_eulers_formula_find_edges,
    "22_eulers_formula_find_vertices": arch_22_eulers_formula_find_vertices,
    "23_eulers_formula_find_faces": arch_23_eulers_formula_find_faces,
    "24_eulers_formula_applicability_check": arch_24_eulers_formula_applicability_check,
    "25_general_prism_formula_for_n_gon": arch_25_general_prism_formula_for_n_gon,
    "26_general_pyramid_formula_for_n_gon": arch_26_general_pyramid_formula_for_n_gon,
    "27_valid_cube_net_latin_cross_svg": arch_27_valid_cube_net_latin_cross_svg,
    "28_valid_cube_net_step_pattern_svg": arch_28_valid_cube_net_step_pattern_svg,
    "29_invalid_cube_net_overlapping_faces_svg": arch_29_invalid_cube_net_overlapping_faces_svg,
    "30_invalid_cube_net_five_in_a_row_svg": arch_30_invalid_cube_net_five_in_a_row_svg,
    "31_opposite_faces_in_cube_net": arch_31_opposite_faces_in_cube_net,
    "32_net_of_rectangular_prism_matching": arch_32_net_of_rectangular_prism_matching,
    "33_net_of_triangular_prism_matching": arch_33_net_of_triangular_prism_matching,
    "34_net_of_square_pyramid_matching": arch_34_net_of_square_pyramid_matching,
    "35_net_of_tetrahedron_matching": arch_35_net_of_tetrahedron_matching,
    "36_cylinder_net_surface_area": arch_36_cylinder_net_surface_area,
    "37_net_of_cone_matching": arch_37_net_of_cone_matching,
    "38_surface_area_from_net": arch_38_surface_area_from_net,
    "39_surface_area_from_net_square_pyramid": arch_39_surface_area_from_net_square_pyramid,
    "40_surface_area_from_net_cylinder_numeric": arch_40_surface_area_from_net_cylinder_numeric,
    "41_platonic_solids_definition": arch_41_platonic_solids_definition,
    "42_identifying_3d_object_from_face_description": arch_42_identifying_3d_object_from_face_description,
    "43_identifying_3d_object_from_two_hexagonal_bases": arch_43_identifying_3d_object_from_two_hexagonal_bases,
    "44_common_misconception_confusing_vertex_and_apex": arch_44_common_misconception_confusing_vertex_and_apex,
    "45_common_misconception_counting_cylinder_as_polyhedron": arch_45_common_misconception_counting_cylinder_as_polyhedron,
    "46_common_misconception_cube_net_six_squares_assumption": arch_46_common_misconception_cube_net_six_squares_assumption,
    "47_right_prism_vs_oblique_prism_concept": arch_47_right_prism_vs_oblique_prism_concept,
    "48_cross_sections_of_3d_solids": arch_48_cross_sections_of_3d_solids,
    "49_building_3d_nets_tabs_and_assembly": arch_49_building_3d_nets_tabs_and_assembly,
    "50_geometric_net_identification": arch_50_geometric_net_identification,
}

SUBSKILLS = list(ARCHETYPE_BUILDERS.keys())

from .geometric_nets_3d_svg import draw_gr7_blender_solid_svg, harden_gr7_net_svg

_SUBSKILL_BLENDER_SOLIDS: Dict[str, tuple[str, str]] = {
    "01_classify_polyhedron_vs_curved_solid": ("cylinder", "Polyhedra vs Curved Solids"),
    "02_classify_prism_vs_pyramid_distinction": ("triangular_prism", "Prism vs Pyramid Geometry"),
    "03_cube_net": ("cube", "Cube — Faces, Vertices, and Edges"),
    "04_rectangular_prism_faces_vertices_edges": ("rectangular_prism", "Rectangular Prism Properties"),
    "05_triangular_prism_faces_vertices_edges": ("triangular_prism", "Triangular Prism Properties"),
    "06_square_pyramid_faces_vertices_edges": ("square_pyramid", "Square-based Pyramid Properties"),
    "07_tetrahedron_faces_vertices_edges": ("tetrahedron", "Regular Tetrahedron Properties"),
    "08_pentagonal_prism_faces_vertices_edges": ("pentagonal_prism", "Pentagonal Prism Properties"),
    "09_hexagonal_prism_faces_vertices_edges": ("hexagonal_prism", "Hexagonal Prism Properties"),
    "10_pentagonal_pyramid_faces_vertices_edges": ("pentagonal_pyramid", "Pentagonal Pyramid Properties"),
    "11_hexagonal_pyramid_faces_vertices_edges": ("hexagonal_pyramid", "Hexagonal Pyramid Properties"),
    "12_octahedron_platonic_solid_properties": ("octahedron", "Regular Octahedron (Platonic Solid)"),
    "13_dodecahedron_platonic_solid_properties": ("dodecahedron", "Regular Dodecahedron (Platonic Solid)"),
    "14_icosahedron_platonic_solid_properties": ("icosahedron", "Regular Icosahedron (Platonic Solid)"),
    "15_cylinder_properties_curved_surfaces": ("cylinder", "Right Circular Cylinder"),
    "16_cone_properties_curved_surfaces": ("cone", "Right Circular Cone"),
    "17_sphere_properties_curved_surfaces": ("sphere", "Sphere — Curved Surface"),
    "18_eulers_formula_calculation": ("octahedron", "Euler's Polyhedron Formula (F + V - E = 2)"),
    "19_eulers_formula_verify_triangular_prism": ("triangular_prism", "Euler's Formula — Triangular Prism"),
    "20_eulers_formula_verify_square_pyramid": ("square_pyramid", "Euler's Formula — Square Pyramid"),
    "21_eulers_formula_find_edges": ("hexagonal_prism", "Euler's Formula — Solving for Edges"),
    "22_eulers_formula_find_vertices": ("pentagonal_prism", "Euler's Formula — Solving for Vertices"),
    "23_eulers_formula_find_faces": ("dodecahedron", "Euler's Formula — Solving for Faces"),
    "24_eulers_formula_applicability_check": ("cylinder", "Euler's Formula — Polyhedron Domain Check"),
    "25_general_prism_formula_for_n_gon": ("hexagonal_prism", "General n-gonal Prism Formula"),
    "26_general_pyramid_formula_for_n_gon": ("hexagonal_pyramid", "General n-gonal Pyramid Formula"),
    "41_platonic_solids_definition": ("icosahedron", "Regular Polyhedra — Platonic Solids"),
    "42_identifying_3d_object_from_face_description": ("square_pyramid", "3D Polyhedron Face & Vertex Analysis"),
    "43_identifying_3d_object_from_two_hexagonal_bases": ("hexagonal_prism", "Two Parallel Bases — Prism Analysis"),
    "44_common_misconception_confusing_vertex_and_apex": ("cone", "Vertex vs Apex in 3D Solids"),
    "45_common_misconception_counting_cylinder_as_polyhedron": ("cylinder", "Curved Surface vs Flat Polygon Faces"),
    "47_right_prism_vs_oblique_prism_concept": ("rectangular_prism", "Right Prism Perpendicular Lateral Faces"),
    "48_cross_sections_of_3d_solids": ("cube", "Parallel Cross-Section of a Cube"),
}


def _enrich_gr7_3d_payload(q: Dict[str, Any], sub: str, eff_seed: int) -> Dict[str, Any]:
    import re as _re
    q["subskill"] = sub
    q.setdefault("grade", 7)
    q.setdefault("subject", "Mathematics")
    q.setdefault("topic", "Geometry of 3D objects")
    q.setdefault("term", 3)
    p_text = str(q.get("prompt") or q.get("question") or "")
    ans_text = str(q.get("correct_answer") or "")
    if q.get("diagram_spec") and isinstance(q["diagram_spec"], dict):
        q["diagram_spec"] = harden_gr7_net_svg(q["diagram_spec"], eff_seed, p_text, ans_text)
    elif sub in _SUBSKILL_BLENDER_SOLIDS:
        solid_id, hdr = _SUBSKILL_BLENDER_SOLIDS[sub]
        words = [w for w in _re.findall(r"\b([A-Za-z]{4,14})\b", p_text) if w.lower() not in {"state", "name", "what", "which", "explain", "determine"}]
        bind_tok = words[0] if words else "Polyhedron"
        if ans_text and bind_tok.lower() == ans_text.strip().lower():
            bind_tok = "Solid"
        q["diagram_spec"] = draw_gr7_blender_solid_svg(
            solid_type=solid_id,
            seed=eff_seed,
            header_label=hdr,
            footer_label=f"3D Reference ({bind_tok})",
            ans_to_mask=ans_text,
        )
    return q


def generate_question(
    subskill: Optional[str] = None,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    eff_seed = seed if seed is not None else random.randint(1, 1_000_000_000)
    rng = random.Random(eff_seed)
    if subskill is None or subskill not in ARCHETYPE_BUILDERS:
        subskill = rng.choice(SUBSKILLS)
    builder = ARCHETYPE_BUILDERS[subskill]
    return _enrich_gr7_3d_payload(builder(rng), subskill, eff_seed)


def generate(
    count: int = 1,
    seed: Optional[int] = None,
    difficulty: str = "medium",
    mode: str = "compound",
    subskill: Optional[str] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    eff_base = seed if seed is not None else random.randint(1, 1_000_000_000)
    rng = random.Random(eff_base)
    questions = []
    target_sub = str(subskill or "").strip().lower()

    if target_sub and target_sub not in ("compound", "all", "mixed", "auto", "default", "none"):
        matched = None
        for k in ARCHETYPE_BUILDERS:
            if target_sub == k.lower() or target_sub in k.lower():
                matched = k
                break
        for i in range(max(1, count)):
            s_i = eff_base + i * 97
            r_i = random.Random(s_i)
            chosen = matched if matched else r_i.choice(SUBSKILLS)
            q = _enrich_gr7_3d_payload(ARCHETYPE_BUILDERS[chosen](r_i), chosen, s_i)
            q["difficulty"] = difficulty
            q["mode"] = mode
            questions.append(q)
        return questions

    for i in range(max(1, count)):
        s_i = eff_base + i * 97
        r_i = random.Random(s_i)
        s = SUBSKILLS[(rng.randint(0, len(SUBSKILLS) - 1) + i) % len(SUBSKILLS)]
        q = _enrich_gr7_3d_payload(ARCHETYPE_BUILDERS[s](r_i), s, s_i)
        q["difficulty"] = difficulty
        q["mode"] = mode
        questions.append(q)

    return questions

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_classify_polyhedron_vs_curved_solid', '02_classify_prism_vs_pyramid_distinction', '03_cube_net', '04_rectangular_prism_faces_vertices_edges', '05_triangular_prism_faces_vertices_edges', '06_square_pyramid_faces_vertices_edges', '07_tetrahedron_faces_vertices_edges', '08_pentagonal_prism_faces_vertices_edges', '09_hexagonal_prism_faces_vertices_edges', '10_pentagonal_pyramid_faces_vertices_edges', '11_hexagonal_pyramid_faces_vertices_edges', '12_octahedron_platonic_solid_properties', '13_dodecahedron_platonic_solid_properties', '14_icosahedron_platonic_solid_properties', '15_cylinder_properties_curved_surfaces', '16_cone_properties_curved_surfaces', '17_sphere_properties_curved_surfaces', '18_eulers_formula_calculation', '19_eulers_formula_verify_triangular_prism', '20_eulers_formula_verify_square_pyramid', '21_eulers_formula_find_edges', '22_eulers_formula_find_vertices', '23_eulers_formula_find_faces', '24_eulers_formula_applicability_check', '25_general_prism_formula_for_n_gon', '26_general_pyramid_formula_for_n_gon', '28_valid_cube_net_step_pattern_svg', '29_invalid_cube_net_overlapping_faces_svg', '31_opposite_faces_in_cube_net', '36_cylinder_net_surface_area', '41_platonic_solids_definition', '42_identifying_3d_object_from_face_description', '43_identifying_3d_object_from_two_hexagonal_bases', '44_common_misconception_confusing_vertex_and_apex', '45_common_misconception_counting_cylinder_as_polyhedron', '46_common_misconception_cube_net_six_squares_assumption', '47_right_prism_vs_oblique_prism_concept', '48_cross_sections_of_3d_solids', '49_building_3d_nets_tabs_and_assembly', '50_geometric_net_identification'])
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
generate_question = _auto2_wrap_pedagogy(generate_question)

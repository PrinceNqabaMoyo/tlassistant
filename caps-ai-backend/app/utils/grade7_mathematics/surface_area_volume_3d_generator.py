"""Grade 7 Mathematics - Surface Area and Volume of 3D Objects Generator (50 Semantic Archetypes).
Grounded in CAPS: curriculum_docs_auto/Mathematics_Gr7/Term 3/01. Surface area and volume of 3D objects.md
Focus: Cubes and rectangular prisms, surface area (closed/open-top/nets), volume, isometric 3D & net SVGs, metric & capacity conversions (cm3, mm3, m3, litres, ml, kl), word problems, scaling factors, and diagnostic autopsy.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .surface_area_volume_3d_archetypes_01_25 import (
    arch_01_cube_surface_area_integer,
    arch_02_cube_surface_area_from_face_area,
    arch_03_cube_edge_from_surface_area,
    arch_04_cube_open_top_surface_area,
    arch_05_cube_volume_integer,
    arch_06_cube_edge_from_volume,
    arch_07_cube_volume_and_surface_area_comparison,
    arch_08_prism_volume,
    arch_09_rectangular_prism_volume_from_base_area,
    arch_10_rectangular_prism_height_from_volume,
    arch_11_rectangular_prism_width_from_volume,
    arch_12_prism_surface_area,
    arch_13_rectangular_prism_surface_area_open_top,
    arch_14_rectangular_prism_net_face_sum,
    arch_15_count_unit_cubes_in_prism_layer,
    arch_16_isometric_cube_svg_volume,
    arch_17_isometric_rectangular_prism_svg_sa,
    arch_18_isometric_rectangular_prism_svg_volume,
    arch_19_net_of_cube_svg_surface_area,
    arch_20_net_of_rectangular_prism_svg_sa,
    arch_21_unit_conversion_cm3_to_mm3,
    arch_22_unit_conversion_mm3_to_cm3,
    arch_23_unit_conversion_m3_to_cm3,
    arch_24_unit_conversion_cm3_to_m3,
    arch_25_volume_capacity_conversion,
)
from .surface_area_volume_3d_archetypes_26_50 import (
    arch_26_capacity_conversion_cm3_to_litres,
    arch_27_capacity_conversion_litres_to_cm3,
    arch_28_capacity_conversion_m3_to_litres,
    arch_29_capacity_conversion_litres_to_m3,
    arch_30_capacity_conversion_m3_to_kilolitres,
    arch_31_word_problem_fish_tank_capacity_litres,
    arch_32_word_problem_swimming_pool_capacity_m3_litres,
    arch_33_word_problem_water_tank_rate_of_filling,
    arch_34_word_problem_painting_outer_walls_surface_area,
    arch_35_word_problem_packaging_small_boxes_into_carton,
    arch_36_word_problem_gift_wrapping_surface_area,
    arch_37_effect_of_doubling_dimensions_on_volume,
    arch_38_effect_of_doubling_dimensions_on_surface_area,
    arch_39_effect_of_tripling_dimensions_on_volume,
    arch_40_composite_solid_two_prisms_volume,
    arch_41_composite_solid_hollow_prism_volume,
    arch_42_liquid_depth_in_rectangular_container,
    arch_43_common_error_cubic_conversion_trap_1m3,
    arch_44_common_error_forgetting_pairs_in_surface_area_trap,
    arch_45_common_error_confusing_volume_and_surface_area_trap,
    arch_46_common_error_open_box_six_faces_trap,
    arch_47_ratio_of_volumes_two_cubes,
    arch_48_ratio_of_surface_areas_two_cubes,
    arch_49_cost_of_tin_plate_surface_area,
    arch_50_surface_area_and_volume_3d_comprehensive_autopsy,
)

ARCHETYPE_BUILDERS = {
    "01_cube_surface_area_integer": arch_01_cube_surface_area_integer,
    "02_cube_surface_area_from_face_area": arch_02_cube_surface_area_from_face_area,
    "03_cube_edge_from_surface_area": arch_03_cube_edge_from_surface_area,
    "04_cube_open_top_surface_area": arch_04_cube_open_top_surface_area,
    "05_cube_volume_integer": arch_05_cube_volume_integer,
    "06_cube_edge_from_volume": arch_06_cube_edge_from_volume,
    "07_cube_volume_and_surface_area_comparison": arch_07_cube_volume_and_surface_area_comparison,
    "08_prism_volume": arch_08_prism_volume,
    "09_rectangular_prism_volume_from_base_area": arch_09_rectangular_prism_volume_from_base_area,
    "10_rectangular_prism_height_from_volume": arch_10_rectangular_prism_height_from_volume,
    "11_rectangular_prism_width_from_volume": arch_11_rectangular_prism_width_from_volume,
    "12_prism_surface_area": arch_12_prism_surface_area,
    "13_rectangular_prism_surface_area_open_top": arch_13_rectangular_prism_surface_area_open_top,
    "14_rectangular_prism_net_face_sum": arch_14_rectangular_prism_net_face_sum,
    "15_count_unit_cubes_in_prism_layer": arch_15_count_unit_cubes_in_prism_layer,
    "16_isometric_cube_svg_volume": arch_16_isometric_cube_svg_volume,
    "17_isometric_rectangular_prism_svg_sa": arch_17_isometric_rectangular_prism_svg_sa,
    "18_isometric_rectangular_prism_svg_volume": arch_18_isometric_rectangular_prism_svg_volume,
    "19_net_of_cube_svg_surface_area": arch_19_net_of_cube_svg_surface_area,
    "20_net_of_rectangular_prism_svg_sa": arch_20_net_of_rectangular_prism_svg_sa,
    "21_unit_conversion_cm3_to_mm3": arch_21_unit_conversion_cm3_to_mm3,
    "22_unit_conversion_mm3_to_cm3": arch_22_unit_conversion_mm3_to_cm3,
    "23_unit_conversion_m3_to_cm3": arch_23_unit_conversion_m3_to_cm3,
    "24_unit_conversion_cm3_to_m3": arch_24_unit_conversion_cm3_to_m3,
    "25_volume_capacity_conversion": arch_25_volume_capacity_conversion,
    "26_capacity_conversion_cm3_to_litres": arch_26_capacity_conversion_cm3_to_litres,
    "27_capacity_conversion_litres_to_cm3": arch_27_capacity_conversion_litres_to_cm3,
    "28_capacity_conversion_m3_to_litres": arch_28_capacity_conversion_m3_to_litres,
    "29_capacity_conversion_litres_to_m3": arch_29_capacity_conversion_litres_to_m3,
    "30_capacity_conversion_m3_to_kilolitres": arch_30_capacity_conversion_m3_to_kilolitres,
    "31_word_problem_fish_tank_capacity_litres": arch_31_word_problem_fish_tank_capacity_litres,
    "32_word_problem_swimming_pool_capacity_m3_litres": arch_32_word_problem_swimming_pool_capacity_m3_litres,
    "33_word_problem_water_tank_rate_of_filling": arch_33_word_problem_water_tank_rate_of_filling,
    "34_word_problem_painting_outer_walls_surface_area": arch_34_word_problem_painting_outer_walls_surface_area,
    "35_word_problem_packaging_small_boxes_into_carton": arch_35_word_problem_packaging_small_boxes_into_carton,
    "36_word_problem_gift_wrapping_surface_area": arch_36_word_problem_gift_wrapping_surface_area,
    "37_effect_of_doubling_dimensions_on_volume": arch_37_effect_of_doubling_dimensions_on_volume,
    "38_effect_of_doubling_dimensions_on_surface_area": arch_38_effect_of_doubling_dimensions_on_surface_area,
    "39_effect_of_tripling_dimensions_on_volume": arch_39_effect_of_tripling_dimensions_on_volume,
    "40_composite_solid_two_prisms_volume": arch_40_composite_solid_two_prisms_volume,
    "41_composite_solid_hollow_prism_volume": arch_41_composite_solid_hollow_prism_volume,
    "42_liquid_depth_in_rectangular_container": arch_42_liquid_depth_in_rectangular_container,
    "43_common_error_cubic_conversion_trap_1m3": arch_43_common_error_cubic_conversion_trap_1m3,
    "44_common_error_forgetting_pairs_in_surface_area_trap": arch_44_common_error_forgetting_pairs_in_surface_area_trap,
    "45_common_error_confusing_volume_and_surface_area_trap": arch_45_common_error_confusing_volume_and_surface_area_trap,
    "46_common_error_open_box_six_faces_trap": arch_46_common_error_open_box_six_faces_trap,
    "47_ratio_of_volumes_two_cubes": arch_47_ratio_of_volumes_two_cubes,
    "48_ratio_of_surface_areas_two_cubes": arch_48_ratio_of_surface_areas_two_cubes,
    "49_cost_of_tin_plate_surface_area": arch_49_cost_of_tin_plate_surface_area,
    "50_surface_area_and_volume_3d_comprehensive_autopsy": arch_50_surface_area_and_volume_3d_comprehensive_autopsy,
}

from .geometric_nets_3d_svg import draw_gr7_blender_solid_svg, harden_gr7_net_svg

SUBSKILLS = list(ARCHETYPE_BUILDERS.keys())

_GR7_SAV_BLENDER_SOLIDS: Dict[str, tuple[str, str]] = {
    "01_cube_surface_area_integer": ("cube", "Cube — Total Surface Area"),
    "02_cube_surface_area_from_face_area": ("cube", "Cube — Surface Area from Single Face"),
    "03_cube_edge_from_surface_area": ("cube", "Cube — Edge Length from Surface Area"),
    "04_cube_open_top_surface_area": ("cube", "Open-Top Cube (5 Square Faces)"),
    "05_cube_volume_integer": ("cube", "Cube — Cubic Volume"),
    "06_cube_edge_from_volume": ("cube", "Cube — Edge Length from Volume"),
    "07_cube_volume_and_surface_area_comparison": ("cube", "Cube — Volume vs Surface Area"),
    "08_prism_volume": ("rectangular_prism", "Right Rectangular Prism — Volume"),
    "09_rectangular_prism_volume_from_base_area": ("rectangular_prism", "Rectangular Prism — Base Area × Height"),
    "10_rectangular_prism_height_from_volume": ("rectangular_prism", "Rectangular Prism — Unknown Height"),
    "11_rectangular_prism_width_from_volume": ("rectangular_prism", "Rectangular Prism — Unknown Width"),
    "12_prism_surface_area": ("rectangular_prism", "Right Rectangular Prism — Surface Area"),
    "13_rectangular_prism_surface_area_open_top": ("rectangular_prism", "Open-Top Rectangular Container (5 Faces)"),
    "15_count_unit_cubes_in_prism_layer": ("rectangular_prism", "Unit Cube Layers in Rectangular Prism"),
    "31_word_problem_fish_tank_capacity_litres": ("rectangular_prism", "Rectangular Fish Tank — Capacity"),
    "32_word_problem_swimming_pool_capacity_m3_litres": ("rectangular_prism", "Rectangular Swimming Pool — Volume"),
    "33_word_problem_water_tank_rate_of_filling": ("rectangular_prism", "Water Storage Tank — Filling Rate"),
    "34_word_problem_painting_outer_walls_surface_area": ("rectangular_prism", "Outer Walls Surface Area"),
    "35_word_problem_packaging_small_boxes_into_carton": ("rectangular_prism", "Packing Small Boxes into Master Carton"),
    "36_word_problem_gift_wrapping_surface_area": ("rectangular_prism", "Gift Box Wrapping — Total Surface Area"),
    "37_effect_of_doubling_dimensions_on_volume": ("cube", "3D Solid Scaling — Doubled Edges (Volume)"),
    "38_effect_of_doubling_dimensions_on_surface_area": ("cube", "3D Solid Scaling — Doubled Edges (Area)"),
    "39_effect_of_tripling_dimensions_on_volume": ("rectangular_prism", "3D Solid Scaling — Tripled Dimensions"),
    "40_composite_solid_two_prisms_volume": ("l_shaped_prism", "Composite L-Shaped Two-Prism Solid"),
    "41_composite_solid_hollow_prism_volume": ("rectangular_prism", "Hollow Rectangular Prism Shell"),
    "42_liquid_depth_in_rectangular_container": ("rectangular_prism", "Liquid Depth in Rectangular Container"),
    "47_ratio_of_volumes_two_cubes": ("cube", "Volume Ratio of Scaled Cubes"),
    "48_ratio_of_surface_areas_two_cubes": ("cube", "Surface Area Ratio of Scaled Cubes"),
    "49_cost_of_tin_plate_surface_area": ("rectangular_prism", "Sheet-Metal Tin Container Surface Area"),
}


def _enrich_gr7_sav_payload(q: Dict[str, Any], sub: str, eff_seed: int) -> Dict[str, Any]:
    import re as _re
    q["subskill"] = sub
    q.setdefault("grade", 7)
    q.setdefault("subject", "Mathematics")
    q.setdefault("topic", "Surface area and volume of 3D objects")
    q.setdefault("term", 3)
    p_text = str(q.get("prompt") or q.get("question") or "")
    w_text = str(q.get("worked_solution") or "")
    ans_text = str(q.get("correct_answer") or "").strip()

    if q.get("diagram_spec") and isinstance(q["diagram_spec"], dict):
        if sub in ("16_isometric_cube_svg_volume", "17_isometric_rectangular_prism_svg_sa", "18_isometric_rectangular_prism_svg_volume"):
            solid_k = "cube" if "cube" in sub else "rectangular_prism"
            exam_plate = f"/diagrams/blender_3d_{solid_k}_exam_stipple.jpg"
            glb_model = f"/models/blender_3d_{solid_k}.glb"
            svg_orig = str(q["diagram_spec"].get("svg") or "")
            img_bg = f'<image href="{exam_plate}" x="20" y="24" width="280" height="170" preserveAspectRatio="xMidYMid meet" opacity="0.22"/>'
            svg_enh = _re.sub(
                r"<svg\b",
                f'<!-- s:{eff_seed} --><svg data-blender-plate="{exam_plate}" data-model-glb="{glb_model}"',
                svg_orig,
                count=1,
            )
            svg_enh = _re.sub(r"(<svg[^>]*>)", r"\1" + img_bg, svg_enh, count=1)
            q["diagram_spec"] = {
                "kind": "inline_svg",
                "diagram_role": "context",
                "blender_plate": exam_plate,
                "model_glb": glb_model,
                "svg": svg_enh,
            }
        else:
            q["diagram_spec"] = harden_gr7_net_svg(q["diagram_spec"], eff_seed, p_text + " " + w_text, ans_text)
    elif sub in _GR7_SAV_BLENDER_SOLIDS:
        solid_id, hdr = _GR7_SAV_BLENDER_SOLIDS[sub]
        nums = _re.findall(r"\b\d+\b", p_text)
        ftr = f"Given Measurement: {nums[0]}" if nums else "3D Mensuration Solid"
        if ans_text and ftr.lower() == ans_text.lower():
            ftr = "3D Mensuration Solid"
        q["diagram_spec"] = draw_gr7_blender_solid_svg(
            solid_type=solid_id,
            seed=eff_seed,
            header_label=hdr,
            footer_label=ftr,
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
    return _enrich_gr7_sav_payload(builder(rng), subskill, eff_seed)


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
    questions: List[Dict[str, Any]] = []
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
            q = _enrich_gr7_sav_payload(ARCHETYPE_BUILDERS[chosen](r_i), chosen, s_i)
            q["difficulty"] = difficulty
            q["mode"] = mode
            questions.append(q)
        return questions

    for i in range(max(1, count)):
        s_i = eff_base + i * 97
        r_i = random.Random(s_i)
        s = SUBSKILLS[(rng.randint(0, len(SUBSKILLS) - 1) + i) % len(SUBSKILLS)]
        q = _enrich_gr7_sav_payload(ARCHETYPE_BUILDERS[s](r_i), s, s_i)
        q["difficulty"] = difficulty
        q["mode"] = mode
        questions.append(q)

    return questions

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['07_cube_volume_and_surface_area_comparison', '11_rectangular_prism_width_from_volume', '13_rectangular_prism_surface_area_open_top', '16_isometric_cube_svg_volume', '17_isometric_rectangular_prism_svg_sa', '18_isometric_rectangular_prism_svg_volume', '22_unit_conversion_mm3_to_cm3', '23_unit_conversion_m3_to_cm3', '24_unit_conversion_cm3_to_m3', '27_capacity_conversion_litres_to_cm3', '29_capacity_conversion_litres_to_m3', '31_word_problem_fish_tank_capacity_litres', '32_word_problem_swimming_pool_capacity_m3_litres', '33_word_problem_water_tank_rate_of_filling', '34_word_problem_painting_outer_walls_surface_area', '35_word_problem_packaging_small_boxes_into_carton', '36_word_problem_gift_wrapping_surface_area', '37_effect_of_doubling_dimensions_on_volume', '38_effect_of_doubling_dimensions_on_surface_area', '39_effect_of_tripling_dimensions_on_volume', '40_composite_solid_two_prisms_volume', '41_composite_solid_hollow_prism_volume', '42_liquid_depth_in_rectangular_container', '43_common_error_cubic_conversion_trap_1m3', '44_common_error_forgetting_pairs_in_surface_area_trap', '45_common_error_confusing_volume_and_surface_area_trap', '46_common_error_open_box_six_faces_trap', '47_ratio_of_volumes_two_cubes', '48_ratio_of_surface_areas_two_cubes', '49_cost_of_tin_plate_surface_area', '50_surface_area_and_volume_3d_comprehensive_autopsy'])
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

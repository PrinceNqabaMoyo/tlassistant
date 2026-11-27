"""Grade 12 Mathematical Literacy - Term 1: SCALE AND MAP WORK Generator.

Exhaustively grounded in:
  - curriculum_source_files/Textbook_MathematicalLiteracy_Gr12_scale-and-map-work.pdf
  - curriculum_docs_auto/MathematicalLiteracy_Gr12/Term 1/01. scale and map work.md
  - Via Afrika Mathematical Literacy Grade 12 (LB Pages 128-145)
  - South African National Curriculum Standards (CAPS pp. 73-75)

Features:
  - 52 distinct subskill archetypes covering:
      * Number Scale Calculations & Conversions (Subskills 1 to 8)
      * Strip Road Maps & Distance Matrix Charts (Subskills 9 to 16)
      * Vehicle Operating Costs — AA Rate Tables (Subskills 17 to 24)
      * Route Costing, Toll Plazas & Multi-Modal Travel (Subskills 25 to 32)
      * Fuel Consumption & Vehicle Range Planning (Subskills 33 to 40)
      * Compass Directions, Bearings & Elevation Views (Subskills 41 to 46)
      * Comprehensive Journey Plans, Multi-Stop Logistics & Itineraries (Subskills 47 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Formula / Scale / Table Factor Identification [1 Mark: Method]
      Step 2: Technical Substitution & Progressive Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Final Units [1 Mark: Accuracy]
  - Strict South African number formatting with comma decimals and space grouping (e.g. 1 400 km, R 4,20/km).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr12_scale_and_map_work import (
    BUILDERS,
    DISPATCH_TABLE,
    SUBSKILLS,
    SUBSKILLS_METADATA,
)


def _build_seeded_gr12_scale_map_svg(item: Dict[str, Any], r: random.Random) -> str:
    """Build a deterministic, seed-varied Paper & Ink Scale / Route / AA Cost Stimulus SVG."""
    import re as _re
    from xml.sax.saxutils import escape as _esc

    p_text = str(item.get("prompt") or item.get("question_text") or "")
    ans_str = str(item.get("correct_answer") or "").strip()

    nums = [n.strip() for n in _re.findall(r"\b\d+(?:[\s]\d{3})*(?:[.,]\d+)?\b", p_text) if n.strip()]
    n1 = nums[0] if nums else str(r.choice([25, 50, 100, 250]))
    n2 = nums[1] if len(nums) > 1 else str(r.choice([120, 350, 568]))
    words = [w for w in _re.findall(r"\b([A-Za-z]{4,14})\b", p_text) if w.lower() not in {"what", "which", "calculate", "determine", "given", "that", "from", "with"}]
    ctx_word = words[0] if words else "Corridor"
    if ans_str and ctx_word.lower() == ans_str.lower():
        ctx_word = "Route"

    seed_tag = r.randint(10000, 999999)
    seg_w = 76 + r.choice([0, 4, 8])
    svg = (
        f'<!-- s:{seed_tag} -->'
        f'<svg viewBox="0 0 540 150" xmlns="http://www.w3.org/2000/svg" width="100%" style="max-width:540px;background:#ffffff;font-family:system-ui,sans-serif;">'
        f'<rect x="8" y="8" width="524" height="134" rx="8" fill="#FAF8F3" stroke="#1E2022" stroke-width="1.5"/>'
        f'<rect x="8" y="8" width="524" height="30" rx="6" fill="#13519C"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">SCALE &amp; ROUTE LOGISTICS STIMULUS — {_esc(ctx_word.upper())}</text>'
        f'<rect x="60" y="62" width="{seg_w}" height="16" fill="#1E2022" stroke="#1E2022" stroke-width="1.5"/>'
        f'<rect x="{60 + seg_w}" y="62" width="{seg_w}" height="16" fill="#FFFFFF" stroke="#1E2022" stroke-width="1.5"/>'
        f'<rect x="{60 + 2 * seg_w}" y="62" width="{seg_w}" height="16" fill="#1E2022" stroke="#1E2022" stroke-width="1.5"/>'
        f'<rect x="{60 + 3 * seg_w}" y="62" width="{seg_w}" height="16" fill="#FFFFFF" stroke="#1E2022" stroke-width="1.5"/>'
        f'<line x1="60" y1="96" x2="{60 + 4 * seg_w}" y2="96" stroke="#2563EB" stroke-width="2"/>'
        f'<circle cx="60" cy="96" r="4" fill="#DC2626"/>'
        f'<circle cx="{60 + 4 * seg_w}" cy="96" r="4" fill="#DC2626"/>'
        f'<text x="60" y="56" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">0</text>'
        f'<text x="{60 + 2 * seg_w}" y="56" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">Ref A: {_esc(n1)}</text>'
        f'<text x="{60 + 4 * seg_w}" y="56" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">Ref B: {_esc(n2)}</text>'
        f'<text x="270" y="122" text-anchor="middle" font-size="10" fill="#334155">Distance = Speed × Time  |  Map Scale 1 : N  |  Total Operating Cost = Fixed + Running</text>'
        f'</svg>'
    )
    return svg


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    archetype_index: Optional[int] = None,
    count: int = 1,
    **kwargs: Any
) -> List[Dict[str, Any]]:
    """Master generation entry point for Grade 12 Mathematical Literacy: Scale and Map Work."""
    r = random.Random(seed)
    results: List[Dict[str, Any]] = []

    for _ in range(max(1, count)):
        chosen_subskill = subskill

        if not chosen_subskill and archetype_index is not None:
            if 0 <= archetype_index < len(SUBSKILLS):
                chosen_subskill = SUBSKILLS[archetype_index]
            else:
                chosen_subskill = SUBSKILLS[archetype_index % len(SUBSKILLS)]

        if not chosen_subskill or chosen_subskill not in DISPATCH_TABLE:
            chosen_subskill = r.choice(SUBSKILLS)

        gen_fn = DISPATCH_TABLE[chosen_subskill]
        item = gen_fn(r)
        item["subskill"] = chosen_subskill
        if not item.get("diagram_spec") and not item.get("diagram"):
            item["diagram_spec"] = {
                "kind": "inline_svg",
                "diagram_role": "context",
                "title": "Map Graphic Scale & Route Reference",
                "svg": _build_seeded_gr12_scale_map_svg(item, r),
            }
        results.append(item)

    return results


def get_subskills() -> List[str]:
    """Return the list of all 52 supported subskill keys."""
    return list(SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['25_sanral_toll_plaza_fees_calculation', '27_long_distance_bus_schedule_timetable', '29_passenger_train_vs_intercity_bus', '30_cost_comparison_solo_driver_vs_bus_vs_carpool', '40_electric_vehicle_vs_petrol_energy_cost_km', '43_overhead_highway_gantry_lane_signage', '45_southern_hemisphere_solar_room_orientation', '48_freight_multi_drop_delivery_shift_duration', '51_car_rental_break_even_driving_distance', '52_sports_team_transport_mode_optimization'])
_AUTO1_DOMAIN = 'Mathematical Literacy'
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
        _req_sub = str(kwargs.get('subskill') or kwargs.get('subskill_id') or '')
        def _maybe_ctx(_q, _idx=0):
            if not isinstance(_q, dict):
                return
            _sub = str(_q.get('subskill') or _q.get('subskill_id') or _q.get('archetype') or '')
            if not _sub or _sub in _AUTO1_STATIC_SUBSKILLS or _req_sub in _AUTO1_STATIC_SUBSKILLS:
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

"""Grade 12 Mathematical Literacy - Term 4: CONVERSIONS AND TIME Generator.

Exhaustively grounded in:
  - curriculum_docs_auto/MathematicalLiteracy_Gr12/Term 4/01. conversions & time.md
  - Via Afrika Mathematical Literacy Grade 12 (LB Pages 18-27)
  - South African National Curriculum Standards (CAPS pp. 62-63)

Features:
  - 52 distinct subskill archetypes covering:
      * Solid, Liquid & Calculated Volume Conversions (Subskills 1 to 8)
      * Area Spread Rates, Paint, Chemicals & Pesticides (Subskills 9 to 16)
      * Building Materials, Concrete Mixes & Mortar Ratios (Subskills 17 to 24)
      * Cooking, Baking & Imperial/Metric Conversions (Subskills 25 to 32)
      * Travel Timetables, Transit & Journey Schedules (Subskills 33 to 40)
      * Speed, Distance & Time Calculations (Subskills 41 to 46)
      * Tide Tables, Daylight Duration & International Time Zones (Subskills 47 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Formula / Conversion Factor / Timetable Identification [1 Mark: Method]
      Step 2: Technical Substitution & Progressive Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Physical Interpretation [1 Mark: Accuracy]
  - Strict South African currency formatting (e.g. R 449,00) and comma decimals (e.g. 11,5 ℓ, 1,2 h).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr12_conversions_and_time import (
    SUBSKILL_DISPATCH,
    SUBSKILL_LIST,
    SUBSKILL_METADATA,
    generate_subskill,
)

SUBSKILLS = [item[0] for item in SUBSKILL_LIST]
DISPATCH_TABLE = SUBSKILL_DISPATCH
SUBSKILLS_METADATA = SUBSKILL_METADATA


def _build_seeded_gr12_conv_time_svg(item: Dict[str, Any], r: random.Random) -> str:
    """Build a deterministic, seed-varied Paper & Ink Measurement/Time Conversion Stimulus SVG."""
    import re as _re
    from xml.sax.saxutils import escape as _esc

    p_text = str(item.get("prompt") or item.get("question_text") or "")
    ans_str = str(item.get("correct_answer") or "").strip()

    times = _re.findall(r"\b\d{1,2}:\d{2}\b", p_text)
    nums = [n.strip() for n in _re.findall(r"\b\d+(?:[\s]\d{3})*(?:[.,]\d+)?\b", p_text) if n.strip()]
    v1 = times[0] if times else (nums[0] if nums else "1 000")
    v2 = times[1] if len(times) > 1 else (nums[1] if len(nums) > 1 else "60")
    words = [w for w in _re.findall(r"\b([A-Za-z]{4,14})\b", p_text) if w.lower() not in {"what", "which", "calculate", "determine", "given", "that", "from", "with"}]
    ctx_word = words[0] if words else "Measurement"
    if ans_str and ctx_word.lower() == ans_str.lower():
        ctx_word = "Quantity"

    seed_tag = r.randint(10000, 999999)
    bw = 132 + r.choice([0, 4, 8])
    svg = (
        f'<!-- s:{seed_tag} -->'
        f'<svg viewBox="0 0 560 156" xmlns="http://www.w3.org/2000/svg" width="100%" style="max-width:560px;background:#ffffff;font-family:system-ui,sans-serif;">'
        f'<rect x="8" y="8" width="544" height="140" rx="8" fill="#FAF8F3" stroke="#1E2022" stroke-width="1.5"/>'
        f'<rect x="8" y="8" width="544" height="30" rx="6" fill="#13519C"/>'
        f'<text x="280" y="28" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">CONVERSIONS &amp; TIME STIMULUS — {_esc(ctx_word.upper())}</text>'
        f'<rect x="28" y="54" width="{bw}" height="46" rx="6" fill="#EFF6FF" stroke="#13519C" stroke-width="1.5"/>'
        f'<text x="{28 + bw // 2}" y="75" text-anchor="middle" font-size="11" font-weight="bold" fill="#13519C">Given A: {_esc(v1)}</text>'
        f'<text x="{28 + bw // 2}" y="92" text-anchor="middle" font-size="9" fill="#475569">km / kL / t / h</text>'
        f'<line x1="{34 + bw}" y1="77" x2="212" y2="77" stroke="#334155" stroke-width="2"/>'
        f'<rect x="218" y="54" width="{bw}" height="46" rx="6" fill="#FFFFFF" stroke="#0284C7" stroke-width="1.5"/>'
        f'<text x="{218 + bw // 2}" y="75" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">Given B: {_esc(v2)}</text>'
        f'<text x="{218 + bw // 2}" y="92" text-anchor="middle" font-size="9" fill="#475569">m / L / kg / min</text>'
        f'<line x1="{224 + bw}" y1="77" x2="402" y2="77" stroke="#334155" stroke-width="2"/>'
        f'<rect x="408" y="54" width="124" height="46" rx="6" fill="#ECFDF5" stroke="#059669" stroke-width="1.5"/>'
        f'<text x="470" y="75" text-anchor="middle" font-size="11" font-weight="bold" fill="#059669">Target Unit</text>'
        f'<text x="470" y="92" text-anchor="middle" font-size="9" fill="#065F46">mm / mL / g / s</text>'
        f'<text x="280" y="128" text-anchor="middle" font-size="10" fill="#334155">1 m³ = 1 kL = 1 000 L  |  1 L = 1 000 mL = 1 000 cm³  |  1 h = 60 min</text>'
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
    """Master generation entry point for Grade 12 Mathematical Literacy: Conversions and Time."""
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
                "title": "Metric Unit & Time Conversion Stimulus",
                "svg": _build_seeded_gr12_conv_time_svg(item, r),
            }
        results.append(item)

    return results


def get_subskills() -> List[str]:
    """Return the list of all 52 supported subskill keys."""
    return list(SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['21_converting_wheelbarrows_to_bucket_ratio', '32_cost_per_unit_volume_comparison', '33_reading_transit_timetable_departures', '37_latest_departure_time_with_buffer', '39_multi_leg_journey_layover_scheduling', '44_travel_time_with_rest_stops', '45_estimated_arrival_with_traffic_slowdown', '49_elapsed_time_between_tides', '50_safe_boating_water_depth_window', '52_international_time_zones_travel'])
_AUTO1_DOMAIN = 'Mathematical Literacy'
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

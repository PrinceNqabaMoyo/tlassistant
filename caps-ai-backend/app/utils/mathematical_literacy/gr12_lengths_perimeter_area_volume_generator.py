"""Grade 12 Mathematical Literacy - Term 1: MEASUREMENT (LENGTHS, PERIMETER, AREA, VOLUME & PACKAGING) Generator.

Exhaustively grounded in:
  - curriculum_source_files/Textbook_MathematicalLiteracy_Gr12_lengths-perimeter-area-and-volume.pdf
  - Via Afrika Mathematical Literacy Grade 12 (LB Pages 162-195)
  - South African National Curriculum Standards (CAPS pp. 58-62)

Features:
  - 52 distinct subskill archetypes covering:
      * Lengths, Perimeters & Boundaries (Subskills 1 to 8)
      * Areas, Paving & Tiling (Subskills 9 to 16)
      * Surface Areas, Painting & Sheeting (Subskills 17 to 24)
      * Volumes, Liquid Capacity & Fill-Time (Subskills 25 to 32)
      * Earthworks, Bulk Materials & Dam Capacities (Subskills 33 to 40)
      * Packaging, 3D Stacking & Volumetric Packing Efficiency (Subskills 41 to 46)
      * Multi-step Project Costing, Quotations & Optimization (Subskills 47 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Formula / Dimension Identification [1 Mark: Method]
      Step 2: Technical Substitution & Progressive Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Final Units [1 Mark: Accuracy]
  - Strict South African number formatting with comma decimals and space grouping (e.g. 1 250,50 m²).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr12_measurement_lengths_perimeter_area_volume import (
    BUILDERS,
    DISPATCH_TABLE,
    SUBSKILLS,
    SUBSKILLS_METADATA,
)


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    archetype_index: Optional[int] = None,
    count: int = 1,
    **kwargs: Any
) -> List[Dict[str, Any]]:
    """Master generation entry point for Grade 12 Mathematical Literacy: Measurement."""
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
        if not item.get("diagram_spec") and not item.get("diagram"):
            item["diagram_spec"] = {
                "kind": "mensuration_3d",
                "diagram_role": "context",
                "title": "3D Measurement & Mensuration Reference Schematic",
                "shape": "rectangular_prism",
                "length_label": "L",
                "width_label": "W",
                "height_label": "H",
            }
        results.append(item)

    return results


def get_subskills() -> List[str]:
    """Return the list of all 52 supported subskill keys."""
    return list(SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['08_multi_strand_barbed_wire_fencing', '13_l_shaped_composite_floor_area', '16_kikuyu_turf_rolls_coverage', '24_corrugated_roof_sheeting_with_overlap', '28_jojo_tank_holding_capacity_litres', '30_daily_water_drawdown_depth', '31_trapezoidal_waste_skip_volume', '32_stepped_concrete_slab_volume', '42_package_orientation_comparison', '44_wasted_airspace_volume_in_box', '45_volumetric_packing_efficiency_percentage'])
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

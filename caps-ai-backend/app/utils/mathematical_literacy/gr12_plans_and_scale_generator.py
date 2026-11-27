"""Grade 12 Mathematical Literacy - Term 2: PLANS AND SCALE Generator.

Exhaustively grounded in:
  - curriculum_docs_auto/MathematicalLiteracy_Gr12/Term 2/01. plans and scale.md
  - Via Afrika Mathematical Literacy Grade 12 (LB Pages 254-263)
  - South African National Curriculum Standards (CAPS pp. 73, 76-78)

Features:
  - 52 distinct subskill archetypes covering:
      * Determining Number Scales & Conversions (Subskills 1 to 8)
      * Bar Scale Construction & Conversion (Subskills 9 to 16)
      * Elevation Plans & Multi-View Projections (Subskills 17 to 24)
      * Architectural Floor Plans, Symbols & SANS Compliance (Subskills 25 to 32)
      * Site Plans, Boundaries & Municipal Bylaws (Subskills 33 to 40)
      * Cross-Sectional Technical Details (Subskills 41 to 46)
      * Material Takeoffs & Construction Costing (Subskills 47 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Formula / Scale / Ratio Identification [1 Mark: Method]
      Step 2: Technical Substitution & Progressive Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Dimension Unit Statement [1 Mark: Accuracy]
  - Strict South African number formatting with comma decimals and space grouping (e.g. 1 200 mm, R 450,00, 15,5 cm).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr12_plans_and_scale import (
    BUILDERS,
    DISPATCH_TABLE,
    SUBSKILLS,
    SUBSKILLS_METADATA,
)


def _build_seeded_gr12_plan_scale_svg(item: Dict[str, Any], r: random.Random) -> str:
    """Build a deterministic, seed-varied Paper & Ink Architectural Plan & Scale Schematic SVG."""
    import re as _re
    from xml.sax.saxutils import escape as _esc

    p_text = str(item.get("prompt") or item.get("question_text") or "")
    ans_str = str(item.get("correct_answer") or "").strip()

    m_scale = _re.search(r"(1\s*:\s*\d[\d\s]*)", p_text)
    nums = [n.strip() for n in _re.findall(r"\b\d+(?:[\s]\d{3})*(?:[.,]\d+)?\b", p_text) if n.strip()]
    sc_tok = m_scale.group(1).strip() if m_scale else "1 : 100"
    d1 = nums[0] if nums else "4,5"
    d2 = nums[1] if len(nums) > 1 else "3,2"
    words = [w for w in _re.findall(r"\b([A-Za-z]{4,14})\b", p_text) if w.lower() not in {"what", "which", "calculate", "determine", "given", "that", "from", "with"}]
    ctx_word = words[0] if words else "Building"
    if ans_str and ctx_word.lower() == ans_str.lower():
        ctx_word = "Structure"

    seed_tag = r.randint(10000, 999999)
    rw = 340 + r.choice([0, 8, 16])
    split_x = 60 + rw // 2
    svg = (
        f'<!-- s:{seed_tag} -->'
        f'<svg viewBox="0 0 540 190" xmlns="http://www.w3.org/2000/svg" width="100%" style="max-width:540px;background:#ffffff;font-family:system-ui,sans-serif;">'
        f'<rect x="8" y="8" width="524" height="174" rx="8" fill="#FAF8F3" stroke="#1E2022" stroke-width="1.5"/>'
        f'<rect x="8" y="8" width="524" height="30" rx="6" fill="#13519C"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">ARCHITECTURAL PLAN &amp; SCALE SCHEMATIC — {_esc(ctx_word.upper())} ({_esc(sc_tok)})</text>'
        f'<rect x="60" y="54" width="{rw}" height="104" fill="#FFFFFF" stroke="#1E293B" stroke-width="3"/>'
        f'<line x1="{split_x}" y1="54" x2="{split_x}" y2="158" stroke="#1E293B" stroke-width="2"/>'
        f'<rect x="{60 + 28}" y="51" width="44" height="6" fill="#38BDF8" stroke="#0284C7" stroke-width="1"/>'
        f'<path d="M {split_x} 118 A 22 22 0 0 1 {split_x + 22} 96" fill="none" stroke="#2563EB" stroke-width="1.5" stroke-dasharray="2,2"/>'
        f'<line x1="{split_x}" y1="118" x2="{split_x + 22}" y2="96" stroke="#2563EB" stroke-width="2"/>'
        f'<text x="{60 + rw // 4}" y="108" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">Zone A ({_esc(d1)})</text>'
        f'<text x="{split_x + rw // 4}" y="108" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">Zone B ({_esc(d2)})</text>'
        f'<circle cx="475" cy="96" r="18" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>'
        f'<polygon points="475,82 480,100 475,95 470,100" fill="#DC2626"/>'
        f'<text x="475" y="76" text-anchor="middle" font-size="10" font-weight="bold" fill="#DC2626">N</text>'
        f'<text x="270" y="174" text-anchor="middle" font-size="10" fill="#475569">Scale Reference: {_esc(sc_tok)}</text>'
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
    """Master generation entry point for Grade 12 Mathematical Literacy: Plans and Scale."""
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
                "title": "Architectural Floor Plan Reference Layout",
                "svg": _build_seeded_gr12_plan_scale_svg(item, r),
            }
        results.append(item)

    return results


def get_subskills() -> List[str]:
    """Return the list of all 52 supported subskill keys."""
    return list(SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['19_shared_measurements_front_vs_left_side_view', '26_decoding_window_symbols_sills_and_frames', '32_circulation_flow_and_door_swing_conflict_safety', '39_true_north_orientation_passive_solar_heating', '42_damp_proof_course_dpc_location_and_purpose'])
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

"""Grade 11 Mathematics — Linear Programming & Investigations: 50 Distinct Semantic Subskill Archetypes.
Deterministic 6-Pillar Generator conforming to South African National Curriculum Standards.
Reference curriculum:
- curriculum_docs_auto/Mathematics_Gr11/Term 1/01. Linear programming.md
- curriculum_docs_auto/Mathematics_Gr11/Term 1/02. investigation and projects.md

Covers 50 distinct semantic subskills (01..50):
- Formulating linear inequality constraints and objective functions from word contexts (01..10)
- Graphing linear inequalities, boundary lines, feasible regions, and corner vertices (11..25)
- Objective function evaluation, search-line gradient method, and corner-point theorem (26..38)
- Applied optimisation models, mathematical investigations, sensitivity analysis, and diagnostic autopsy (39..50)
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from ._math_common import rng
from .linear_programming_archetypes_01_25 import ARCHETYPES_01_25
from .linear_programming_archetypes_26_50 import ARCHETYPES_26_50

ARCHETYPES: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {
    **ARCHETYPES_01_25,
    **ARCHETYPES_26_50,
}

BUILDERS = ARCHETYPES
SUBSKILLS: List[str] = list(ARCHETYPES.keys())
ORDERED_SUBSKILLS: List[str] = SUBSKILLS
AVAILABLE_SUBSKILLS: List[str] = SUBSKILLS

LEGACY_BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {
    "elementary_inequalities_formulation": ARCHETYPES["06_formulate_two_resource_manufacturing_system_from_table"],
    "elementary_corner_points": ARCHETYPES["22_list_all_corner_point_vertices_of_bounded_feasible_region_svg"],
    "elementary_profit_maximisation": ARCHETYPES["27_maximise_profit_using_corner_point_theorem_svg"],
}


def get_subskills() -> List[str]:
    """Return the ordered list of 50 semantic subskill identifiers."""
    return list(SUBSKILLS)


def _build_seeded_lp_constraint_svg(q: Dict[str, Any], seed_val: int) -> str:
    """Build a deterministic, seed-varied Paper & Ink LP constraint-domain SVG bound to prompt tokens."""
    import re as _re
    from xml.sax.saxutils import escape as _esc

    p_text = str(q.get("question_text") or q.get("prompt") or "")
    ans_str = str(q.get("correct_answer") or q.get("expected_answer") or "").strip()

    raw_nums = [int(m) for m in _re.findall(r"\b(\d{1,4})\b", p_text) if int(m) > 0]
    n1 = raw_nums[0] if len(raw_nums) >= 1 else (10 + (seed_val % 9))
    n2 = raw_nums[1] if len(raw_nums) >= 2 else (14 + (seed_val % 11))
    words = [
        w for w in _re.findall(r"\b([A-Za-z]{4,14})\b", p_text)
        if w.lower() not in {"write", "down", "state", "find", "calculate", "determine", "given", "that", "with", "from", "into", "linear", "inequality", "constraint", "constraints"}
    ]
    focus_word = words[0].title() if words else "Resource"

    # Geometry varies deterministically across seeds [101, 102, 103]
    ox = 58 + (seed_val % 5) * 2
    oy = 202 - (seed_val % 3) * 2
    pw = 250 + (seed_val % 4) * 4
    ph = 148 + (seed_val % 3) * 3
    x_end = ox + int(pw * (0.68 + (seed_val % 5) * 0.04))
    y_end = oy - int(ph * (0.66 + ((seed_val // 2) % 5) * 0.04))
    mid_x = int((ox + x_end) * 0.52)
    mid_y = int((oy + y_end) * 0.52)

    lbl_top = f"Bound A: {n1}"
    lbl_right = f"Bound B: {n2}"
    lbl_hdr = f"First-Quadrant Constraint Plane ({focus_word}: {n1}, {n2})"
    if ans_str and len(ans_str) >= 3:
        if lbl_top.lower() == ans_str.lower():
            lbl_top = "Bound A"
        if lbl_right.lower() == ans_str.lower():
            lbl_right = "Bound B"

    svg = (
        f'<!-- s:{seed_val} -->'
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 240" width="100%" '
        f'style="max-width:420px;background:#ffffff;font-family:system-ui,sans-serif;">'
        f'<rect x="4" y="4" width="412" height="232" rx="8" fill="#FAF8F3" stroke="#CBD5E1" stroke-width="1.5"/>'
        f'<text x="210" y="24" text-anchor="middle" font-size="11" font-weight="bold" fill="#1E293B">{_esc(lbl_hdr)}</text>'
        f'<polygon points="{ox},{oy} {ox},{y_end} {mid_x},{mid_y} {x_end},{oy}" fill="#DBEAFE" fill-opacity="0.65" stroke="#2563EB" stroke-width="1.5"/>'
        f'<line x1="{ox}" y1="36" x2="{ox}" y2="{oy}" stroke="#1E293B" stroke-width="2"/>'
        f'<line x1="{ox}" y1="{oy}" x2="{ox + pw}" y2="{oy}" stroke="#1E293B" stroke-width="2"/>'
        f'<line x1="{ox}" y1="{y_end}" x2="{x_end}" y2="{oy}" stroke="#1D4ED8" stroke-width="2" stroke-dasharray="5,3"/>'
        f'<circle cx="{ox}" cy="{y_end}" r="4" fill="#1D4ED8"/>'
        f'<circle cx="{x_end}" cy="{oy}" r="4" fill="#1D4ED8"/>'
        f'<circle cx="{ox}" cy="{oy}" r="3.5" fill="#0F172A"/>'
        f'<text x="{ox + 8}" y="{y_end + 4}" font-size="10" font-weight="600" fill="#1E3A8A">{_esc(lbl_top)}</text>'
        f'<text x="{x_end}" y="{oy + 16}" text-anchor="middle" font-size="10" font-weight="600" fill="#1E3A8A">{_esc(lbl_right)}</text>'
        f'<text x="{ox - 8}" y="{oy + 14}" text-anchor="end" font-size="10" fill="#475569">O(0; 0)</text>'
        f'<text x="{ox + pw - 4}" y="{oy - 6}" text-anchor="end" font-size="11" font-weight="bold" fill="#0F172A">x ≥ 0</text>'
        f'<text x="{ox + 8}" y="46" font-size="11" font-weight="bold" fill="#0F172A">y ≥ 0</text>'
        f'</svg>'
    )
    return svg


def _ensure_lp_diagram(q: Dict[str, Any], seed_val: int = 101) -> Dict[str, Any]:
    if isinstance(q, dict) and not q.get("diagram_spec") and not q.get("diagram"):
        q["diagram_spec"] = {
            "kind": "inline_svg",
            "diagram_role": "context",
            "title": "Linear Programming Constraint Domain",
            "svg": _build_seeded_lp_constraint_svg(q, seed_val),
        }
    return q


def generate_question(subskill: Optional[str] = None, seed: Optional[int] = None) -> Dict[str, Any]:
    """Generate a single deterministic Linear Programming question for the requested subskill."""
    eff_seed = seed if seed is not None else 101
    r = rng(seed)
    if subskill and subskill in ARCHETYPES:
        return _ensure_lp_diagram(ARCHETYPES[subskill](r), eff_seed)
    if subskill and subskill in LEGACY_BUILDERS:
        return _ensure_lp_diagram(LEGACY_BUILDERS[subskill](r), eff_seed)
    chosen = r.choice(SUBSKILLS)
    return _ensure_lp_diagram(ARCHETYPES[chosen](r), eff_seed)


def generate(
    seed: Optional[int] = None,
    count: int = 1,
    mode: str = "compound",
    subskill: Optional[str] = None,
    difficulty: str = "medium",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Public 6-pillar generator entry point returning {'questions': [...]}."""
    eff_seed = seed if seed is not None else 101
    r = rng(seed)
    questions: List[Dict[str, Any]] = []

    target_key: Optional[str] = None
    if subskill and subskill in ARCHETYPES:
        target_key = subskill
    elif mode in ARCHETYPES:
        target_key = mode
    elif subskill and subskill in LEGACY_BUILDERS:
        target_key = subskill
    elif mode in LEGACY_BUILDERS:
        target_key = mode

    for i in range(max(1, count)):
        item_seed = r.randint(1, 1_000_000_000) + i * 97
        sub_r = rng(item_seed)
        if target_key and target_key in ARCHETYPES:
            questions.append(_ensure_lp_diagram(ARCHETYPES[target_key](sub_r), eff_seed + i))
        elif target_key and target_key in LEGACY_BUILDERS:
            questions.append(_ensure_lp_diagram(LEGACY_BUILDERS[target_key](sub_r), eff_seed + i))
        else:
            key = SUBSKILLS[(r.randint(0, len(SUBSKILLS) - 1) + i) % len(SUBSKILLS)]
            questions.append(_ensure_lp_diagram(ARCHETYPES[key](sub_r), eff_seed + i))

    return {"questions": questions}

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

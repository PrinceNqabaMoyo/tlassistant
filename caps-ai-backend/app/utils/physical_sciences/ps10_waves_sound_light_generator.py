"""Physical Sciences Grade 10 — Waves, Sound & Light Dedicated Generator.

Curriculum Grounding:
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 1/07. Transverse pulses.md
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 1/08. Transverse waves.md
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 1/09. Longitudinal waves.md
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 1/10. Sound.md
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 1/11. Electromagnetic radiation.md

Registered Topics in caps_term_registry_data.json:
1. Transverse pulses (Grade 10 Term 1)
2. Transverse waves (Grade 10 Term 1)
3. Longitudinal waves (Grade 10 Term 1)
4. Sound (Grade 10 Term 1)
5. Electromagnetic radiation (Grade 10 Term 1)

Complies with the 6-Pillar Generator Contract:
1. Term & Calendar Metadata: term=1, caps_weight_percent=15, suggested_duration_mins=4.
2. 50 Distinct Semantic Subskills (01..50), 0 synthetic shims.
3. Standardized Misconceptions.
4. Teacher-Editable Marking Schema.
5. Deterministic 3-Tier Hints.
6. South African comma decimal convention ("," / "{,}").
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.physical_sciences.ps10_waves_sound_light_archetypes_01_25 import BUILDERS_01_25
from app.utils.physical_sciences.ps10_waves_sound_light_archetypes_26_50 import BUILDERS_26_50

TOPIC = "grade10_waves_sound_light"
LO = "PS10.WSL"

# Aggregate all 50 distinct semantic archetype builders
BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "compound": "50_waves_sound_light_diagnostic_synthesis",
    "concepts": "01_transverse_pulse_definition_and_medium",
    "scaffold": "12_crest_trough_and_amplitude_from_wave_graph",
    "transverse_wave_diagram": "12_crest_trough_and_amplitude_from_wave_graph",
    "elementary_wave_speed": "19_wave_equation_speed_frequency_wavelength",
    "elementary_sound_echo": "37_echo_distance_and_reflection_time",
    "elementary_photon_energy": "48_photon_energy_calculation_from_frequency",
}


def get_subskills() -> List[str]:
    """Return ordered list of all 50 semantic subskill identifiers."""
    return list(SUBSKILLS)


def _resolve_builder(target: Optional[str]) -> Optional[Callable[[random.Random], Dict[str, Any]]]:
    if not target or target in ("mixed", "all", "default"):
        return None
    if target in BUILDERS:
        return BUILDERS[target]
    if target in LEGACY_ALIASES and LEGACY_ALIASES[target] in BUILDERS:
        return BUILDERS[LEGACY_ALIASES[target]]
    t_low = str(target).strip().lower()
    for k, b in BUILDERS.items():
        if t_low == k.lower() or t_low in k.lower():
            return b
    return None


import re as _re


def _clean_ps10_payload(q: Dict[str, Any]) -> Dict[str, Any]:
    """Normalize dict-list hints to 3-tier strings and strip baked A./B./C./D. option prefixes."""
    if not isinstance(q, dict):
        return q
    raw_hints = q.get("hints")
    if isinstance(raw_hints, list):
        clean_hints: Dict[str, str] = {}
        for idx, h in enumerate(raw_hints[:3], start=1):
            if isinstance(h, dict):
                clean_hints[f"tier_{idx}"] = str(h.get("text") or h.get("hint") or h.get("content") or "").strip()
            else:
                clean_hints[f"tier_{idx}"] = str(h).strip()
        if clean_hints:
            q["hints"] = clean_hints

    opts = q.get("options")
    if isinstance(opts, list) and opts:
        prefix_pat = _re.compile(r"^\s*[A-D]\.\s+")
        if any(prefix_pat.match(str(o)) for o in opts):
            q["options"] = [prefix_pat.sub("", str(o)).strip() for o in opts]
            for k in ("correct_answer", "expected_answer", "sample_answer", "answer"):
                val = q.get(k)
                if isinstance(val, str) and prefix_pat.match(val):
                    q[k] = prefix_pat.sub("", val).strip()
    return q


def generate_question(
    subskill: Optional[str] = None,
    difficulty: str = "medium",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generate a single deterministic 6-pillar question for Grade 10 Waves, Sound & Light."""
    base_seed = 42 if seed is None else int(seed)
    r = random.Random(base_seed)
    effective_target = subskill or kwargs.get("archetype") or kwargs.get("mode")
    builder = _resolve_builder(effective_target)
    if not builder:
        chosen_subskill = SUBSKILLS[base_seed % len(SUBSKILLS)]
        builder = BUILDERS[chosen_subskill]

    q = _clean_ps10_payload(builder(r))
    q["seed"] = base_seed
    q["difficulty"] = difficulty
    return q


def generate(
    subskill: str = "concepts",
    difficulty: str = "medium",
    count: int = 1,
    grade: str = "10",
    seed: Optional[int] = None,
    mode: str = "compound",
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Master generation endpoint for Grade 10 Physical Sciences Waves, Sound & Light."""
    base_seed = 42 if seed is None else int(seed)
    effective_target = (
        subskill
        if (subskill and subskill not in ("concepts", "default", "mixed", "all"))
        else (kwargs.get("archetype") or mode)
    )

    questions: List[Dict[str, Any]] = []
    for i in range(max(1, count)):
        sub_seed = base_seed + i * 37
        r = random.Random(sub_seed)
        builder = _resolve_builder(effective_target)
        if not builder:
            chosen_subskill = SUBSKILLS[(base_seed + i) % len(SUBSKILLS)]
            builder = BUILDERS[chosen_subskill]

        q = _clean_ps10_payload(builder(r))
        q["seed"] = sub_seed
        q["difficulty"] = difficulty
        q["grade"] = str(grade)
        q["mode"] = mode
        questions.append(q)

    return questions

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['02_pulse_amplitude_and_pulse_length_identification', '12_crest_trough_and_amplitude_from_wave_graph', '13_wavelength_definition_and_measurement', '22_displacement_time_graph_interpretation', '23_displacement_position_graph_interpretation'])
_AUTO1_DOMAIN = 'Physical Sciences'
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

"""Grade 12 Physical Sciences — Rate and Extent of Reaction, Chemical Equilibrium & The Chemical Industry.
100% aligned with South African National Curriculum Standards (CAPS Grade 12 Physical Sciences Paper 2 Chemistry).
Satisfies the 6-Pillar Generator Contract. Zero-LLM deterministic implementation.

Grounded strictly in:
- curriculum_docs_auto/PhysicalSciences_Gr12/Term 2/01. Rate and Extent of Reaction.md
- curriculum_docs_auto/PhysicalSciences_Gr12/Term 2/02. Chemical equilibrium.md
- curriculum_docs_auto/PhysicalSciences_Gr12/Term 3/05. The chemical industry.md

Maps to 3 South African National Curriculum Standards Topics:
1. Rate and Extent of Reaction (Grade 12 Term 2)
2. Chemical equilibrium (Grade 12 Term 2)
3. The chemical industry (Grade 12 Term 3)

Exports 50 distinct semantic subskills (01_<name> .. 50_<name>) across two modular archetype files (< 2000 lines each).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade12_physical_sciences.stoichiometry_equilibrium_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.grade12_physical_sciences.stoichiometry_equilibrium_archetypes_26_50 import (
    BUILDERS_26_50,
)

try:
    from app.utils.physical_sciences.physical_sciences_builders import (
        build_gas_evolution_rate_apparatus_question,
    )
except ImportError:
    from ..physical_sciences.physical_sciences_builders import (
        build_gas_evolution_rate_apparatus_question,
    )

TOPIC = "physical_sciences_chemistry_equilibrium"
LO = "phys12_rates_equilibrium_chemical_industry"

ARCHETYPE_BUILDERS: Dict[str, Any] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

BUILDERS: Dict[str, Any] = ARCHETYPE_BUILDERS
ARCHETYPES: Dict[str, Any] = ARCHETYPE_BUILDERS

SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(SUBSKILLS)
AVAILABLE_SUBSKILLS: List[str] = list(SUBSKILLS)

# Legacy shorthand aliases for backwards compatibility
LEGACY_ALIASES: Dict[str, str] = {
    "compound": "50_equilibrium_capstone_misconception_autopsy",
    "elementary_molar_mass_calc": "48_npk_fertilizer_ratio_and_percentage_calculations",
    "elementary_kc_expression": "26_equilibrium_constant_kc_expression_homogeneous",
    "reaction_energy_profile": "15_catalyzed_energy_profile_diagram",
    "gas_evolution_rate_apparatus": "08_measuring_rate_gas_syringe_apparatus",
    "rates": "01_reaction_rate_definition_and_units",
    "collision_theory": "02_collision_theory_criteria",
    "maxwell_boltzmann": "03_maxwell_boltzmann_temperature_shift",
    "equilibrium": "22_dynamic_chemical_equilibrium_definition",
    "le_chatelier": "34_le_chatelier_principle_statement",
    "ice_table": "41_ice_table_kc_calculation_moles_and_volume",
    "haber_process": "45_industrial_haber_process_compromise_conditions",
    "contact_process": "46_industrial_contact_process_conditions_and_oleum",
    "ostwald_process": "47_industrial_ostwald_process_nitric_acid",
    "fertilizer": "48_npk_fertilizer_ratio_and_percentage_calculations",
    "eutrophication": "49_eutrophication_environmental_impact",
}


def get_subskills() -> List[str]:
    """Return all 50 semantic subskills."""
    return list(SUBSKILLS)


def _normalize_stoich_payload(q: Dict[str, Any]) -> Dict[str, Any]:
    """Normalize 1_nudge/2_concept/3_breakdown hints, answers, and stepped memos."""
    if not isinstance(q, dict):
        return q
    raw_h = q.get("hints")
    if isinstance(raw_h, dict) and ("1_nudge" in raw_h or "2_concept" in raw_h):
        t1 = str(raw_h.get("1_nudge") or raw_h.get("tier_1") or "").strip()
        t2 = str(raw_h.get("2_concept") or raw_h.get("tier_2") or "").strip()
        t3_raw = str(raw_h.get("3_breakdown") or raw_h.get("tier_3") or "").strip()
        # Keep tier_3 as guided procedural scaffold distinct from worked_solution/sample_answer
        sample_str = str(q.get("sample_answer") or q.get("worked_solution") or "").strip()
        if not t3_raw or t3_raw == sample_str:
            mps = (q.get("marking_schema") or {}).get("marking_points") or []
            if isinstance(mps, list) and mps:
                t3 = "Break your solution into the required steps: " + "; ".join(
                    str(p.get("desc", "")).split(":")[0].strip() for p in mps[:3] if isinstance(p, dict)
                ) + "."
            else:
                t3 = "Write down the governing chemistry law or balanced equation first, then justify each part with explicit units and equilibrium reasoning."
        else:
            t3 = t3_raw
        q["hints"] = {"tier_1": t1, "tier_2": t2, "tier_3": t3}

    if not q.get("correct_answer") and q.get("ideal_answer"):
        q["correct_answer"] = q["ideal_answer"]
    if not q.get("worked_solution") and q.get("sample_answer"):
        mps = (q.get("marking_schema") or {}).get("marking_points") or []
        steps = []
        step_lines = []
        for idx, p in enumerate(mps):
            if isinstance(p, dict) and p.get("desc"):
                m_val = int(p.get("marks") or 1)
                m_tag = f"{m_val}A" if idx == len(mps) - 1 else f"{m_val}M"
                step_lines.append(f"**Step {idx + 1} [{m_tag}]:** {p['desc']}")
                steps.append({"step": idx + 1, "justification": str(p["desc"]), "to_latex": str(p["desc"])[:120]})
        base_sample = str(q["sample_answer"]).replace(".**", ".")
        q["worked_solution"] = ("\n".join(step_lines) + "\n\n" + base_sample) if step_lines else base_sample
        if steps:
            q["canonical_solution"] = {"steps": steps}
    return q


def generate_question(
    subskill: Optional[str] = None,
    seed: Optional[int] = None,
    difficulty: str = "medium",
    mode: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generate a single deterministic Grade 12 Chemistry Equilibrium question."""
    base_seed = seed if seed is not None else random.randint(1, 1_000_000)
    rng = random.Random(base_seed)

    if subskill in ("rate_apparatus", "gas_evolution_rate_apparatus"):
        return build_gas_evolution_rate_apparatus_question(base_seed, grade=12)

    target = subskill or (mode if mode and mode in LEGACY_ALIASES else None)
    if target and target not in ("mixed", "all", ""):
        resolved = LEGACY_ALIASES.get(target, target)
        builder = ARCHETYPE_BUILDERS.get(resolved)
        if not builder:
            matches = [s for s in ORDERED_SUBSKILLS if target.lower() in s.lower()]
            builder = ARCHETYPE_BUILDERS[matches[0]] if matches else ARCHETYPE_BUILDERS[ORDERED_SUBSKILLS[0]]
    else:
        chosen = rng.choice(ORDERED_SUBSKILLS)
        builder = ARCHETYPE_BUILDERS[chosen]

    q = _normalize_stoich_payload(builder(rng))
    if seed is not None:
        q["seed"] = seed
    return q


def generate(
    subskill: Optional[str] = None,
    difficulty: str = "medium",
    count: int = 1,
    seed: Optional[int] = None,
    mode: Optional[str] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Generate a list of deterministic Grade 12 Chemistry Equilibrium questions."""
    base_seed = seed if seed is not None else random.randint(1, 1_000_000)
    questions: List[Dict[str, Any]] = []

    for i in range(max(1, count)):
        curr_seed = base_seed + (i * 37)
        if subskill and subskill not in ("mixed", "all", ""):
            q = generate_question(subskill=subskill, seed=curr_seed, difficulty=difficulty, mode=mode, **kwargs)
        else:
            sub = ORDERED_SUBSKILLS[(base_seed + i) % len(ORDERED_SUBSKILLS)]
            q = generate_question(subskill=sub, seed=curr_seed, difficulty=difficulty, mode=mode, **kwargs)
        questions.append(q)

    return questions

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['18_mass_loss_time_graph_analysis', '20_rate_determining_step_and_intermediates', '23_microscopic_vs_macroscopic_equilibrium', '25_reversible_reaction_concentration_time_graph', '45_industrial_haber_process_compromise_conditions', '46_industrial_contact_process_conditions_and_oleum', '47_industrial_ostwald_process_nitric_acid', '49_eutrophication_environmental_impact'])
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

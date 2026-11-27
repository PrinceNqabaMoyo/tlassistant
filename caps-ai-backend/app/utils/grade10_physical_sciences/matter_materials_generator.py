"""Grade 10 Physical Sciences — Matter & Materials Master Generator.
Grounding:
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 1/02. Classification of matter.md
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 1/04. The atom.md
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 1/05. The periodic table.md
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 1/06. Chemical bonding.md
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 2/01. The particles that substances are made of.md
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 4/01. The hydrosphere.md
- curriculum_docs_auto/PhysicalSciences_Gr10/Term 4/02. Units of measurement applied.md

Complies strictly with 6-Pillar Generator Contract:
1. Metadata: term=1, 2, 4, caps_weight_percent, suggested_duration_mins.
2. 50 distinct semantic subskills (0 synthetic shims).
3. Standardized Misconceptions tags.
4. Teacher-Editable Marking Schema.
5. Deterministic 3-Tier Hints.
6. South African comma decimal convention (",").
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_physical_sciences.matter_materials_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.grade10_physical_sciences.matter_materials_archetypes_26_50 import (
    BUILDERS_26_50,
)

TOPIC = "Classification of matter"

# 50 Semantic Archetypes
ARCHETYPES: Dict[str, Any] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

SUBSKILLS: List[str] = list(ARCHETYPES.keys())
ORDERED_SUBSKILLS: List[str] = list(SUBSKILLS)
AVAILABLE_SUBSKILLS: List[str] = list(SUBSKILLS)

BUILDERS: Dict[str, Any] = {
    **ARCHETYPES,
}
ALL_BUILDERS: Dict[str, Any] = {
    **BUILDERS,
}

# Legacy fallback builders for backward compatibility
def _legacy_compound(r: random.Random, **kwargs: Any) -> Dict[str, Any]:
    sub = r.choice([
        "01_classify_substance_element_compound_mixture",
        "07_atomic_number_mass_number_subatomic_particles",
        "12_sp_electron_configuration_notation_elements_1_to_20",
        "28_covalent_bonding_polyatomic_molecules_water_ammonia_methane",
        "39_percentage_composition_by_mass_calculation",
        "43_concentration_of_solutions_standard_volumetric_prep",
    ])
    return ARCHETYPES[sub](r)


def _legacy_mole(r: random.Random, **kwargs: Any) -> Dict[str, Any]:
    return ARCHETYPES["43_concentration_of_solutions_standard_volumetric_prep"](r)


def _legacy_isotopes(r: random.Random, **kwargs: Any) -> Dict[str, Any]:
    return ARCHETYPES["09_relative_atomic_mass_from_isotopic_abundance"](r)


def _legacy_bohr(r: random.Random, **kwargs: Any) -> Dict[str, Any]:
    return ARCHETYPES["11_bohr_model_energy_levels_quantum_shells"](r)


LEGACY_BUILDERS: Dict[str, Any] = {
    "compound": _legacy_compound,
    "mole": _legacy_mole,
    "concentration": _legacy_mole,
    "stoichiometry": _legacy_mole,
    "isotopes": _legacy_isotopes,
    "atomic_structure": _legacy_isotopes,
    "periodic_table": lambda r, **kw: ARCHETYPES["16_periodic_table_periods_groups_and_blocks"](r),
    "bohr_diagram": _legacy_bohr,
    "atomic_bohr_structure": _legacy_bohr,
    "bonding": lambda r, **kw: ARCHETYPES["29_ionic_bonding_electron_transfer_and_ion_formation"](r),
    "covalent": lambda r, **kw: ARCHETYPES["27_covalent_bonding_electron_sharing_diatomic_molecules_svg"](r),
    "ionic": lambda r, **kw: ARCHETYPES["30_ionic_crystal_lattice_structure_and_properties_svg"](r),
    "metallic": lambda r, **kw: ARCHETYPES["31_metallic_bonding_sea_of_delocalised_electrons_svg"](r),
    "empirical_formula": lambda r, **kw: ARCHETYPES["40_empirical_formula_from_percentage_composition"](r),
    "hydrosphere": lambda r, **kw: ARCHETYPES["44_hydrosphere_water_cycle_reservoirs_and_phase_changes_svg"](r),
    "elementary_mole_calculation": _legacy_mole,
    "elementary_solution_concentration": _legacy_mole,
    "elementary_isotope_abundance": _legacy_isotopes,
    "elementary_electron_config": lambda r, **kw: ARCHETYPES["12_sp_electron_configuration_notation_elements_1_to_20"](r),
}


def get_subskills() -> List[str]:
    """Return all 50 semantic subskills."""
    return list(SUBSKILLS)


import re as _re


def _clean_matter_latex(q: Dict[str, Any]) -> Dict[str, Any]:
    """Convert bare \\textbf{...} and \\text{...} prompt wrappers into clean Markdown/KaTeX."""
    if not isinstance(q, dict):
        return q
    for k in ("prompt", "question", "question_text"):
        val = q.get(k)
        if isinstance(val, str) and ("\\textbf{" in val or "\\text{" in val):
            s = _re.sub(r"\\textbf\{([^}]*)\}", r"**\1**", val)
            s = _re.sub(r"\\text\{([^}]*)\}", r"\1", s)
            # Wrap bare subscripted formulas like H_2O or N_2O_4 inside $...$ when not already in math mode
            if "$" not in s:
                s = _re.sub(r"(?<!\$)\b([A-Z][a-z]?(?:_\d+|[A-Z][a-z]?_\d+)+)\b(?!\$)", r"$\1$", s)
            q[k] = s
    return q


def generate_question(
    subskill: Optional[str] = None,
    seed: Optional[int] = None,
    difficulty: str = "medium",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generate a single deterministic question for a subskill."""
    r = random.Random(seed if seed is not None else 42)
    target = subskill or r.choice(SUBSKILLS)

    builder = BUILDERS.get(target) or LEGACY_BUILDERS.get(target)
    if not builder:
        builder = ARCHETYPES.get(r.choice(SUBSKILLS))

    try:
        q = builder(r)
    except TypeError:
        q = builder(r, difficulty=difficulty)

    q = _clean_matter_latex(q)
    if seed is not None:
        q["seed"] = seed
    return q


def generate(
    subskill: Optional[str] = None,
    difficulty: str = "medium",
    count: int = 1,
    seed: Optional[int] = None,
    mode: Optional[str] = None,
    grade: str = "10",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Primary generator interface required by central generator registry and validation suite."""
    base_seed = 42 if seed is None else int(seed)
    chosen_target = subskill or mode

    questions = []
    for i in range(max(1, count)):
        curr_seed = base_seed * 1000 + i
        r = random.Random(curr_seed)

        target = chosen_target
        if not target or (target not in BUILDERS and target not in LEGACY_BUILDERS):
            target = SUBSKILLS[i % len(SUBSKILLS)]

        builder = BUILDERS.get(target) or LEGACY_BUILDERS.get(target)
        if not builder:
            builder = ARCHETYPES.get(SUBSKILLS[0])

        try:
            q = builder(r)
        except TypeError:
            q = builder(r, difficulty=difficulty)

        q = _clean_matter_latex(q)
        q["seed"] = curr_seed
        questions.append(q)

    return {"questions": questions}

# diagram_role: context (declarative physical sciences context visualization)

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

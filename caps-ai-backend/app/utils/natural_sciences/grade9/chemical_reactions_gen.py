"""Grade 9 Natural Sciences: Term 2 - Chemical Reactions Generator (50 Semantic Archetypes).
100% Aligned with South African National Curriculum Standards.
Grounded directly in curriculum_docs_auto/NaturalSciences_Gr9/Term 2/01. Chemical reactions.md.
Adheres strictly to the 6-Pillar Generator Contract and Zero-Meta-Curriculum Invariant.
"""
from __future__ import annotations
import random
from typing import Any, Callable, Dict, List, Optional

from .chemical_reactions_archetypes_01_25 import BUILDERS_01_25
from .chemical_reactions_archetypes_26_50 import BUILDERS_26_50

CURRICULUM_DOC = "curriculum_docs_auto/NaturalSciences_Gr9/Term 2/01. Chemical reactions.md"

ARCHETYPE_BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = SUBSKILLS

DISPATCH_TABLE: Dict[Any, Callable[[random.Random], Dict[str, Any]]] = dict(ARCHETYPE_BUILDERS)

# Add integer 1..50 and 2-digit string "01".."50" keys
for idx, key in enumerate(SUBSKILLS, 1):
    DISPATCH_TABLE[idx] = ARCHETYPE_BUILDERS[key]
    DISPATCH_TABLE[f"{idx:02d}"] = ARCHETYPE_BUILDERS[key]

# Legacy backward compatibility aliases
if "19_law_of_conservation_of_atoms_principle" in ARCHETYPE_BUILDERS:
    DISPATCH_TABLE["law_of_conservation_of_atoms"] = ARCHETYPE_BUILDERS["19_law_of_conservation_of_atoms_principle"]
    DISPATCH_TABLE["balancing_synthesis_reactions"] = ARCHETYPE_BUILDERS["27_balancing_synthesis_hydrogen_and_oxygen_to_water"]
    DISPATCH_TABLE["subscripts_vs_coefficients"] = ARCHETYPE_BUILDERS["17_subscripts_indicate_atoms_per_molecule_immutable"]
    DISPATCH_TABLE["macroscopic_reaction_evidence"] = ARCHETYPE_BUILDERS["03_macroscopic_evidence_of_reaction_gas_precipitate_color_temp"]
    DISPATCH_TABLE["particle_reaction_modeling"] = ARCHETYPE_BUILDERS["09_particle_model_diagram_rearrangement_of_atoms"]


def get_subskills() -> List[str]:
    """Returns the list of 50 semantic subskill archetype IDs."""
    return list(SUBSKILLS)


def generate(
    subskill: Optional[str] = None,
    count: int = 1,
    seed: Optional[int] = None,
    difficulty: str = "medium",
    mode: str = "compound",
    archetype_index: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """
    Main entry point for Grade 9 Natural Sciences: Chemical Reactions Generator.
    Supports exact archetype dispatch via subskill or archetype_index, and compound mode.
    Returns a list of question dicts adhering to the 6-pillar contract.
    """
    rng = random.Random(seed) if seed is not None else random.Random()
    questions: List[Dict[str, Any]] = []

    for _ in range(max(1, count)):
        builder: Optional[Callable[[random.Random], Dict[str, Any]]] = None

        if subskill is not None:
            sub_key = str(subskill).strip()
            if sub_key in DISPATCH_TABLE:
                builder = DISPATCH_TABLE[sub_key]
            else:
                sub_lower = sub_key.lower()
                for k, b in DISPATCH_TABLE.items():
                    if isinstance(k, str) and (sub_lower in k.lower() or k.lower() in sub_lower):
                        builder = b
                        break

        if builder is None and archetype_index is not None:
            try:
                idx = int(archetype_index)
                if idx in DISPATCH_TABLE:
                    builder = DISPATCH_TABLE[idx]
                elif 1 <= idx <= len(SUBSKILLS):
                    builder = ARCHETYPE_BUILDERS[SUBSKILLS[idx - 1]]
            except (ValueError, TypeError):
                pass

        if builder is None:
            chosen = rng.choice(SUBSKILLS)
            builder = ARCHETYPE_BUILDERS[chosen]

        q = builder(rng)
        q.setdefault("grade", 9)
        q.setdefault("subject", "Natural Sciences")
        q.setdefault("topic", "Chemical reactions")
        q.setdefault("term", 2)
        q.setdefault("difficulty", difficulty)
        questions.append(q)

    return questions


def generate_question(
    subskill: Optional[str] = None,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Single question generation entry point."""
    return generate(subskill=subskill, count=1, seed=seed, **kwargs)[0]

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['06_the_reaction_arrow_yields_meaning_and_direction', '09_particle_model_diagram_rearrangement_of_atoms', '10_atomic_rearrangement_concept_no_new_atoms_created', '11_bond_breaking_requires_energy_endothermic_step', '12_bond_making_releases_energy_exothermic_step', '15_particle_diagram_counting_reactant_vs_product_molecules', '16_particle_diagram_identifying_unreacted_excess_atoms', '19_law_of_conservation_of_atoms_principle', '26_why_equations_must_be_balanced_stoichiometry', '27_balancing_synthesis_hydrogen_and_oxygen_to_water', '28_balancing_synthesis_magnesium_and_oxygen_to_magnesium_oxide', '29_balancing_synthesis_iron_and_oxygen_to_iron_iii_oxide', '30_balancing_synthesis_iron_and_sulfur_to_iron_ii_sulfide', '31_balancing_combustion_carbon_to_carbon_dioxide', '32_balancing_combustion_carbon_to_carbon_monoxide', '33_balancing_combustion_methane_gas_ch4_plus_o2', '34_balancing_combustion_propane_gas_c3h8_plus_o2', '35_balancing_decomposition_hydrogen_peroxide_catalyst', '36_balancing_decomposition_calcium_carbonate_thermal', '37_balancing_decomposition_potassium_chlorate_to_kcl_and_o2', '38_balancing_metal_acid_zinc_and_hydrochloric_acid', '39_balancing_metal_acid_magnesium_and_hydrochloric_acid', '40_balancing_metal_acid_iron_and_hydrochloric_acid', '41_balancing_neutralization_hydrochloric_acid_and_sodium_hydroxide', '42_balancing_acid_carbonate_calcium_carbonate_and_hydrochloric_acid', '43_gas_tests_hydrogen_pop_test_investigation', '44_gas_tests_oxygen_glowing_splint_reignition', '45_gas_tests_carbon_dioxide_limewater_milky', '46_common_mistakes_altering_subscripts_to_balance', '47_common_mistakes_inserting_coefficients_inside_formulas', '48_evaluating_experimental_reaction_rate_temperature_effect', '50_chemical_reactions_master_synthesis_and_balancing_challenge'])
_AUTO1_DOMAIN = 'Natural Sciences'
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

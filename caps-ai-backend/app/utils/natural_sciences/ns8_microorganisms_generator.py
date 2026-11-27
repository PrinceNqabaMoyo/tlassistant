"""Grade 8 Natural Sciences: Term 2 - Microorganisms Generator (50 Semantic Archetypes).
100% Aligned with South African National Curriculum Standards.
Grounded directly in curriculum_docs_auto/NaturalSciences_Gr8/Term 2/03. Microorganisms.md.
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from .ns8_microorganisms_archetypes_01_25 import BUILDERS as BUILDERS_01_25
from .ns8_microorganisms_archetypes_26_50 import BUILDERS as BUILDERS_26_50

BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

SUBSKILLS: List[str] = list(BUILDERS.keys())

LEGACY_MAP: Dict[str, str] = {
    "microorganism_types_and_characteristics": "01_microorganisms_definition_and_microscopic_scale",
    "pathogens_and_infectious_diseases": "15_pathogenic_bacteria_tuberculosis_transmission_and_symptoms",
    "beneficial_uses_of_microorganisms": "27_yeast_alcoholic_fermentation_baking_and_brewing",
    "preventing_spread_and_sterilisation": "37_food_preservation_heat_pasteurisation_and_canning_sterilisation",
    "antibiotics_vs_antivirals_efficacy": "09_why_antibiotics_are_ineffective_against_viruses",
}


def get_archetypes() -> List[str]:
    return list(SUBSKILLS)


def _resolve_subskill(target: Optional[str]) -> str:
    if not target:
        return random.choice(SUBSKILLS)
    s = target.strip().lower()
    if s in BUILDERS:
        return s
    if s in LEGACY_MAP:
        return LEGACY_MAP[s]
    for k in SUBSKILLS:
        if k.startswith(s) or s in k:
            return k
    return SUBSKILLS[0]


def generate(
    subskill: Optional[str] = None,
    archetype: Optional[str] = None,
    count: int = 1,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Generate deterministic questions for Grade 8 Natural Sciences: Microorganisms."""
    chosen_target = subskill or archetype
    rng = random.Random(seed) if seed is not None else random.Random()
    questions: List[Dict[str, Any]] = []

    for i in range(count):
        sub_seed = rng.randint(1000, 999999) if count > 1 else seed
        sub_rng = random.Random(sub_seed) if sub_seed is not None else rng
        if chosen_target:
            chosen = _resolve_subskill(chosen_target)
        else:
            chosen = SUBSKILLS[i % len(SUBSKILLS)]
        builder = BUILDERS[chosen]
        q = builder(sub_rng)
        # Strip bold markdown giveaways from MCQ options and repair broken **** in memos
        if isinstance(q.get("options"), list):
            q["options"] = [str(o).replace("**", "").strip() for o in q["options"]]
        for k in ("correct_answer", "sample_answer", "expected_answer"):
            if isinstance(q.get(k), str):
                q[k] = q[k].replace("**", "").strip()
        for k in ("worked_solution", "explanation"):
            if isinstance(q.get(k), str):
                q[k] = q[k].replace("****", "**")
        hints = q.get("hints")
        if isinstance(hints, dict):
            t3 = str(hints.get("tier_3") or "")
            if "Execute the full calculation" in t3 or "checking units, signs" in t3:
                hints["tier_3"] = "Rule out abiotic or biologically implausible distractors and match the exact microscopic structure, role, or disease mechanism described."
        questions.append(q)

    return questions

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['04_viruses_acellular_nature_living_vs_nonliving_boundary', '05_viral_structure_capsid_protein_and_dna_or_rna_core', '06_viruses_as_obligate_intracellular_parasites_mechanism', '07_bacteriophages_structure_and_bacterial_infection', '09_why_antibiotics_are_ineffective_against_viruses', '15_pathogenic_bacteria_tuberculosis_transmission_and_symptoms', '16_pathogenic_bacteria_cholera_waterborne_dehydration_and_treatment', '17_antibiotic_treatment_discovery_penicillin_and_mechanism', '19_kingdom_protista_eukaryotic_diversity_overview', '23_malaria_symptoms_prevention_bednets_and_treatment', '34_human_microbiome_gut_flora_digestion_and_immunity'])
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

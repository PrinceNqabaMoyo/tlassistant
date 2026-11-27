"""Natural Sciences Grade 9 Term 1: Digestive System Generator (50 Semantic Archetypes).
100% Aligned with South African National Curriculum Standards.
Grounded directly in curriculum_docs_auto/NaturalSciences_Gr9/Term 1/02. Systems in the human body.md & digestive curriculum requirements.
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from .digestive_system_archetypes_01_25 import BUILDERS as BUILDERS_01_25
from .digestive_system_archetypes_26_50 import BUILDERS as BUILDERS_26_50

BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = SUBSKILLS
TOPIC_NAME = "Digestive system"

LEGACY_MAP: Dict[str, str] = {
    "alimentary_canal_anatomy": "01_digestive_mouth_oral_cavity_plate_identification",
    "mechanical_vs_chemical_digestion": "15_mechanical_digestion_mastication_teeth_churning_peristalsis",
    "villus_histology_and_absorption": "09_villus_microvilli_brush_border_plate_identification",
    "laboratory_food_tests": "26_food_test_iodine_test_for_starch_blue_black_coloration",
    "dietary_health_and_disorders": "32_balanced_diet_seven_essential_components_energy_and_growth",
    "digestive_anatomy": "01_digestive_mouth_oral_cavity_plate_identification",
    "diagram": "01_digestive_mouth_oral_cavity_plate_identification",
    "villus": "09_villus_microvilli_brush_border_plate_identification",
    "villi": "09_villus_microvilli_brush_border_plate_identification",
    "absorption_villus": "09_villus_microvilli_brush_border_plate_identification",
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


def _normalize_res(res: Dict[str, Any]) -> Dict[str, Any]:
    if "topic" not in res:
        res["topic"] = TOPIC_NAME
    if "grade" not in res:
        res["grade"] = "9"
    if "term" not in res:
        res["term"] = 1
    if "question" not in res and "prompt" in res:
        res["question"] = res["prompt"]
    if "prompt" not in res and "question" in res:
        res["prompt"] = res["question"]
    if "marking_guide" not in res and "marking_schema" in res:
        res["marking_guide"] = res["marking_schema"]
    if "marking_schema" not in res and "marking_guide" in res:
        res["marking_schema"] = res["marking_guide"]
    return res


def generate(
    subskill: Optional[str] = None,
    archetype: Optional[str] = None,
    count: int = 1,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Generate deterministic questions for Grade 9 Natural Sciences: Digestive system."""
    chosen_target = subskill or archetype
    rng = random.Random(seed) if seed is not None else random.Random()
    questions: List[Dict[str, Any]] = []

    for i in range(count):
        sub_seed = rng.randint(1000, 999999) if count > 1 else seed
        sub_rng = random.Random(sub_seed) if sub_seed is not None else rng
        if chosen_target and chosen_target not in ("mixed", "auto", "default", ""):
            chosen = _resolve_subskill(chosen_target)
        else:
            chosen = SUBSKILLS[i % len(SUBSKILLS)]
        builder = BUILDERS[chosen]
        q = builder(sub_rng)
        questions.append(_normalize_res(q))

    return questions

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['16_chemical_digestion_enzymatic_hydrolysis_lock_and_key_hypothesis', '19_digestive_enzymes_lipases_bile_salts_emulsification_lipids', '21_pancreatic_juice_bicarbonate_neutralization_and_enzymes', '22_bile_synthesis_gallbladder_storage_emulsification_mechanism', '23_small_intestine_structural_adaptations_for_absorption', '24_hepatic_portal_system_liver_processing_glycogen_deamination', '25_large_intestine_water_mineral_reabsorption_and_feces_formation', '33_dietary_deficiency_kwashiorkor_protein_deficiency_edema', '34_dietary_deficiency_marasmus_severe_calorie_starvation_wasting', '35_dietary_deficiency_vitamin_c_scurvy_bleeding_gums_collagen', '36_dietary_deficiency_vitamin_d_calcium_rickets_osteomalacia', '37_dietary_deficiency_iron_anemia_fatigue_hemoglobin', '38_dietary_deficiency_vitamin_a_night_blindness_rhodopsin', '39_dietary_deficiency_iodine_goiter_thyroid_enlargement', '40_eating_disorders_anorexia_nervosa_psychological_wasting', '41_eating_disorders_bulimia_nervosa_binge_purge_tooth_erosion', '42_lifestyle_conditions_obesity_type2_diabetes_atherosclerosis', '43_gastrointestinal_pathology_peptic_ulcers_helicobacter_pylori', '44_gastrointestinal_pathology_diarrhea_cholera_dehydration_ors', '45_gastrointestinal_pathology_constipation_dietary_roughage_fiber', '46_gastrointestinal_pathology_liver_cirrhosis_alcohol_fibrosis', '48_evaluating_enzyme_activity_ph_optimum_pepsin_vs_amylase', '49_evaluating_dialysis_tubing_visking_model_of_small_intestine'])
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

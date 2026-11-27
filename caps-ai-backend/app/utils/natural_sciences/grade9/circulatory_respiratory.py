"""Natural Sciences Grade 9 Term 1: Circulatory and Respiratory Systems Generator (50 Semantic Archetypes).
100% Aligned with South African National Curriculum Standards.
Grounded directly in curriculum_docs_auto/NaturalSciences_Gr9/Term 1/04. Circulatory and respiratory systems.md.
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from .circulatory_respiratory_archetypes_01_25 import BUILDERS as BUILDERS_01_25
from .circulatory_respiratory_archetypes_26_50 import BUILDERS as BUILDERS_26_50

BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = SUBSKILLS
TOPIC_NAME = "Circulatory and respiratory systems"

LEGACY_MAP: Dict[str, str] = {
    "heart_structure_and_double_circulation": "03_heart_anatomy_right_atrium_plate_identification",
    "breathing_mechanics": "23_ventilation_mechanics_inhalation_diaphragm_intercostals_thoracic_volume",
    "alveolus_gaseous_exchange": "11_alveolus_anatomy_lumen_air_space_plate_identification",
    "blood_vessels_comparison": "18_blood_vessels_structural_comparison_artery_vein_capillary_wall_thickness",
    "pulse_rate_exercise_investigation": "29_investigating_pulse_rate_radial_carotid_artery_beats_per_minute",
    "heart": "09_heart_anatomy_aorta_plate_identification",
    "alveolus": "11_alveolus_anatomy_lumen_air_space_plate_identification",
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
    """Generate deterministic questions for Grade 9 Natural Sciences: Circulatory and respiratory systems."""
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
_AUTO1_STATIC_SUBSKILLS = set(['01_heart_anatomy_superior_vena_cava_plate_identification', '02_heart_anatomy_inferior_vena_cava_plate_identification', '03_heart_anatomy_right_atrium_plate_identification', '04_heart_anatomy_right_ventricle_plate_identification', '05_heart_anatomy_pulmonary_artery_plate_identification', '06_heart_anatomy_pulmonary_veins_plate_identification', '07_heart_anatomy_left_atrium_plate_identification', '08_heart_anatomy_left_ventricle_plate_identification', '09_heart_anatomy_aorta_plate_identification', '10_heart_anatomy_interventricular_septum_plate_identification', '23_ventilation_mechanics_inhalation_diaphragm_intercostals_thoracic_volume', '24_ventilation_mechanics_exhalation_elastic_recoil_and_pressure_gradients', '26_cellular_respiration_link_glucose_oxygen_atp_carbon_dioxide_water', '30_investigating_exhaled_air_limewater_calcium_carbonate_cloudiness', '31_bell_jar_model_balloons_rubber_sheet_analogy_limitations', '34_respiratory_disorders_chronic_bronchitis_mucus_airway_obstruction', '35_respiratory_disorders_emphysema_alveolar_wall_destruction_surface_loss', '37_respiratory_infections_pneumonia_alveolar_fluid_consolidation', '39_cardiovascular_disorders_hypertension_high_blood_pressure_risks', '40_cardiovascular_disorders_atherosclerosis_plaque_coronary_artery_disease', '41_cardiovascular_disorders_myocardial_infarction_heart_attack_ischemia', '43_healthy_lifestyle_aerobic_exercise_cardiac_output_stroke_volume', '45_first_aid_cpr_cardiopulmonary_resuscitation_chest_compressions_aed', '46_first_aid_choking_heimlich_maneuver_foreign_body_airway_obstruction', '48_blood_transfusions_rhesus_factor_rh_incompatibility_erythroblastosis_fetalis'])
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

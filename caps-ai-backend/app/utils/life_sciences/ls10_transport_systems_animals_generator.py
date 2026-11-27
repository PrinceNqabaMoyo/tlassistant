"""Life Sciences Grade 10 Term 2: Transport Systems in Animals Dedicated 50-Archetype Generator.

Fully grounded in:
- curriculum_docs_auto/LifeSciences_Gr10/Term 2/05. Transport systems in animals.md
- South African National Curriculum Statement Standards for Grade 10 Life Sciences (Term 2)

Diagram Policy:
- CAMPBELL_CURATED_PLATE with master="heart" (minimum 12 subskills with source plate provenance)
- Inline vector SVGs for blood vessel histology, ECG waveforms, and capillary fluid exchange.

Implements the 6-pillar contract with 50 distinct semantic archetypes (01 to 50):
01_open_vs_closed_circulation
02_single_vs_double_circulation
03_pulmonary_vs_systemic_circuits
04_external_cardiac_anatomy
05_cardiac_plate_superior_inferior_venae_cavae
06_cardiac_plate_right_atrium_tricuspid
07_cardiac_plate_right_ventricle_pulmonary_artery
08_cardiac_plate_pulmonary_veins_left_atrium
09_cardiac_plate_bicuspid_mitral_valve
10_cardiac_plate_aorta_systemic_arch
11_cardiac_plate_interventricular_septum
12_cardiac_plate_chordae_tendineae_papillary
13_cardiac_plate_semilunar_valves
14_cardiac_plate_myocardial_wall_thickness
15_cardiac_plate_electrical_nodes_sa_av
16_directional_blood_flow_sequence
17_cardiac_cycle_atrial_systole
18_cardiac_cycle_ventricular_systole
19_cardiac_cycle_general_diastole
20_heart_sounds_valve_closure_physics
21_cardiac_conduction_bundle_purkinje
22_ecg_waveform_deflections
23_autonomic_regulation_of_heart_rate
24_cardiac_output_and_stroke_volume_math
25_diagnostic_misconception_cardiac_flow
26_blood_vessel_histology_tunics
27_arterial_structure_and_pulse_wave
28_vein_structure_and_pocket_valves
29_venous_return_mechanisms
30_capillary_microcirculation_exchange
31_capillary_fluid_exchange_starling
32_tissue_fluid_formation_and_composition
33_lymphatic_system_vessels_and_lacteals
34_lymph_nodes_and_immune_filtration
35_lymph_circulation_and_venous_drainage
36_lymphatic_functions_and_oedema
37_blood_pressure_measurement_sphygmomanometer
38_hypertension_pathophysiology_and_risks
39_atherosclerosis_plaque_progression
40_coronary_artery_disease_and_angina
41_myocardial_infarction_and_cardiac_arrest
42_coronary_angioplasty_and_stents
43_coronary_artery_bypass_graft_cabg
44_artificial_cardiac_pacemakers
45_heart_valve_replacement_surgery
46_heart_transplantation_and_immunosuppression
47_aneurysms_and_stroke_pathology
48_cardiovascular_fitness_and_heart_rate_recovery
49_capstone_hemodynamic_synthesis_rider
50_diagnostic_misconception_circulatory_pathology
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences.ls10_transport_systems_animals_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.life_sciences.ls10_transport_systems_animals_archetypes_26_50 import (
    BUILDERS_26_50,
)

BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

ORDERED_SUBSKILLS: List[str] = [
    "01_open_vs_closed_circulation",
    "02_single_vs_double_circulation",
    "03_pulmonary_vs_systemic_circuits",
    "04_external_cardiac_anatomy",
    "05_cardiac_plate_superior_inferior_venae_cavae",
    "06_cardiac_plate_right_atrium_tricuspid",
    "07_cardiac_plate_right_ventricle_pulmonary_artery",
    "08_cardiac_plate_pulmonary_veins_left_atrium",
    "09_cardiac_plate_bicuspid_mitral_valve",
    "10_cardiac_plate_aorta_systemic_arch",
    "11_cardiac_plate_interventricular_septum",
    "12_cardiac_plate_chordae_tendineae_papillary",
    "13_cardiac_plate_semilunar_valves",
    "14_cardiac_plate_myocardial_wall_thickness",
    "15_cardiac_plate_electrical_nodes_sa_av",
    "16_directional_blood_flow_sequence",
    "17_cardiac_cycle_atrial_systole",
    "18_cardiac_cycle_ventricular_systole",
    "19_cardiac_cycle_general_diastole",
    "20_heart_sounds_valve_closure_physics",
    "21_cardiac_conduction_bundle_purkinje",
    "22_ecg_waveform_deflections",
    "23_autonomic_regulation_of_heart_rate",
    "24_cardiac_output_and_stroke_volume_math",
    "25_diagnostic_misconception_cardiac_flow",
    "26_blood_vessel_histology_tunics",
    "27_arterial_structure_and_pulse_wave",
    "28_vein_structure_and_pocket_valves",
    "29_venous_return_mechanisms",
    "30_capillary_microcirculation_exchange",
    "31_capillary_fluid_exchange_starling",
    "32_tissue_fluid_formation_and_composition",
    "33_lymphatic_system_vessels_and_lacteals",
    "34_lymph_nodes_and_immune_filtration",
    "35_lymph_circulation_and_venous_drainage",
    "36_lymphatic_functions_and_oedema",
    "37_blood_pressure_measurement_sphygmomanometer",
    "38_hypertension_pathophysiology_and_risks",
    "39_atherosclerosis_plaque_progression",
    "40_coronary_artery_disease_and_angina",
    "41_myocardial_infarction_and_cardiac_arrest",
    "42_coronary_angioplasty_and_stents",
    "43_coronary_artery_bypass_graft_cabg",
    "44_artificial_cardiac_pacemakers",
    "45_heart_valve_replacement_surgery",
    "46_heart_transplantation_and_immunosuppression",
    "47_aneurysms_and_stroke_pathology",
    "48_cardiovascular_fitness_and_heart_rate_recovery",
    "49_capstone_hemodynamic_synthesis_rider",
    "50_diagnostic_misconception_circulatory_pathology",
]

SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)
AVAILABLE_SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {
    "heart_external_and_internal_anatomy": "05_cardiac_plate_superior_inferior_venae_cavae",
    "cardiac_cycle_and_electrical_control": "17_cardiac_cycle_atrial_systole",
    "open_closed_single_double_circulation": "01_open_vs_closed_circulation",
    "blood_vessel_histology_and_function": "26_blood_vessel_histology_tunics",
    "electrical_pacemaker_and_ecg": "15_cardiac_plate_electrical_nodes_sa_av",
    "lymphatic_system_and_cardiovascular_diseases": "36_lymphatic_functions_and_oedema",
}

ARCHETYPES: Dict[str, Dict[str, Any]] = {
    subskill: {
        "id": subskill,
        "name": subskill.replace("_", " ").title(),
        "phase": 1 if i < 25 else 2,
    }
    for i, subskill in enumerate(ORDERED_SUBSKILLS)
}


def get_subskills() -> List[str]:
    return list(ORDERED_SUBSKILLS)


def _resolve_subskill(subskill: Optional[str]) -> str:
    if not subskill:
        return ORDERED_SUBSKILLS[0]
    if subskill in BUILDERS:
        return subskill
    if subskill in LEGACY_ALIASES:
        return LEGACY_ALIASES[subskill]
    # Prefix or partial match
    for s in ORDERED_SUBSKILLS:
        if s.startswith(subskill) or subskill in s:
            return s
    return ORDERED_SUBSKILLS[0]


def generate_question(seed: int = 101, subskill: Optional[str] = None) -> Dict[str, Any]:
    resolved = _resolve_subskill(subskill)
    builder = BUILDERS.get(resolved, BUILDERS[ORDERED_SUBSKILLS[0]])
    return builder(seed)


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    effective_seed = seed if seed is not None else random.randint(1, 1000000)
    resolved_subskill = _resolve_subskill(subskill)
    builder = BUILDERS.get(resolved_subskill, BUILDERS[ORDERED_SUBSKILLS[0]])
    return builder(effective_seed)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_open_vs_closed_circulation', '02_single_vs_double_circulation', '05_cardiac_plate_superior_inferior_venae_cavae', '06_cardiac_plate_right_atrium_tricuspid', '07_cardiac_plate_right_ventricle_pulmonary_artery', '08_cardiac_plate_pulmonary_veins_left_atrium', '09_cardiac_plate_bicuspid_mitral_valve', '10_cardiac_plate_aorta_systemic_arch', '11_cardiac_plate_interventricular_septum', '12_cardiac_plate_chordae_tendineae_papillary', '13_cardiac_plate_semilunar_valves', '14_cardiac_plate_myocardial_wall_thickness', '15_cardiac_plate_electrical_nodes_sa_av', '16_directional_blood_flow_sequence', '17_cardiac_cycle_atrial_systole', '18_cardiac_cycle_ventricular_systole', '19_cardiac_cycle_general_diastole', '20_heart_sounds_valve_closure_physics', '21_cardiac_conduction_bundle_purkinje', '22_ecg_waveform_deflections', '26_blood_vessel_histology_tunics', '27_arterial_structure_and_pulse_wave', '28_vein_structure_and_pocket_valves', '30_capillary_microcirculation_exchange', '31_capillary_fluid_exchange_starling', '32_tissue_fluid_formation_and_composition', '33_lymphatic_system_vessels_and_lacteals', '34_lymph_nodes_and_immune_filtration', '35_lymph_circulation_and_venous_drainage', '36_lymphatic_functions_and_oedema', '38_hypertension_pathophysiology_and_risks', '39_atherosclerosis_plaque_progression', '40_coronary_artery_disease_and_angina', '41_myocardial_infarction_and_cardiac_arrest', '42_coronary_angioplasty_and_stents', '43_coronary_artery_bypass_graft_cabg', '45_heart_valve_replacement_surgery', '46_heart_transplantation_and_immunosuppression', '47_aneurysms_and_stroke_pathology', '48_cardiovascular_fitness_and_heart_rate_recovery', '49_capstone_hemodynamic_synthesis_rider'])
_AUTO1_DOMAIN = 'Life Sciences'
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

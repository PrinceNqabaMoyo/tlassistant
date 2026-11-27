"""Grade 10 Life Sciences: Support Systems in Animals Question Generator.

Fully aligned with South African National Curriculum Standards:
- Term 2 Topic: support systems in animals
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Subskills 08-21 backed by Campbell Curated Plate master="human_skeleton" (13 plate subskills, exceeds min 12 requirement)
- Zero LLM calls, 100% deterministic SymPy/Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls10_support_systems_animals_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls10_support_systems_animals_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "skeletal_types": "01_skeletal_types_hydrostatic_exo_endo_comparison",
    "hydrostatic_skeleton": "02_hydrostatic_skeleton_hydrodynamics_and_locomotion",
    "exoskeleton": "03_exoskeleton_chitinous_protection_moulting_constraints",
    "endoskeleton": "04_endoskeleton_vertebrate_growth_and_calcification",
    "terrestrial_transition": "05_terrestrial_transition_buoyancy_loss_and_limb_support",
    "functions_of_skeleton": "06_functions_of_human_skeleton_systemic_overview",
    "hemopoiesis": "07_hemopoiesis_and_calcium_phosphate_mineral_reservoir",
    "axial_appendicular": "08_axial_vs_appendicular_skeleton_classification",
    "skull": "09_skull_cranial_bones_and_sutures_protection",
    "foramen_magnum": "10_foramen_magnum_and_occipital_condyles_articulation",
    "mandible": "11_facial_bones_mandible_mastication_and_dental_formula",
    "cervical_vertebrae": "12_cervical_vertebrae_atlas_axis_head_rotation",
    "vertebral_column": "13_thoracic_lumbar_sacral_vertebrae_curvature_shock_absorption",
    "intervertebral_discs": "14_intervertebral_fibrocartilage_discs_structure_function",
    "rib_cage": "15_thoracic_cage_sternum_true_false_floating_ribs",
    "pectoral_girdle": "16_pectoral_girdle_clavicle_and_scapula_mobility",
    "upper_limb": "17_upper_limb_bones_humerus_radius_ulna_hand",
    "pelvic_girdle": "18_pelvic_girdle_ilium_ischium_pubis_acetabulum",
    "pelvic_dimorphism": "19_pelvic_dimorphism_male_vs_female_childbirth_adaptation",
    "lower_limb": "20_lower_limb_bones_femur_patella_tibia_fibula",
    "foot_skeleton": "21_foot_skeleton_tarsals_calcaneum_metatarsals_arch",
    "long_bone": "22_long_bone_macro_anatomy_epiphysis_diaphysis_periosteum",
    "bone_histology": "23_bone_histology_haversian_systems_osteocytes_lamellae",
    "cartilage": "24_cartilage_histology_hyaline_elastic_fibrocartilage",
    "tendons_ligaments": "25_dense_connective_tissues_tendons_vs_ligaments",
    "joints": "26_joint_classification_fibrous_cartilaginous_synovial",
    "synovial_joint": "27_synovial_joint_structural_anatomy_capsule_synovial_fluid",
    "ball_and_socket": "28_ball_and_socket_joint_triaxial_mobility_shoulder_hip",
    "hinge_joint": "29_hinge_joint_uniaxial_articulation_elbow_knee",
    "pivot_joint": "30_pivot_joint_rotational_mobility_atlas_axis_radioulnar",
    "gliding_joint": "31_gliding_planar_joints_carpals_and_tarsals",
    "skeletal_muscle": "32_skeletal_muscle_hierarchical_organization_epimysium_fascicles",
    "sarcomere": "33_sarcomere_microscopic_ultrastructure_z_a_i_h_bands",
    "sliding_filament": "34_sliding_filament_model_actin_myosin_cross_bridges",
    "calcium_troponin": "35_calcium_troponin_tropomyosin_regulatory_switch",
    "atp_crossbridge": "36_atp_hydrolysis_myosin_power_stroke_and_detachment",
    "rigor_mortis": "37_rigor_mortis_postmortem_atp_depletion_mechanism",
    "antagonistic_muscles": "38_antagonistic_muscle_pairs_biceps_flexor_triceps_extensor",
    "biceps_triceps": "38_antagonistic_muscle_pairs_biceps_flexor_triceps_extensor",
    "quadriceps_hamstrings": "39_quadriceps_and_hamstrings_antagonism_locomotion",
    "levers": "40_biomechanical_levers_in_human_body_first_second_third_class",
    "rickets": "41_rickets_vitamin_d_calcium_deficiency_bone_softening",
    "osteoporosis": "42_osteoporosis_osteoclast_resorption_estrogen_postmenopausal",
    "osteoarthritis": "43_osteoarthritis_degenerative_articular_cartilage_wear",
    "rheumatoid_arthritis": "44_rheumatoid_arthritis_autoimmune_synovial_pannus",
    "arthroplasty": "45_joint_replacement_arthroplasty_biomechanical_prosthesis",
    "decalcification": "46_investigation_organic_vs_inorganic_bone_matrix_decalcification",
    "roasting": "47_investigation_roasting_bone_collagen_denaturation",
    "locomotion": "48_locomotion_energy_efficiency_struts_and_bipedalism",
    "capstone_musculoskeletal": "49_capstone_musculoskeletal_integration_rider",
    "diagnostic_locomotion": "50_diagnostic_misconception_autopsy_locomotion_pathology",
}


def get_subskills() -> List[str]:
    """Returns the ordered list of all 50 subskills for Grade 10 Support Systems in Animals."""
    return list(ORDERED_SUBSKILLS)


def generate_question(seed: int, subskill: Optional[str] = None, mode: str = "practice") -> Dict[str, Any]:
    """Generates a single deterministic question conforming to the 6-pillar contract."""
    r = random.Random(seed)

    if subskill is None:
        chosen_subskill = r.choice(ORDERED_SUBSKILLS)
    elif subskill in LEGACY_ALIASES:
        chosen_subskill = LEGACY_ALIASES[subskill]
    elif subskill in BUILDERS:
        chosen_subskill = subskill
    else:
        matched = [s for s in ORDERED_SUBSKILLS if subskill in s]
        chosen_subskill = matched[0] if matched else r.choice(ORDERED_SUBSKILLS)

    builder_fn = BUILDERS[chosen_subskill]
    q = builder_fn(seed=seed, mode=mode)

    q["term"] = 2
    q["grade"] = 10
    q["subject"] = "Life Sciences"
    q["topic"] = "support systems in animals"
    q["caps_weight_percent"] = 20
    q["suggested_duration_mins"] = 3
    q["subskill"] = chosen_subskill
    q["generator_key"] = "grade10_life_sciences_support_systems_animals"
    if not q.get("diagram_spec") and not q.get("diagram"):
        q["diagram_spec"] = {
            "kind": "process_flow",
            "diagram_role": "context",
            "title": "Human Musculoskeletal Support & Locomotion System",
            "steps": [
                "Axial & Appendicular Skeleton",
                "Synovial & Fibrous Joints",
                "Tendons & Ligaments",
                "Antagonistic Muscle Pairs",
                "Biomechanical Lever Action",
            ],
        }

    return q


def generate(seed: int, subskill: Optional[str] = None, mode: str = "practice", **kwargs: Any) -> Dict[str, Any]:
    """Wrapper function for compatibility with legacy test harnesses."""
    return generate_question(seed=seed, subskill=subskill, mode=mode)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['06_functions_of_human_skeleton_systemic_overview', '08_axial_vs_appendicular_skeleton_classification', '14_intervertebral_fibrocartilage_discs_structure_function', '22_long_bone_macro_anatomy_epiphysis_diaphysis_periosteum', '23_bone_histology_haversian_systems_osteocytes_lamellae', '25_dense_connective_tissues_tendons_vs_ligaments', '26_joint_classification_fibrous_cartilaginous_synovial', '27_synovial_joint_structural_anatomy_capsule_synovial_fluid', '30_pivot_joint_rotational_mobility_atlas_axis_radioulnar', '31_gliding_planar_joints_carpals_and_tarsals', '32_skeletal_muscle_hierarchical_organization_epimysium_fascicles', '34_sliding_filament_model_actin_myosin_cross_bridges', '35_calcium_troponin_tropomyosin_regulatory_switch', '36_atp_hydrolysis_myosin_power_stroke_and_detachment', '37_rigor_mortis_postmortem_atp_depletion_mechanism', '39_quadriceps_and_hamstrings_antagonism_locomotion', '41_rickets_vitamin_d_calcium_deficiency_bone_softening', '42_osteoporosis_osteoclast_resorption_estrogen_postmenopausal', '43_osteoarthritis_degenerative_articular_cartilage_wear', '44_rheumatoid_arthritis_autoimmune_synovial_pannus', '46_investigation_organic_vs_inorganic_bone_matrix_decalcification', '47_investigation_roasting_bone_collagen_denaturation', '48_locomotion_energy_efficiency_struts_and_bipedalism', '49_capstone_musculoskeletal_integration_rider', '50_diagnostic_misconception_autopsy_locomotion_pathology'])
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

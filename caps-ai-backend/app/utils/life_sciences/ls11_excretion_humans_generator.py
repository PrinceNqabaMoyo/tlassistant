"""Grade 11 Life Sciences: Excretion in Humans Topic Generator.

Central router coordinating 50 distinct semantic subskills across:
- Excretory organs and metabolic waste products (lungs, skin, liver deamination, kidneys)
- Macroscopic urinary system anatomy (kidneys, ureters, bladder, urethra, sphincters)
- Coronal kidney section and blood vessels (cortex, medulla, renal pelvis, renal artery/vein)
- Nephron microscopic ultrastructure with Campbell Curated Plate 'human_nephron'
- Renal corpuscle & Malpighian body (Bowman's capsule, podocyte pedicels, glomerulus)
- Ultrafiltration dynamics, Starling forces, and Net Filtration Pressure calculations
- Glomerular filtration barrier sieve mechanics (endothelium, basement membrane, slits)
- Tubular reabsorption (100% glucose recovery in PCT, microvilli, Na+/K+ ATPase, obligatory vs facultative)
- Countercurrent multiplier mechanism in Loop of Henle and medullary hypertonicity
- Tubular secretion (H+, K+, creatinine, drugs) and blood pH homeostasis (7.35-7.45)
- Endocrine osmoregulation (hypothalamic osmoreceptors, posterior pituitary ADH, aquaporins)
- Negative feedback loops (dehydration vs overhydration, concentrated vs dilute urine)
- Aldosterone mineralocorticoid, sodium retention, and blood pressure regulation
- Pathologies & clinical interventions (kidney stones, bilharzia, renal failure, haemodialysis countercurrent circuit, peritoneal dialysis, kidney transplantation & HLA typing)
- Practical scientific investigations (urinalysis chemical tests for glucose, protein, and salts)

Complies with 6-Pillar Generator Contract, Zero-Shim Rule, and Diagram Doctrine.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences.ls11_excretion_humans_archetypes_01_25 import (
    build_01_excretion_biological_definition_and_metabolic_waste_distinction,
    build_02_human_excretory_organs_and_excretory_products_matrix,
    build_03_liver_deamination_of_amino_acids_and_urea_formation,
    build_04_skin_sweat_glands_excretion_and_thermoregulation,
    build_05_lungs_carbon_dioxide_and_water_vapour_excretion,
    build_06_distinction_between_excretion_secretion_and_egestion,
    build_07_urinary_system_macroscopic_organs_anatomical_layout,
    build_08_kidney_longitudinal_section_cortex_medulla_and_pelvis,
    build_09_renal_artery_and_renal_vein_blood_composition_comparison,
    build_10_ureters_peristaltic_urine_propulsion_to_urinary_bladder,
    build_11_urinary_bladder_transitional_epithelium_and_detrusor_muscle,
    build_12_urethra_anatomy_and_internal_external_sphincter_reflexes,
    build_13_nephron_as_structural_and_functional_unit_of_kidney,
    build_14_renal_corpuscle_malpighian_body_anatomical_composition,
    build_15_bowmans_capsule_double_walled_cup_and_capsular_space,
    build_16_glomerulus_capillary_knot_and_fenestrated_endothelium,
    build_17_afferent_versus_efferent_arteriole_diameter_disparity,
    build_18_podocytes_pedicels_and_ultrafiltration_slits,
    build_19_proximal_convoluted_tubule_microvilli_and_mitochondria,
    build_20_loop_of_henle_hairpin_countercurrent_descending_limb,
    build_21_loop_of_henle_ascending_limb_active_salt_pumping,
    build_22_distal_convoluted_tubule_cortex_location_and_structure,
    build_23_collecting_duct_medullary_pathway_to_renal_papilla,
    build_24_cortical_versus_juxtamedullary_nephrons_medullary_depth,
    build_25_ultrafiltration_high_hydrostatic_pressure_generation,
)
from app.utils.life_sciences.ls11_excretion_humans_archetypes_26_50 import (
    build_26_opposing_pressures_capsular_hydrostatic_and_colloid_osmotic,
    build_27_net_filtration_pressure_calculation_and_starling_forces,
    build_28_glomerular_filtration_barrier_three_layer_sieve_mechanics,
    build_29_glomerular_filtrate_composition_vs_blood_plasma_retention,
    build_30_clinical_proteinuria_and_haematuria_filtration_slit_damage,
    build_31_tubular_reabsorption_pct_complete_active_glucose_recovery,
    build_32_sodium_potassium_atpase_and_secondary_active_transport,
    build_33_obligatory_versus_facultative_water_reabsorption_pathways,
    build_34_countercurrent_multiplier_mechanism_medullary_hypertonicity,
    build_35_tubular_secretion_potassium_hydrogen_and_creatinine_clearance,
    build_36_blood_ph_homeostatic_regulation_h_plus_and_bicarbonate,
    build_37_osmoregulation_hypothalamic_osmoreceptors_and_thirst_centre,
    build_38_adh_release_from_posterior_pituitary_and_target_aquaporins,
    build_39_adh_negative_feedback_loop_dehydration_concentrated_urine,
    build_40_adh_negative_feedback_loop_overhydration_dilute_urine,
    build_41_aldosterone_mineralocorticoid_sodium_retention_and_raas,
    build_42_quantitative_urine_volume_and_specific_gravity_analysis,
    build_43_kidney_stones_calcium_oxalate_urolithiasis_and_lithotripsy,
    build_44_bilharzia_schistosoma_haematobium_life_cycle_and_haematuria,
    build_45_acute_and_chronic_renal_failure_causes_and_uraemia,
    build_46_haemodialysis_artificial_kidney_dialyser_circuit_and_countercurrent,
    build_47_dialysis_fluid_composition_isotonicity_and_diffusion_gradients,
    build_48_peritoneal_dialysis_peritoneum_as_natural_semipermeable_membrane,
    build_49_kidney_transplantation_hla_tissue_typing_and_immunosuppression,
    build_50_scientific_investigation_urinalysis_glucose_protein_and_salt_tests,
)

BUILDERS: Dict[str, Callable[[int, str], Dict[str, Any]]] = {
    "01_excretion_biological_definition_and_metabolic_waste_distinction": build_01_excretion_biological_definition_and_metabolic_waste_distinction,
    "02_human_excretory_organs_and_excretory_products_matrix": build_02_human_excretory_organs_and_excretory_products_matrix,
    "03_liver_deamination_of_amino_acids_and_urea_formation": build_03_liver_deamination_of_amino_acids_and_urea_formation,
    "04_skin_sweat_glands_excretion_and_thermoregulation": build_04_skin_sweat_glands_excretion_and_thermoregulation,
    "05_lungs_carbon_dioxide_and_water_vapour_excretion": build_05_lungs_carbon_dioxide_and_water_vapour_excretion,
    "06_distinction_between_excretion_secretion_and_egestion": build_06_distinction_between_excretion_secretion_and_egestion,
    "07_urinary_system_macroscopic_organs_anatomical_layout": build_07_urinary_system_macroscopic_organs_anatomical_layout,
    "08_kidney_longitudinal_section_cortex_medulla_and_pelvis": build_08_kidney_longitudinal_section_cortex_medulla_and_pelvis,
    "09_renal_artery_and_renal_vein_blood_composition_comparison": build_09_renal_artery_and_renal_vein_blood_composition_comparison,
    "10_ureters_peristaltic_urine_propulsion_to_urinary_bladder": build_10_ureters_peristaltic_urine_propulsion_to_urinary_bladder,
    "11_urinary_bladder_transitional_epithelium_and_detrusor_muscle": build_11_urinary_bladder_transitional_epithelium_and_detrusor_muscle,
    "12_urethra_anatomy_and_internal_external_sphincter_reflexes": build_12_urethra_anatomy_and_internal_external_sphincter_reflexes,
    "13_nephron_as_structural_and_functional_unit_of_kidney": build_13_nephron_as_structural_and_functional_unit_of_kidney,
    "14_renal_corpuscle_malpighian_body_anatomical_composition": build_14_renal_corpuscle_malpighian_body_anatomical_composition,
    "15_bowmans_capsule_double_walled_cup_and_capsular_space": build_15_bowmans_capsule_double_walled_cup_and_capsular_space,
    "16_glomerulus_capillary_knot_and_fenestrated_endothelium": build_16_glomerulus_capillary_knot_and_fenestrated_endothelium,
    "17_afferent_versus_efferent_arteriole_diameter_disparity": build_17_afferent_versus_efferent_arteriole_diameter_disparity,
    "18_podocytes_pedicels_and_ultrafiltration_slits": build_18_podocytes_pedicels_and_ultrafiltration_slits,
    "19_proximal_convoluted_tubule_microvilli_and_mitochondria": build_19_proximal_convoluted_tubule_microvilli_and_mitochondria,
    "20_loop_of_henle_hairpin_countercurrent_descending_limb": build_20_loop_of_henle_hairpin_countercurrent_descending_limb,
    "21_loop_of_henle_ascending_limb_active_salt_pumping": build_21_loop_of_henle_ascending_limb_active_salt_pumping,
    "22_distal_convoluted_tubule_cortex_location_and_structure": build_22_distal_convoluted_tubule_cortex_location_and_structure,
    "23_collecting_duct_medullary_pathway_to_renal_papilla": build_23_collecting_duct_medullary_pathway_to_renal_papilla,
    "24_cortical_versus_juxtamedullary_nephrons_medullary_depth": build_24_cortical_versus_juxtamedullary_nephrons_medullary_depth,
    "25_ultrafiltration_high_hydrostatic_pressure_generation": build_25_ultrafiltration_high_hydrostatic_pressure_generation,
    "26_opposing_pressures_capsular_hydrostatic_and_colloid_osmotic": build_26_opposing_pressures_capsular_hydrostatic_and_colloid_osmotic,
    "27_net_filtration_pressure_calculation_and_starling_forces": build_27_net_filtration_pressure_calculation_and_starling_forces,
    "28_glomerular_filtration_barrier_three_layer_sieve_mechanics": build_28_glomerular_filtration_barrier_three_layer_sieve_mechanics,
    "29_glomerular_filtrate_composition_vs_blood_plasma_retention": build_29_glomerular_filtrate_composition_vs_blood_plasma_retention,
    "30_clinical_proteinuria_and_haematuria_filtration_slit_damage": build_30_clinical_proteinuria_and_haematuria_filtration_slit_damage,
    "31_tubular_reabsorption_pct_complete_active_glucose_recovery": build_31_tubular_reabsorption_pct_complete_active_glucose_recovery,
    "32_sodium_potassium_atpase_and_secondary_active_transport": build_32_sodium_potassium_atpase_and_secondary_active_transport,
    "33_obligatory_versus_facultative_water_reabsorption_pathways": build_33_obligatory_versus_facultative_water_reabsorption_pathways,
    "34_countercurrent_multiplier_mechanism_medullary_hypertonicity": build_34_countercurrent_multiplier_mechanism_medullary_hypertonicity,
    "35_tubular_secretion_potassium_hydrogen_and_creatinine_clearance": build_35_tubular_secretion_potassium_hydrogen_and_creatinine_clearance,
    "36_blood_ph_homeostatic_regulation_h_plus_and_bicarbonate": build_36_blood_ph_homeostatic_regulation_h_plus_and_bicarbonate,
    "37_osmoregulation_hypothalamic_osmoreceptors_and_thirst_centre": build_37_osmoregulation_hypothalamic_osmoreceptors_and_thirst_centre,
    "38_adh_release_from_posterior_pituitary_and_target_aquaporins": build_38_adh_release_from_posterior_pituitary_and_target_aquaporins,
    "39_adh_negative_feedback_loop_dehydration_concentrated_urine": build_39_adh_negative_feedback_loop_dehydration_concentrated_urine,
    "40_adh_negative_feedback_loop_overhydration_dilute_urine": build_40_adh_negative_feedback_loop_overhydration_dilute_urine,
    "41_aldosterone_mineralocorticoid_sodium_retention_and_raas": build_41_aldosterone_mineralocorticoid_sodium_retention_and_raas,
    "42_quantitative_urine_volume_and_specific_gravity_analysis": build_42_quantitative_urine_volume_and_specific_gravity_analysis,
    "43_kidney_stones_calcium_oxalate_urolithiasis_and_lithotripsy": build_43_kidney_stones_calcium_oxalate_urolithiasis_and_lithotripsy,
    "44_bilharzia_schistosoma_haematobium_life_cycle_and_haematuria": build_44_bilharzia_schistosoma_haematobium_life_cycle_and_haematuria,
    "45_acute_and_chronic_renal_failure_causes_and_uraemia": build_45_acute_and_chronic_renal_failure_causes_and_uraemia,
    "46_haemodialysis_artificial_kidney_dialyser_circuit_and_countercurrent": build_46_haemodialysis_artificial_kidney_dialyser_circuit_and_countercurrent,
    "47_dialysis_fluid_composition_isotonicity_and_diffusion_gradients": build_47_dialysis_fluid_composition_isotonicity_and_diffusion_gradients,
    "48_peritoneal_dialysis_peritoneum_as_natural_semipermeable_membrane": build_48_peritoneal_dialysis_peritoneum_as_natural_semipermeable_membrane,
    "49_kidney_transplantation_hla_tissue_typing_and_immunosuppression": build_49_kidney_transplantation_hla_tissue_typing_and_immunosuppression,
    "50_scientific_investigation_urinalysis_glucose_protein_and_salt_tests": build_50_scientific_investigation_urinalysis_glucose_protein_and_salt_tests,
}

SUBSKILLS: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "nephron_microstructure_anatomy": "13_nephron_as_structural_and_functional_unit_of_kidney",
    "excretory_organs_and_kidney_anatomy": "08_kidney_longitudinal_section_cortex_medulla_and_pelvis",
    "ultrafiltration_mechanisms": "25_ultrafiltration_high_hydrostatic_pressure_generation",
    "tubular_reabsorption_secretion": "31_tubular_reabsorption_pct_complete_active_glucose_recovery",
    "osmoregulation_and_adh_homeostasis": "39_adh_negative_feedback_loop_dehydration_concentrated_urine",
    "human_nephron": "13_nephron_as_structural_and_functional_unit_of_kidney",
    "nephron": "13_nephron_as_structural_and_functional_unit_of_kidney",
    "kidney": "08_kidney_longitudinal_section_cortex_medulla_and_pelvis",
    "osmoregulation": "37_osmoregulation_hypothalamic_osmoreceptors_and_thirst_centre",
    "dialysis": "46_haemodialysis_artificial_kidney_dialyser_circuit_and_countercurrent",
}


def get_subskills() -> List[str]:
    """Return all 50 registered subskill IDs."""
    return list(SUBSKILLS)


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    count: int = 1,
    seed: Optional[int] = None,
    mode: str = "compound",
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Master generation entry point for Grade 11 Excretion in Humans."""
    base_seed = seed if seed is not None else random.randint(1, 1_000_000_000)
    questions: List[Dict[str, Any]] = []

    # Resolve legacy aliases
    target_subskill = LEGACY_ALIASES.get(subskill, subskill)

    for i in range(count):
        item_seed = base_seed + i * 37

        if target_subskill in BUILDERS:
            builder = BUILDERS[target_subskill]
        elif target_subskill == "mixed" or target_subskill not in BUILDERS:
            # Deterministic round-robin selection across 50 subskills
            chosen_key = SUBSKILLS[(base_seed + i) % len(SUBSKILLS)]
            builder = BUILDERS[chosen_key]
        else:
            builder = BUILDERS[SUBSKILLS[0]]

        q = builder(item_seed, mode)
        questions.append(q)

    return questions


def generate_variant(seed: int, mode: str = "practice", **kwargs: Any) -> List[Dict[str, Any]]:
    return generate(count=1, seed=seed, mode=mode, **kwargs)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_excretion_biological_definition_and_metabolic_waste_distinction', '02_human_excretory_organs_and_excretory_products_matrix', '03_liver_deamination_of_amino_acids_and_urea_formation', '04_skin_sweat_glands_excretion_and_thermoregulation', '05_lungs_carbon_dioxide_and_water_vapour_excretion', '06_distinction_between_excretion_secretion_and_egestion', '07_urinary_system_macroscopic_organs_anatomical_layout', '08_kidney_longitudinal_section_cortex_medulla_and_pelvis', '09_renal_artery_and_renal_vein_blood_composition_comparison', '10_ureters_peristaltic_urine_propulsion_to_urinary_bladder', '11_urinary_bladder_transitional_epithelium_and_detrusor_muscle', '12_urethra_anatomy_and_internal_external_sphincter_reflexes', '18_podocytes_pedicels_and_ultrafiltration_slits', '26_opposing_pressures_capsular_hydrostatic_and_colloid_osmotic', '28_glomerular_filtration_barrier_three_layer_sieve_mechanics', '29_glomerular_filtrate_composition_vs_blood_plasma_retention', '30_clinical_proteinuria_and_haematuria_filtration_slit_damage', '31_tubular_reabsorption_pct_complete_active_glucose_recovery', '32_sodium_potassium_atpase_and_secondary_active_transport', '33_obligatory_versus_facultative_water_reabsorption_pathways', '34_countercurrent_multiplier_mechanism_medullary_hypertonicity', '35_tubular_secretion_potassium_hydrogen_and_creatinine_clearance', '36_blood_ph_homeostatic_regulation_h_plus_and_bicarbonate', '37_osmoregulation_hypothalamic_osmoreceptors_and_thirst_centre', '38_adh_release_from_posterior_pituitary_and_target_aquaporins', '39_adh_negative_feedback_loop_dehydration_concentrated_urine', '40_adh_negative_feedback_loop_overhydration_dilute_urine', '41_aldosterone_mineralocorticoid_sodium_retention_and_raas', '43_kidney_stones_calcium_oxalate_urolithiasis_and_lithotripsy', '44_bilharzia_schistosoma_haematobium_life_cycle_and_haematuria', '45_acute_and_chronic_renal_failure_causes_and_uraemia', '46_haemodialysis_artificial_kidney_dialyser_circuit_and_countercurrent', '47_dialysis_fluid_composition_isotonicity_and_diffusion_gradients', '48_peritoneal_dialysis_peritoneum_as_natural_semipermeable_membrane', '49_kidney_transplantation_hla_tissue_typing_and_immunosuppression', '50_scientific_investigation_urinalysis_glucose_protein_and_salt_tests'])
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
generate_variant = _auto2_wrap_pedagogy(generate_variant)

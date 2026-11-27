"""Grade 11 Life Sciences: Photosynthesis Topic Generator.

Central router coordinating 50 distinct semantic subskills across:
- Biochemical equations and stoichiometry
- Chloroplast ultrastructure (membranes, grana, stroma, starch granules)
- Light-dependent phase (photolysis, ATP synthase, NADPH)
- Light-independent phase / Calvin cycle (RuBisCO fixation, reduction, regeneration)
- Limiting factors (light, CO2, temperature, bivariate interactions)
- Agronomic greenhouse controls (lighting, CO2 enrichment, ventilation)
- Scientific practical investigations (destarching, starch test, foil strip,
  KOH bell jars, variegated leaf, Elodea bubble counting, Audus micro-burette,
  wavelength filters, heat shielding, validity & reliability)

Complies with 6-Pillar Generator Contract, Zero-Shim Rule, and Zero-Leak Diagram Policy.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences.ls11_photosynthesis_archetypes_01_25 import (
    build_01_photosynthesis_word_equation_and_energy_conversion,
    build_02_photosynthesis_balanced_chemical_equation_and_stoichiometry,
    build_03_anabolic_nature_and_endergonic_glucose_synthesis,
    build_04_chloroplast_double_membrane_and_internal_compartmentalisation,
    build_05_chloroplast_thylakoid_grana_ultrastructure_and_surface_area,
    build_06_chloroplast_liquid_stroma_matrix_and_enzymes,
    build_07_chloroplast_pigments_chlorophyll_absorption_spectrum,
    build_08_chloroplast_starch_granule_storage_and_osmoregulation,
    build_09_light_dependent_phase_exact_site_and_requirements,
    build_10_photolysis_of_water_and_oxygen_byproduct_release,
    build_11_photophosphorylation_and_atp_synthesis,
    build_12_nadph_formation_and_coenzyme_reduction,
    build_13_light_independent_phase_exact_site_and_requirements,
    build_14_calvin_cycle_carbon_dioxide_fixation_by_rubisco,
    build_15_reduction_of_fixed_carbon_to_glucose,
    build_16_regeneration_of_adp_and_nadp_recycling,
    build_17_comparative_matrix_light_dependent_vs_light_independent_phases,
    build_18_fate_of_synthesized_glucose_in_plant_metabolism,
    build_19_ecological_role_primary_production_and_food_chains,
    build_20_global_carbon_cycle_and_atmospheric_gas_balance,
    build_21_limiting_factor_principle_blackman_law,
    build_22_light_intensity_limiting_curve_and_saturation_plateau,
    build_23_light_compensation_point_and_net_gas_exchange,
    build_24_carbon_dioxide_concentration_limiting_curve,
    build_25_temperature_bell_curve_and_optimum_enzyme_kinetics,
)
from app.utils.life_sciences.ls11_photosynthesis_archetypes_26_50 import (
    build_26_combined_limiting_factors_bivariate_analysis,
    build_27_greenhouse_carbon_dioxide_enrichment_agronomy,
    build_28_greenhouse_supplementary_lighting_photoperiod,
    build_29_greenhouse_temperature_regulation_and_ventilation,
    build_30_hydroponic_and_greenhouse_yield_optimization_economics,
    build_31_scientific_investigation_destarching_rationale,
    build_32_starch_test_boiling_water_step_membrane_disruption,
    build_33_starch_test_ethanol_water_bath_chlorophyll_extraction,
    build_34_starch_test_warm_rinse_and_iodine_colour_interpretation,
    build_35_investigation_light_requirement_foil_screen_technique,
    build_36_investigation_light_requirement_experimental_controls_and_variables,
    build_37_investigation_carbon_dioxide_requirement_chemical_absorbents,
    build_38_investigation_carbon_dioxide_requirement_bell_jar_deductions,
    build_39_investigation_chlorophyll_requirement_variegated_leaf_anatomy,
    build_40_investigation_chlorophyll_requirement_deductions_and_mapping,
    build_41_investigation_oxygen_release_elodea_funnel_apparatus,
    build_42_investigation_oxygen_release_glowing_splint_confirmatory_test,
    build_43_investigation_rate_measurement_bubble_counting_method,
    build_44_investigation_rate_measurement_audus_microburette_apparatus,
    build_45_investigation_distance_and_light_intensity_inverse_square_law,
    build_46_investigation_sodium_bicarbonate_concentration_gradient,
    build_47_investigation_water_bath_temperature_series_and_bubble_rate,
    build_48_investigation_optical_wavelength_filters_and_action_spectrum,
    build_49_experimental_design_controlled_variables_and_heat_shielding,
    build_50_investigation_validity_reliability_and_data_tabulation,
)

BUILDERS: Dict[str, Callable[[int, str], Dict[str, Any]]] = {
    "01_photosynthesis_word_equation_and_energy_conversion": build_01_photosynthesis_word_equation_and_energy_conversion,
    "02_photosynthesis_balanced_chemical_equation_and_stoichiometry": build_02_photosynthesis_balanced_chemical_equation_and_stoichiometry,
    "03_anabolic_nature_and_endergonic_glucose_synthesis": build_03_anabolic_nature_and_endergonic_glucose_synthesis,
    "04_chloroplast_double_membrane_and_internal_compartmentalisation": build_04_chloroplast_double_membrane_and_internal_compartmentalisation,
    "05_chloroplast_thylakoid_grana_ultrastructure_and_surface_area": build_05_chloroplast_thylakoid_grana_ultrastructure_and_surface_area,
    "06_chloroplast_liquid_stroma_matrix_and_enzymes": build_06_chloroplast_liquid_stroma_matrix_and_enzymes,
    "07_chloroplast_pigments_chlorophyll_absorption_spectrum": build_07_chloroplast_pigments_chlorophyll_absorption_spectrum,
    "08_chloroplast_starch_granule_storage_and_osmoregulation": build_08_chloroplast_starch_granule_storage_and_osmoregulation,
    "09_light_dependent_phase_exact_site_and_requirements": build_09_light_dependent_phase_exact_site_and_requirements,
    "10_photolysis_of_water_and_oxygen_byproduct_release": build_10_photolysis_of_water_and_oxygen_byproduct_release,
    "11_photophosphorylation_and_atp_synthesis": build_11_photophosphorylation_and_atp_synthesis,
    "12_nadph_formation_and_coenzyme_reduction": build_12_nadph_formation_and_coenzyme_reduction,
    "13_light_independent_phase_exact_site_and_requirements": build_13_light_independent_phase_exact_site_and_requirements,
    "14_calvin_cycle_carbon_dioxide_fixation_by_rubisco": build_14_calvin_cycle_carbon_dioxide_fixation_by_rubisco,
    "15_reduction_of_fixed_carbon_to_glucose": build_15_reduction_of_fixed_carbon_to_glucose,
    "16_regeneration_of_adp_and_nadp_recycling": build_16_regeneration_of_adp_and_nadp_recycling,
    "17_comparative_matrix_light_dependent_vs_light_independent_phases": build_17_comparative_matrix_light_dependent_vs_light_independent_phases,
    "18_fate_of_synthesized_glucose_in_plant_metabolism": build_18_fate_of_synthesized_glucose_in_plant_metabolism,
    "19_ecological_role_primary_production_and_food_chains": build_19_ecological_role_primary_production_and_food_chains,
    "20_global_carbon_cycle_and_atmospheric_gas_balance": build_20_global_carbon_cycle_and_atmospheric_gas_balance,
    "21_limiting_factor_principle_blackman_law": build_21_limiting_factor_principle_blackman_law,
    "22_light_intensity_limiting_curve_and_saturation_plateau": build_22_light_intensity_limiting_curve_and_saturation_plateau,
    "23_light_compensation_point_and_net_gas_exchange": build_23_light_compensation_point_and_net_gas_exchange,
    "24_carbon_dioxide_concentration_limiting_curve": build_24_carbon_dioxide_concentration_limiting_curve,
    "25_temperature_bell_curve_and_optimum_enzyme_kinetics": build_25_temperature_bell_curve_and_optimum_enzyme_kinetics,
    "26_combined_limiting_factors_bivariate_analysis": build_26_combined_limiting_factors_bivariate_analysis,
    "27_greenhouse_carbon_dioxide_enrichment_agronomy": build_27_greenhouse_carbon_dioxide_enrichment_agronomy,
    "28_greenhouse_supplementary_lighting_photoperiod": build_28_greenhouse_supplementary_lighting_photoperiod,
    "29_greenhouse_temperature_regulation_and_ventilation": build_29_greenhouse_temperature_regulation_and_ventilation,
    "30_hydroponic_and_greenhouse_yield_optimization_economics": build_30_hydroponic_and_greenhouse_yield_optimization_economics,
    "31_scientific_investigation_destarching_rationale": build_31_scientific_investigation_destarching_rationale,
    "32_starch_test_boiling_water_step_membrane_disruption": build_32_starch_test_boiling_water_step_membrane_disruption,
    "33_starch_test_ethanol_water_bath_chlorophyll_extraction": build_33_starch_test_ethanol_water_bath_chlorophyll_extraction,
    "34_starch_test_warm_rinse_and_iodine_colour_interpretation": build_34_starch_test_warm_rinse_and_iodine_colour_interpretation,
    "35_investigation_light_requirement_foil_screen_technique": build_35_investigation_light_requirement_foil_screen_technique,
    "36_investigation_light_requirement_experimental_controls_and_variables": build_36_investigation_light_requirement_experimental_controls_and_variables,
    "37_investigation_carbon_dioxide_requirement_chemical_absorbents": build_37_investigation_carbon_dioxide_requirement_chemical_absorbents,
    "38_investigation_carbon_dioxide_requirement_bell_jar_deductions": build_38_investigation_carbon_dioxide_requirement_bell_jar_deductions,
    "39_investigation_chlorophyll_requirement_variegated_leaf_anatomy": build_39_investigation_chlorophyll_requirement_variegated_leaf_anatomy,
    "40_investigation_chlorophyll_requirement_deductions_and_mapping": build_40_investigation_chlorophyll_requirement_deductions_and_mapping,
    "41_investigation_oxygen_release_elodea_funnel_apparatus": build_41_investigation_oxygen_release_elodea_funnel_apparatus,
    "42_investigation_oxygen_release_glowing_splint_confirmatory_test": build_42_investigation_oxygen_release_glowing_splint_confirmatory_test,
    "43_investigation_rate_measurement_bubble_counting_method": build_43_investigation_rate_measurement_bubble_counting_method,
    "44_investigation_rate_measurement_audus_microburette_apparatus": build_44_investigation_rate_measurement_audus_microburette_apparatus,
    "45_investigation_distance_and_light_intensity_inverse_square_law": build_45_investigation_distance_and_light_intensity_inverse_square_law,
    "46_investigation_sodium_bicarbonate_concentration_gradient": build_46_investigation_sodium_bicarbonate_concentration_gradient,
    "47_investigation_water_bath_temperature_series_and_bubble_rate": build_47_investigation_water_bath_temperature_series_and_bubble_rate,
    "48_investigation_optical_wavelength_filters_and_action_spectrum": build_48_investigation_optical_wavelength_filters_and_action_spectrum,
    "49_experimental_design_controlled_variables_and_heat_shielding": build_49_experimental_design_controlled_variables_and_heat_shielding,
    "50_investigation_validity_reliability_and_data_tabulation": build_50_investigation_validity_reliability_and_data_tabulation,
}

SUBSKILLS: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "chloroplast_phases": "09_light_dependent_phase_exact_site_and_requirements",
    "limiting_factors": "21_limiting_factor_principle_blackman_law",
    "starch_test": "34_starch_test_warm_rinse_and_iodine_colour_interpretation",
    "destarching": "31_scientific_investigation_destarching_rationale",
    "leaf_transverse_section": "04_chloroplast_double_membrane_and_internal_compartmentalisation",
    "palisade_photosynthesis": "05_chloroplast_thylakoid_grana_ultrastructure_and_surface_area",
    "plant_leaf": "05_chloroplast_thylakoid_grana_ultrastructure_and_surface_area",
    "leaf_adaptations_photosynthesis": "05_chloroplast_thylakoid_grana_ultrastructure_and_surface_area",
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
    """Master generation entry point for Grade 11 Photosynthesis."""
    base_seed = seed if seed is not None else random.randint(1, 1_000_000_000)
    rng = random.Random(base_seed)
    questions: List[Dict[str, Any]] = []

    # Resolve legacy aliases
    target_subskill = LEGACY_ALIASES.get(subskill, subskill)

    for i in range(count):
        item_seed = base_seed + i * 37

        if target_subskill in BUILDERS:
            builder = BUILDERS[target_subskill]
        elif target_subskill == "mixed" or target_subskill not in BUILDERS:
            # Deterministic round-robin / selection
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
_AUTO1_STATIC_SUBSKILLS = set(['01_photosynthesis_word_equation_and_energy_conversion', '02_photosynthesis_balanced_chemical_equation_and_stoichiometry', '03_anabolic_nature_and_endergonic_glucose_synthesis', '04_chloroplast_double_membrane_and_internal_compartmentalisation', '05_chloroplast_thylakoid_grana_ultrastructure_and_surface_area', '06_chloroplast_liquid_stroma_matrix_and_enzymes', '07_chloroplast_pigments_chlorophyll_absorption_spectrum', '08_chloroplast_starch_granule_storage_and_osmoregulation', '09_light_dependent_phase_exact_site_and_requirements', '10_photolysis_of_water_and_oxygen_byproduct_release', '11_photophosphorylation_and_atp_synthesis', '12_nadph_formation_and_coenzyme_reduction', '13_light_independent_phase_exact_site_and_requirements', '14_calvin_cycle_carbon_dioxide_fixation_by_rubisco', '15_reduction_of_fixed_carbon_to_glucose', '16_regeneration_of_adp_and_nadp_recycling', '17_comparative_matrix_light_dependent_vs_light_independent_phases', '18_fate_of_synthesized_glucose_in_plant_metabolism', '19_ecological_role_primary_production_and_food_chains', '20_global_carbon_cycle_and_atmospheric_gas_balance', '21_limiting_factor_principle_blackman_law', '22_light_intensity_limiting_curve_and_saturation_plateau', '23_light_compensation_point_and_net_gas_exchange', '24_carbon_dioxide_concentration_limiting_curve', '26_combined_limiting_factors_bivariate_analysis', '28_greenhouse_supplementary_lighting_photoperiod', '30_hydroponic_and_greenhouse_yield_optimization_economics', '32_starch_test_boiling_water_step_membrane_disruption', '33_starch_test_ethanol_water_bath_chlorophyll_extraction', '34_starch_test_warm_rinse_and_iodine_colour_interpretation', '35_investigation_light_requirement_foil_screen_technique', '36_investigation_light_requirement_experimental_controls_and_variables', '37_investigation_carbon_dioxide_requirement_chemical_absorbents', '38_investigation_carbon_dioxide_requirement_bell_jar_deductions', '39_investigation_chlorophyll_requirement_variegated_leaf_anatomy', '40_investigation_chlorophyll_requirement_deductions_and_mapping', '41_investigation_oxygen_release_elodea_funnel_apparatus', '42_investigation_oxygen_release_glowing_splint_confirmatory_test', '45_investigation_distance_and_light_intensity_inverse_square_law', '46_investigation_sodium_bicarbonate_concentration_gradient', '47_investigation_water_bath_temperature_series_and_bubble_rate', '48_investigation_optical_wavelength_filters_and_action_spectrum', '49_experimental_design_controlled_variables_and_heat_shielding', '50_investigation_validity_reliability_and_data_tabulation'])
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

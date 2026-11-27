"""
Grade 12 Life Sciences: Reproductive Strategies in Vertebrates 50-Archetype Generator
Central Coordinator Module
Grounding: curriculum_docs_auto/LifeSciences_Gr12/Term 2/01. Reproductive strategies in vertebrates.md

Exposes 50 distinct semantic subskills:
- 01_reproductive_strategy_survival_value to 25_evolutionary_radiation_vertebrate_modes
- 26_amniotic_egg_evolutionary_breakthrough to 50_investigation_bird_nestling_growth_rates_and_care
Zero synthetic shims. Fully compliant with 6-pillar CAPS generator contract.
"""

import random
from typing import Dict, Any, List, Optional

# Import builders 01-25
from app.utils.life_sciences.ls12_reproductive_strategies_vertebrates_archetypes_01_25 import (
    archetype_01_reproductive_strategy_survival_value,
    archetype_02_gamete_energy_investment_tradeoffs,
    archetype_03_external_fertilisation_aquatic_adaptations,
    archetype_04_external_fertilisation_fecundity_compensation,
    archetype_05_internal_fertilisation_terrestrial_transition,
    archetype_06_internal_fertilisation_efficiency_gamete_numbers,
    archetype_07_ovipary_aquatic_eggs_jelly_coat,
    archetype_08_ovipary_terrestrial_shelled_eggs,
    archetype_09_ovipary_yolk_nutrition_mechanism,
    archetype_10_ovipary_temperature_regulation_incubation,
    archetype_11_ovipary_predation_vulnerability_and_clutch_size,
    archetype_12_ovipary_external_vs_internal_fertilisation_cases,
    archetype_13_monotremes_oviparous_mammalian_bridge,
    archetype_14_ovovivipary_definition_and_yolk_dependence,
    archetype_15_ovovivipary_internal_incubation_protection,
    archetype_16_ovovivipary_birth_of_live_young,
    archetype_17_ovovivipary_taxonomic_examples,
    archetype_18_ovovivipary_matrotrophy_absence_verification,
    archetype_19_ovovivipary_vs_ovipary_fecundity_and_energy,
    archetype_20_vivipary_definition_placental_connection,
    archetype_21_placental_microcirculation_and_exchange,
    archetype_22_vivipary_maximum_maternal_energetic_investment,
    archetype_23_vivipary_survival_rate_and_litter_size,
    archetype_24_comparative_reproduction_modes_matrix,
    archetype_25_evolutionary_radiation_vertebrate_modes,
)

# Import builders 26-50
from app.utils.life_sciences.ls12_reproductive_strategies_vertebrates_archetypes_26_50 import (
    archetype_26_amniotic_egg_evolutionary_breakthrough,
    archetype_27_amnion_and_amniotic_fluid_biomechanics,
    archetype_28_chorion_gaseous_exchange_architecture,
    archetype_29_allantois_nitrogenous_waste_and_respiration,
    archetype_30_yolk_sac_nutrient_transport_kinetics,
    archetype_31_albumen_water_reservoir_and_protein_buffer,
    archetype_32_porous_shell_calcium_and_gas_permeability,
    archetype_33_amniotic_membranes_fate_in_human_gestation,
    archetype_34_altricial_development_neonatal_morphology,
    archetype_35_precocial_development_neonatal_morphology,
    archetype_36_egg_yolk_quantity_correlation_with_development,
    archetype_37_altricial_species_ecological_nest_security,
    archetype_38_precocial_species_ground_predation_avoidance,
    archetype_39_altricial_energetic_allocation_pre_vs_postnatal,
    archetype_40_precocial_energetic_allocation_pre_vs_postnatal,
    archetype_41_altricial_vs_precocial_contrast_table,
    archetype_42_parental_care_definition_and_survival_curve,
    archetype_43_nest_building_and_microclimate_engineering,
    archetype_44_incubation_brooding_and_thermoregulation,
    archetype_45_predator_defence_and_territorial_vigilance,
    archetype_46_offspring_provisioning_and_lactation,
    archetype_47_teaching_and_survival_skill_transmission,
    archetype_48_fecundity_vs_parental_care_inverse_relationship,
    archetype_49_r_selected_vs_k_selected_reproductive_strategies,
    archetype_50_investigation_bird_nestling_growth_rates_and_care,
)

BUILDERS: Dict[str, Any] = {
    # 01-25
    "01_reproductive_strategy_survival_value": archetype_01_reproductive_strategy_survival_value,
    "02_gamete_energy_investment_tradeoffs": archetype_02_gamete_energy_investment_tradeoffs,
    "03_external_fertilisation_aquatic_adaptations": archetype_03_external_fertilisation_aquatic_adaptations,
    "04_external_fertilisation_fecundity_compensation": archetype_04_external_fertilisation_fecundity_compensation,
    "05_internal_fertilisation_terrestrial_transition": archetype_05_internal_fertilisation_terrestrial_transition,
    "06_internal_fertilisation_efficiency_gamete_numbers": archetype_06_internal_fertilisation_efficiency_gamete_numbers,
    "07_ovipary_aquatic_eggs_jelly_coat": archetype_07_ovipary_aquatic_eggs_jelly_coat,
    "08_ovipary_terrestrial_shelled_eggs": archetype_08_ovipary_terrestrial_shelled_eggs,
    "09_ovipary_yolk_nutrition_mechanism": archetype_09_ovipary_yolk_nutrition_mechanism,
    "10_ovipary_temperature_regulation_incubation": archetype_10_ovipary_temperature_regulation_incubation,
    "11_ovipary_predation_vulnerability_and_clutch_size": archetype_11_ovipary_predation_vulnerability_and_clutch_size,
    "12_ovipary_external_vs_internal_fertilisation_cases": archetype_12_ovipary_external_vs_internal_fertilisation_cases,
    "13_monotremes_oviparous_mammalian_bridge": archetype_13_monotremes_oviparous_mammalian_bridge,
    "14_ovovivipary_definition_and_yolk_dependence": archetype_14_ovovivipary_definition_and_yolk_dependence,
    "15_ovovivipary_internal_incubation_protection": archetype_15_ovovivipary_internal_incubation_protection,
    "16_ovovivipary_birth_of_live_young": archetype_16_ovovivipary_birth_of_live_young,
    "17_ovovivipary_taxonomic_examples": archetype_17_ovovivipary_taxonomic_examples,
    "18_ovovivipary_matrotrophy_absence_verification": archetype_18_ovovivipary_matrotrophy_absence_verification,
    "19_ovovivipary_vs_ovipary_fecundity_and_energy": archetype_19_ovovivipary_vs_ovipary_fecundity_and_energy,
    "20_vivipary_definition_placental_connection": archetype_20_vivipary_definition_placental_connection,
    "21_placental_microcirculation_and_exchange": archetype_21_placental_microcirculation_and_exchange,
    "22_vivipary_maximum_maternal_energetic_investment": archetype_22_vivipary_maximum_maternal_energetic_investment,
    "23_vivipary_survival_rate_and_litter_size": archetype_23_vivipary_survival_rate_and_litter_size,
    "24_comparative_reproduction_modes_matrix": archetype_24_comparative_reproduction_modes_matrix,
    "25_evolutionary_radiation_vertebrate_modes": archetype_25_evolutionary_radiation_vertebrate_modes,
    # 26-50
    "26_amniotic_egg_evolutionary_breakthrough": archetype_26_amniotic_egg_evolutionary_breakthrough,
    "27_amnion_and_amniotic_fluid_biomechanics": archetype_27_amnion_and_amniotic_fluid_biomechanics,
    "28_chorion_gaseous_exchange_architecture": archetype_28_chorion_gaseous_exchange_architecture,
    "29_allantois_nitrogenous_waste_and_respiration": archetype_29_allantois_nitrogenous_waste_and_respiration,
    "30_yolk_sac_nutrient_transport_kinetics": archetype_30_yolk_sac_nutrient_transport_kinetics,
    "31_albumen_water_reservoir_and_protein_buffer": archetype_31_albumen_water_reservoir_and_protein_buffer,
    "32_porous_shell_calcium_and_gas_permeability": archetype_32_porous_shell_calcium_and_gas_permeability,
    "33_amniotic_membranes_fate_in_human_gestation": archetype_33_amniotic_membranes_fate_in_human_gestation,
    "34_altricial_development_neonatal_morphology": archetype_34_altricial_development_neonatal_morphology,
    "35_precocial_development_neonatal_morphology": archetype_35_precocial_development_neonatal_morphology,
    "36_egg_yolk_quantity_correlation_with_development": archetype_36_egg_yolk_quantity_correlation_with_development,
    "37_altricial_species_ecological_nest_security": archetype_37_altricial_species_ecological_nest_security,
    "38_precocial_species_ground_predation_avoidance": archetype_38_precocial_species_ground_predation_avoidance,
    "39_altricial_energetic_allocation_pre_vs_postnatal": archetype_39_altricial_energetic_allocation_pre_vs_postnatal,
    "40_precocial_energetic_allocation_pre_vs_postnatal": archetype_40_precocial_energetic_allocation_pre_vs_postnatal,
    "41_altricial_vs_precocial_contrast_table": archetype_41_altricial_vs_precocial_contrast_table,
    "42_parental_care_definition_and_survival_curve": archetype_42_parental_care_definition_and_survival_curve,
    "43_nest_building_and_microclimate_engineering": archetype_43_nest_building_and_microclimate_engineering,
    "44_incubation_brooding_and_thermoregulation": archetype_44_incubation_brooding_and_thermoregulation,
    "45_predator_defence_and_territorial_vigilance": archetype_45_predator_defence_and_territorial_vigilance,
    "46_offspring_provisioning_and_lactation": archetype_46_offspring_provisioning_and_lactation,
    "47_teaching_and_survival_skill_transmission": archetype_47_teaching_and_survival_skill_transmission,
    "48_fecundity_vs_parental_care_inverse_relationship": archetype_48_fecundity_vs_parental_care_inverse_relationship,
    "49_r_selected_vs_k_selected_reproductive_strategies": archetype_49_r_selected_vs_k_selected_reproductive_strategies,
    "50_investigation_bird_nestling_growth_rates_and_care": archetype_50_investigation_bird_nestling_growth_rates_and_care,
}

SUBSKILLS: List[Dict[str, Any]] = [
    {"id": sid, "name": sid.replace("_", " ").title()}
    for sid in BUILDERS.keys()
]

LEGACY_ALIASES: Dict[str, str] = {
    f"subskill_{i}": sid for i, sid in enumerate(BUILDERS.keys(), start=1)
}


def get_subskills() -> List[Dict[str, Any]]:
    return SUBSKILLS


def generate(subskill_id: Optional[str] = None, seed: Optional[int] = None) -> Dict[str, Any]:
    """
    Central entry point for Grade 12 Life Sciences: Reproductive Strategies in Vertebrates.
    """
    if seed is None:
        seed = random.randint(1, 1000000)

    if subskill_id is None:
        rng = random.Random(seed)
        subskill_id = rng.choice(list(BUILDERS.keys()))
    elif subskill_id in LEGACY_ALIASES:
        subskill_id = LEGACY_ALIASES[subskill_id]

    if subskill_id not in BUILDERS:
        # Fallback to first archetype if unknown
        subskill_id = list(BUILDERS.keys())[0]

    builder = BUILDERS[subskill_id]
    result = builder(seed)
    result["seed"] = seed
    return result


def generate_variant(subskill_id: str, seed: int) -> Dict[str, Any]:
    return generate(subskill_id=subskill_id, seed=seed)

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

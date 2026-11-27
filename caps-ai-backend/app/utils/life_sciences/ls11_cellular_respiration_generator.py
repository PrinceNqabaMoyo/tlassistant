"""Grade 11 Life Sciences: Cellular Respiration Topic Generator.

Central router coordinating 50 distinct semantic subskills across:
- Respiration definition, ATP energetics, and chemical equations
- Mitochondrion ultrastructure (membranes, cristae, matrix, mtDNA)
- Glycolysis (cytosol, glucose splitting to pyruvate, net 2 ATP, NADH)
- Link reaction & Krebs cycle (matrix, acetyl-CoA, decarboxylation, NADH/FADH2)
- Oxidative phosphorylation (cristae, ETC cytochromes, chemiosmosis, ATP synthase, O2 terminal acceptor)
- Quantitative ATP accounting (36 to 38 ATP budget)
- Anaerobic respiration (lactic acid fermentation, muscle fatigue, oxygen debt, Cori cycle)
- Alcoholic fermentation (yeast, plants, brewing, winemaking, bread baking)
- Comparative matrix & evolutionary origins
- Scientific practical investigations (oxygen uptake respirometers, KOH/soda lime absorbent,
  manometer pressure kinetics, boiled/disinfected controls, limewater CO2 tests,
  vacuum flask heat release physics, anaerobic yeast with paraffin seal, rate calculations,
  temperature kinetics, and investigation validity/reliability)

Complies with 6-Pillar Generator Contract, Zero-Shim Rule, and Zero-Leak Diagram Policy.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences.ls11_cellular_respiration_archetypes_01_25 import (
    build_01_cellular_respiration_definition_and_catabolic_nature,
    build_02_atp_molecular_structure_and_adenosine_nucleotide,
    build_03_atp_adp_cycle_and_biological_energy_currency,
    build_04_aerobic_cellular_respiration_word_and_chemical_equation,
    build_05_mitochondrion_outer_and_inner_double_membrane,
    build_06_mitochondrion_cristae_surface_area_adaptation,
    build_07_mitochondrion_liquid_matrix_composition_and_mtdna,
    build_08_three_stages_overview_and_cellular_compartmentalisation,
    build_09_glycolysis_location_raw_materials_and_reactants,
    build_10_glycolysis_glucose_splitting_to_pyruvic_acid,
    build_11_glycolysis_net_atp_yield_and_nadh_reduction,
    build_12_transition_link_reaction_pyruvate_to_acetyl_coa,
    build_13_krebs_cycle_exact_location_and_starting_reactants,
    build_14_krebs_cycle_cyclical_decarboxylation_and_carbon_loss,
    build_15_krebs_cycle_reduction_of_coenzymes_nadh_and_fadh2,
    build_16_krebs_cycle_substrate_level_atp_synthesis,
    build_17_oxidative_phosphorylation_exact_location_and_machinery,
    build_18_electron_transport_chain_redox_flow_and_cytochromes,
    build_19_chemiosmotic_proton_gradient_pumping_across_inner_membrane,
    build_20_atp_synthase_stalked_particles_and_rotary_phosphorylation,
    build_21_oxygen_as_terminal_electron_acceptor_and_water_synthesis,
    build_22_quantitative_aerobic_atp_accounting_and_energy_balance,
    build_23_anaerobic_respiration_definition_and_oxygen_absence,
    build_24_lactic_acid_fermentation_in_human_skeletal_muscle,
    build_25_lactic_acid_fermentation_regeneration_of_nad_plus,
)
from app.utils.life_sciences.ls11_cellular_respiration_archetypes_26_50 import (
    build_26_muscle_fatigue_cramping_and_lactic_acid_accumulation,
    build_27_oxygen_debt_recovery_and_hepatic_gluconeogenesis,
    build_28_alcoholic_fermentation_in_yeast_and_plant_tissues,
    build_29_industrial_biotechnology_brewing_and_wine_making,
    build_30_industrial_biotechnology_baking_and_dough_rising,
    build_31_comparative_matrix_aerobic_vs_anaerobic_respiration,
    build_32_evolutionary_significance_of_anaerobic_to_aerobic_transition,
    build_33_scientific_investigation_oxygen_consumption_germinating_seeds,
    build_34_respirometer_carbon_dioxide_absorbent_function,
    build_35_respirometer_manometer_fluid_movement_and_pressure_drop,
    build_36_respirometer_experimental_controls_and_killed_seeds,
    build_37_investigation_carbon_dioxide_release_germinating_seeds,
    build_38_limewater_precipitation_reaction_and_calcium_carbonate,
    build_39_investigation_carbon_dioxide_dead_seeds_and_disinfection,
    build_40_investigation_heat_energy_release_vacuum_flasks,
    build_41_vacuum_flask_heat_loss_prevention_physics,
    build_42_investigation_heat_release_temperature_curve_interpretation,
    build_43_investigation_anaerobic_respiration_in_yeast_apparatus,
    build_44_liquid_paraffin_oil_seal_barrier_function,
    build_45_anaerobic_yeast_carbon_dioxide_evolution_and_limewater,
    build_46_anaerobic_yeast_ethanol_detection_and_smell,
    build_47_respirometer_rate_calculation_mm3_per_minute,
    build_48_temperature_effect_on_cellular_respiration_rate,
    build_49_experimental_design_controlling_microbial_contamination,
    build_50_investigation_validity_reliability_and_seed_mass_normalization,
)

BUILDERS: Dict[str, Callable[[int, str], Dict[str, Any]]] = {
    "01_cellular_respiration_definition_and_catabolic_nature": build_01_cellular_respiration_definition_and_catabolic_nature,
    "02_atp_molecular_structure_and_adenosine_nucleotide": build_02_atp_molecular_structure_and_adenosine_nucleotide,
    "03_atp_adp_cycle_and_biological_energy_currency": build_03_atp_adp_cycle_and_biological_energy_currency,
    "04_aerobic_cellular_respiration_word_and_chemical_equation": build_04_aerobic_cellular_respiration_word_and_chemical_equation,
    "05_mitochondrion_outer_and_inner_double_membrane": build_05_mitochondrion_outer_and_inner_double_membrane,
    "06_mitochondrion_cristae_surface_area_adaptation": build_06_mitochondrion_cristae_surface_area_adaptation,
    "07_mitochondrion_liquid_matrix_composition_and_mtdna": build_07_mitochondrion_liquid_matrix_composition_and_mtdna,
    "08_three_stages_overview_and_cellular_compartmentalisation": build_08_three_stages_overview_and_cellular_compartmentalisation,
    "09_glycolysis_location_raw_materials_and_reactants": build_09_glycolysis_location_raw_materials_and_reactants,
    "10_glycolysis_glucose_splitting_to_pyruvic_acid": build_10_glycolysis_glucose_splitting_to_pyruvic_acid,
    "11_glycolysis_net_atp_yield_and_nadh_reduction": build_11_glycolysis_net_atp_yield_and_nadh_reduction,
    "12_transition_link_reaction_pyruvate_to_acetyl_coa": build_12_transition_link_reaction_pyruvate_to_acetyl_coa,
    "13_krebs_cycle_exact_location_and_starting_reactants": build_13_krebs_cycle_exact_location_and_starting_reactants,
    "14_krebs_cycle_cyclical_decarboxylation_and_carbon_loss": build_14_krebs_cycle_cyclical_decarboxylation_and_carbon_loss,
    "15_krebs_cycle_reduction_of_coenzymes_nadh_and_fadh2": build_15_krebs_cycle_reduction_of_coenzymes_nadh_and_fadh2,
    "16_krebs_cycle_substrate_level_atp_synthesis": build_16_krebs_cycle_substrate_level_atp_synthesis,
    "17_oxidative_phosphorylation_exact_location_and_machinery": build_17_oxidative_phosphorylation_exact_location_and_machinery,
    "18_electron_transport_chain_redox_flow_and_cytochromes": build_18_electron_transport_chain_redox_flow_and_cytochromes,
    "19_chemiosmotic_proton_gradient_pumping_across_inner_membrane": build_19_chemiosmotic_proton_gradient_pumping_across_inner_membrane,
    "20_atp_synthase_stalked_particles_and_rotary_phosphorylation": build_20_atp_synthase_stalked_particles_and_rotary_phosphorylation,
    "21_oxygen_as_terminal_electron_acceptor_and_water_synthesis": build_21_oxygen_as_terminal_electron_acceptor_and_water_synthesis,
    "22_quantitative_aerobic_atp_accounting_and_energy_balance": build_22_quantitative_aerobic_atp_accounting_and_energy_balance,
    "23_anaerobic_respiration_definition_and_oxygen_absence": build_23_anaerobic_respiration_definition_and_oxygen_absence,
    "24_lactic_acid_fermentation_in_human_skeletal_muscle": build_24_lactic_acid_fermentation_in_human_skeletal_muscle,
    "25_lactic_acid_fermentation_regeneration_of_nad_plus": build_25_lactic_acid_fermentation_regeneration_of_nad_plus,
    "26_muscle_fatigue_cramping_and_lactic_acid_accumulation": build_26_muscle_fatigue_cramping_and_lactic_acid_accumulation,
    "27_oxygen_debt_recovery_and_hepatic_gluconeogenesis": build_27_oxygen_debt_recovery_and_hepatic_gluconeogenesis,
    "28_alcoholic_fermentation_in_yeast_and_plant_tissues": build_28_alcoholic_fermentation_in_yeast_and_plant_tissues,
    "29_industrial_biotechnology_brewing_and_wine_making": build_29_industrial_biotechnology_brewing_and_wine_making,
    "30_industrial_biotechnology_baking_and_dough_rising": build_30_industrial_biotechnology_baking_and_dough_rising,
    "31_comparative_matrix_aerobic_vs_anaerobic_respiration": build_31_comparative_matrix_aerobic_vs_anaerobic_respiration,
    "32_evolutionary_significance_of_anaerobic_to_aerobic_transition": build_32_evolutionary_significance_of_anaerobic_to_aerobic_transition,
    "33_scientific_investigation_oxygen_consumption_germinating_seeds": build_33_scientific_investigation_oxygen_consumption_germinating_seeds,
    "34_respirometer_carbon_dioxide_absorbent_function": build_34_respirometer_carbon_dioxide_absorbent_function,
    "35_respirometer_manometer_fluid_movement_and_pressure_drop": build_35_respirometer_manometer_fluid_movement_and_pressure_drop,
    "36_respirometer_experimental_controls_and_killed_seeds": build_36_respirometer_experimental_controls_and_killed_seeds,
    "37_investigation_carbon_dioxide_release_germinating_seeds": build_37_investigation_carbon_dioxide_release_germinating_seeds,
    "38_limewater_precipitation_reaction_and_calcium_carbonate": build_38_limewater_precipitation_reaction_and_calcium_carbonate,
    "39_investigation_carbon_dioxide_dead_seeds_and_disinfection": build_39_investigation_carbon_dioxide_dead_seeds_and_disinfection,
    "40_investigation_heat_energy_release_vacuum_flasks": build_40_investigation_heat_energy_release_vacuum_flasks,
    "41_vacuum_flask_heat_loss_prevention_physics": build_41_vacuum_flask_heat_loss_prevention_physics,
    "42_investigation_heat_release_temperature_curve_interpretation": build_42_investigation_heat_release_temperature_curve_interpretation,
    "43_investigation_anaerobic_respiration_in_yeast_apparatus": build_43_investigation_anaerobic_respiration_in_yeast_apparatus,
    "44_liquid_paraffin_oil_seal_barrier_function": build_44_liquid_paraffin_oil_seal_barrier_function,
    "45_anaerobic_yeast_carbon_dioxide_evolution_and_limewater": build_45_anaerobic_yeast_carbon_dioxide_evolution_and_limewater,
    "46_anaerobic_yeast_ethanol_detection_and_smell": build_46_anaerobic_yeast_ethanol_detection_and_smell,
    "47_respirometer_rate_calculation_mm3_per_minute": build_47_respirometer_rate_calculation_mm3_per_minute,
    "48_temperature_effect_on_cellular_respiration_rate": build_48_temperature_effect_on_cellular_respiration_rate,
    "49_experimental_design_controlling_microbial_contamination": build_49_experimental_design_controlling_microbial_contamination,
    "50_investigation_validity_reliability_and_seed_mass_normalization": build_50_investigation_validity_reliability_and_seed_mass_normalization,
}

SUBSKILLS: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "aerobic_stages": "08_three_stages_overview_and_cellular_compartmentalisation",
    "atp_yield": "22_quantitative_aerobic_atp_accounting_and_energy_balance",
    "anaerobic_fermentation": "28_alcoholic_fermentation_in_yeast_and_plant_tissues",
    "respirometer": "33_scientific_investigation_oxygen_consumption_germinating_seeds",
    "lactic_acid": "24_lactic_acid_fermentation_in_human_skeletal_muscle",
    "glycolysis": "09_glycolysis_location_raw_materials_and_reactants",
    "krebs_cycle": "13_krebs_cycle_exact_location_and_starting_reactants",
    "oxidative_phosphorylation": "17_oxidative_phosphorylation_exact_location_and_machinery",
    "mitochondrion": "05_mitochondrion_outer_and_inner_double_membrane",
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
    """Master generation entry point for Grade 11 Cellular Respiration."""
    base_seed = seed if seed is not None else random.randint(1, 1_000_000_000)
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
_AUTO1_STATIC_SUBSKILLS = set(['01_cellular_respiration_definition_and_catabolic_nature', '02_atp_molecular_structure_and_adenosine_nucleotide', '03_atp_adp_cycle_and_biological_energy_currency', '04_aerobic_cellular_respiration_word_and_chemical_equation', '05_mitochondrion_outer_and_inner_double_membrane', '06_mitochondrion_cristae_surface_area_adaptation', '07_mitochondrion_liquid_matrix_composition_and_mtdna', '08_three_stages_overview_and_cellular_compartmentalisation', '09_glycolysis_location_raw_materials_and_reactants', '10_glycolysis_glucose_splitting_to_pyruvic_acid', '11_glycolysis_net_atp_yield_and_nadh_reduction', '12_transition_link_reaction_pyruvate_to_acetyl_coa', '13_krebs_cycle_exact_location_and_starting_reactants', '14_krebs_cycle_cyclical_decarboxylation_and_carbon_loss', '15_krebs_cycle_reduction_of_coenzymes_nadh_and_fadh2', '16_krebs_cycle_substrate_level_atp_synthesis', '17_oxidative_phosphorylation_exact_location_and_machinery', '18_electron_transport_chain_redox_flow_and_cytochromes', '19_chemiosmotic_proton_gradient_pumping_across_inner_membrane', '20_atp_synthase_stalked_particles_and_rotary_phosphorylation', '21_oxygen_as_terminal_electron_acceptor_and_water_synthesis', '22_quantitative_aerobic_atp_accounting_and_energy_balance', '23_anaerobic_respiration_definition_and_oxygen_absence', '24_lactic_acid_fermentation_in_human_skeletal_muscle', '25_lactic_acid_fermentation_regeneration_of_nad_plus', '31_comparative_matrix_aerobic_vs_anaerobic_respiration', '32_evolutionary_significance_of_anaerobic_to_aerobic_transition', '36_respirometer_experimental_controls_and_killed_seeds', '38_limewater_precipitation_reaction_and_calcium_carbonate', '39_investigation_carbon_dioxide_dead_seeds_and_disinfection', '41_vacuum_flask_heat_loss_prevention_physics', '43_investigation_anaerobic_respiration_in_yeast_apparatus', '44_liquid_paraffin_oil_seal_barrier_function', '46_anaerobic_yeast_ethanol_detection_and_smell', '49_experimental_design_controlling_microbial_contamination', '50_investigation_validity_reliability_and_seed_mass_normalization'])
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

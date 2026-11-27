"""Life Sciences Grade 10 Term 1: The Chemistry of Life Dedicated 50-Archetype Generator.

Fully grounded in:
- curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. The chemistry of life.md
- South African National Curriculum Statement Standards for Grade 10 Life Sciences (Term 1)

Implements the 6-pillar contract with 50 distinct semantic archetypes (01 to 50):
01_water_molecular_polarity_hydrogen_bonding
02_water_thermal_properties_temperature_regulation
03_water_as_universal_solvent_and_reaction_medium
04_water_form_support_turgor_hydrostatic_skeleton
05_water_transport_and_lubrication_roles
06_minerals_macronutrients_vs_micronutrients
07_plant_minerals_nitrogen_phosphorus_potassium
08_plant_mineral_deficiencies_chlorosis_stunting
09_human_minerals_calcium_phosphorus_skeletal
10_human_mineral_deficiencies_anaemia_goitre_rickets
11_agricultural_fertilisers_npk_ratio_calculations
12_eutrophication_environmental_cascade_cycle
13_indigenous_knowledge_natural_fertilisers
14_organic_vs_inorganic_carbon_backbone_definition
15_carbohydrates_general_formula_and_elements
16_monosaccharides_glucose_fructose_galactose
17_monosaccharide_ring_structures_hexose
18_disaccharides_condensation_and_hydrolysis
19_disaccharides_maltose_sucrose_lactose
20_polysaccharides_starch_structure_and_storage
21_polysaccharides_glycogen_animal_storage
22_polysaccharides_cellulose_structural_wall
23_carbohydrates_structural_comparison_matrix
24_food_test_starch_iodine_investigation
25_food_test_reducing_sugars_benedicts_assay
26_food_test_non_reducing_sugars_acid_hydrolysis
27_lipids_elemental_makeup_and_triglyceride_structure
28_lipids_saturated_vs_unsaturated_fatty_acids
29_lipids_cholesterol_atherosclerosis_cardiovascular
30_lipids_biological_functions_insulation_protection
31_food_test_lipids_ethanol_emulsion_grease_spot
32_proteins_amino_acid_monomer_structure
33_proteins_peptide_bond_condensation_synthesis
34_proteins_four_levels_of_structural_folding
35_proteins_denaturation_causes_and_consequences
36_proteins_functional_diversity_structural_enzymes_hormones
37_food_test_proteins_biuret_test_investigation
38_enzymes_biological_catalysts_activation_energy
39_enzymes_lock_and_key_catalytic_mechanism
40_enzymes_temperature_velocity_and_optimum_curve
41_enzymes_ph_sensitivity_and_stomach_vs_intestine
42_enzymes_substrate_concentration_saturation_vmax
43_enzymes_everyday_applications_biotech
44_nucleic_acids_nucleotide_monomer_overview
45_vitamins_fat_soluble_adk_metabolic_roles
46_vitamins_water_soluble_bc_deficiency_scurvy
47_recommended_dietary_allowance_rda_and_balanced_diet
48_comprehensive_biochemical_nutritional_label_analysis
49_capstone_biochemical_synthesis_rider
50_diagnostic_misconception_autopsy_chemistry_of_life
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences.ls10_chemistry_of_life_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.life_sciences.ls10_chemistry_of_life_archetypes_26_50 import (
    BUILDERS_26_50,
)

# Merge all 50 distinct subskill builders
BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

ORDERED_SUBSKILLS: List[str] = [
    "01_water_molecular_polarity_hydrogen_bonding",
    "02_water_thermal_properties_temperature_regulation",
    "03_water_as_universal_solvent_and_reaction_medium",
    "04_water_form_support_turgor_hydrostatic_skeleton",
    "05_water_transport_and_lubrication_roles",
    "06_minerals_macronutrients_vs_micronutrients",
    "07_plant_minerals_nitrogen_phosphorus_potassium",
    "08_plant_mineral_deficiencies_chlorosis_stunting",
    "09_human_minerals_calcium_phosphorus_skeletal",
    "10_human_mineral_deficiencies_anaemia_goitre_rickets",
    "11_agricultural_fertilisers_npk_ratio_calculations",
    "12_eutrophication_environmental_cascade_cycle",
    "13_indigenous_knowledge_natural_fertilisers",
    "14_organic_vs_inorganic_carbon_backbone_definition",
    "15_carbohydrates_general_formula_and_elements",
    "16_monosaccharides_glucose_fructose_galactose",
    "17_monosaccharide_ring_structures_hexose",
    "18_disaccharides_condensation_and_hydrolysis",
    "19_disaccharides_maltose_sucrose_lactose",
    "20_polysaccharides_starch_structure_and_storage",
    "21_polysaccharides_glycogen_animal_storage",
    "22_polysaccharides_cellulose_structural_wall",
    "23_carbohydrates_structural_comparison_matrix",
    "24_food_test_starch_iodine_investigation",
    "25_food_test_reducing_sugars_benedicts_assay",
    "26_food_test_non_reducing_sugars_acid_hydrolysis",
    "27_lipids_elemental_makeup_and_triglyceride_structure",
    "28_lipids_saturated_vs_unsaturated_fatty_acids",
    "29_lipids_cholesterol_atherosclerosis_cardiovascular",
    "30_lipids_biological_functions_insulation_protection",
    "31_food_test_lipids_ethanol_emulsion_grease_spot",
    "32_proteins_amino_acid_monomer_structure",
    "33_proteins_peptide_bond_condensation_synthesis",
    "34_proteins_four_levels_of_structural_folding",
    "35_proteins_denaturation_causes_and_consequences",
    "36_proteins_functional_diversity_structural_enzymes_hormones",
    "37_food_test_proteins_biuret_test_investigation",
    "38_enzymes_biological_catalysts_activation_energy",
    "39_enzymes_lock_and_key_catalytic_mechanism",
    "40_enzymes_temperature_velocity_and_optimum_curve",
    "41_enzymes_ph_sensitivity_and_stomach_vs_intestine",
    "42_enzymes_substrate_concentration_saturation_vmax",
    "43_enzymes_everyday_applications_biotech",
    "44_nucleic_acids_nucleotide_monomer_overview",
    "45_vitamins_fat_soluble_adk_metabolic_roles",
    "46_vitamins_water_soluble_bc_deficiency_scurvy",
    "47_recommended_dietary_allowance_rda_and_balanced_diet",
    "48_comprehensive_biochemical_nutritional_label_analysis",
    "49_capstone_biochemical_synthesis_rider",
    "50_diagnostic_misconception_autopsy_chemistry_of_life",
]

SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)
ARCHETYPES: List[str] = list(ORDERED_SUBSKILLS)
AVAILABLE_SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {
    "water": "01_water_molecular_polarity_hydrogen_bonding",
    "water_properties": "02_water_thermal_properties_temperature_regulation",
    "minerals": "06_minerals_macronutrients_vs_micronutrients",
    "mineral_deficiency": "08_plant_mineral_deficiencies_chlorosis_stunting",
    "fertilisers": "11_agricultural_fertilisers_npk_ratio_calculations",
    "eutrophication": "12_eutrophication_environmental_cascade_cycle",
    "carbohydrates": "15_carbohydrates_general_formula_and_elements",
    "monosaccharides": "16_monosaccharides_glucose_fructose_galactose",
    "disaccharides": "18_disaccharides_condensation_and_hydrolysis",
    "polysaccharides": "20_polysaccharides_starch_structure_and_storage",
    "lipids": "27_lipids_elemental_makeup_and_triglyceride_structure",
    "fats": "28_lipids_saturated_vs_unsaturated_fatty_acids",
    "proteins": "32_proteins_amino_acid_monomer_structure",
    "enzymes": "38_enzymes_biological_catalysts_activation_energy",
    "lock_and_key": "39_enzymes_lock_and_key_catalytic_mechanism",
    "nucleic_acids": "44_nucleic_acids_nucleotide_monomer_overview",
    "vitamins": "45_vitamins_fat_soluble_adk_metabolic_roles",
    "food_tests": "24_food_test_starch_iodine_investigation",
    "starch_test": "24_food_test_starch_iodine_investigation",
    "benedicts_test": "25_food_test_reducing_sugars_benedicts_assay",
    "biuret_test": "37_food_test_proteins_biuret_test_investigation",
    "ethanol_emulsion": "31_food_test_lipids_ethanol_emulsion_grease_spot",
}


def get_subskills() -> List[str]:
    """Return the complete list of 50 distinct semantic subskills."""
    return list(ORDERED_SUBSKILLS)


def generate_question(
    subskill: str,
    seed: int,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generate a single deterministic question for a given subskill and seed."""
    resolved = LEGACY_ALIASES.get(subskill, subskill)
    builder = BUILDERS.get(resolved)
    if not builder:
        rng = random.Random(seed)
        resolved = rng.choice(ORDERED_SUBSKILLS)
        builder = BUILDERS[resolved]
    return builder(seed)


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Universal 6-pillar entry point for The Chemistry of Life."""
    rng = random.Random(seed)
    actual_seed = seed if seed is not None else rng.randint(1, 1_000_000_000)

    if subskill == "mixed" or not subskill:
        chosen_subskill = rng.choice(ORDERED_SUBSKILLS)
    else:
        chosen_subskill = LEGACY_ALIASES.get(subskill, subskill)
        if chosen_subskill not in BUILDERS:
            chosen_subskill = rng.choice(ORDERED_SUBSKILLS)

    question = generate_question(chosen_subskill, actual_seed, **kwargs)
    question["difficulty"] = difficulty
    question["mode"] = mode
    return question

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_water_molecular_polarity_hydrogen_bonding', '03_water_as_universal_solvent_and_reaction_medium', '05_water_transport_and_lubrication_roles', '06_minerals_macronutrients_vs_micronutrients', '09_human_minerals_calcium_phosphorus_skeletal', '12_eutrophication_environmental_cascade_cycle', '14_organic_vs_inorganic_carbon_backbone_definition', '15_carbohydrates_general_formula_and_elements', '16_monosaccharides_glucose_fructose_galactose', '20_polysaccharides_starch_structure_and_storage', '21_polysaccharides_glycogen_animal_storage', '22_polysaccharides_cellulose_structural_wall', '26_food_test_non_reducing_sugars_acid_hydrolysis', '27_lipids_elemental_makeup_and_triglyceride_structure', '29_lipids_cholesterol_atherosclerosis_cardiovascular', '33_proteins_peptide_bond_condensation_synthesis', '38_enzymes_biological_catalysts_activation_energy', '39_enzymes_lock_and_key_catalytic_mechanism', '41_enzymes_ph_sensitivity_and_stomach_vs_intestine', '42_enzymes_substrate_concentration_saturation_vmax', '44_nucleic_acids_nucleotide_monomer_overview', '46_vitamins_water_soluble_bc_deficiency_scurvy', '47_recommended_dietary_allowance_rda_and_balanced_diet', '49_capstone_biochemical_synthesis_rider'])
_AUTO1_DOMAIN = 'Life Sciences'
_AUTO1_ENTROPY_WIRED = True

def _auto1_wrap_gen(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None:
            for _a in args:
                if isinstance(_a, int) and not isinstance(_a, bool):
                    _seed = _a
                    break
        _eff_seed = _seed if _seed is not None else 101
        _res = _orig_fn(*args, **kwargs)
        def _maybe_ctx(_q, _idx=0):
            if not isinstance(_q, dict):
                return
            _sub = str(_q.get('subskill') or _q.get('subskill_id') or _q.get('archetype') or '')
            if not _sub or _sub in _AUTO1_STATIC_SUBSKILLS:
                _auto1_apply_sa_ctx(_q, _eff_seed + _idx, _AUTO1_DOMAIN)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _idx, _q in enumerate(_res['questions']):
                    _maybe_ctx(_q, _idx)
            else:
                _maybe_ctx(_res, 0)
        elif isinstance(_res, list):
            for _idx, _q in enumerate(_res):
                _maybe_ctx(_q, _idx)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = _orig_fn
    return _wrapped
generate = _auto1_wrap_gen(generate)
generate_question = _auto1_wrap_gen(generate_question)

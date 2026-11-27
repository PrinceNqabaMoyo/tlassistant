"""Life Sciences Grade 10 Term 1: Introduction to Life Sciences Dedicated 50-Archetype Generator.

Fully grounded in:
- curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. Introduction to life sciences.md
- South African National Curriculum Statement Standards for Grade 10 Life Sciences (Term 1)

Implements the 6-pillar contract with 50 distinct semantic archetypes (01 to 50):
01_branches_and_biological_organisation
02_scientific_hypothesis_formulation
03_independent_dependent_variables
04_controlled_fixed_variables
05_control_group_vs_experimental_group
06_investigation_validity_criteria
07_investigation_reliability_criteria
08_qualitative_vs_quantitative_data
09_scientific_aim_and_investigative_question
10_sa_to_volume_ratio_cube_scaling
11_cell_size_scaling_diffusion_limits
12_cell_shape_adaptations_maximizing_sa
13_light_microscope_components_functions
14_total_magnification_calculation
15_actual_size_magnification_formula
16_microscopy_unit_conversions
17_scale_bar_magnification_and_size
18_biological_drawing_rules
19_light_vs_electron_microscopy
20_wet_mount_slide_preparation
21_resolving_power_vs_magnification
22_2d_laboratory_apparatus_diagrams
23_apparatus_precision_and_selection
24_microscopic_field_of_view_cell_count
25_diagnostic_misconception_experimental_design
26_scientific_data_tables
27_line_graph_construction_rules
28_line_graph_reading_and_trends
29_bar_graph_discrete_data
30_histogram_grouped_continuous_data
31_pie_chart_proportional_data
32_comparative_double_line_graphs
33_percentage_increase_calculation
34_percentage_decrease_calculation
35_rate_of_biological_process
36_interpolation_and_extrapolation
37_outliers_and_anomalous_data
38_formulating_valid_conclusions
39_personal_protective_equipment_ppe
40_ghs_hazard_pictograms
41_bunsen_burner_safety_and_flames
42_heating_flammable_liquids_water_bath
43_biological_specimen_handling_and_disposal
44_chemical_spills_and_emergency_response
45_ethical_principles_human_research
46_ethical_principles_animal_research
47_indigenous_knowledge_systems_biology
48_deductive_experimental_audit_rider
49_statistical_measures_biology_data
50_diagnostic_misconception_intro_autopsy
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences.ls10_intro_life_sciences_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.life_sciences.ls10_intro_life_sciences_archetypes_26_50 import (
    BUILDERS_26_50,
)

BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

ORDERED_SUBSKILLS: List[str] = [
    "01_branches_and_biological_organisation",
    "02_scientific_hypothesis_formulation",
    "03_independent_dependent_variables",
    "04_controlled_fixed_variables",
    "05_control_group_vs_experimental_group",
    "06_investigation_validity_criteria",
    "07_investigation_reliability_criteria",
    "08_qualitative_vs_quantitative_data",
    "09_scientific_aim_and_investigative_question",
    "10_sa_to_volume_ratio_cube_scaling",
    "11_cell_size_scaling_diffusion_limits",
    "12_cell_shape_adaptations_maximizing_sa",
    "13_light_microscope_components_functions",
    "14_total_magnification_calculation",
    "15_actual_size_magnification_formula",
    "16_microscopy_unit_conversions",
    "17_scale_bar_magnification_and_size",
    "18_biological_drawing_rules",
    "19_light_vs_electron_microscopy",
    "20_wet_mount_slide_preparation",
    "21_resolving_power_vs_magnification",
    "22_2d_laboratory_apparatus_diagrams",
    "23_apparatus_precision_and_selection",
    "24_microscopic_field_of_view_cell_count",
    "25_diagnostic_misconception_experimental_design",
    "26_scientific_data_tables",
    "27_line_graph_construction_rules",
    "28_line_graph_reading_and_trends",
    "29_bar_graph_discrete_data",
    "30_histogram_grouped_continuous_data",
    "31_pie_chart_proportional_data",
    "32_comparative_double_line_graphs",
    "33_percentage_increase_calculation",
    "34_percentage_decrease_calculation",
    "35_rate_of_biological_process",
    "36_interpolation_and_extrapolation",
    "37_outliers_and_anomalous_data",
    "38_formulating_valid_conclusions",
    "39_personal_protective_equipment_ppe",
    "40_ghs_hazard_pictograms",
    "41_bunsen_burner_safety_and_flames",
    "42_heating_flammable_liquids_water_bath",
    "43_biological_specimen_handling_and_disposal",
    "44_chemical_spills_and_emergency_response",
    "45_ethical_principles_human_research",
    "46_ethical_principles_animal_research",
    "47_indigenous_knowledge_systems_biology",
    "48_deductive_experimental_audit_rider",
    "49_statistical_measures_biology_data",
    "50_diagnostic_misconception_intro_autopsy",
]

SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)
AVAILABLE_SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {
    "scientific_method": "02_scientific_hypothesis_formulation",
    "variables": "03_independent_dependent_variables",
    "microscopy": "13_light_microscope_components_functions",
    "surface_area_volume": "10_sa_to_volume_ratio_cube_scaling",
    "graphs": "27_line_graph_construction_rules",
    "data_tables": "26_scientific_data_tables",
    "safety": "39_personal_protective_equipment_ppe",
    "ethics": "45_ethical_principles_human_research",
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
    # Prefix match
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
_AUTO1_STATIC_SUBSKILLS = set(['18_biological_drawing_rules', '21_resolving_power_vs_magnification', '26_scientific_data_tables', '29_bar_graph_discrete_data', '30_histogram_grouped_continuous_data', '31_pie_chart_proportional_data', '32_comparative_double_line_graphs', '36_interpolation_and_extrapolation', '40_ghs_hazard_pictograms', '42_heating_flammable_liquids_water_bath', '48_deductive_experimental_audit_rider'])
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

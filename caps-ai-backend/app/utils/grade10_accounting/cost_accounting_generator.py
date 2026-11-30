"""Grade 10 Accounting: Cost Accounting (Introductory Manufacturing Concepts) Generator.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 3/01. Cost accounting.md
(Via Afrika Grade 10 Accounting, Term 3 Topic 2).

Enforces >=50 distinct semantic subskills:
  - 01–25: Authored in cost_accounting_archetypes_01_25.py
  - 26–50: Authored in cost_accounting_archetypes_26_50.py

Pillars covered:
  1. Cost Accounting Fundamentals & Enterprise Types (01–10)
  2. Cost Behaviour: Fixed vs Variable Costs (11–20)
  3. Prime Costs & Factory Overhead Schedules (21–30)
  4. Cost of Sales, Mark-up & Profitability in Manufacturing (31–40)
  5. Cost Control, Variance Analysis & Ethical Governance (41–50)
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade10_accounting import (
    cost_accounting_archetypes_01_25 as a01_25,
    cost_accounting_archetypes_26_50 as a26_50,
)

ARCHETYPES: Dict[str, Callable[[int], Dict[str, Any]]] = {
    # 01–25
    "01_types_of_enterprises_trading_service_manufacturing": a01_25.archetype_01_types_of_enterprises_trading_service_manufacturing,
    "02_concept_of_cost_monetary_sacrifice": a01_25.archetype_02_concept_of_cost_monetary_sacrifice,
    "03_direct_vs_indirect_cost_traceability": a01_25.archetype_03_direct_vs_indirect_cost_traceability,
    "04_direct_material_definition_and_examples": a01_25.archetype_04_direct_material_definition_and_examples,
    "05_indirect_material_consumables_definition_examples": a01_25.archetype_05_indirect_material_consumables_definition_examples,
    "06_direct_labour_artisans_wages_definition_examples": a01_25.archetype_06_direct_labour_artisans_wages_definition_examples,
    "07_indirect_labour_supervisors_cleaners_definition_examples": a01_25.archetype_07_indirect_labour_supervisors_cleaners_definition_examples,
    "08_factory_overheads_definition_and_components": a01_25.archetype_08_factory_overheads_definition_and_components,
    "09_non_manufacturing_period_costs_admin_selling_distribution": a01_25.archetype_09_non_manufacturing_period_costs_admin_selling_distribution,
    "10_product_costs_inventoriable_vs_period_costs_distinction": a01_25.archetype_10_product_costs_inventoriable_vs_period_costs_distinction,
    "11_fixed_costs_definition_and_total_behaviour": a01_25.archetype_11_fixed_costs_definition_and_total_behaviour,
    "12_fixed_cost_per_unit_dilution_economies_of_scale": a01_25.archetype_12_fixed_cost_per_unit_dilution_economies_of_scale,
    "13_variable_costs_definition_and_total_behaviour": a01_25.archetype_13_variable_costs_definition_and_total_behaviour,
    "14_variable_cost_per_unit_constant_nature": a01_25.archetype_14_variable_cost_per_unit_constant_nature,
    "15_semi_variable_mixed_costs_separation": a01_25.archetype_15_semi_variable_mixed_costs_separation,
    "16_cost_classification_schedule_fixed_vs_variable_drill": a01_25.archetype_16_cost_classification_schedule_fixed_vs_variable_drill,
    "17_total_cost_formula_fixed_plus_variable": a01_25.archetype_17_total_cost_formula_fixed_plus_variable,
    "18_cost_equation_fixed_plus_variable_per_unit_times_units": a01_25.archetype_18_cost_equation_fixed_plus_variable_per_unit_times_units,
    "19_step_fixed_costs_capacity_bands_and_shifts": a01_25.archetype_19_step_fixed_costs_capacity_bands_and_shifts,
    "20_relevant_range_concept_in_manufacturing": a01_25.archetype_20_relevant_range_concept_in_manufacturing,
    "21_prime_cost_primary_cost_formula_material_plus_labour": a01_25.archetype_21_prime_cost_primary_cost_formula_material_plus_labour,
    "22_direct_material_cost_purchase_carriage_customs_discounts": a01_25.archetype_22_direct_material_cost_purchase_carriage_customs_discounts,
    "23_direct_material_usage_quantity_and_rate_calculation": a01_25.archetype_23_direct_material_usage_quantity_and_rate_calculation,
    "24_direct_labour_cost_normal_hours_plus_overtime_premium": a01_25.archetype_24_direct_labour_cost_normal_hours_plus_overtime_premium,
    "25_employer_contributions_on_factory_direct_wages": a01_25.archetype_25_employer_contributions_on_factory_direct_wages,

    # 26–50
    "26_factory_overheads_schedule_compilation": a26_50.archetype_26_factory_overheads_schedule_compilation,
    "27_apportionment_of_shared_costs_floor_area_m2_basis": a26_50.archetype_27_apportionment_of_shared_costs_floor_area_m2_basis,
    "28_total_cost_of_production_prime_cost_plus_overheads": a26_50.archetype_28_total_cost_of_production_prime_cost_plus_overheads,
    "29_unit_cost_of_production_calculation": a26_50.archetype_29_unit_cost_of_production_calculation,
    "30_reconciling_unit_cost_differences_volume_changes": a26_50.archetype_30_reconciling_unit_cost_differences_volume_changes,
    "31_cost_of_sales_in_manufacturing_units_sold_times_unit_cost": a26_50.archetype_31_cost_of_sales_in_manufacturing_units_sold_times_unit_cost,
    "32_finished_goods_inventory_valuation_at_unit_cost": a26_50.archetype_32_finished_goods_inventory_valuation_at_unit_cost,
    "33_work_in_process_wip_concept_and_stages_of_completion": a26_50.archetype_33_work_in_process_wip_concept_and_stages_of_completion,
    "34_impact_of_wip_opening_plus_costs_minus_closing": a26_50.archetype_34_impact_of_wip_opening_plus_costs_minus_closing,
    "35_setting_selling_price_with_markup_on_production_cost": a26_50.archetype_35_setting_selling_price_with_markup_on_production_cost,
    "36_gross_profit_calculation_sales_minus_cost_of_sales": a26_50.archetype_36_gross_profit_calculation_sales_minus_cost_of_sales,
    "37_net_profit_calculation_gross_profit_minus_period_costs": a26_50.archetype_37_net_profit_calculation_gross_profit_minus_period_costs,
    "38_contribution_margin_per_unit_sp_minus_vc": a26_50.archetype_38_contribution_margin_per_unit_sp_minus_vc,
    "39_total_contribution_margin_revenue_minus_variable_costs": a26_50.archetype_39_total_contribution_margin_revenue_minus_variable_costs,
    "40_break_even_point_conceptual_zero_profit_threshold": a26_50.archetype_40_break_even_point_conceptual_zero_profit_threshold,
    "41_material_usage_variance_actual_vs_standard_recipe": a26_50.archetype_41_material_usage_variance_actual_vs_standard_recipe,
    "42_material_price_variance_actual_vs_standard_price": a26_50.archetype_42_material_price_variance_actual_vs_standard_price,
    "43_labour_efficiency_variance_standard_hours_vs_timesheets": a26_50.archetype_43_labour_efficiency_variance_standard_hours_vs_timesheets,
    "44_overtime_costs_control_scheduling_vs_production_rush": a26_50.archetype_44_overtime_costs_control_scheduling_vs_production_rush,
    "45_scrap_wastage_and_spoilage_control_in_fabrication": a26_50.archetype_45_scrap_wastage_and_spoilage_control_in_fabrication,
    "46_quality_control_inspections_avoiding_customer_returns": a26_50.archetype_46_quality_control_inspections_avoiding_customer_returns,
    "47_ethical_sourcing_of_raw_materials_fair_trade_sustainability": a26_50.archetype_47_ethical_sourcing_of_raw_materials_fair_trade_sustainability,
    "48_workplace_safety_ohsa_in_factory_environments": a26_50.archetype_48_workplace_safety_ohsa_in_factory_environments,
    "49_internal_controls_over_raw_materials_storeroom_requisitions": a26_50.archetype_49_internal_controls_over_raw_materials_storeroom_requisitions,
    "50_comprehensive_cost_accounting_master_case": a26_50.archetype_50_comprehensive_cost_accounting_master_case,
}

ARCHETYPE_KEYS: List[str] = list(ARCHETYPES.keys())
SUBSKILLS: List[str] = ARCHETYPE_KEYS
VALID_SUBSKILLS: List[str] = ARCHETYPE_KEYS
AVAILABLE_SUBSKILLS: List[str] = ARCHETYPE_KEYS
BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = ARCHETYPES


def _normalize_payload(raw: Dict[str, Any], seed: int, subskill_id: str) -> Dict[str, Any]:
    """Ensures consistent, schema-compliant keys across all consumers."""
    payload = dict(raw)
    p_text = payload.get("question_text") or payload.get("prompt") or ""
    c_ans = payload.get("correct_answer") or payload.get("expected_answer") or payload.get("sample_answer") or ""

    if not payload.get("worked_solution"):
        rubric_items = [
            f"• {item.get('criterion')} ({item.get('marks')} mark)"
            for item in payload.get("marking_schema", [])
            if isinstance(item, dict) and "criterion" in item
        ]
        rubric_str = "\n".join(rubric_items) if rubric_items else "• Correct manufacturing cost calculation and ledger schedule presentation."
        payload["worked_solution"] = (
            f"### Memorandum & Worked Solution\n\n"
            f"**Correct Solution:**\n{c_ans}\n\n"
            f"**Marking Criteria:**\n{rubric_str}\n\n"
            f"**Cost Accounting Dimension:**\n{subskill_id.replace('_', ' ').title()}"
        )

    payload["id"] = payload.get("id") or f"acct10_cost_{subskill_id}_{seed}"
    payload["subskill_id"] = subskill_id
    payload["subskill"] = subskill_id
    payload["prompt"] = p_text
    payload["question_text"] = p_text
    payload["sample_answer"] = c_ans
    payload["expected_answer"] = c_ans
    payload["explanation"] = payload.get("explanation") or payload["worked_solution"]
    payload["difficulty"] = payload.get("difficulty") or "medium"
    payload["modality"] = "accounting"
    payload["solution_type"] = payload.get("solution_type") or "multiple_choice"
    payload["seed"] = seed
    return payload


def generate_single_archetype(
    target_subskill: str,
    seed: int,
) -> Dict[str, Any]:
    """Executes a single designated archetype builder with full normalization."""
    builder = ARCHETYPES.get(target_subskill)
    if not builder:
        builder = ARCHETYPES[ARCHETYPE_KEYS[seed % len(ARCHETYPE_KEYS)]]
        target_subskill = ARCHETYPE_KEYS[seed % len(ARCHETYPE_KEYS)]
    raw = builder(seed)
    return _normalize_payload(raw, seed, target_subskill)


def generate_questions(
    *,
    subskill: Optional[str] = None,
    subskill_id: Optional[str] = None,
    difficulty: str = "medium",
    question_type: Optional[str] = None,
    count: int = 1,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Master entry point for Grade 10 Cost Accounting questions (50-Archetype Engine)."""
    base_seed = seed if seed is not None else random.randint(1000, 99999)
    n = max(1, min(int(count), 50))

    target = subskill or subskill_id or kwargs.get("archetype")
    if target in ("mixed", "all", "concepts", "cost", "cost_accounting", "", None):
        target = None

    results: List[Dict[str, Any]] = []
    for i in range(n):
        s_seed = base_seed + (i * 1007)
        if target and target in ARCHETYPES:
            active_sub = target
        else:
            active_sub = ARCHETYPE_KEYS[(base_seed + i) % len(ARCHETYPE_KEYS)]
        q = generate_single_archetype(active_sub, s_seed)
        results.append(q)

    return results


def generate(
    subskill: Optional[str] = None,
    subskill_id: Optional[str] = None,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Single question generation entry point."""
    actual_seed = seed if seed is not None else random.randint(1000, 99999)
    target = subskill or subskill_id or kwargs.get("archetype")
    if not target or target not in ARCHETYPES:
        target = ARCHETYPE_KEYS[actual_seed % len(ARCHETYPE_KEYS)]
    return generate_single_archetype(target, actual_seed)


def generate_variant(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Compatibility wrapper returning a single variant payload."""
    return generate(subskill=subskill, seed=seed, **kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of 50 subskill IDs."""
    return list(ARCHETYPE_KEYS)


def get_topic_archetypes() -> Dict[str, Any]:
    """Returns archetype inventory for registry discovery."""
    return {
        "topic": "Cost accounting",
        "grade": "10",
        "subject": "Accounting",
        "archetypes": list(ARCHETYPE_KEYS),
        "count": len(ARCHETYPE_KEYS),
    }

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=10, topic_family='cost_accounting')

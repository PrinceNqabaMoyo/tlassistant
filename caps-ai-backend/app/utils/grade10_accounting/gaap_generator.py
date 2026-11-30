"""Grade 10 Accounting: GAAP and Accounting Principles Generator.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 1/01. Accounting principles.md
(Via Afrika Grade 10 Accounting, Topic 3, Pages 24-29).

Enforces >=50 distinct semantic subskills:
  - 01–25: Authored in gaap_archetypes_01_25.py
  - 26–50: Authored in gaap_archetypes_26_50.py

Pillars covered:
  1. Accounting Policy and GAAP Framework (01–08)
  2. Historical Cost Principle (09–16)
  3. Prudence / Conservatism Principle (17–25)
  4. Materiality Principle (26–32)
  5. Business Entity Rule (33–40)
  6. Going Concern Assumption (41–45)
  7. Matching Principle & Multi-Principle Synthesis (46–50)
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade10_accounting import (
    gaap_archetypes_01_25 as a01_25,
    gaap_archetypes_26_50 as a26_50,
)

ARCHETYPES: Dict[str, Callable[[int], Dict[str, Any]]] = {
    # 01–25
    "01_accounting_policy_definition_and_consistency": a01_25.archetype_01_accounting_policy_definition_and_consistency,
    "02_publicising_accounting_policy_notes": a01_25.archetype_02_publicising_accounting_policy_notes,
    "03_gaap_definition_and_need_for_standardisation": a01_25.archetype_03_gaap_definition_and_need_for_standardisation,
    "04_accounting_standards_board_role": a01_25.archetype_04_accounting_standards_board_role,
    "05_ifrs_and_ifrs_for_smes_transition": a01_25.archetype_05_ifrs_and_ifrs_for_smes_transition,
    "06_saica_professional_body_role": a01_25.archetype_06_saica_professional_body_role,
    "07_rules_based_vs_principles_based_framework": a01_25.archetype_07_rules_based_vs_principles_based_framework,
    "08_consequences_of_inconsistent_accounting_policies": a01_25.archetype_08_consequences_of_inconsistent_accounting_policies,
    "09_historical_cost_rule_original_purchase_price": a01_25.archetype_09_historical_cost_rule_original_purchase_price,
    "10_land_and_buildings_revaluation_restriction": a01_25.archetype_10_land_and_buildings_revaluation_restriction,
    "11_capital_cost_elements_freight_and_installation": a01_25.archetype_11_capital_cost_elements_freight_and_installation,
    "12_vehicles_and_equipment_gross_cost_disclosure": a01_25.archetype_12_vehicles_and_equipment_gross_cost_disclosure,
    "13_trading_stock_valuation_at_cost_price": a01_25.archetype_13_trading_stock_valuation_at_cost_price,
    "14_historical_cost_scenario_diagnostic_loan_inflation": a01_25.archetype_14_historical_cost_scenario_diagnostic_loan_inflation,
    "15_trade_discount_vs_cash_discount_in_asset_cost": a01_25.archetype_15_trade_discount_vs_cash_discount_in_asset_cost,
    "16_depreciation_and_carrying_value_relationship": a01_25.archetype_16_depreciation_and_carrying_value_relationship,
    "17_prudence_rule_conservatism_under_uncertainty": a01_25.archetype_17_prudence_rule_conservatism_under_uncertainty,
    "18_trading_stock_lower_of_cost_or_net_realizable_value": a01_25.archetype_18_trading_stock_lower_of_cost_or_net_realizable_value,
    "19_provision_for_bad_debts_allowance": a01_25.archetype_19_provision_for_bad_debts_allowance,
    "20_writing_off_irrecoverable_bad_debts": a01_25.archetype_20_writing_off_irrecoverable_bad_debts,
    "21_depreciation_as_prudent_wear_allocation": a01_25.archetype_21_depreciation_as_prudent_wear_allocation,
    "22_contingent_liabilities_note_disclosure": a01_25.archetype_22_contingent_liabilities_note_disclosure,
    "23_prudence_scenario_diagnostic_unearned_profit": a01_25.archetype_23_prudence_scenario_diagnostic_unearned_profit,
    "24_prudence_vs_optimism_balance_sheet_impact": a01_25.archetype_24_prudence_vs_optimism_balance_sheet_impact,
    "25_materiality_concept_definition_and_threshold": a01_25.archetype_25_materiality_concept_definition_and_threshold,

    # 26–50
    "26_expensing_low_value_durable_equipment": a26_50.archetype_26_expensing_low_value_durable_equipment,
    "27_sundry_general_expenses_grouping": a26_50.archetype_27_sundry_general_expenses_grouping,
    "28_rounding_off_in_financial_statements": a26_50.archetype_28_rounding_off_in_financial_statements,
    "29_quantitative_vs_qualitative_materiality": a26_50.archetype_29_quantitative_vs_qualitative_materiality,
    "30_separate_disclosure_of_interest_expense": a26_50.archetype_30_separate_disclosure_of_interest_expense,
    "31_materiality_sole_trader_practical_threshold": a26_50.archetype_31_materiality_sole_trader_practical_threshold,
    "32_materiality_omission_of_trivial_year_end_adjustments": a26_50.archetype_32_materiality_omission_of_trivial_year_end_adjustments,
    "33_business_entity_rule_definition_and_separation": a26_50.archetype_33_business_entity_rule_definition_and_separation,
    "34_owner_personal_expenses_debited_to_drawings": a26_50.archetype_34_owner_personal_expenses_debited_to_drawings,
    "35_owner_personal_assets_contributed_as_capital": a26_50.archetype_35_owner_personal_assets_contributed_as_capital,
    "36_dedicated_business_bank_account_requirement": a26_50.archetype_36_dedicated_business_bank_account_requirement,
    "37_owner_drawings_of_trading_stock_at_cost": a26_50.archetype_37_owner_drawings_of_trading_stock_at_cost,
    "38_business_entity_scenario_diagnostic_home_repairs": a26_50.archetype_38_business_entity_scenario_diagnostic_home_repairs,
    "39_legal_vs_accounting_entity_distinction": a26_50.archetype_39_legal_vs_accounting_entity_distinction,
    "40_business_entity_impact_on_net_profit_calculation": a26_50.archetype_40_business_entity_impact_on_net_profit_calculation,
    "41_going_concern_assumption_definition": a26_50.archetype_41_going_concern_assumption_definition,
    "42_justification_for_non_current_asset_carrying_value": a26_50.archetype_42_justification_for_non_current_asset_carrying_value,
    "43_deferral_of_prepayments_under_going_concern": a26_50.archetype_43_deferral_of_prepayments_under_going_concern,
    "44_going_concern_doubt_red_flags_and_disclosure": a26_50.archetype_44_going_concern_doubt_red_flags_and_disclosure,
    "45_going_concern_vs_liquidation_basis_comparison": a26_50.archetype_45_going_concern_vs_liquidation_basis_comparison,
    "46_matching_principle_definition_revenue_and_expenses": a26_50.archetype_46_matching_principle_definition_revenue_and_expenses,
    "47_accrued_expenses_year_end_matching": a26_50.archetype_47_accrued_expenses_year_end_matching,
    "48_prepaid_expenses_year_end_matching": a26_50.archetype_48_prepaid_expenses_year_end_matching,
    "49_accrued_income_and_deferred_revenue": a26_50.archetype_49_accrued_income_and_deferred_revenue,
    "50_gaap_comprehensive_scenario_multi_principle_synthesis": a26_50.archetype_50_gaap_comprehensive_scenario_multi_principle_synthesis,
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

    # Generate worked solution if absent
    if not payload.get("worked_solution"):
        rubric_items = [
            f"• {item.get('criterion')} ({item.get('marks')} mark)"
            for item in payload.get("marking_schema", [])
            if isinstance(item, dict) and "criterion" in item
        ]
        rubric_str = "\n".join(rubric_items) if rubric_items else "• Correct identification and application of GAAP principle."
        payload["worked_solution"] = (
            f"### Memorandum & Worked Solution\n\n"
            f"**Correct Evaluation:**\n{c_ans}\n\n"
            f"**Scoring Guidelines:**\n{rubric_str}\n\n"
            f"**Underlying GAAP Principle:**\n{subskill_id.replace('_', ' ').title()}"
        )

    payload["id"] = payload.get("id") or f"acct10_gaap_{subskill_id}_{seed}"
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


def generate_grade10_gaap_questions(
    *,
    subskill: Optional[str] = None,
    subskill_id: Optional[str] = None,
    difficulty: str = "medium",
    question_type: Optional[str] = None,
    count: int = 1,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Master entry point for Grade 10 Accounting GAAP questions (50-Archetype Engine)."""
    base_seed = seed if seed is not None else random.randint(1000, 99999)
    n = max(1, min(int(count), 50))

    target = subskill or subskill_id or kwargs.get("archetype")
    if target in ("mixed", "all", "concepts", "gaap", "", None):
        target = None

    results: List[Dict[str, Any]] = []
    for i in range(n):
        s_seed = base_seed + (i * 1007)
        if target and target in ARCHETYPES:
            active_sub = target
        else:
            # Deterministically cycle or pick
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
        "topic": "Accounting principles",
        "grade": "10",
        "subject": "Accounting",
        "archetypes": list(ARCHETYPE_KEYS),
        "count": len(ARCHETYPE_KEYS),
    }

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['03_gaap_definition_and_need_for_standardisation', '04_accounting_standards_board_role', '05_ifrs_and_ifrs_for_smes_transition', '06_saica_professional_body_role', '07_rules_based_vs_principles_based_framework', '17_prudence_rule_conservatism_under_uncertainty', '25_materiality_concept_definition_and_threshold', '41_going_concern_assumption_definition', '45_going_concern_vs_liquidation_basis_comparison', '46_matching_principle_definition_revenue_and_expenses'])
_AUTO1_DOMAIN = 'Accounting'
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
generate_grade10_gaap_questions = _auto1_wrap_gen(generate_grade10_gaap_questions)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=10, topic_family='gaap')

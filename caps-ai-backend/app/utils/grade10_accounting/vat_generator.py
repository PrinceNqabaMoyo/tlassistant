"""Grade 10 Accounting: Valued Added Tax (VAT) Generator.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 2/01. Valued Added Tax.md
(Via Afrika Grade 10 Accounting, Term 2 Topic 4).

Enforces >=50 distinct semantic subskills:
  - 01–25: Authored in vat_archetypes_01_25.py
  - 26–50: Authored in vat_archetypes_26_50.py

Pillars covered:
  1. VAT Fundamentals, Terminology & Registration Thresholds (01–10)
  2. Three Categories of Supplies & Non-Supplies (11–20)
  3. Mathematical VAT Calculations (15% Rate) (21–30)
  4. VAT Input, VAT Output & Prohibited Input Deductions (31–40)
  5. Subsidiary Journals, VAT Control Account & SARS Settlement (41–50)
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade10_accounting import (
    vat_archetypes_01_25 as a01_25,
    vat_archetypes_26_50 as a26_50,
)

ARCHETYPES: Dict[str, Callable[[int], Dict[str, Any]]] = {
    # 01–25
    "01_what_is_vat_indirect_tax_vendor_agent": a01_25.archetype_01_what_is_vat_indirect_tax_vendor_agent,
    "02_standard_vat_rate_south_africa_15_percent": a01_25.archetype_02_standard_vat_rate_south_africa_15_percent,
    "03_compulsory_registration_threshold_1_million": a01_25.archetype_03_compulsory_registration_threshold_1_million,
    "04_voluntary_registration_threshold_50000": a01_25.archetype_04_voluntary_registration_threshold_50000,
    "05_unregistered_business_charging_vat_illegality_penalties": a01_25.archetype_05_unregistered_business_charging_vat_illegality_penalties,
    "06_tax_evasion_vs_tax_avoidance_distinction": a01_25.archetype_06_tax_evasion_vs_tax_avoidance_distinction,
    "07_tax_periods_and_vat201_submission_deadlines": a01_25.archetype_07_tax_periods_and_vat201_submission_deadlines,
    "08_penalties_and_interest_for_late_vat_payment": a01_25.archetype_08_penalties_and_interest_for_late_vat_payment,
    "09_valid_tax_invoice_statutory_requirements_10_elements": a01_25.archetype_09_valid_tax_invoice_statutory_requirements_10_elements,
    "10_full_tax_invoice_vs_abridged_tax_invoice_thresholds": a01_25.archetype_10_full_tax_invoice_vs_abridged_tax_invoice_thresholds,
    "11_three_categories_of_supplies_classification": a01_25.archetype_11_three_categories_of_supplies_classification,
    "12_zero_rated_basic_foodstuffs_identification": a01_25.archetype_12_zero_rated_basic_foodstuffs_identification,
    "13_rationale_for_zero_rating_basic_foodstuffs": a01_25.archetype_13_rationale_for_zero_rating_basic_foodstuffs,
    "14_zero_rated_non_food_items_paraffin_exports": a01_25.archetype_14_zero_rated_non_food_items_paraffin_exports,
    "15_zero_rated_vs_standard_rated_white_vs_brown_bread": a01_25.archetype_15_zero_rated_vs_standard_rated_white_vs_brown_bread,
    "16_exempt_supplies_definition_and_no_input_vat_rule": a01_25.archetype_16_exempt_supplies_definition_and_no_input_vat_rule,
    "17_exempt_services_residential_rental_accommodation": a01_25.archetype_17_exempt_services_residential_rental_accommodation,
    "18_exempt_services_public_road_rail_passenger_transport": a01_25.archetype_18_exempt_services_public_road_rail_passenger_transport,
    "19_exempt_services_educational_institutions": a01_25.archetype_19_exempt_services_educational_institutions,
    "20_exempt_services_and_non_supplies_financial_salaries": a01_25.archetype_20_exempt_services_and_non_supplies_financial_salaries,
    "21_calculate_vat_from_exclusive_amount_15_percent": a01_25.archetype_21_calculate_vat_from_exclusive_amount_15_percent,
    "22_calculate_inclusive_amount_from_exclusive_1_15": a01_25.archetype_22_calculate_inclusive_amount_from_exclusive_1_15,
    "23_calculate_vat_from_inclusive_amount_15_over_115": a01_25.archetype_23_calculate_vat_from_inclusive_amount_15_over_115,
    "24_calculate_exclusive_amount_from_inclusive_amount": a01_25.archetype_24_calculate_exclusive_amount_from_inclusive_amount,
    "25_calculate_exclusive_amount_from_vat_amount": a01_25.archetype_25_calculate_exclusive_amount_from_vat_amount,

    # 26–50
    "26_calculate_inclusive_amount_from_vat_amount": a26_50.archetype_26_calculate_inclusive_amount_from_vat_amount,
    "27_mixed_basket_checkout_calculation_standard_zero_exempt": a26_50.archetype_27_mixed_basket_checkout_calculation_standard_zero_exempt,
    "28_trade_discount_and_settlement_discount_effect_on_vat": a26_50.archetype_28_trade_discount_and_settlement_discount_effect_on_vat,
    "29_markup_margin_and_vat_selling_price_calculations": a26_50.archetype_29_markup_margin_and_vat_selling_price_calculations,
    "30_identifying_and_correcting_arithmetic_vat_errors": a26_50.archetype_30_identifying_and_correcting_arithmetic_vat_errors,
    "31_vat_output_concept_liability_credit_balance": a26_50.archetype_31_vat_output_concept_liability_credit_balance,
    "32_vat_input_concept_receivable_debit_balance": a26_50.archetype_32_vat_input_concept_receivable_debit_balance,
    "33_prohibited_input_vat_entertainment_expenses": a26_50.archetype_33_prohibited_input_vat_entertainment_expenses,
    "34_prohibited_input_vat_passenger_motor_vehicles": a26_50.archetype_34_prohibited_input_vat_passenger_motor_vehicles,
    "35_prohibited_input_vat_club_memberships_recreation": a26_50.archetype_35_prohibited_input_vat_club_memberships_recreation,
    "36_legitimate_input_vat_commercial_vehicles_equipment": a26_50.archetype_36_legitimate_input_vat_commercial_vehicles_equipment,
    "37_vat_on_bad_debts_written_off_input_vat_relief": a26_50.archetype_37_vat_on_bad_debts_written_off_input_vat_relief,
    "38_vat_on_recovery_of_bad_debts_output_vat_liability": a26_50.archetype_38_vat_on_recovery_of_bad_debts_output_vat_liability,
    "39_vat_on_owner_drawings_of_trading_stock_output_vat": a26_50.archetype_39_vat_on_owner_drawings_of_trading_stock_output_vat,
    "40_vat_treatment_of_cash_and_private_asset_drawings": a26_50.archetype_40_vat_treatment_of_cash_and_private_asset_drawings,
    "41_recording_vat_in_cash_receipts_journal_crj": a26_50.archetype_41_recording_vat_in_cash_receipts_journal_crj,
    "42_recording_vat_in_cash_payments_journal_cpj": a26_50.archetype_42_recording_vat_in_cash_payments_journal_cpj,
    "43_recording_vat_in_debtors_journal_dj": a26_50.archetype_43_recording_vat_in_debtors_journal_dj,
    "44_recording_vat_in_debtors_allowances_journal_daj": a26_50.archetype_44_recording_vat_in_debtors_allowances_journal_daj,
    "45_recording_vat_in_creditors_journal_cj": a26_50.archetype_45_recording_vat_in_creditors_journal_cj,
    "46_recording_vat_in_creditors_allowances_journal_caj": a26_50.archetype_46_recording_vat_in_creditors_allowances_journal_caj,
    "47_general_ledger_vat_control_account_postings": a26_50.archetype_47_general_ledger_vat_control_account_postings,
    "48_calculating_net_balance_owed_to_or_refundable_by_sars": a26_50.archetype_48_calculating_net_balance_owed_to_or_refundable_by_sars,
    "49_settlement_of_vat_liability_to_sars_via_cpj_eft": a26_50.archetype_49_settlement_of_vat_liability_to_sars_via_cpj_eft,
    "50_comprehensive_vat_master_problem_and_vat201_reconciliation": a26_50.archetype_50_comprehensive_vat_master_problem_and_vat201_reconciliation,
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
        rubric_str = "\n".join(rubric_items) if rubric_items else "• Correct VAT calculation and accounting ledger treatment."
        payload["worked_solution"] = (
            f"### Memorandum & Worked Solution\n\n"
            f"**Correct Solution:**\n{c_ans}\n\n"
            f"**Marking Criteria:**\n{rubric_str}\n\n"
            f"**Statutory VAT Context:**\n{subskill_id.replace('_', ' ').title()}"
        )

    payload["id"] = payload.get("id") or f"acct10_vat_{subskill_id}_{seed}"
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
    """Master entry point for Grade 10 Accounting VAT questions (50-Archetype Engine)."""
    base_seed = seed if seed is not None else random.randint(1000, 99999)
    n = max(1, min(int(count), 50))

    target = subskill or subskill_id or kwargs.get("archetype")
    if target in ("mixed", "all", "concepts", "vat", "", None):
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
        "topic": "Valued Added Tax",
        "grade": "10",
        "subject": "Accounting",
        "archetypes": list(ARCHETYPE_KEYS),
        "count": len(ARCHETYPE_KEYS),
    }

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=10, topic_family='vat')

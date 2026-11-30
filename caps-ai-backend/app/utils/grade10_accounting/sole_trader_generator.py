"""Grade 10 Accounting: Financial Accounting of a Sole Trader Generator.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 1/01. Financial accounting of a sole trader.md
(Via Afrika Grade 10 Accounting, Pages 35-115).

Enforces >=50 distinct semantic subskills:
  - 01–25: Authored in sole_trader_archetypes_01_25.py
  - 26–50: Authored in sole_trader_archetypes_26_50.py

Pillars covered:
  1. Sole Trader Conceptual Foundations & Ownership (01–08)
  2. Source Documents & Subsidiary Journals (09–20)
  3. General Ledger Rules & Balance Sheet Accounts (21–25)
  4. General Ledger Nominal Accounts & Balancing (26–34)
  5. Subsidiary Ledgers & Control Account Reconciliation (35–42)
  6. Trial Balance Extraction & Accounting Equation Verification (43–50)
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade10_accounting import (
    sole_trader_archetypes_01_25 as a01_25,
    sole_trader_archetypes_26_50 as a26_50,
)

ARCHETYPES: Dict[str, Callable[[int], Dict[str, Any]]] = {
    # 01–25
    "01_forms_of_ownership_characteristics_comparison": a01_25.archetype_01_forms_of_ownership_characteristics_comparison,
    "02_service_business_vs_retailing_business_distinction": a01_25.archetype_02_service_business_vs_retailing_business_distinction,
    "03_accounting_timeframes_financial_year_and_horizons": a01_25.archetype_03_accounting_timeframes_financial_year_and_horizons,
    "04_accounting_cycle_sequence_and_stages": a01_25.archetype_04_accounting_cycle_sequence_and_stages,
    "05_tangible_fixed_assets_acquisition_and_historical_cost": a01_25.archetype_05_tangible_fixed_assets_acquisition_and_historical_cost,
    "06_financial_assets_fixed_deposit_and_interest_classification": a01_25.archetype_06_financial_assets_fixed_deposit_and_interest_classification,
    "07_current_assets_liquidity_ladder_and_definition": a01_25.archetype_07_current_assets_liquidity_ladder_and_definition,
    "08_liabilities_classification_non_current_loan_vs_current_creditors": a01_25.archetype_08_liabilities_classification_non_current_loan_vs_current_creditors,
    "09_source_document_identification_cash_receipts": a01_25.archetype_09_source_document_identification_cash_receipts,
    "10_source_document_identification_cash_payments": a01_25.archetype_10_source_document_identification_cash_payments,
    "11_source_document_credit_transactions_invoices_and_notes": a01_25.archetype_11_source_document_credit_transactions_invoices_and_notes,
    "12_petty_cash_voucher_and_bank_statement_source_documents": a01_25.archetype_12_petty_cash_voucher_and_bank_statement_source_documents,
    "13_cash_receipts_journal_analysis_of_receipts_and_bank_posting": a01_25.archetype_13_cash_receipts_journal_analysis_of_receipts_and_bank_posting,
    "14_cash_receipts_journal_cost_of_sales_calculation": a01_25.archetype_14_cash_receipts_journal_cost_of_sales_calculation,
    "15_cash_payments_journal_bank_and_analysis_columns": a01_25.archetype_15_cash_payments_journal_bank_and_analysis_columns,
    "16_debtors_journal_recording_credit_sales_at_selling_and_cost": a01_25.archetype_16_debtors_journal_recording_credit_sales_at_selling_and_cost,
    "17_debtors_allowances_journal_returns_and_price_reductions": a01_25.archetype_17_debtors_allowances_journal_returns_and_price_reductions,
    "18_creditors_journal_credit_purchases_of_stock_and_equipment": a01_25.archetype_18_creditors_journal_credit_purchases_of_stock_and_equipment,
    "19_creditors_allowances_journal_debit_notes_and_rebates": a01_25.archetype_19_creditors_allowances_journal_debit_notes_and_rebates,
    "20_petty_cash_journal_imprest_system_and_restoration": a01_25.archetype_20_petty_cash_journal_imprest_system_and_restoration,
    "21_rules_of_debit_and_credit_dead_clic_framework": a01_25.archetype_21_rules_of_debit_and_credit_dead_clic_framework,
    "22_capital_and_drawings_accounts_posting": a01_25.archetype_22_capital_and_drawings_accounts_posting,
    "23_fixed_assets_accounts_land_buildings_vehicles_equipment": a01_25.archetype_23_fixed_assets_accounts_land_buildings_vehicles_equipment,
    "24_trading_stock_account_perpetual_system_postings": a01_25.archetype_24_trading_stock_account_perpetual_system_postings,
    "25_debtors_control_account_postings_summary": a01_25.archetype_25_debtors_control_account_postings_summary,

    # 26–50
    "26_creditors_control_account_postings_summary": a26_50.archetype_26_creditors_control_account_postings_summary,
    "27_bank_account_general_ledger_favourable_vs_overdrawn": a26_50.archetype_27_bank_account_general_ledger_favourable_vs_overdrawn,
    "28_cash_float_and_petty_cash_ledger_accounts": a26_50.archetype_28_cash_float_and_petty_cash_ledger_accounts,
    "29_operating_income_accounts_sales_fee_income_rent_income": a26_50.archetype_29_operating_income_accounts_sales_fee_income_rent_income,
    "30_operating_expense_accounts_salaries_stationery_rent_expense": a26_50.archetype_30_operating_expense_accounts_salaries_stationery_rent_expense,
    "31_cost_of_sales_nominal_account_closing_and_purpose": a26_50.archetype_31_cost_of_sales_nominal_account_closing_and_purpose,
    "32_balancing_ledger_asset_accounts_at_month_end": a26_50.archetype_32_balancing_ledger_asset_accounts_at_month_end,
    "33_balancing_ledger_liability_and_capital_accounts": a26_50.archetype_33_balancing_ledger_liability_and_capital_accounts,
    "34_ruling_off_nominal_accounts_cumulative_totals": a26_50.archetype_34_ruling_off_nominal_accounts_cumulative_totals,
    "35_debtors_ledger_individual_account_posting": a26_50.archetype_35_debtors_ledger_individual_account_posting,
    "36_debtors_list_extraction_and_aging": a26_50.archetype_36_debtors_list_extraction_and_aging,
    "37_creditors_ledger_individual_account_posting": a26_50.archetype_37_creditors_ledger_individual_account_posting,
    "38_creditors_list_extraction_at_month_end": a26_50.archetype_38_creditors_list_extraction_at_month_end,
    "39_reconciliation_debtors_list_to_debtors_control_account": a26_50.archetype_39_reconciliation_debtors_list_to_debtors_control_account,
    "40_reconciliation_creditors_list_to_creditors_control_account": a26_50.archetype_40_reconciliation_creditors_list_to_creditors_control_account,
    "41_correcting_transposition_errors_in_subsidiary_ledger": a26_50.archetype_41_correcting_transposition_errors_in_subsidiary_ledger,
    "42_internal_control_over_credit_sales_and_collections": a26_50.archetype_42_internal_control_over_credit_sales_and_collections,
    "43_pre_adjustment_trial_balance_structure": a26_50.archetype_43_pre_adjustment_trial_balance_structure,
    "44_trial_balance_debit_credit_balance_assignment": a26_50.archetype_44_trial_balance_debit_credit_balance_assignment,
    "45_missing_figure_calculation_in_trial_balance": a26_50.archetype_45_missing_figure_calculation_in_trial_balance,
    "46_trial_balance_limitations_errors_not_revealed": a26_50.archetype_46_trial_balance_limitations_errors_not_revealed,
    "47_error_of_principle_vs_error_of_commission_diagnostic": a26_50.archetype_47_error_of_principle_vs_error_of_commission_diagnostic,
    "48_accounting_equation_analysis_crj_transactions": a26_50.archetype_48_accounting_equation_analysis_crj_transactions,
    "49_accounting_equation_analysis_cpj_transactions": a26_50.archetype_49_accounting_equation_analysis_cpj_transactions,
    "50_accounting_equation_analysis_dj_and_cj_credit_transactions": a26_50.archetype_50_accounting_equation_analysis_dj_and_cj_credit_transactions,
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
        rubric_str = "\n".join(rubric_items) if rubric_items else "• Correct application of sole trader double-entry accounting."
        payload["worked_solution"] = (
            f"### Memorandum & Worked Solution\n\n"
            f"**Correct Evaluation:**\n{c_ans}\n\n"
            f"**Scoring Guidelines:**\n{rubric_str}\n\n"
            f"**Curriculum Subskill:**\n{subskill_id.replace('_', ' ').title()}"
        )

    payload["id"] = payload.get("id") or f"acct10_sole_{subskill_id}_{seed}"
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
    """Master entry point for Grade 10 Accounting Sole Trader questions (50-Archetype Engine)."""
    base_seed = seed if seed is not None else random.randint(1000, 99999)
    n = max(1, min(int(count), 50))

    target = subskill or subskill_id or kwargs.get("archetype")
    if target in ("mixed", "all", "concepts", "sole_trader", "", None):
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
        "topic": "Financial accounting of a sole trader",
        "grade": "10",
        "subject": "Accounting",
        "archetypes": list(ARCHETYPE_KEYS),
        "count": len(ARCHETYPE_KEYS),
    }

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=10, topic_family='sole_trader')

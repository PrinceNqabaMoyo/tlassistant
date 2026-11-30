"""Grade 10 Accounting: Ethics Generator.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 2/01. Ethics.md
(Via Afrika Grade 10 Accounting, Term 2 Topic 1, Pages 1-358).

Enforces >=50 distinct semantic subskills:
  - 01–25: Authored in ethics_archetypes_01_25.py
  - 26–50: Authored in ethics_archetypes_26_50.py

Pillars covered:
  1. Fundamental Concepts and Code of Ethics Foundations (01–10)
  2. Professional Accounting Body Ethical Principles (11–20)
  3. The 3 P's of Responsible Management & Corporate Governance (21–30)
  4. Financial Ethics, Fraud Detection, and Forensic Scenarios (31–40)
  5. Whistleblowing, Legal Compliance, and Comprehensive Case Studies (41–50)
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade10_accounting import (
    ethics_archetypes_01_25 as a01_25,
    ethics_archetypes_26_50 as a26_50,
)

ARCHETYPES: Dict[str, Callable[[int], Dict[str, Any]]] = {
    # 01–25
    "01_code_of_ethics_definition_and_scope": a01_25.archetype_01_code_of_ethics_definition_and_scope,
    "02_code_of_ethics_purpose_and_stakeholder_trust": a01_25.archetype_02_code_of_ethics_purpose_and_stakeholder_trust,
    "03_core_universal_values_honesty_integrity_diversity": a01_25.archetype_03_core_universal_values_honesty_integrity_diversity,
    "04_joint_employer_employee_responsibility": a01_25.archetype_04_joint_employer_employee_responsibility,
    "05_disciplinary_procedures_and_consequences_for_violations": a01_25.archetype_05_disciplinary_procedures_and_consequences_for_violations,
    "06_transparency_in_financial_reporting_and_operations": a01_25.archetype_06_transparency_in_financial_reporting_and_operations,
    "07_accountability_taking_responsibility_and_justifying_actions": a01_25.archetype_07_accountability_taking_responsibility_and_justifying_actions,
    "08_fairness_and_objective_unbiased_treatment": a01_25.archetype_08_fairness_and_objective_unbiased_treatment,
    "09_professional_conduct_workplace_etiquette_and_respect": a01_25.archetype_09_professional_conduct_workplace_etiquette_and_respect,
    "10_technical_and_professional_standards_compliance": a01_25.archetype_10_technical_and_professional_standards_compliance,
    "11_integrity_principle_honesty_and_sincerity": a01_25.archetype_11_integrity_principle_honesty_and_sincerity,
    "12_objectivity_principle_resisting_undue_influence_and_bias": a01_25.archetype_12_objectivity_principle_resisting_undue_influence_and_bias,
    "13_professional_competence_and_due_care_diligent_service": a01_25.archetype_13_professional_competence_and_due_care_diligent_service,
    "14_confidentiality_rule_client_privacy_and_prohibited_leaks": a01_25.archetype_14_confidentiality_rule_client_privacy_and_prohibited_leaks,
    "15_boundaries_of_confidentiality_subpoenas_vs_whistleblowing": a01_25.archetype_15_boundaries_of_confidentiality_subpoenas_vs_whistleblowing,
    "16_professional_behaviour_and_reputation_preservation": a01_25.archetype_16_professional_behaviour_and_reputation_preservation,
    "17_conflict_of_interest_undisclosed_supplier_affiliations": a01_25.archetype_17_conflict_of_interest_undisclosed_supplier_affiliations,
    "18_gifts_hospitality_and_bribery_risk_thresholds": a01_25.archetype_18_gifts_hospitality_and_bribery_risk_thresholds,
    "19_ethical_dilemma_identification_competing_loyalties": a01_25.archetype_19_ethical_dilemma_identification_competing_loyalties,
    "20_ethical_dilemma_resolution_framework_four_stages": a01_25.archetype_20_ethical_dilemma_resolution_framework_four_stages,
    "21_triple_bottom_line_three_ps_sustainable_management": a01_25.archetype_21_triple_bottom_line_three_ps_sustainable_management,
    "22_people_stakeholder_fair_wages_and_workplace_safety": a01_25.archetype_22_people_stakeholder_fair_wages_and_workplace_safety,
    "23_planet_environmental_stewardship_and_resource_care": a01_25.archetype_23_planet_environmental_stewardship_and_resource_care,
    "24_profit_ethical_sustainable_return_without_exploitation": a01_25.archetype_24_profit_ethical_sustainable_return_without_exploitation,
    "25_king_iv_corporate_governance_ethical_culture": a01_25.archetype_25_king_iv_corporate_governance_ethical_culture,

    # 26–50
    "26_ethical_leadership_characteristics_tone_at_the_top": a26_50.archetype_26_ethical_leadership_characteristics_tone_at_the_top,
    "27_exploitation_vs_fair_trade_supplier_terms": a26_50.archetype_27_exploitation_vs_fair_trade_supplier_terms,
    "28_consumer_protection_and_transparency_in_labeling": a26_50.archetype_28_consumer_protection_and_transparency_in_labeling,
    "29_employee_rights_and_ethical_workplace_culture": a26_50.archetype_29_employee_rights_and_ethical_workplace_culture,
    "30_corporate_social_responsibility_csr_initiatives": a26_50.archetype_30_corporate_social_responsibility_csr_initiatives,
    "31_fictitious_expenses_fraud_diagnostic": a26_50.archetype_31_fictitious_expenses_fraud_diagnostic,
    "32_inappropriate_drawings_unrecorded_cash_or_stock": a26_50.archetype_32_inappropriate_drawings_unrecorded_cash_or_stock,
    "33_inventory_shrinkage_and_count_sheet_falsification": a26_50.archetype_33_inventory_shrinkage_and_count_sheet_falsification,
    "34_overstating_asset_valuations_loan_inflation_diagnostic": a26_50.archetype_34_overstating_asset_valuations_loan_inflation_diagnostic,
    "35_understating_income_cash_skimming_tax_evasion": a26_50.archetype_35_understating_income_cash_skimming_tax_evasion,
    "36_misclassifying_operating_expenses_as_assets": a26_50.archetype_36_misclassifying_operating_expenses_as_assets,
    "37_premature_revenue_recognition_unearned_sales": a26_50.archetype_37_premature_revenue_recognition_unearned_sales,
    "38_teeming_and_lading_lapping_cash_concealment": a26_50.archetype_38_teeming_and_lading_lapping_cash_concealment,
    "39_payroll_fraud_ghost_employees_and_timecard_padding": a26_50.archetype_39_payroll_fraud_ghost_employees_and_timecard_padding,
    "40_kickbacks_and_procurement_collusion_tender_fraud": a26_50.archetype_40_kickbacks_and_procurement_collusion_tender_fraud,
    "41_whistleblowing_definition_and_protected_disclosures_act": a26_50.archetype_41_whistleblowing_definition_and_protected_disclosures_act,
    "42_internal_reporting_mechanisms_ethics_hotlines": a26_50.archetype_42_internal_reporting_mechanisms_ethics_hotlines,
    "43_retaliation_risks_and_occupational_detriment_safeguards": a26_50.archetype_43_retaliation_risks_and_occupational_detriment_safeguards,
    "44_statutory_compliance_precca_and_companies_act": a26_50.archetype_44_statutory_compliance_precca_and_companies_act,
    "45_tax_avoidance_vs_illegal_tax_evasion_distinction": a26_50.archetype_45_tax_avoidance_vs_illegal_tax_evasion_distinction,
    "46_environmental_liability_and_industrial_pollution_ethics": a26_50.archetype_46_environmental_liability_and_industrial_pollution_ethics,
    "47_case_study_manager_pressured_to_conceal_cash_from_sars": a26_50.archetype_47_case_study_manager_pressured_to_conceal_cash_from_sars,
    "48_case_study_purchasing_officer_receiving_luxury_supplier_trips": a26_50.archetype_48_case_study_purchasing_officer_receiving_luxury_supplier_trips,
    "49_case_study_warehouse_supervisor_colluding_with_drivers": a26_50.archetype_49_case_study_warehouse_supervisor_colluding_with_drivers,
    "50_comprehensive_multi_stakeholder_ethical_dilemma_matrix": a26_50.archetype_50_comprehensive_multi_stakeholder_ethical_dilemma_matrix,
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
        rubric_str = "\n".join(rubric_items) if rubric_items else "• Correct ethical evaluation and adherence to accounting standards."
        payload["worked_solution"] = (
            f"### Memorandum & Worked Solution\n\n"
            f"**Correct Evaluation:**\n{c_ans}\n\n"
            f"**Scoring Guidelines:**\n{rubric_str}\n\n"
            f"**Ethical Principle / Dimension:**\n{subskill_id.replace('_', ' ').title()}"
        )

    payload["id"] = payload.get("id") or f"acct10_ethics_{subskill_id}_{seed}"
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
    """Master entry point for Grade 10 Accounting Ethics questions (50-Archetype Engine)."""
    base_seed = seed if seed is not None else random.randint(1000, 99999)
    n = max(1, min(int(count), 50))

    target = subskill or subskill_id or kwargs.get("archetype")
    if target in ("mixed", "all", "concepts", "ethics", "", None):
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
        "topic": "Ethics",
        "grade": "10",
        "subject": "Accounting",
        "archetypes": list(ARCHETYPE_KEYS),
        "count": len(ARCHETYPE_KEYS),
    }

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['15_boundaries_of_confidentiality_subpoenas_vs_whistleblowing', '16_professional_behaviour_and_reputation_preservation', '20_ethical_dilemma_resolution_framework_four_stages', '25_king_iv_corporate_governance_ethical_culture'])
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
generate_questions = _auto1_wrap_gen(generate_questions)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=10, topic_family='ethics')

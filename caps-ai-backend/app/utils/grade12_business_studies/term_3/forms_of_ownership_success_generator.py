"""Grade 12 Business Studies - Term 3 - Topic 9: Forms of ownership Success & failure in business.
Central 50-Archetype Dispatcher and 6-Pillar Generator Module.

Strictly compliant with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade12_business_studies.term_3.forms_of_ownership_success_archetypes_01_25 import (
    SUBSKILLS_01_25,
)
from app.utils.grade12_business_studies.term_3.forms_of_ownership_success_archetypes_26_50 import (
    SUBSKILLS_26_50,
)

# ---------------------------------------------------------------------------
# Master 50-Archetype Registry
# ---------------------------------------------------------------------------

ARCHETYPE_BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {}

for s_id, fn in SUBSKILLS_01_25:
    ARCHETYPE_BUILDERS[s_id] = (lambda f: lambda seed: f(random.Random(seed)))(fn)

for s_id, fn in SUBSKILLS_26_50:
    ARCHETYPE_BUILDERS[s_id] = (lambda f: lambda seed: f(random.Random(seed)))(fn)

ALL_SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
SUBSKILLS: List[str] = ALL_SUBSKILLS
ARCHETYPES: List[str] = ALL_SUBSKILLS
VALID_SUBSKILLS: List[str] = ALL_SUBSKILLS
AVAILABLE_SUBSKILLS: List[str] = ALL_SUBSKILLS


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype subskills."""
    return list(ALL_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns all 50 archetype subskills for curriculum manifest alignment."""
    return list(ALL_SUBSKILLS)


def generate(
    seed: Optional[int] = None,
    subskill_id: Optional[str] = None,
    subskill: Optional[str] = None,
    archetype: Optional[str] = None,
    mode: Optional[str] = None,
    count: int = 1,
    difficulty: str = "medium",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Primary 6-pillar generator dispatcher for Grade 12 Business Studies:
    Forms of ownership Success & failure in business.

    Args:
        seed: Deterministic integer seed.
        subskill_id: Specific subskill identifier (01_... to 50_...).
        subskill: Alias for subskill_id.
        archetype: Alias for subskill_id.
        mode: Optional mode filter.
        count: Number of questions.
        difficulty: Question difficulty setting.
        **kwargs: Optional parameter forwarding.

    Returns:
        Fully-formed question dictionary conforming to the 6-pillar contract.
    """
    if seed is None:
        seed = random.randint(100, 999_999)

    rng = random.Random(seed)

    target_subskill = (
        subskill_id
        or subskill
        or archetype
        or (mode if mode in ARCHETYPE_BUILDERS else None)
    )

    if target_subskill and target_subskill in ARCHETYPE_BUILDERS:
        builder = ARCHETYPE_BUILDERS[target_subskill]
    else:
        chosen_subskill = rng.choice(ALL_SUBSKILLS)
        builder = ARCHETYPE_BUILDERS[chosen_subskill]

    return builder(seed)


def generate_single_archetype(subskill_id: str, seed: int = 101) -> Dict[str, Any]:
    """Generates a single question for a given archetype subskill."""
    if subskill_id not in ARCHETYPE_BUILDERS:
        raise ValueError(f"Unknown subskill: {subskill_id}. Must be one of {len(ALL_SUBSKILLS)} archetypes.")
    return ARCHETYPE_BUILDERS[subskill_id](seed)


def generate_variant(subskill_id: str, seed: int = 101) -> Dict[str, Any]:
    """Generates a question variant for a specific subskill (test suite alias)."""
    return generate_single_archetype(subskill_id, seed)


def generate_batch(subskill_id: str, count: int = 5, start_seed: int = 100) -> List[Dict[str, Any]]:
    """Generates a batch of distinct variants for a given subskill."""
    if subskill_id not in ARCHETYPE_BUILDERS:
        raise ValueError(f"Unknown subskill: {subskill_id}")
    return [ARCHETYPE_BUILDERS[subskill_id](start_seed + i) for i in range(count)]


def generate_questions(
    seed: Optional[int] = None,
    count: int = 1,
    subskill: Optional[str] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Multi-item generator adapter."""
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)
    questions = []
    for _ in range(count):
        s = rng.randint(1, 1_000_000)
        questions.append(generate(seed=s, subskill_id=subskill, **kwargs))
    return questions


# Backward compatibility aliases for legacy route registrations
generate_forms_of_ownership = generate
generate_forms_of_ownership_success = generate

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['05_sole_trader_capital_success_and_failure_factors', '06_sole_trader_management_and_decision_speed', '09_partnership_joint_and_several_unlimited_liability', '10_partnership_capital_pooling_and_borrowing_capacity', '11_partnership_management_specialization_vs_conflict', '13_close_corporation_characteristics_and_historical_status', '15_private_company_pty_ltd_characteristics_and_name_suffix', '16_private_company_limited_liability_and_separate_entity', '17_private_company_capital_raising_via_private_equity', '18_private_company_board_of_directors_and_specialized_management', '19_private_company_corporate_taxation_and_dividends_tax', '20_private_company_legal_requirements_and_audit_exemption', '21_public_company_ltd_characteristics_and_jse_listing', '22_public_company_raising_large_scale_public_capital', '23_public_company_separation_of_ownership_and_control', '24_public_company_prospectus_and_legal_compliance_costs', '25_public_company_financial_disclosure_and_annual_audits', '27_state_owned_company_soc_ltd_mandate_and_governance', '28_non_profit_company_npc_mandate_and_tax_exemptions', '29_cooperatives_characteristics_and_one_member_one_vote', '30_comparative_criteria_capital_across_all_forms', '31_comparative_criteria_management_across_all_forms', '32_comparative_criteria_taxation_progressive_vs_flat_corporate', '33_comparative_criteria_division_of_profits_across_all_forms', '34_comparative_criteria_legislation_and_compliance_burden', '35_scenario_analysis_sole_trader_overcoming_capital_scarcity', '36_scenario_analysis_partnership_dissolution_risk_and_continuity', '38_scenario_analysis_converting_pty_ltd_to_jse_public_company', '39_impact_of_memorandum_of_incorporation_moi_on_companies', '41_evaluating_failure_risk_management_succession_vacuum', '42_evaluating_failure_risk_hostile_takeover_and_dilution_in_public_ltd', '43_shareholders_rights_agm_voting_and_dividend_entitlement', '44_fiduciary_duties_of_directors_under_companies_act_71_of_2008', '46_choosing_appropriate_form_of_ownership_for_rural_farming_coop', '47_choosing_appropriate_form_of_ownership_for_legal_medical_practice', '49_strategic_restructuring_and_corporate_governance_king_iv', '50_master_forms_of_ownership_success_and_failure_synthesis'])
_AUTO1_DOMAIN = 'Business Studies'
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
generate_batch = _auto1_wrap_gen(generate_batch)
generate_questions = _auto1_wrap_gen(generate_questions)
generate_single_archetype = _auto1_wrap_gen(generate_single_archetype)
generate_variant = _auto1_wrap_gen(generate_variant)

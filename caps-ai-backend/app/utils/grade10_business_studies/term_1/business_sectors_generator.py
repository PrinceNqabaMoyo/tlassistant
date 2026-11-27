"""Grade 10 Business Studies Term 1 Topic 5: Business sectors.
Central 50-Archetype Dispatcher & Generator Module.

Strictly compliant with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade10_business_studies.term_1.business_sectors_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade10_business_studies.term_1.business_sectors_archetypes_26_50 import (
    BUILDERS_26_50,
    SUBSKILLS_26_50,
)
from app.utils.grade10_business_studies.term_1.business_sectors_legacy_generator import (
    generate as generate_legacy,
)

# ---------------------------------------------------------------------------
# Master 50-Archetype Registry
# ---------------------------------------------------------------------------

ARCHETYPE_BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {}
ARCHETYPE_BUILDERS.update(BUILDERS_01_25)
ARCHETYPE_BUILDERS.update(BUILDERS_26_50)

ALL_SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
SUBSKILLS: List[str] = ALL_SUBSKILLS
ARCHETYPES: List[str] = ALL_SUBSKILLS


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype subskills."""
    return list(ALL_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns all 50 archetype subskills for curriculum manifest alignment."""
    return list(ALL_SUBSKILLS)


def generate(seed: Optional[int] = None, subskill_id: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
    """Primary 6-pillar generator dispatcher for Grade 10 Business Sectors.

    Args:
        seed: Deterministic integer seed.
        subskill_id: Specific subskill identifier (01_... to 50_...).
        **kwargs: Optional legacy parameter forwarding.

    Returns:
        Fully-formed question dictionary conforming to the 6-pillar contract.
    """
    if seed is None:
        seed = random.randint(100, 999_999)

    rng = random.Random(seed)

    # Legacy subskill parameter forwarding
    subskill = subskill_id or kwargs.get("subskill")
    if subskill and subskill in ARCHETYPE_BUILDERS:
        builder = ARCHETYPE_BUILDERS[subskill]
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


# Legacy alias
generate_business_sectors = generate

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['02_primary_sector_agricultural_farming_and_crop_cultivation', '03_primary_sector_mining_quarrying_and_mineral_extraction', '04_primary_sector_forestry_and_commercial_timber_harvesting', '05_primary_sector_marine_fishing_and_aquaculture', '07_secondary_sector_food_processing_and_milling_factories', '08_secondary_sector_industrial_construction_and_civil_engineering', '09_secondary_sector_heavy_metal_fabrication_and_assembly', '11_tertiary_sector_wholesale_and_retail_trade_operations', '12_tertiary_sector_commercial_banking_and_financial_services', '13_tertiary_sector_hospitality_tourism_and_recreation', '14_tertiary_sector_transport_logistics_and_freight_warehousing', '15_interdependence_linear_supply_chain_primary_to_secondary_to_tertiary', '16_interdependence_non_linear_backward_and_forward_linkages', '17_interdependence_primary_sector_reliance_on_secondary_machinery', '18_interdependence_secondary_sector_reliance_on_tertiary_services', '19_classifying_business_scenarios_into_primary_secondary_tertiary', '20_economic_contribution_of_the_three_sectors_to_gdp', '22_formal_sector_characteristics_regular_wages_and_bcea_protection', '23_formal_sector_importance_gdp_measurement_and_tax_revenue', '24_informal_sector_definition_unregistered_and_self_employment', '25_informal_sector_characteristics_irregular_earnings_and_long_hours', '26_informal_sector_importance_poverty_alleviation_and_job_creation', '27_informal_sector_types_spaza_shops_street_vendors_and_home_services', '28_contrasting_formal_vs_informal_sectors_across_core_criteria', '29_labor_protection_contrast_bcea_coida_uif_vs_informal_vulnerability', '30_calculating_economic_contribution_formal_gdp_vs_informal_estimates', '31_transition_pathways_supporting_informal_businesses_to_formalize', '32_south_africas_mixed_economy_dual_ownership_structure', '33_public_sector_definition_government_ownership_and_state_organs', '34_public_sector_purpose_public_goods_infrastructure_and_equality', '35_public_sector_three_spheres_national_provincial_and_local_government', '36_state_owned_companies_socs_soes_parastatals_role_in_energy_and_transport', '37_private_sector_definition_private_ownership_and_profit_motive', '38_private_sector_purpose_consumer_choice_innovation_and_wealth_creation', '39_contrasting_public_vs_private_sectors_ownership_aims_and_funding', '40_public_private_partnerships_ppps_definition_and_infrastructure_delivery', '41_privatisation_concept_rationale_and_economic_impact', '43_identifying_public_vs_private_enterprises_from_south_african_cases', '44_cross_classification_matrix_sector_ownership_and_formality_mapping', '45_challenges_faced_by_businesses_in_each_of_the_three_sectors', '47_informal_spaza_shop_supply_links_to_formal_fmcg_manufacturers', '48_state_owned_enterprise_operational_failures_and_private_sector_disruption', '49_municipal_by_laws_and_zoning_regulations_for_informal_traders', '50_master_comprehensive_business_sectors_audit_and_economic_flow_case'])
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
generate_business_sectors = _auto1_wrap_gen(generate_business_sectors)
generate_questions = _auto1_wrap_gen(generate_questions)
generate_single_archetype = _auto1_wrap_gen(generate_single_archetype)
generate_variant = _auto1_wrap_gen(generate_variant)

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
generate_batch = _auto2_wrap_pedagogy(generate_batch)
generate_business_sectors = _auto2_wrap_pedagogy(generate_business_sectors)
generate_questions = _auto2_wrap_pedagogy(generate_questions)
generate_single_archetype = _auto2_wrap_pedagogy(generate_single_archetype)
generate_variant = _auto2_wrap_pedagogy(generate_variant)

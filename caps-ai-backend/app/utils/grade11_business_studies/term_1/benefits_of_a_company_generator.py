"""Grade 11 Business Studies Term 1 Topic 6: Benefits of a company over other forms of ownership.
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

from app.utils.grade11_business_studies.term_1.benefits_of_a_company_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.grade11_business_studies.term_1.benefits_of_a_company_archetypes_26_50 import (
    BUILDERS_26_50,
)
from app.utils.grade11_business_studies.term_1.benefits_of_a_company_legacy_generator import (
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
    """Primary 6-pillar generator dispatcher for Grade 11 Benefits of a Company.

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
        raise KeyError(f"Archetype subskill '{subskill_id}' not found in registry.")
    return ARCHETYPE_BUILDERS[subskill_id](seed)


def generate_variant(seed: int = 101, **kwargs: Any) -> Dict[str, Any]:
    """Variant dispatcher compatible with backend query params."""
    subskill_id = kwargs.get("subskill") or kwargs.get("subskill_id")
    return generate(seed=seed, subskill_id=subskill_id, **kwargs)


def generate_batch(seeds: List[int], subskill_id: Optional[str] = None) -> List[Dict[str, Any]]:
    """Generates a batch of questions across multiple seeds."""
    return [generate(seed=s, subskill_id=subskill_id) for s in seeds]


def generate_questions(seed: int = 101, count: int = 1) -> List[Dict[str, Any]]:
    """Legacy question list interface."""
    return [generate(seed=seed + i) for i in range(count)]


# Legacy router aliases
generate_benefits = generate
generate_benefits_of_a_company = generate

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['02_forms_of_ownership_partnership_characteristics', '03_forms_of_ownership_close_corporation_status', '05_public_company_ltd_characteristics', '06_personal_liability_company_inc_characteristics', '07_state_owned_company_soc_ltd_characteristics', '08_non_profit_company_npc_characteristics', '10_company_benefit_limited_liability', '11_company_benefit_capital_raising_capacity', '14_company_benefit_transferability_of_shares', '16_company_benefit_taxation_allowances_and_deductions', '18_company_challenge_agency_problem_and_conflict', '19_company_challenge_public_disclosure_and_auditing', '20_company_challenge_taxation_burdens', '21_company_challenge_strict_regulatory_compliance', '22_company_formation_procedure_step_by_step', '23_company_naming_legal_requirements', '25_memorandum_of_incorporation_moi_nature_and_role', '26_memorandum_of_incorporation_moi_compulsory_aspects', '27_notice_of_incorporation_content_and_lodging', '28_prospectus_meaning_and_legal_mandate', '29_prospectus_minimum_subscription_clause', '30_initial_public_offering_ipo_mechanisms', '31_secondary_offering_mechanisms', '32_prospectus_compulsory_contents', '33_comparative_liability_sole_trader_vs_company', '34_comparative_continuity_partnership_vs_company', '35_comparative_capital_cc_vs_public_company', '36_comparative_management_sole_proprietor_vs_company', '37_comparative_taxation_sole_trader_vs_company', '38_conversion_sole_proprietor_to_private_company', '39_conversion_partnership_to_personal_liability_company', '40_conversion_private_company_to_public_company', '41_state_owned_company_soc_challenges', '42_non_profit_company_npc_governance', '43_director_personal_liability_reckless_trading', '48_corporate_governance_king_iv_alignment', '49_strategic_ownership_selection_for_growth', '50_master_company_incorporation_and_governance_synthesis'])
_AUTO1_DOMAIN = 'Business Studies'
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

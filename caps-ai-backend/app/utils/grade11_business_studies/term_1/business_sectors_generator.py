"""Grade 11 Business Studies Term 1 Topic 5: Business sectors.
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

from app.utils.grade11_business_studies.term_1.business_sectors_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.grade11_business_studies.term_1.business_sectors_archetypes_26_50 import (
    BUILDERS_26_50,
)
from app.utils.grade11_business_studies.term_1.business_sectors_legacy_generator import (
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
    """Primary 6-pillar generator dispatcher for Grade 11 Business Sectors.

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
generate_sectors = generate
generate_business_sectors = generate

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['02_primary_sector_key_industries', '06_secondary_sector_key_industries', '10_tertiary_sector_key_industries', '14_forward_linkages_concept_and_mechanisms', '15_forward_linkage_forestry_to_timber_to_retail', '16_forward_linkage_agriculture_to_food_processing_to_retail', '17_forward_linkage_mining_to_smelting_to_industrial', '18_backward_linkages_concept_and_mechanisms', '22_interdependence_within_primary_sector', '23_interdependence_within_secondary_sector', '25_intersectoral_synergy_and_bottleneck_risks', '26_public_sector_meaning_and_purpose', '27_private_sector_meaning_and_purpose', '28_public_vs_private_sector_comparative_roles', '29_public_private_partnerships_ppp_infrastructure', '30_formal_sector_meaning_and_characteristics', '31_informal_sector_meaning_and_characteristics', '32_informal_sector_socio_economic_role', '33_informal_sector_challenges', '34_transition_from_informal_to_formal_sector', '35_primary_sector_value_addition_beneficiation', '38_petrol_station_case_intersectoral_linkages', '39_textile_and_apparel_case_sector_classification', '40_mining_and_metallurgy_case_sector_classification', '41_citrus_and_beverage_case_sector_classification', '46_sectoral_gdp_contribution_analysis', '47_sectoral_employment_absorption_capacity', '48_sustainable_practices_across_three_sectors', '49_government_support_programmes_across_sectors', '50_master_intersectoral_value_chain_synthesis'])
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

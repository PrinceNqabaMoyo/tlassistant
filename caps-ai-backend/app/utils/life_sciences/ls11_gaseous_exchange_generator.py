"""Grade 11 Life Sciences: Gaseous Exchange Question Generator.

Fully aligned with South African National Curriculum Standards:
- Grade 11 Term 3 Topic: Gaseous exchange
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Vector 2D / Graph diagram specs (inline SVG diagrams with seed variation) and curated plates.
- Zero LLM calls, 100% deterministic SymPy/Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_gaseous_exchange_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls11_gaseous_exchange_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    # Legacy 5 subskills
    "alveolus_gas_exchange_anatomy": "16_alveolus_microscopic_anatomy_curated_plate_identification",
    "exchange_surface_requirements": "02_requirements_efficient_gas_exchange_surface_ficks_law",
    "breathing_ventilation_mechanics": "19_inhalation_mechanics_diaphragm_flattening_intercostal_contraction",
    "gas_transport_mechanisms": "27_oxygen_transport_in_blood_oxyhaemoglobin_reversible_binding",
    "homeostatic_co2_control": "32_homeostatic_control_of_breathing_chemoreceptors_medulla_oblongata",
    # Additional common aliases
    "alveolus": "16_alveolus_microscopic_anatomy_curated_plate_identification",
    "alveolus_anatomy": "16_alveolus_microscopic_anatomy_curated_plate_identification",
    "alveolus_gas_exchange": "16_alveolus_microscopic_anatomy_curated_plate_identification",
    "ventilation": "19_inhalation_mechanics_diaphragm_flattening_intercostal_contraction",
    "ventilation_mechanics": "19_inhalation_mechanics_diaphragm_flattening_intercostal_contraction",
    "bell_jar": "22_bell_jar_breathing_model_mechanics_and_structural_analogues",
    "bell_jar_model": "22_bell_jar_breathing_model_mechanics_and_structural_analogues",
    "limewater": "25_two_flask_limewater_apparatus_investigation_co2_enrichment",
    "limewater_test": "25_two_flask_limewater_apparatus_investigation_co2_enrichment",
    "gas_transport": "27_oxygen_transport_in_blood_oxyhaemoglobin_reversible_binding",
    "oxygen_transport": "27_oxygen_transport_in_blood_oxyhaemoglobin_reversible_binding",
    "carbon_dioxide_transport": "29_carbon_dioxide_transport_bicarbonate_ions_carbonic_anhydrase",
    "homeostasis": "32_homeostatic_control_of_breathing_chemoreceptors_medulla_oblongata",
    "breathing_homeostasis": "32_homeostatic_control_of_breathing_chemoreceptors_medulla_oblongata",
    "spirometry": "38_spirometer_trace_analysis_tidal_volume_vital_capacity",
    "lung_volumes": "38_spirometer_trace_analysis_tidal_volume_vital_capacity",
    "emphysema": "41_emphysema_pathology_alveolar_septa_destruction_surface_area_loss",
}


def _resolve_subskill(subskill: Optional[str], seed: int) -> str:
    if not subskill or subskill in ("mixed", "auto", "compound", "all"):
        return ORDERED_SUBSKILLS[seed % len(ORDERED_SUBSKILLS)]

    if subskill in BUILDERS:
        return subskill

    if subskill in LEGACY_ALIASES:
        return LEGACY_ALIASES[subskill]

    s_clean = subskill.strip().lower()
    for k in ORDERED_SUBSKILLS:
        if s_clean == k.lower():
            return k
    for k in ORDERED_SUBSKILLS:
        if s_clean in k.lower():
            return k

    # Numerical matching (e.g. "1" or "01")
    if s_clean.isdigit():
        num = int(s_clean)
        if 1 <= num <= len(ORDERED_SUBSKILLS):
            return ORDERED_SUBSKILLS[num - 1]

    return ORDERED_SUBSKILLS[seed % len(ORDERED_SUBSKILLS)]


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Central entry point complying with the 6-pillar contract."""
    r = random.Random(seed)
    actual_seed = seed if seed is not None else r.randint(1, 1_000_000_000)

    chosen_subskill = _resolve_subskill(subskill, actual_seed)
    builder_fn = BUILDERS[chosen_subskill]

    question = builder_fn(actual_seed, mode=mode)
    question["difficulty"] = difficulty
    return question


def generate_batch(
    count: int = 10,
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    r = random.Random(seed)
    base_seed = seed if seed is not None else r.randint(1, 1_000_000_000)
    return [
        generate(subskill=subskill, difficulty=difficulty, mode=mode, seed=base_seed + i, **kwargs)
        for i in range(count)
    ]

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

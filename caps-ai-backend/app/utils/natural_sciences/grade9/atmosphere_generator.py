"""Grade 9 Natural Sciences: Term 4 - The Atmosphere Generator.
100% Aligned with South African National Curriculum Standards.
Grounded directly in curriculum_docs_auto/NaturalSciences_Gr9/Term 4/04. Atmosphere.md.
50 Distinct Semantic Archetypes (01 to 50).
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from .atmosphere_archetypes_01_25 import BUILDERS_01_25
from .atmosphere_archetypes_26_50 import BUILDERS_26_50

CURRICULUM_DOC = "curriculum_docs_auto/NaturalSciences_Gr9/Term 4/04. Atmosphere.md"

ARCHETYPE_BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = SUBSKILLS


def generate(
    subskill: Optional[str] = None,
    count: int = 1,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Generate questions for The Atmosphere.

    Returns a list of question dicts adhering to the 6-pillar contract.
    """
    rng = random.Random(seed) if seed is not None else random.Random()
    results: List[Dict[str, Any]] = []

    for _ in range(max(1, count)):
        chosen_subskill = subskill
        if not chosen_subskill or chosen_subskill not in ARCHETYPE_BUILDERS:
            chosen_subskill = rng.choice(SUBSKILLS)
        builder = ARCHETYPE_BUILDERS[chosen_subskill]
        q = builder(rng)
        # Ensure common metadata
        q.setdefault("grade", 9)
        q.setdefault("subject", "Natural Sciences")
        q.setdefault("term", 4)
        q.setdefault("topic", "The atmosphere")
        results.append(q)

    return results


def generate_question(
    subskill: Optional[str] = None,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Single question generation entry point."""
    return generate(subskill=subskill, count=1, seed=seed, **kwargs)[0]

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['02_atmospheric_pressure_gravitational_density_gradient', '04_five_thermal_layers_vertical_sequence', '06_troposphere_weather_engine_convection_and_clouds', '07_stratosphere_temperature_inversion_and_stability', '08_ozone_layer_formation_chapman_photochemical_cycle', '09_ozone_shielding_uv_b_and_uv_c_radiation_protection', '10_cfcs_chlorofluorocarbons_catalytic_ozone_depletion', '11_antarctic_ozone_hole_polar_stratospheric_clouds', '12_montreal_protocol_international_treaty_and_recovery', '15_noctilucent_clouds_polar_mesospheric_ice_crystals', '17_ionosphere_plasma_layer_and_am_radio_skip', '20_exosphere_transition_to_interplanetary_vacuum', '21_incoming_solar_radiation_insolation_spectrum', '23_terrestrial_radiation_outgoing_longwave_infrared', '24_natural_greenhouse_effect_life_sustaining_equilibrium', '25_greenhouse_gases_infrared_absorption_molecular_vibrations', '26_water_vapor_most_abundant_natural_greenhouse_gas', '29_nitrous_oxide_agricultural_fertilizers_and_emissions', '30_enhanced_greenhouse_effect_anthropogenic_global_warming', '31_fossil_fuel_combustion_carbon_cycle_imbalance', '32_deforestation_loss_of_photosynthetic_carbon_sinks', '33_keeling_curve_exponential_co2_rise_since_industrial_era', '35_polar_ice_sheet_melting_and_sea_level_rise_physics', '36_positive_climate_feedback_ice_albedo_feedback_loop', '37_positive_climate_feedback_permafrost_thaw_methane_release', '38_droughts_and_heatwaves_southern_african_climate_impacts', '41_carbon_footprint_measurement_individual_and_national', '43_energy_efficiency_led_lighting_and_building_insulation', '44_carbon_capture_and_geological_storage_technologies', '45_reforestation_and_ecosystem_restoration_carbon_sinks', '46_paris_agreement_and_cop_international_climate_treaties', '48_photochemical_smog_tropospheric_ozone_and_nox', '49_acid_rain_sulfur_dioxide_and_nitrogen_oxides_chemistry'])
_AUTO1_DOMAIN = 'Natural Sciences'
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
generate_question = _auto1_wrap_gen(generate_question)

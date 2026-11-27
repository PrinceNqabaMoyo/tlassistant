"""Grade 9 Natural Sciences: Term 4 - Birth life and the death of a star Generator.
100% Aligned with South African National Curriculum Standards.
Grounded directly in curriculum_docs_auto/NaturalSciences_Gr9/Term 3/04. Birth life and the death of a star.md.
50 Distinct Semantic Archetypes (01 to 50).
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from .stellar_evolution_archetypes_01_25 import BUILDERS_01_25
from .stellar_evolution_archetypes_26_50 import BUILDERS_26_50

CURRICULUM_DOC = "curriculum_docs_auto/NaturalSciences_Gr9/Term 3/04. Birth life and the death of a star.md"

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
    """Generate questions for Birth life and the death of a star.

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
        q.setdefault("topic", "Birth life and the death of a star")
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
_AUTO1_STATIC_SUBSKILLS = set(['04_core_temperature_ignition_threshold', '05_thermonuclear_fusion_hydrogen_to_helium', '08_star_mass_and_lifespan_inverse_relationship', '10_star_color_and_surface_temperature_law', '11_rigel_vs_betelgeuse_color_comparison', '12_light_year_definition_and_astronomical_distance', '14_proxima_centauri_distance_calculation', '15_stellar_winds_and_protoplanetary_disk_clearing', '16_orion_nebula_southern_sky_observation', '17_pillars_of_creation_stellar_nursery', '18_corona_australis_star_forming_region', '19_low_mass_star_hydrogen_exhaustion_core_contraction', '20_red_giant_expansion_and_cooling', '21_helium_fusion_triple_alpha_process', '22_planetary_nebula_outer_envelope_ejection', '23_white_dwarf_dense_carbon_oxygen_core', '24_white_dwarf_density_and_size_comparison', '25_black_dwarf_ultimate_cooling_endpoint', '27_red_supergiant_multishell_fusion', '28_iron_core_nuclear_energy_sink', '29_core_collapse_catastrophic_gravitational_implosion', '30_supernova_type_ii_cosmic_explosion', '32_chemical_enrichment_of_interstellar_medium', '33_neutron_star_formation_and_extreme_density', '34_pulsar_rotating_magnetic_neutron_star', '36_event_horizon_and_schwarzschild_radius', '37_singularity_concept_infinite_density', '38_hertzsprung_russell_diagram_axes_and_structure', '39_hr_diagram_main_sequence_diagonal_band', '40_hr_diagram_giant_and_supergiant_regions', '41_hr_diagram_white_dwarf_region', '42_sun_position_and_future_track_on_hr_diagram', '43_stellar_magnitude_apparent_vs_absolute', '44_spectral_classification_obafgkm_sequence', '45_parallax_and_astronomical_distance_measurement', '46_nuclear_fusion_mass_deficit_einstein_relation', '47_solar_radiation_pressure_and_coronal_mass_ejection', '48_salt_sutherland_astronomical_observatory', '49_meerkat_and_ska_radio_astronomy_in_karoo', '50_cosmic_recycling_and_stellar_generations'])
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

"""Grade 12 Life Sciences: Human Responses to the Environment 50-Archetype Generator.

Central Coordinator Module
Grounding: curriculum_docs_auto/LifeSciences_Gr12/Term 2/01. Human responses to the environment.md

Exposes 50 distinct semantic subskills:
- 01_nervous_vs_endocrine_coordination_comparison to 25_curated_plate_eye_blind_spot_and_optic_nerve
- 26_accommodation_distant_vision_mechanics to 50_hearing_loss_conductive_vs_sensorineural
Includes 16 Campbell Curated Plate subskills across 'human_eye' and 'human_ear' with dynamic pin isolation,
and 34 Vector 2D / Graph inline SVG subskills.
Zero synthetic shims. Fully compliant with 6-pillar CAPS generator contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

# Import builders 01-25
from app.utils.life_sciences.ls12_human_responses_environment_archetypes_01_25 import (
    archetype_01_nervous_vs_endocrine_coordination_comparison,
    archetype_02_cns_protection_cranium_meninges_csf,
    archetype_03_cerebrum_hemispheres_and_voluntary_functions,
    archetype_04_corpus_callosum_interhemispheric_integration,
    archetype_05_cerebellum_motor_coordination_and_muscle_tone,
    archetype_06_medulla_oblongata_vital_autonomic_centres,
    archetype_07_hypothalamus_homeostatic_regulatory_hub,
    archetype_08_spinal_cord_cytoarchitecture_grey_vs_white_matter,
    archetype_09_autonomic_nervous_system_sympathetic_vs_parasympathetic,
    archetype_10_neuron_structural_types_motor_sensory_interneuron,
    archetype_11_myelin_sheath_schwann_cells_saltatory_conduction,
    archetype_12_synapse_neurotransmitter_physiology,
    archetype_13_reflex_arc_five_component_pathway,
    archetype_14_reflex_action_vs_voluntary_action_protective_value,
    archetype_15_dorsal_vs_ventral_root_lesion_diagnostics,
    archetype_16_alzheimers_disease_etiology_and_pathology,
    archetype_17_multiple_sclerosis_autoimmune_demyelination,
    archetype_18_curated_plate_eye_cornea,
    archetype_19_curated_plate_eye_iris_and_pupil,
    archetype_20_curated_plate_eye_biconvex_lens,
    archetype_21_curated_plate_eye_ciliary_body_and_ligaments,
    archetype_22_curated_plate_eye_sclera_and_choroid,
    archetype_23_curated_plate_eye_retina_photoreceptors,
    archetype_24_curated_plate_eye_fovea_centralis,
    archetype_25_curated_plate_eye_blind_spot_and_optic_nerve,
)

# Import builders 26-50
from app.utils.life_sciences.ls12_human_responses_environment_archetypes_26_50 import (
    archetype_26_accommodation_distant_vision_mechanics,
    archetype_27_accommodation_near_vision_mechanics,
    archetype_28_accommodation_loss_presbyopia_aging,
    archetype_29_pupillary_reflex_bright_light_miosis,
    archetype_30_pupillary_reflex_dim_light_mydriasis,
    archetype_31_myopia_short_sightedness_etiology_and_correction,
    archetype_32_hypermetropia_long_sightedness_etiology_and_correction,
    archetype_33_astigmatism_corneal_curvature_irregularity,
    archetype_34_cataracts_lens_protein_opacification,
    archetype_35_curated_plate_ear_pinna,
    archetype_36_curated_plate_ear_auditory_canal,
    archetype_37_curated_plate_ear_tympanic_membrane,
    archetype_38_curated_plate_ear_ossicles,
    archetype_39_curated_plate_ear_eustachian_tube,
    archetype_40_curated_plate_ear_cochlea,
    archetype_41_curated_plate_ear_semicircular_canals,
    archetype_42_curated_plate_ear_auditory_nerve,
    archetype_43_hearing_transduction_pathway_step_by_step,
    archetype_44_cochlear_hair_cell_mechanotransduction,
    archetype_45_round_window_pressure_relief_dissipation,
    archetype_46_dynamic_balance_semicircular_canals_cristae,
    archetype_47_static_balance_maculae_otoliths_gravity,
    archetype_48_equilibrium_integration_cerebellar_posture_control,
    archetype_49_otitis_media_middle_ear_infection_and_grommets,
    archetype_50_hearing_loss_conductive_vs_sensorineural,
)

BUILDERS: Dict[str, Any] = {
    # 01-25
    "01_nervous_vs_endocrine_coordination_comparison": archetype_01_nervous_vs_endocrine_coordination_comparison,
    "02_cns_protection_cranium_meninges_csf": archetype_02_cns_protection_cranium_meninges_csf,
    "03_cerebrum_hemispheres_and_voluntary_functions": archetype_03_cerebrum_hemispheres_and_voluntary_functions,
    "04_corpus_callosum_interhemispheric_integration": archetype_04_corpus_callosum_interhemispheric_integration,
    "05_cerebellum_motor_coordination_and_muscle_tone": archetype_05_cerebellum_motor_coordination_and_muscle_tone,
    "06_medulla_oblongata_vital_autonomic_centres": archetype_06_medulla_oblongata_vital_autonomic_centres,
    "07_hypothalamus_homeostatic_regulatory_hub": archetype_07_hypothalamus_homeostatic_regulatory_hub,
    "08_spinal_cord_cytoarchitecture_grey_vs_white_matter": archetype_08_spinal_cord_cytoarchitecture_grey_vs_white_matter,
    "09_autonomic_nervous_system_sympathetic_vs_parasympathetic": archetype_09_autonomic_nervous_system_sympathetic_vs_parasympathetic,
    "10_neuron_structural_types_motor_sensory_interneuron": archetype_10_neuron_structural_types_motor_sensory_interneuron,
    "11_myelin_sheath_schwann_cells_saltatory_conduction": archetype_11_myelin_sheath_schwann_cells_saltatory_conduction,
    "12_synapse_neurotransmitter_physiology": archetype_12_synapse_neurotransmitter_physiology,
    "13_reflex_arc_five_component_pathway": archetype_13_reflex_arc_five_component_pathway,
    "14_reflex_action_vs_voluntary_action_protective_value": archetype_14_reflex_action_vs_voluntary_action_protective_value,
    "15_dorsal_vs_ventral_root_lesion_diagnostics": archetype_15_dorsal_vs_ventral_root_lesion_diagnostics,
    "16_alzheimers_disease_etiology_and_pathology": archetype_16_alzheimers_disease_etiology_and_pathology,
    "17_multiple_sclerosis_autoimmune_demyelination": archetype_17_multiple_sclerosis_autoimmune_demyelination,
    "18_curated_plate_eye_cornea": archetype_18_curated_plate_eye_cornea,
    "19_curated_plate_eye_iris_and_pupil": archetype_19_curated_plate_eye_iris_and_pupil,
    "20_curated_plate_eye_biconvex_lens": archetype_20_curated_plate_eye_biconvex_lens,
    "21_curated_plate_eye_ciliary_body_and_ligaments": archetype_21_curated_plate_eye_ciliary_body_and_ligaments,
    "22_curated_plate_eye_sclera_and_choroid": archetype_22_curated_plate_eye_sclera_and_choroid,
    "23_curated_plate_eye_retina_photoreceptors": archetype_23_curated_plate_eye_retina_photoreceptors,
    "24_curated_plate_eye_fovea_centralis": archetype_24_curated_plate_eye_fovea_centralis,
    "25_curated_plate_eye_blind_spot_and_optic_nerve": archetype_25_curated_plate_eye_blind_spot_and_optic_nerve,
    # 26-50
    "26_accommodation_distant_vision_mechanics": archetype_26_accommodation_distant_vision_mechanics,
    "27_accommodation_near_vision_mechanics": archetype_27_accommodation_near_vision_mechanics,
    "28_accommodation_loss_presbyopia_aging": archetype_28_accommodation_loss_presbyopia_aging,
    "29_pupillary_reflex_bright_light_miosis": archetype_29_pupillary_reflex_bright_light_miosis,
    "30_pupillary_reflex_dim_light_mydriasis": archetype_30_pupillary_reflex_dim_light_mydriasis,
    "31_myopia_short_sightedness_etiology_and_correction": archetype_31_myopia_short_sightedness_etiology_and_correction,
    "32_hypermetropia_long_sightedness_etiology_and_correction": archetype_32_hypermetropia_long_sightedness_etiology_and_correction,
    "33_astigmatism_corneal_curvature_irregularity": archetype_33_astigmatism_corneal_curvature_irregularity,
    "34_cataracts_lens_protein_opacification": archetype_34_cataracts_lens_protein_opacification,
    "35_curated_plate_ear_pinna": archetype_35_curated_plate_ear_pinna,
    "36_curated_plate_ear_auditory_canal": archetype_36_curated_plate_ear_auditory_canal,
    "37_curated_plate_ear_tympanic_membrane": archetype_37_curated_plate_ear_tympanic_membrane,
    "38_curated_plate_ear_ossicles": archetype_38_curated_plate_ear_ossicles,
    "39_curated_plate_ear_eustachian_tube": archetype_39_curated_plate_ear_eustachian_tube,
    "40_curated_plate_ear_cochlea": archetype_40_curated_plate_ear_cochlea,
    "41_curated_plate_ear_semicircular_canals": archetype_41_curated_plate_ear_semicircular_canals,
    "42_curated_plate_ear_auditory_nerve": archetype_42_curated_plate_ear_auditory_nerve,
    "43_hearing_transduction_pathway_step_by_step": archetype_43_hearing_transduction_pathway_step_by_step,
    "44_cochlear_hair_cell_mechanotransduction": archetype_44_cochlear_hair_cell_mechanotransduction,
    "45_round_window_pressure_relief_dissipation": archetype_45_round_window_pressure_relief_dissipation,
    "46_dynamic_balance_semicircular_canals_cristae": archetype_46_dynamic_balance_semicircular_canals_cristae,
    "47_static_balance_maculae_otoliths_gravity": archetype_47_static_balance_maculae_otoliths_gravity,
    "48_equilibrium_integration_cerebellar_posture_control": archetype_48_equilibrium_integration_cerebellar_posture_control,
    "49_otitis_media_middle_ear_infection_and_grommets": archetype_49_otitis_media_middle_ear_infection_and_grommets,
    "50_hearing_loss_conductive_vs_sensorineural": archetype_50_hearing_loss_conductive_vs_sensorineural,
}

SUBSKILLS: List[Dict[str, Any]] = [
    {"id": sid, "name": sid.replace("_", " ").title()}
    for sid in BUILDERS.keys()
]

LEGACY_ALIASES: Dict[str, str] = {
    f"subskill_{i}": sid for i, sid in enumerate(BUILDERS.keys(), start=1)
}
# Map domain aliases
LEGACY_ALIASES.update({
    "human_eye": "18_curated_plate_eye_cornea",
    "eye": "20_curated_plate_eye_biconvex_lens",
    "accommodation": "26_accommodation_distant_vision_mechanics",
    "pupillary_reflex": "29_pupillary_reflex_bright_light_miosis",
    "eye_defects": "31_myopia_short_sightedness_etiology_and_correction",
    "human_ear": "40_curated_plate_ear_cochlea",
    "ear": "37_curated_plate_ear_tympanic_membrane",
    "hearing_pathway": "43_hearing_transduction_pathway_step_by_step",
    "balance_mechanism": "46_dynamic_balance_semicircular_canals_cristae",
    "ear_defects": "49_otitis_media_middle_ear_infection_and_grommets",
    "reflex_arc": "13_reflex_arc_five_component_pathway",
    "brain_functions": "03_cerebrum_hemispheres_and_voluntary_functions",
    "nervous_divisions": "09_autonomic_nervous_system_sympathetic_vs_parasympathetic",
})


def get_subskills() -> List[Dict[str, Any]]:
    return SUBSKILLS


def generate(
    subskill: Optional[str] = None,
    subskill_id: Optional[str] = None,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Central entry point for Grade 12 Life Sciences: Human Responses to the Environment."""
    if seed is None:
        seed = random.randint(1, 1_000_000)

    target = subskill or subskill_id or kwargs.get("archetype")
    if target in ("mixed", "auto", "default", None, ""):
        rng = random.Random(seed)
        target = rng.choice(list(BUILDERS.keys()))
    elif target in LEGACY_ALIASES:
        target = LEGACY_ALIASES[target]

    if target not in BUILDERS:
        target = list(BUILDERS.keys())[0]

    builder = BUILDERS[target]
    result = builder(seed)
    result["seed"] = seed
    return result


def generate_variant(subskill_id: str, seed: int) -> Dict[str, Any]:
    return generate(subskill=subskill_id, seed=seed)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['06_medulla_oblongata_vital_autonomic_centres', '08_spinal_cord_cytoarchitecture_grey_vs_white_matter', '14_reflex_action_vs_voluntary_action_protective_value', '16_alzheimers_disease_etiology_and_pathology', '17_multiple_sclerosis_autoimmune_demyelination', '28_accommodation_loss_presbyopia_aging', '29_pupillary_reflex_bright_light_miosis', '30_pupillary_reflex_dim_light_mydriasis', '31_myopia_short_sightedness_etiology_and_correction', '32_hypermetropia_long_sightedness_etiology_and_correction', '33_astigmatism_corneal_curvature_irregularity', '34_cataracts_lens_protein_opacification', '43_hearing_transduction_pathway_step_by_step', '44_cochlear_hair_cell_mechanotransduction', '45_round_window_pressure_relief_dissipation', '48_equilibrium_integration_cerebellar_posture_control', '49_otitis_media_middle_ear_infection_and_grommets'])
_AUTO1_DOMAIN = 'Life Sciences'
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
generate_variant = _auto1_wrap_gen(generate_variant)

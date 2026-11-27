"""Grade 11 Life Sciences: Human Impact on the Environment Topic Generator.

Central router coordinating 50 distinct semantic subskills across:
- Atmosphere & climate change (greenhouse effect, global warming, carbon footprint, ozone layer)
- Water availability (scarcity in SA, dams, wetlands, alien trees, conservation solutions)
- Water quality (eutrophication, acid mine drainage, thermal pollution, miniSASS, purification)
- Food security (pillars, population pressure, soil erosion, biomagnification, sustainable farming, GM crops)
- Loss of biodiversity (ecosystem services, habitat fragmentation, poaching, alien invasives, biocontrol, CITES)
- Solid waste disposal (sanitary landfills, leachate, methane harvesting, 5 Rs waste hierarchy, recycling reclaimers, nuclear waste, EIA)

Complies with 6-Pillar Generator Contract, Zero-Shim Rule, and Zero-Leak Diagram Policy.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences.ls11_human_impact_environment_archetypes_01_25 import (
    build_subskill_01,
    build_subskill_02,
    build_subskill_03,
    build_subskill_04,
    build_subskill_05,
    build_subskill_06,
    build_subskill_07,
    build_subskill_08,
    build_subskill_09,
    build_subskill_10,
    build_subskill_11,
    build_subskill_12,
    build_subskill_13,
    build_subskill_14,
    build_subskill_15,
    build_subskill_16,
    build_subskill_17,
    build_subskill_18,
    build_subskill_19,
    build_subskill_20,
    build_subskill_21,
    build_subskill_22,
    build_subskill_23,
    build_subskill_24,
    build_subskill_25,
)
from app.utils.life_sciences.ls11_human_impact_environment_archetypes_26_50 import (
    build_subskill_26,
    build_subskill_27,
    build_subskill_28,
    build_subskill_29,
    build_subskill_30,
    build_subskill_31,
    build_subskill_32,
    build_subskill_33,
    build_subskill_34,
    build_subskill_35,
    build_subskill_36,
    build_subskill_37,
    build_subskill_38,
    build_subskill_39,
    build_subskill_40,
    build_subskill_41,
    build_subskill_42,
    build_subskill_43,
    build_subskill_44,
    build_subskill_45,
    build_subskill_46,
    build_subskill_47,
    build_subskill_48,
    build_subskill_49,
    build_subskill_50,
)

BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_greenhouse_effect_radiation_balance": build_subskill_01,
    "02_greenhouse_gas_sources_eskom": build_subskill_02,
    "03_global_warming_temperature_trends": build_subskill_03,
    "04_carbon_footprint_calculation": build_subskill_04,
    "05_deforestation_impacts": build_subskill_05,
    "06_global_warming_consequences": build_subskill_06,
    "07_ocean_acidification": build_subskill_07,
    "08_ozone_layer_stratosphere_vs_troposphere": build_subskill_08,
    "09_ozone_depletion_cfc_mechanism": build_subskill_09,
    "10_ozone_depletion_consequences": build_subskill_10,
    "11_montreal_protocol_international_action": build_subskill_11,
    "12_carbon_sink_and_tax_policy": build_subskill_12,
    "13_south_africa_water_scarcity": build_subskill_13,
    "14_dam_construction_impacts": build_subskill_14,
    "15_wetland_destruction_and_sponge_effect": build_subskill_15,
    "16_agricultural_over_irrigation": build_subskill_16,
    "17_alien_plant_invasion_water_loss": build_subskill_17,
    "18_water_conservation_solutions": build_subskill_18,
    "19_water_pollutants_overview": build_subskill_19,
    "20_eutrophication_mechanism": build_subskill_20,
    "21_eutrophication_graph_interpretation": build_subskill_21,
    "22_acid_mine_drainage_chemistry": build_subskill_22,
    "23_thermal_pollution_aquatic": build_subskill_23,
    "24_minisass_macroinvertebrate_bioindicators": build_subskill_24,
    "25_water_purification_stages": build_subskill_25,
    "26_food_security_definition_pillars": build_subskill_26,
    "27_threats_population_growth_and_drought": build_subskill_27,
    "28_soil_degradation_and_erosion": build_subskill_28,
    "29_pesticides_biomagnification_bioaccumulation": build_subskill_29,
    "30_sustainable_agriculture_practices": build_subskill_30,
    "31_integrated_pest_management_ipm": build_subskill_31,
    "32_genetically_modified_crops": build_subskill_32,
    "33_food_loss_and_waste_supply_chain": build_subskill_33,
    "34_biodiversity_values_ecosystem_services": build_subskill_34,
    "35_habitat_destruction_fragmentation": build_subskill_35,
    "36_poaching_wildlife_trade": build_subskill_36,
    "37_alien_invasive_species_impacts": build_subskill_37,
    "38_biological_control_alien_weeds": build_subskill_38,
    "39_traditional_medicine_muthi_trade": build_subskill_39,
    "40_conservation_in_situ_vs_ex_situ": build_subskill_40,
    "41_cites_and_anti_poaching_legislation": build_subskill_41,
    "42_ecotourism_community_conservation": build_subskill_42,
    "43_waste_generation_and_types": build_subskill_43,
    "44_landfill_anatomy_and_leachate": build_subskill_44,
    "45_landfill_methane_harvesting": build_subskill_45,
    "46_waste_management_hierarchy_5rs": build_subskill_46,
    "47_recycling_economics_and_informal_waste_pickers": build_subskill_47,
    "48_nuclear_waste_disposal_koeberg_vaalputs": build_subskill_48,
    "49_carbon_tax_polluter_pays_principle": build_subskill_49,
    "50_environmental_impact_assessment_eia": build_subskill_50,
}

SUBSKILLS: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "greenhouse_effect": "01_greenhouse_effect_radiation_balance",
    "global_warming": "03_global_warming_temperature_trends",
    "carbon_footprint": "04_carbon_footprint_calculation",
    "ozone_depletion": "09_ozone_depletion_cfc_mechanism",
    "water_scarcity": "13_south_africa_water_scarcity",
    "wetlands": "15_wetland_destruction_and_sponge_effect",
    "eutrophication": "20_eutrophication_mechanism",
    "acid_mine_drainage": "22_acid_mine_drainage_chemistry",
    "minisass": "24_minisass_macroinvertebrate_bioindicators",
    "food_security": "26_food_security_definition_pillars",
    "biomagnification": "29_pesticides_biomagnification_bioaccumulation",
    "sustainable_agriculture": "30_sustainable_agriculture_practices",
    "gm_crops": "32_genetically_modified_crops",
    "biodiversity": "34_biodiversity_values_ecosystem_services",
    "alien_invasives": "37_alien_invasive_species_impacts",
    "biocontrol": "38_biological_control_alien_weeds",
    "cites": "41_cites_and_anti_poaching_legislation",
    "landfills": "44_landfill_anatomy_and_leachate",
    "waste_hierarchy": "46_waste_management_hierarchy_5rs",
    "nuclear_waste": "48_nuclear_waste_disposal_koeberg_vaalputs",
}


def get_subskills() -> List[str]:
    """Returns all 50 registered subskill identifiers."""
    return list(SUBSKILLS)


def generate(subskill: Optional[str] = None, seed: Optional[int] = None, **kwargs: Any) -> Dict[str, Any]:
    """Central entry point implementing the 6-pillar question generator contract."""
    if seed is None:
        seed = random.randint(1, 1000000)

    target_sub = subskill or kwargs.get("subskill_id") or kwargs.get("archetype")
    if target_sub is None or str(target_sub).strip().lower() in ("all", "mixed", "compound", "default", ""):
        rng = random.Random(seed)
        target_sub = rng.choice(SUBSKILLS)

    resolved_subskill = LEGACY_ALIASES.get(str(target_sub), str(target_sub))
    builder = BUILDERS.get(resolved_subskill)
    if not builder:
        t_low = resolved_subskill.strip().lower()
        matched = next((k for k in SUBSKILLS if t_low == k.lower() or t_low in k.lower()), None)
        if matched:
            resolved_subskill = matched
            builder = BUILDERS[matched]
        else:
            builder = BUILDERS[SUBSKILLS[0]]
            resolved_subskill = SUBSKILLS[0]

    question_data = builder(seed)

    # Normalize list-of-dict hints into clean 3-tier string dict
    raw_hints = question_data.get("hints")
    clean_hints: Dict[str, str] = {}
    if isinstance(raw_hints, list):
        for idx, h in enumerate(raw_hints[:3], start=1):
            if isinstance(h, dict):
                clean_hints[f"tier_{idx}"] = str(h.get("text") or h.get("hint") or h.get("content") or "").strip()
            else:
                clean_hints[f"tier_{idx}"] = str(h).strip()
    elif isinstance(raw_hints, dict):
        clean_hints = {str(k): str(v) for k, v in raw_hints.items()}

    # Normalize marking_schema list into 6-pillar marking_points dict & [M]/[A] memo steps
    raw_ms = question_data.get("marking_schema")
    marking_points: List[Dict[str, Any]] = []
    if isinstance(raw_ms, list):
        for idx, pt in enumerate(raw_ms, start=1):
            if isinstance(pt, dict):
                desc = str(pt.get("description") or pt.get("desc") or pt.get("criterion") or f"Criterion {idx}").strip()
                pts = int(pt.get("points") or pt.get("marks") or 1)
                marking_points.append({"id": f"mp{idx}", "desc": desc, "marks": pts, "editable": True})
    elif isinstance(raw_ms, dict) and isinstance(raw_ms.get("marking_points"), list):
        marking_points = raw_ms["marking_points"]

    total_marks = sum(int(p.get("marks", 1)) for p in marking_points) if marking_points else 3
    step_lines = []
    canonical_steps = []
    for idx, p in enumerate(marking_points):
        m_tag = f"{p['marks']}A" if idx == len(marking_points) - 1 else f"{p['marks']}M"
        step_lines.append(f"**Step {idx + 1} [{m_tag}]:** {p['desc']}")
        canonical_steps.append({"step": idx + 1, "justification": p["desc"], "to_latex": p["desc"][:120]})
    worked_sol = "\n".join(step_lines) + f"\n\n**Verified Synthesis:** {question_data['correct_answer']}" if step_lines else question_data["correct_answer"]

    # Standard 6-pillar envelope
    payload: Dict[str, Any] = {
        "grade": 11,
        "subject": "Life Sciences",
        "topic": "Human impact on the environment",
        "subskill": resolved_subskill,
        "subskill_id": resolved_subskill,
        "seed": seed,
        "mode": f"elementary_{resolved_subskill}",
        "term": 4,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 5,
        "marks": total_marks,
        "title": question_data.get("title", "Human Impact on the Environment"),
        "question_text": question_data["question_text"],
        "marking_schema": {
            "total_marks": total_marks,
            "marking_points": marking_points,
            "carry_forward_rule": "consequential_accuracy",
        },
        "hints": clean_hints if clean_hints else raw_hints,
        "correct_answer": question_data["correct_answer"],
        "expected_answer": question_data["correct_answer"],
        "worked_solution": worked_sol,
        "canonical_solution": {"steps": canonical_steps} if canonical_steps else worked_sol,
        "diagram_spec": question_data.get("diagram_spec"),
        "misconception_tags": [
            "greenhouse_vs_ozone_confusion",
            "bioaccumulation_vs_biomagnification",
            "algae_oxygen_consumption_fallacy",
            "point_vs_nonpoint_pollution",
            "5rs_waste_hierarchy_inversion",
        ],
    }

    return payload


def generate_variant(subskill: str, seed: int) -> Dict[str, Any]:
    """Generates a specific subskill question variant with fixed seed."""
    return generate(subskill=subskill, seed=seed)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['41_cites_and_anti_poaching_legislation', '46_waste_management_hierarchy_5rs'])
_AUTO1_DOMAIN = 'Life Sciences'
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
generate_variant = _auto2_wrap_pedagogy(generate_variant)

"""Grade 12 Life Sciences: Human Reproduction Question Generator.

Fully aligned with South African National Curriculum Standards:
- Grade 12 Term 2 Topic 2: Human Reproduction (Chapter 2)
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Campbell Curated Plates (male_reproductive, female_reproductive) & Vector 2D SVG diagrams
- Zero LLM calls, 100% deterministic Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls12_human_reproduction_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls12_human_reproduction_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    # Common topic aliases & shortcuts
    "male_anatomy": "01_male_anatomy_testes_seminiferous_tubules_and_leydig_cells",
    "male_reproductive": "01_male_anatomy_testes_seminiferous_tubules_and_leydig_cells",
    "testes": "01_male_anatomy_testes_seminiferous_tubules_and_leydig_cells",
    "scrotum": "02_male_anatomy_scrotum_thermoregulation_testicular_temperature",
    "vas_deferens": "04_male_anatomy_vas_deferens_sperm_transport_peristalsis",
    "female_anatomy": "09_female_anatomy_ovaries_oogenesis_and_estrogen_progesterone_secretion",
    "female_reproductive": "09_female_anatomy_ovaries_oogenesis_and_estrogen_progesterone_secretion",
    "ovary": "09_female_anatomy_ovaries_oogenesis_and_estrogen_progesterone_secretion",
    "fallopian_tubes": "10_female_anatomy_fallopian_tubes_oviducts_ciliated_epithelium_fertilization_site",
    "uterus": "12_female_anatomy_uterus_myometrium_muscle_contractions_parturition",
    "endometrium": "13_female_anatomy_endometrium_vascular_lining_blastocyst_implantation",
    "puberty": "15_puberty_onset_hypothalamic_gnrh_pituitary_fsh_lh_activation",
    "spermatogenesis": "18_spermatogenesis_seminiferous_tubules_meiotic_differentiation_timing",
    "sperm": "19_sperm_cell_structure_acrosome_hydrolytic_enzymes_penetration",
    "oogenesis": "21_oogenesis_timeline_prenatal_meiotic_arrest_prophase_i_and_primordial_follicles",
    "menstrual_cycle": "25_menstrual_cycle_overview_ovarian_cycle_versus_uterine_endometrial_cycle",
    "menstruation": "26_menstrual_cycle_phase_1_menstruation_days_1_to_5_endometrial_shedding",
    "follicular_phase": "27_menstrual_cycle_phase_2_follicular_phase_fsh_graafian_follicle_growth",
    "ovulation": "29_menstrual_cycle_phase_3_ovulation_day_14_lh_surge_follicle_rupture",
    "luteal_phase": "30_menstrual_cycle_phase_4_luteal_phase_corpus_luteum_progesterone_secretion",
    "corpus_luteum": "30_menstrual_cycle_phase_4_luteal_phase_corpus_luteum_progesterone_secretion",
    "fertilisation": "34_fertilization_mechanism_capacitation_acrosome_reaction_cortical_granules",
    "fertilization": "34_fertilization_mechanism_capacitation_acrosome_reaction_cortical_granules",
    "cleavage": "35_cleavage_cascade_zygote_mitotic_cleavage_to_morula_solid_cell_ball",
    "blastocyst": "36_blastocyst_formation_inner_cell_mass_and_trophoblast_differentiation",
    "implantation": "37_implantation_blastocyst_burrowing_into_vascular_endometrium_days_6_to_8",
    "hcg": "38_trophoblast_hcg_secretion_maintaining_corpus_luteum_pregnancy_tests",
    "amnion": "40_extra_embryonic_membranes_amnion_and_amniotic_fluid_shock_absorption",
    "placenta": "42_placenta_physiology_diffusional_nutrient_respiratory_waste_exchange",
    "umbilical_cord": "44_umbilical_cord_anatomy_one_umbilical_vein_and_two_umbilical_arteries",
    "contraception": "46_contraception_hormonal_combined_pill_and_injections_ovulation_suppression",
    "condoms": "47_contraception_barrier_methods_male_female_condoms_and_sti_prevention",
    "iud": "48_contraception_intrauterine_devices_iud_copper_vs_hormonal_mechanisms",
    "vasectomy": "49_contraception_surgical_sterilization_vasectomy_versus_tubal_ligation",
    "infertility": "50_infertility_causes_and_assisted_reproductive_technology_ivf_icsi",
    "ivf": "50_infertility_causes_and_assisted_reproductive_technology_ivf_icsi",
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
    """Generates a batch of distinct seeded questions."""
    base_seed = seed if seed is not None else random.randint(1, 1_000_000_000)
    questions: List[Dict[str, Any]] = []
    for i in range(count):
        q = generate(
            subskill=subskill,
            difficulty=difficulty,
            mode=mode,
            seed=base_seed + i,
            **kwargs,
        )
        questions.append(q)
    return questions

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

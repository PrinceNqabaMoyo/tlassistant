"""Grade 12 Physical Sciences — Electrodynamics & Electric Circuits Generator.
Deterministic 6-pillar question generator covering Paper 1 (Physics Term 3):
- Subskills 01–25: Electrodynamics (Magnetic flux, Faraday's Law, Lenz's Law, Fleming's rules,
  AC alternator, DC generator, split-ring commutator, DC motor, AC peak vs rms).
- Subskills 26–50: AC Power & Electric Circuits (Average power, domestic electricity cost,
  emf definition, internal resistance r, lost volts Ir, terminal pd, graphical V vs I,
  series & parallel resistor networks with r, circuit dynamics & bulb brightness,
  transmission lines, and diagnostic autopsy).

Zero-Meta-Curriculum Invariant strictly enforced.
"""
from __future__ import annotations

import math
import random
from typing import Any, Dict, List, Optional

try:
    from app.utils.physical_sciences.physical_sciences_builders import (
        build_ac_dc_generator_motor_apparatus_question,
    )
except ImportError:
    try:
        from ..physical_sciences.physical_sciences_builders import (
            build_ac_dc_generator_motor_apparatus_question,
        )
    except Exception:
        build_ac_dc_generator_motor_apparatus_question = None  # type: ignore

try:
    from app.utils.grade12_physical_sciences.electrodynamics_circuits_archetypes_01_25 import (
        BUILDERS_01_25,
    )
    from app.utils.grade12_physical_sciences.electrodynamics_circuits_archetypes_26_50 import (
        BUILDERS_26_50,
    )
except ImportError:
    from .electrodynamics_circuits_archetypes_01_25 import BUILDERS_01_25
    from .electrodynamics_circuits_archetypes_26_50 import BUILDERS_26_50


def _rng(seed: Optional[int] = None) -> random.Random:
    r = random.Random()
    if seed is not None:
        r.seed(int(seed))
    return r


def _fmt_sa(val: float | int, places: int = 2) -> str:
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return str(int(val))
    s = f"{val:.{places}f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


# ============================================================================ #
# 50 SEMANTIC ARCHETYPES EXPORT
# ============================================================================ #
ARCHETYPES: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}
SUBSKILLS: List[str] = list(ARCHETYPES.keys())
ORDERED_SUBSKILLS: List[str] = list(ARCHETYPES.keys())
AVAILABLE_SUBSKILLS: List[str] = list(ARCHETYPES.keys())
BUILDERS: Dict[str, Any] = {**ARCHETYPES}


# ============================================================================ #
# LEGACY DRILL BUILDERS (Preserved for backwards compatibility)
# ============================================================================ #
def _build_ac_rms_drill(r: random.Random) -> Dict[str, Any]:
    v_rms = r.choice([220, 230, 240, 110, 120])
    p_ave = r.choice([1000, 1200, 1500, 1800, 2000, 2200, 2500])

    v_max = round(v_rms * math.sqrt(2), 1)
    i_rms = round(p_ave / v_rms, 2)
    i_max = round(i_rms * math.sqrt(2), 2)
    r_val = round((v_rms**2) / p_ave, 2)

    prompt = (
        f"An electric kettle is marked with the power rating **${p_ave}\\text{{ W}}, {v_rms}\\text{{ V}}$**.\n"
        f"It is connected to a standard alternating current (AC) domestic wall socket.\n\n"
        f"1. Calculate the peak (maximum) voltage ($V_{{max}}$) supplied to the kettle.\n"
        f"2. Calculate the rms current ($I_{{rms}}$) flowing through the heating element.\n"
        f"3. Calculate the resistance ($R$) of the heating element.\n"
        f"4. Calculate the maximum (peak) current ($I_{{max}}$)."
    )

    sol = (
        f"1. $V_{{rms}} = \\frac{{V_{{max}}}}{{\\sqrt{{2}}}}$\n"
        f"   $V_{{max}} = V_{{rms}} \\times \\sqrt{{2}} = {v_rms} \\times \\sqrt{{2}} = {_fmt_sa(v_max)}\\text{{ V}}$\n\n"
        f"2. $P_{{ave}} = V_{{rms}} I_{{rms}}$\n"
        f"   $I_{{rms}} = \\frac{{{p_ave}}}{{{v_rms}}} = {_fmt_sa(i_rms)}\\text{{ A}}$\n\n"
        f"3. $R = \\frac{{V_{{rms}}^2}}{{P_{{ave}}}} = \\frac{{{v_rms}^2}}{{{p_ave}}} = {_fmt_sa(r_val)}\\ \\Omega$\n\n"
        f"4. $I_{{max}} = I_{{rms}} \\times \\sqrt{{2}} = {_fmt_sa(i_rms)} \\times \\sqrt{{2}} = {_fmt_sa(i_max)}\\text{{ A}}$"
    )

    return {
        "id": f"g12_ps_ac_rms_{r.randint(10000, 99999)}",
        "type": "compound",
        "modality": "electrodynamics",
        "prompt": prompt,
        "correct_answer": f"Vmax={_fmt_sa(v_max)} V, Irms={_fmt_sa(i_rms)} A, R={_fmt_sa(r_val)} Ohm",
        "worked_solution": sol,
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Formula: Vrms = Vmax / sqrt(2)", "marks": 1, "editable": True},
                {"id": "mp2", "desc": f"Calculate Vmax = {_fmt_sa(v_max)} V", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Formula: Pave = Vrms * Irms", "marks": 1, "editable": True},
                {"id": "mp4", "desc": f"Calculate Irms = {_fmt_sa(i_rms)} A", "marks": 1, "editable": True},
                {"id": "mp5", "desc": f"Calculate R = {_fmt_sa(r_val)} Ohm", "marks": 1, "editable": True},
                {"id": "mp6", "desc": f"Calculate Imax = {_fmt_sa(i_max)} A", "marks": 1, "editable": True},
            ],
            "deductions": [{"rule": "confused_rms_and_peak_values", "penalty": -1}],
            "carry_forward_rule": "consequential_accuracy",
        },
        "hints": {
            "tier_1": "Recall: $V_{rms} = \\frac{V_{max}}{\\sqrt{2}}$ and $P_{ave} = V_{rms} I_{rms}$.",
            "tier_2": "Household rated values are always root-mean-square (rms) values, not peak values.",
            "tier_3": f"$V_{{max}} = {v_rms} \\times \\sqrt{{2}} = {_fmt_sa(v_max)}\\text{{ V}}$. $I_{{rms}} = {p_ave} / {v_rms} = {_fmt_sa(i_rms)}\\text{{ A}}$.",
        },
        "misconception_tags": ["confused_rms_and_peak_values"],
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 5,
    }


def _build_machines_drill(r: random.Random) -> Dict[str, Any]:
    machine_type = r.choice(["AC Generator", "DC Generator", "Electric Motor"])

    if machine_type == "AC Generator":
        principle = "Electromagnetic induction (Faraday's Law)"
        component = "Slip rings"
        energy_conv = "Mechanical energy to electrical energy"
        function_comp = "Allow continuous electrical contact with rotating coil without tangling wires, delivering alternating current to the external circuit."
    elif machine_type == "DC Generator":
        principle = "Electromagnetic induction (Faraday's Law)"
        component = "Split-ring commutator"
        energy_conv = "Mechanical energy to electrical energy"
        function_comp = "Reverses the external circuit connections every half-cycle to ensure direct current flows in one direction only."
    else:
        principle = "The motor effect (force experienced by a current-carrying conductor in a magnetic field)"
        component = "Split-ring commutator"
        energy_conv = "Electrical energy to mechanical energy"
        function_comp = "Reverses current direction in the armature coil every half-cycle so that the torque continues in a constant direction of rotation."

    prompt = (
        f"Consider an electrical machine: **{machine_type}**.\n\n"
        f"1. State the fundamental **operating physical principle** of this machine.\n"
        f"2. State the essential **energy conversion** that takes place.\n"
        f"3. Name the component used to connect the rotating coil to the external circuit (**slip rings** or **split-ring commutator**).\n"
        f"4. State the function of this component in the {machine_type}."
    )

    sol = (
        f"1. Physical principle: **{principle}**\n"
        f"2. Energy conversion: **{energy_conv}**\n"
        f"3. Component: **{component}**\n"
        f"4. Function: {function_comp}"
    )

    return {
        "id": f"g12_ps_mach_{r.randint(10000, 99999)}",
        "type": "compound",
        "modality": "electrodynamics",
        "prompt": prompt,
        "correct_answer": f"Principle: {principle}, Component: {component}",
        "worked_solution": sol,
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": f"State physical principle: {principle}", "marks": 1, "editable": True},
                {"id": "mp2", "desc": f"State energy conversion: {energy_conv}", "marks": 1, "editable": True},
                {"id": "mp3", "desc": f"Identify component: {component}", "marks": 1, "editable": True},
                {"id": "mp4", "desc": f"State component function: {function_comp}", "marks": 1, "editable": True},
            ],
            "deductions": [{"rule": "split_ring_vs_slip_ring_confusion", "penalty": -1}],
            "carry_forward_rule": "consequential_accuracy",
        },
        "hints": {
            "tier_1": "Generators convert mechanical to electrical energy via electromagnetic induction. Motors do the opposite via the motor effect.",
            "tier_2": "AC generators use smooth SLIP RINGS. DC generators and DC motors use SPLIT-RING COMMUTATORS.",
            "tier_3": f"{machine_type}: Principle is {principle}, uses {component}.",
        },
        "misconception_tags": ["split_ring_vs_slip_ring_confusion", "motor_effect_vs_electromagnetic_induction"],
        "term": 3,
        "caps_weight_percent": 12,
        "suggested_duration_mins": 4,
    }


def _build_internal_resistance_drill(r: random.Random) -> Dict[str, Any]:
    emf = r.choice([9.0, 12.0, 15.0, 18.0, 24.0])
    r_int = round(r.uniform(0.5, 2.5), 2)
    r_ext = round(r.choice([4.0, 5.0, 6.0, 8.0, 10.0]), 2)

    i_current = round(emf / (r_ext + r_int), 2)
    v_load = round(i_current * r_ext, 2)
    v_lost = round(i_current * r_int, 2)

    prompt = (
        f"A battery with an electromotive force (emf) of **${_fmt_sa(emf)}\\text{{ V}}$** and internal resistance **$r$** "
        f"is connected in series with a resistor of resistance **$R = {_fmt_sa(r_ext)}\\ \\Omega$** and an open switch.\n"
        f"When the switch is closed, a current of **${_fmt_sa(i_current)}\\text{{ A}}$** is measured by an ammeter.\n\n"
        f"1. Define the term *electromotive force (emf)*.\n"
        f"2. Calculate the terminal potential difference across the battery ($V_{{load}}$).\n"
        f"3. Calculate the 'lost volts' across the internal resistance of the battery ($V_{{lost}}$).\n"
        f"4. Calculate the internal resistance ($r$) of the battery."
    )

    sol = (
        f"1. **Electromotive force (emf):** The maximum energy provided by a battery per unit charge passing through it.\n"
        f"2. $V_{{load}} = I R_{{ext}} = {_fmt_sa(i_current)} \\times {_fmt_sa(r_ext)} = {_fmt_sa(v_load)}\\text{{ V}}$\n"
        f"3. $V_{{lost}} = \\text{{emf}} - V_{{load}} = {_fmt_sa(emf)} - {_fmt_sa(v_load)} = {_fmt_sa(v_lost)}\\text{{ V}}$\n"
        f"4. $\\text{{emf}} = I(R_{{ext}} + r)$\n"
        f"   ${_fmt_sa(emf)} = {_fmt_sa(i_current)}({_fmt_sa(r_ext)} + r)$\n"
        f"   ${_fmt_sa(r_ext)} + r = \\frac{{{_fmt_sa(emf)}}}{{{_fmt_sa(i_current)}}} = {_fmt_sa(round(emf / i_current, 2))}$\n"
        f"   $r = {_fmt_sa(round(emf / i_current, 2))} - {_fmt_sa(r_ext)} = {_fmt_sa(r_int)}\\ \\Omega$"
    )

    return {
        "id": f"g12_ps_circ_int_{r.randint(10000, 99999)}",
        "type": "compound",
        "modality": "circuit",
        "prompt": prompt,
        "question": prompt,
        "circuit_spec": {
            "type": "series",
            "voltage": emf,
            "components": [
                {"type": "battery", "voltage": emf, "internal_resistance": r_int, "label": f"EMF={_fmt_sa(emf)} V, r={_fmt_sa(r_int)} Ω"},
                {"type": "switch", "state": "closed"},
                {"type": "ammeter", "label": "A", "reading": i_current},
                {"type": "resistor", "id": "R_ext", "resistance": r_ext, "label": f"R ({_fmt_sa(r_ext)} Ω)"}
            ]
        },
        "sub_parts": [
            {"id": "part_1", "label": "1. Definition of emf", "marks": 1, "expected_answer": "Maximum energy provided per unit charge"},
            {"id": "part_2", "label": "2. Terminal potential difference (Vload)", "marks": 2, "expected_answer": f"{_fmt_sa(v_load)}"},
            {"id": "part_3", "label": "3. Lost volts (Vlost)", "marks": 1, "expected_answer": f"{_fmt_sa(v_lost)}"},
            {"id": "part_4", "label": "4. Internal resistance (r)", "marks": 1, "expected_answer": f"{_fmt_sa(r_int)}"}
        ],
        "expected_answer": f"Vload={_fmt_sa(v_load)} V, r={_fmt_sa(r_int)} Ohm",
        "worked_solution": sol,
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Definition: Total energy transferred per unit charge", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Formula: Vload = I * Rext", "marks": 1, "editable": True},
                {"id": "mp3", "desc": f"Calculate Vload = {_fmt_sa(v_load)} V", "marks": 1, "editable": True},
                {"id": "mp4", "desc": "Formula: emf = I(R + r)", "marks": 1, "editable": True},
                {"id": "mp5", "desc": f"Calculate r = {_fmt_sa(r_int)} Ohm", "marks": 1, "editable": True},
            ],
            "deductions": [{"rule": "forgot_internal_resistance_drop", "penalty": -1}],
            "carry_forward_rule": "consequential_accuracy",
        },
        "hints": {
            "tier_1": "Recall: $\\text{emf} = V_{load} + V_{lost} = I(R + r)$.",
            "tier_2": "Terminal potential difference is $V_{ext} = IR_{ext}$. Lost volts is $V_{lost} = Ir$.",
            "tier_3": f"$V_{{load}} = {_fmt_sa(i_current)} \\times {_fmt_sa(r_ext)} = {_fmt_sa(v_load)}\\text{{ V}}$. $r = ({_fmt_sa(emf)} - {_fmt_sa(v_load)}) / {_fmt_sa(i_current)} = {_fmt_sa(r_int)}\\ \\Omega$.",
        },
        "misconception_tags": ["forgot_internal_resistance_drop"],
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 5,
    }


# ============================================================================ #
# TOPIC-SPECIFIC DISPATCHERS (ELECTRODYNAMICS & ELECTRIC CIRCUITS)
# ============================================================================ #

def generate_electrodynamics(seed: Optional[int] = None, mode: str = "compound", **kwargs) -> Dict[str, Any]:
    """Dedicated generator for Grade 12 Electrodynamics (Electrical machines & AC theory)."""
    r = _rng(seed)
    subskill = kwargs.get("subskill")

    # Direct semantic archetype hit
    if subskill and subskill in ARCHETYPES:
        return ARCHETYPES[subskill](r)

    # Legacy mode handling
    if mode == "elementary_ac_rms":
        return _build_ac_rms_drill(r)
    elif mode == "elementary_generators_motors":
        return _build_machines_drill(r)
    elif mode in ("ac_dc_generator_motor_apparatus", "generator_diagram") or subskill in ("ac_dc_generator_motor_apparatus", "generator", "motor", "apparatus"):
        if build_ac_dc_generator_motor_apparatus_question:
            return build_ac_dc_generator_motor_apparatus_question(seed=int(seed) if seed is not None else r.randint(1000, 9999), grade=12)
        return ARCHETYPES["06_ac_generator_components_and_functions"](r)

    # If subskill is a key in ARCHETYPES (e.g. from validator loop)
    if mode in ARCHETYPES:
        return ARCHETYPES[mode](r)

    # Default: Pick uniformly from the 50 semantic archetypes
    chosen_subskill = r.choice(SUBSKILLS)
    return ARCHETYPES[chosen_subskill](r)


def generate_electric_circuits(seed: Optional[int] = None, mode: str = "compound", **kwargs) -> Dict[str, Any]:
    """Dedicated generator for Grade 12 Electric Circuits (Internal resistance & lost volts)."""
    r = _rng(seed)
    subskill = kwargs.get("subskill")

    # Direct semantic archetype hit
    if subskill and subskill in ARCHETYPES:
        return ARCHETYPES[subskill](r)

    # Legacy mode handling
    if mode == "elementary_internal_resistance":
        return _build_internal_resistance_drill(r)

    if mode in ARCHETYPES:
        return ARCHETYPES[mode](r)

    # Default: Pick uniformly from the 50 semantic archetypes
    chosen_subskill = r.choice(SUBSKILLS)
    return ARCHETYPES[chosen_subskill](r)


def generate_question(subskill: Optional[str] = None, seed: Optional[int] = None, difficulty: Optional[str] = None, **kwargs) -> Dict[str, Any]:
    """Unified single-question generation entry point."""
    r = _rng(seed)
    if subskill and subskill in ARCHETYPES:
        return ARCHETYPES[subskill](r)

    chosen_subskill = r.choice(SUBSKILLS)
    return ARCHETYPES[chosen_subskill](r)


def generate(seed: Optional[int] = None, mode: str = "compound", **kwargs) -> Dict[str, Any]:
    """Main generator entrypoint adhering to 6-pillar contract."""
    topic = str(kwargs.get("topic") or "").lower()
    subskill = kwargs.get("subskill")

    if subskill and subskill in ARCHETYPES:
        r = _rng(seed)
        return ARCHETYPES[subskill](r)

    if any(k in topic for k in ("circuit", "internal", "resistance", "series", "parallel")):
        return generate_electric_circuits(seed=seed, mode=mode, **kwargs)
    elif any(k in topic for k in ("electro", "motor", "generator", "armature", "ac ", "alternat")):
        return generate_electrodynamics(seed=seed, mode=mode, **kwargs)

    # Default to electrodynamics / circuits
    return generate_electrodynamics(seed=seed, mode=mode, **kwargs)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['07_ac_generator_slip_rings_and_brushes_function', '08_ac_generator_induced_emf_sinusoidal_waveform', '09_ac_generator_coil_orientation_and_induced_emf', '11_dc_generator_split_ring_commutator_function', '12_dc_generator_pulsating_direct_current_waveform', '13_comparison_ac_generator_versus_dc_generator', '14_dc_electric_motor_operating_principle_motor_effect', '16_dc_motor_split_ring_commutator_role_in_rotation', '17_comparison_electric_motor_versus_electric_generator', '18_methods_to_increase_motor_torque_and_power', '20_root_mean_square_rms_voltage_and_current_definitions', '37_graphical_analysis_terminal_voltage_vs_current_intercept_and_slope', '47_circuit_dynamics_opening_switch_effect_on_bulb_brightness'])
_AUTO1_DOMAIN = 'Physical Sciences'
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
generate_electric_circuits = _auto1_wrap_gen(generate_electric_circuits)
generate_electrodynamics = _auto1_wrap_gen(generate_electrodynamics)
generate_question = _auto1_wrap_gen(generate_question)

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
generate_electric_circuits = _auto2_wrap_pedagogy(generate_electric_circuits)
generate_electrodynamics = _auto2_wrap_pedagogy(generate_electrodynamics)
generate_question = _auto2_wrap_pedagogy(generate_question)

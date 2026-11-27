"""Difference Between Financial and Managerial Accounting - Archetypes 26 to 50
Linear Cost Functions, High-Low Method, CVP Break-Even, Budget Variances, and Master Case.

Strictly aligned with South African South African National Curriculum Standards for Grade 10 Accounting Term 4 Topic 2.
6-Pillar Generator Contract compliance. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_accounting.financial_vs_managerial_common import (
    BUSINESS_NAMES,
    MANAGER_NAMES,
    T,
    build_budget_control_cycle_svg,
    build_cost_classification_hierarchy_svg,
    build_cvp_break_even_graph_svg,
    build_financial_vs_managerial_matrix_svg,
    finish,
    pct_fmt,
    pick,
    rand_fmt,
)


def _mask_svg_target_value(d_spec, ans_val):
    """Masks the active question's exact target answer inside the SVG <text> node at source."""
    if not ans_val or not d_spec:
        return d_spec
    import re as _re
    ans_s = str(ans_val).strip()
    if len(ans_s) < 3:
        return d_spec
    svg_s = d_spec.get("svg") if isinstance(d_spec, dict) else (d_spec if isinstance(d_spec, str) else "")
    if not svg_s or "<svg" not in svg_s:
        return d_spec
    pat = _re.compile(r"(<text[^>]*>\s*)" + _re.escape(ans_s) + r"(\s*</text>)", _re.IGNORECASE)
    if pat.search(svg_s):
        new_svg = pat.sub(r"\1?\2", svg_s)
        if isinstance(d_spec, dict):
            return {**d_spec, "svg": new_svg}
        return new_svg
    return d_spec


def _ensure_distinct_mcq_options(opts, correct_ans):
    """Perturbs colliding numeric/formula distractors in-place so all 4 MCQ options are distinct."""
    if not isinstance(opts, list) or len(opts) < 2:
        return opts
    import re as _re
    seen = set()
    corr_s = str(correct_ans).strip() if correct_ans is not None else ""
    if corr_s:
        seen.add(corr_s.lower())
    out = []
    corr_kept = False
    for o in opts:
        s = str(o).strip()
        if s.lower() == corr_s.lower() and not corr_kept:
            corr_kept = True
            out.append(s)
            continue
        if s.lower() not in seen:
            seen.add(s.lower())
            out.append(s)
            continue
        # Perturb the first integer/decimal token in the colliding distractor
        cand = s
        for step in (1, -1, 2, -2, 3, 5, 10, 100, 1000, 5000, 10000):
            # Prefer matching larger Rand/decimal numbers cleanly
            m_rand = _re.search(r"R\s*(\d[\d\s]*\d|\d+)", s)
            if m_rand:
                raw_n = m_rand.group(1).replace(" ", "")
                val = int(raw_n)
                delta = step * (1000 if val >= 10000 else (100 if val >= 1000 else 10))
                new_val = max(0, val + delta)
                fmt_new = f"{new_val:,}".replace(",", " ")
                cand = s[:m_rand.start(1)] + fmt_new + s[m_rand.end(1):]
            else:
                m_num = _re.search(r"(-?\d+(?:[.,]|\{,\})\d+|-?\d+)", s)
                if m_num:
                    tok = m_num.group(1)
                    if "{,}" in tok or "," in tok:
                        sep = "{,}" if "{,}" in tok else ","
                        fval = float(tok.replace("{,}", ".").replace(",", "."))
                        nval = round(fval + step * 0.5, 2)
                        ntok = f"{nval:.2f}".rstrip("0").rstrip(".").replace(".", sep)
                        cand = s[:m_num.start(1)] + ntok + s[m_num.end(1):]
                    else:
                        ival = int(tok)
                        nval = ival + step
                        cand = s[:m_num.start(1)] + str(nval) + s[m_num.end(1):]
            if cand.lower() not in seen:
                break
        if cand.lower() in seen:
            # Flip sign or prefix qualifier if text-only
            cand = s.replace("Favourable", "Unadjusted").replace("Overdraft", "Adjusted") if ("Favourable" in s or "Overdraft" in s) else f"Adjusted {s}"
        seen.add(cand.lower())
        out.append(cand)
    return out


def b26_linear_total_cost_model(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    fc = r.randint(80, 180) * 1000
    vc_unit = r.randint(25, 60)
    units = r.choice([2000, 3000, 4000, 5000])
    tot_cost = fc + (vc_unit * units)

    q = (
        f"In the production department of {biz}, total monthly fixed overheads equal {rand_fmt(fc)} "
        f"and the variable manufacturing cost is {rand_fmt(vc_unit)} per unit. "
        f"Applying the linear cost equation: Total Cost = Fixed Cost + (Variable Cost per unit x Units), "
        f"calculate the total manufacturing cost for a planned production volume of {units:,} units."
    )
    c = rand_fmt(tot_cost)
    d = [
        rand_fmt(fc + (vc_unit * units) + 20000),
        rand_fmt(vc_unit * units),
        rand_fmt(fc + vc_unit),
    ]
    exp = (
        f"Linear Total Cost Model:\n"
        f"Total Cost = Fixed Cost ({rand_fmt(fc)}) + [Variable Cost per unit ({rand_fmt(vc_unit)}) x Units ({units:,})]\n"
        f"= {rand_fmt(fc)} + {rand_fmt(vc_unit * units)} = {rand_fmt(tot_cost)}."
    )
    hint = "Multiply unit variable cost by total units, then add the total fixed cost."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, fc, vc_unit, vc_unit + 35, fc // 35))
    return finish(seed, 26, "26_linear_total_cost_model", item, "single_choice", ["misconception_omitting_fixed_costs_from_total_cost"])


def b27_cost_projection_at_differing_production_levels(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    fc = r.randint(100, 200) * 1000
    vc_unit = r.randint(30, 75)
    lvl1 = 2000
    lvl2 = 3500
    cost_lvl1 = fc + (vc_unit * lvl1)
    cost_lvl2 = fc + (vc_unit * lvl2)
    diff_cost = cost_lvl2 - cost_lvl1

    q = (
        f"{biz} is preparing quarterly cost forecasts. Fixed costs are {rand_fmt(fc)} and variable cost is {rand_fmt(vc_unit)} per unit. "
        f"Calculate the total cost at {lvl1:,} units and at {lvl2:,} units, and state the incremental cost of expanding output by {lvl2 - lvl1:,} units."
    )
    c = f"At {lvl1:,} units: {rand_fmt(cost_lvl1)}; At {lvl2:,} units: {rand_fmt(cost_lvl2)}; Incremental Cost = {rand_fmt(diff_cost)}."
    d = [
        f"At {lvl1:,} units: {rand_fmt(cost_lvl1)}; At {lvl2:,} units: {rand_fmt(cost_lvl2 + 15000)}; Incremental Cost = {rand_fmt(diff_cost + 15000)}.",
        f"At {lvl1:,} units: {rand_fmt(vc_unit * lvl1)}; At {lvl2:,} units: {rand_fmt(vc_unit * lvl2)}; Incremental Cost = {rand_fmt(vc_unit * (lvl2 - lvl1))}.",
        f"At {lvl1:,} units: {rand_fmt(cost_lvl1)}; At {lvl2:,} units: {rand_fmt(cost_lvl2)}; Incremental Cost = {rand_fmt(fc)}.",
    ]
    exp = (
        f"Cost Calculations:\n"
        f"1. Cost at {lvl1:,} units = {rand_fmt(fc)} + ({lvl1:,} x {rand_fmt(vc_unit)}) = {rand_fmt(cost_lvl1)}.\n"
        f"2. Cost at {lvl2:,} units = {rand_fmt(fc)} + ({lvl2:,} x {rand_fmt(vc_unit)}) = {rand_fmt(cost_lvl2)}.\n"
        f"3. Incremental Cost = {rand_fmt(cost_lvl2)} - {rand_fmt(cost_lvl1)} = {rand_fmt(diff_cost)} (which equals {lvl2 - lvl1:,} additional units x {rand_fmt(vc_unit)})."
    )
    hint = "Because fixed costs do not change, incremental cost equals additional units times unit variable cost."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, fc, vc_unit, vc_unit + 40, fc // 40))
    return finish(seed, 27, "27_cost_projection_at_differing_production_levels", item, "multiple_choice", ["misconception_adding_fixed_costs_twice_to_incremental_cost"])


def b28_high_low_method_cost_separation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    fc_true = r.randint(40, 90) * 1000
    vc_true = r.choice([15, 20, 25, 30])

    low_units = 1000
    high_units = 4000
    low_cost = fc_true + (vc_true * low_units)
    high_cost = fc_true + (vc_true * high_units)

    q = (
        f"The maintenance records of {biz} show the following mixed costs at two activity extremes:\n"
        f"- Lowest Activity: {low_units:,} hours worked, Total Cost: {rand_fmt(low_cost)}\n"
        f"- Highest Activity: {high_units:,} hours worked, Total Cost: {rand_fmt(high_cost)}\n\n"
        f"Applying the High-Low method, calculate the variable cost per hour and the monthly fixed cost baseline."
    )
    c = f"Variable Cost = {rand_fmt(vc_true)} per hour; Fixed Cost = {rand_fmt(fc_true)}."
    d = [
        f"Variable Cost = {rand_fmt(vc_true + 5)} per hour; Fixed Cost = {rand_fmt(fc_true - 15000)}.",
        f"Variable Cost = {rand_fmt(low_cost // low_units)} per hour; Fixed Cost = R0.",
        f"Variable Cost = {rand_fmt(vc_true)} per hour; Fixed Cost = {rand_fmt(low_cost)}.",
    ]
    exp = (
        f"High-Low Separation Method:\n"
        f"1. Variable Cost per hour = Change in Cost / Change in Activity\n"
        f"= ({rand_fmt(high_cost)} - {rand_fmt(low_cost)}) / ({high_units:,} - {low_units:,})\n"
        f"= {rand_fmt(high_cost - low_cost)} / {high_units - low_units:,} hours = {rand_fmt(vc_true)} per hour.\n"
        f"2. Fixed Cost Baseline = Total Cost - (Variable Cost per hour x Activity)\n"
        f"= {rand_fmt(high_cost)} - ({high_units:,} x {rand_fmt(vc_true)}) = {rand_fmt(fc_true)}."
    )
    hint = "Divide the difference in total cost by the difference in units to get the variable rate."
    table = {
        "headers": ["Activity Level", "Machine Hours", "Total Cost", "Cost Components"],
        "rows": [
            [{"value": "High Activity", "type": "given"}, {"value": f"{high_units:,}", "type": "given"}, {"value": rand_fmt(high_cost), "type": "given"}, {"value": f"FC + ({high_units:,} x VC)", "type": "given"}],
            [{"value": "Low Activity", "type": "given"}, {"value": f"{low_units:,}", "type": "given"}, {"value": rand_fmt(low_cost), "type": "given"}, {"value": f"FC + ({low_units:,} x VC)", "type": "given"}],
            [{"value": "Difference", "type": "given"}, {"value": f"{high_units - low_units:,}", "type": "given"}, {"value": rand_fmt(high_cost - low_cost), "type": "given"}, {"value": "Pure Variable Component", "type": "given"}],
            [{"value": "Calculated VC / hour", "type": "required"}, {"value": "Variable Rate", "type": "given"}, {"value": rand_fmt(vc_true), "type": "required"}, {"value": "Per hour", "type": "given"}],
            [{"value": "Calculated Fixed Baseline", "type": "required"}, {"value": "Fixed Component", "type": "given"}, {"value": rand_fmt(fc_true), "type": "required"}, {"value": "Per month", "type": "given"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Factory Overheads", 140000, 80000, fc_true), table)
    return finish(seed, 28, "28_high_low_method_cost_separation", item, "tabular_calculation", ["misconception_dividing_total_cost_by_units_to_find_variable_cost"])


def b29_relevant_range_concept_and_boundaries(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"In managerial cost accounting for {biz}, define the concept of 'Relevant Range' and explain "
        f"its significance when assuming that fixed costs remain constant."
    )
    c = "The relevant range is the span of operating activity or volume over which specific cost behaviour assumptions (such as total fixed costs remaining constant) remain valid."
    d = [
        "The relevant range refers exclusively to the maximum credit limit granted by suppliers.",
        "The relevant range is the distance in kilometres between the factory and retail stores.",
        "The relevant range means fixed costs remain identical even if production expands to infinity.",
    ]
    exp = (
        f"Fixed costs only stay constant within the relevant range of operating capacity. "
        f"If {biz} exceeds its relevant range (e.g. producing beyond 10 000 units), it must rent an additional factory or buy more machinery, which shifts total fixed costs upward."
    )
    hint = "Relevant range is the band of volume over which cost behaviour assumptions hold true."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, 120000, 25, 55, 4000))
    return finish(seed, 29, "29_relevant_range_concept_and_boundaries", item, "multiple_choice", ["misconception_assuming_fixed_costs_never_change_at_any_volume"])


def b30_step_fixed_costs_in_capacity_expansion(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    base_fc = r.randint(60, 100) * 1000
    supervisor_sal = r.randint(25, 45) * 1000

    q = (
        f"At {biz}, factory supervision costs {rand_fmt(base_fc)} per year for one shift of up to 5 000 units. "
        f"When annual demand reaches 5 001 units, a second shift must be introduced, requiring an additional supervisor at {rand_fmt(supervisor_sal)}. "
        f"What cost pattern does factory supervision represent, and what is the total supervision cost at 6 000 units?"
    )
    c = f"Step-fixed cost; Total supervision cost at 6 000 units = {rand_fmt(base_fc + supervisor_sal)}."
    d = [
        f"Strictly variable cost; Total supervision cost at 6 000 units = {rand_fmt(int(base_fc * 1.2))}.",
        f"Pure fixed cost that never changes; Total supervision cost = {rand_fmt(base_fc)}.",
        f"Direct material cost; Total supervision cost = {rand_fmt(supervisor_sal)}.",
    ]
    exp = (
        f"A step-fixed cost remains constant over a range of activity, then jumps to a higher plateau when a capacity threshold is crossed. "
        f"For 0–5 000 units: {rand_fmt(base_fc)}. At 6 000 units (second shift): {rand_fmt(base_fc)} + {rand_fmt(supervisor_sal)} = {rand_fmt(base_fc + supervisor_sal)}."
    )
    hint = "Step-fixed costs remain fixed over an output band, then step up when capacity is added."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, base_fc + supervisor_sal, 20, 50, (base_fc + supervisor_sal) // 30))
    return finish(seed, 30, "30_step_fixed_costs_in_capacity_expansion", item, "multiple_choice", ["misconception_treating_step_costs_as_linear_variable"])


def b31_contribution_margin_per_unit_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    selling_price = r.randint(80, 160)
    var_cost = int(selling_price * r.choice([0.45, 0.50, 0.55, 0.60]))
    cm_unit = selling_price - var_cost

    q = (
        f"{biz} manufactures a standard handcrafted wooden chair that sells for {rand_fmt(selling_price)} per unit. "
        f"The variable cost of production and marketing is {rand_fmt(var_cost)} per unit. "
        f"Calculate the Contribution Margin per unit and explain what it contributes towards."
    )
    c = f"Contribution Margin = {rand_fmt(cm_unit)} per unit; it contributes first towards covering total fixed costs, and once covered, contributes to operating net profit."
    d = [
        f"Contribution Margin = {rand_fmt(selling_price + var_cost)} per unit; it represents the total sales proceeds.",
        f"Contribution Margin = {rand_fmt(var_cost)} per unit; it represents the amount paid to trade creditors.",
        f"Contribution Margin = {rand_fmt(cm_unit - 15)} per unit; it represents the tax paid to SARS.",
    ]
    exp = (
        f"Contribution Margin per unit = Selling Price per unit ({rand_fmt(selling_price)}) - Variable Cost per unit ({rand_fmt(var_cost)}) = {rand_fmt(cm_unit)}.\n"
        f"Every chair sold provides {rand_fmt(cm_unit)} to absorb fixed overheads and generate profit."
    )
    hint = "Contribution Margin per unit = Selling Price per unit minus Variable Cost per unit."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, 150000, var_cost, selling_price, 150000 // cm_unit))
    return finish(seed, 31, "31_contribution_margin_per_unit_calculation", item, "multiple_choice", ["misconception_confusing_contribution_margin_with_gross_profit"])


def b32_contribution_margin_ratio_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sp = r.choice([100, 150, 200, 250])
    cm_pct = r.choice([30, 40, 50, 60])
    cm_unit = int(sp * cm_pct / 100)
    vc_unit = sp - cm_unit

    q = (
        f"A product manufactured by {biz} has a selling price of {rand_fmt(sp)} and variable costs of {rand_fmt(vc_unit)} per unit. "
        f"Calculate the Contribution Margin Ratio (percentage contribution margin on selling price)."
    )
    c = pct_fmt(cm_pct)
    d = [
        pct_fmt(100 - cm_pct),
        pct_fmt(cm_pct + 10),
        pct_fmt(round((cm_unit / vc_unit) * 100, 1)),
    ]
    exp = (
        f"Contribution Margin per unit = {rand_fmt(sp)} - {rand_fmt(vc_unit)} = {rand_fmt(cm_unit)}.\n"
        f"Contribution Margin Ratio = (Contribution Margin per unit / Selling Price per unit) x 100\n"
        f"= ({rand_fmt(cm_unit)} / {rand_fmt(sp)}) x 100 = {pct_fmt(cm_pct)}."
    )
    hint = "Contribution margin ratio = (Contribution margin per unit / Selling price per unit) x 100."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, 120000, vc_unit, sp, 120000 // cm_unit))
    return finish(seed, 32, "32_contribution_margin_ratio_calculation", item, "single_choice", ["misconception_calculating_contribution_ratio_on_variable_cost"])


def b33_break_even_point_in_units_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sp = r.choice([120, 150, 180, 200])
    vc = int(sp * 0.60)
    cm = sp - vc
    bep_units = r.choice([2500, 3000, 4000, 5000])
    fc = bep_units * cm

    q = (
        f"{biz} has total annual fixed costs of {rand_fmt(fc)}. The selling price per unit is {rand_fmt(sp)} "
        f"and the variable cost per unit is {rand_fmt(vc)}. "
        f"Calculate the Break-Even Point (BEP) in units and explain what happens at this activity level."
    )
    c = f"BEP = {bep_units:,} units; at this volume, Total Revenue equals Total Cost, resulting in neither a profit nor a loss (Operating Profit = R0)."
    d = [
        f"BEP = {bep_units + 1000:,} units; at this volume, the business maximizes its cash balance.",
        f"BEP = {fc // sp:,} units; at this volume, fixed costs equal variable costs.",
        f"BEP = {bep_units:,} units; at this volume, the owner earns a 50% return on equity.",
    ]
    exp = (
        f"Break-Even Point in Units = Total Fixed Costs / Contribution Margin per unit\n"
        f"Contribution Margin per unit = {rand_fmt(sp)} - {rand_fmt(vc)} = {rand_fmt(cm)}.\n"
        f"BEP = {rand_fmt(fc)} / {rand_fmt(cm)} = {bep_units:,} units.\n"
        f"At {bep_units:,} units, Total Revenue ({rand_fmt(bep_units * sp)}) equals Total Costs ({rand_fmt(fc + bep_units * vc)}), Net Profit = R0."
    )
    hint = "BEP in units = Fixed Costs / Contribution per unit."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, fc, vc, sp, bep_units))
    return finish(seed, 33, "33_break_even_point_in_units_calculation", item, "multiple_choice", ["misconception_dividing_fixed_costs_by_selling_price_for_bep_units"])


def b34_break_even_point_in_rands_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sp = r.choice([80, 100, 120, 150])
    cm_ratio = r.choice([0.40, 0.50])
    fc = r.randint(120, 240) * 1000
    bep_rand = int(fc / cm_ratio)
    bep_units = bep_rand // sp
    vc = sp - int(sp * cm_ratio)

    q = (
        f"The financial budget of {biz} reflects total fixed costs of {rand_fmt(fc)}. "
        f"The product sells for {rand_fmt(sp)} per unit with a Contribution Margin Ratio of {int(cm_ratio * 100)}%. "
        f"Calculate the Break-Even Point in Rands (sales revenue needed to break even)."
    )
    c = rand_fmt(bep_rand)
    d = [
        rand_fmt(bep_rand - 30000),
        rand_fmt(int(fc * cm_ratio)),
        rand_fmt(bep_rand + 50000),
    ]
    exp = (
        f"Break-Even Point in Rands = Total Fixed Costs / Contribution Margin Ratio\n"
        f"= {rand_fmt(fc)} / {cm_ratio:.2f} = {rand_fmt(bep_rand)}.\n"
        f"(Check: BEP in units = {bep_rand} / {rand_fmt(sp)} = {bep_units:,} units; {bep_units:,} x {rand_fmt(sp)} = {rand_fmt(bep_rand)})."
    )
    hint = "BEP in Rands = Fixed Costs / Contribution Margin Ratio (or BEP units x Selling Price)."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, fc, vc, sp, bep_units))
    return finish(seed, 34, "34_break_even_point_in_rands_calculation", item, "single_choice", ["misconception_multiplying_fixed_costs_by_cm_ratio"])


def b35_margin_of_safety_in_units_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    bep_units = r.randint(3, 6) * 1000
    expected_units = bep_units + r.randint(1200, 2800)
    mos_units = expected_units - bep_units

    q = (
        f"{biz} budgeted sales of {expected_units:,} units for the forthcoming year. "
        f"The break-even sales volume is calculated as {bep_units:,} units. "
        f"Calculate the Margin of Safety in units and explain its operational significance."
    )
    c = f"Margin of Safety = {mos_units:,} units; it represents the sales volume cushion by which demand can decline before the business incurs an operational loss."
    d = [
        f"Margin of Safety = {expected_units + bep_units:,} units; it represents total inventory holding capacity.",
        f"Margin of Safety = {expected_units:,} units; it represents the target units required by SARS.",
        f"Margin of Safety = {mos_units - 500:,} units; it represents factory scrap allowance.",
    ]
    exp = (
        f"Margin of Safety (Units) = Expected Sales Volume ({expected_units:,}) - Break-Even Sales Volume ({bep_units:,}) = {mos_units:,} units.\n"
        f"A larger Margin of Safety means the business has a comfortable protective cushion against economic downturns."
    )
    hint = "Margin of Safety = Expected Sales minus Break-Even Sales."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, bep_units * 30, 25, 55, bep_units))
    return finish(seed, 35, "35_margin_of_safety_in_units_calculation", item, "multiple_choice", ["misconception_adding_bep_sales_to_expected_sales_for_mos"])


def b36_margin_of_safety_percentage_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    expected_sales = r.choice([5000, 8000, 10000])
    mos_pct = r.choice([20.0, 25.0, 30.0, 40.0])
    mos_units = int(expected_sales * mos_pct / 100)
    bep_units = expected_sales - mos_units

    q = (
        f"{biz} has budgeted sales of {expected_sales:,} units and a calculated break-even point of {bep_units:,} units. "
        f"Calculate the Margin of Safety percentage."
    )
    c = pct_fmt(mos_pct)
    d = [
        pct_fmt(100.0 - mos_pct),
        pct_fmt(mos_pct + 10.0),
        pct_fmt(round((bep_units / expected_sales) * 100, 1)),
    ]
    exp = (
        f"Margin of Safety in Units = {expected_sales:,} - {bep_units:,} = {mos_units:,} units.\n"
        f"Margin of Safety % = (Margin of Safety in Units / Expected Sales Volume) x 100\n"
        f"= ({mos_units:,} / {expected_sales:,}) x 100 = {pct_fmt(mos_pct)}."
    )
    hint = "Margin of Safety % = (Margin of Safety / Expected Sales) x 100."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, bep_units * 25, 20, 45, bep_units))
    return finish(seed, 36, "36_margin_of_safety_percentage_calculation", item, "single_choice", ["misconception_calculating_mos_percentage_on_bep_sales"])


def b37_target_profit_production_volume(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sp = r.choice([100, 120, 150])
    vc = int(sp * 0.50)
    cm = sp - vc
    fc = r.randint(100, 180) * 1000
    target_profit = r.randint(40, 90) * 1000
    req_units = (fc + target_profit) // cm

    q = (
        f"The proprietor of {biz} wants to earn a target operating profit of {rand_fmt(target_profit)} for the year. "
        f"Total fixed costs are {rand_fmt(fc)}, the selling price per unit is {rand_fmt(sp)}, "
        f"and the variable cost is {rand_fmt(vc)} per unit. "
        f"Calculate the number of units that must be produced and sold to achieve this target profit."
    )
    c = f"{req_units:,} units"
    d = [
        f"{fc // cm:,} units",
        f"{(fc + target_profit) // sp:,} units",
        f"{req_units + 1000:,} units",
    ]
    exp = (
        f"Target Profit Volume = (Fixed Costs + Target Profit) / Contribution Margin per unit\n"
        f"Contribution per unit = {rand_fmt(sp)} - {rand_fmt(vc)} = {rand_fmt(cm)}.\n"
        f"Required Units = ({rand_fmt(fc)} + {rand_fmt(target_profit)}) / {rand_fmt(cm)} = {req_units:,} units."
    )
    hint = "Add target profit to fixed costs, then divide by unit contribution margin."
    table = {
        "headers": ["Financial Parameter", "Value", "Formula Reference"],
        "rows": [
            [{"value": "Total Fixed Costs", "type": "given"}, {"value": rand_fmt(fc), "type": "given"}, {"value": "Given annual overheads", "type": "given"}],
            [{"value": "Target Operating Profit", "type": "given"}, {"value": rand_fmt(target_profit), "type": "given"}, {"value": "Proprietor earnings goal", "type": "given"}],
            [{"value": "Total Contribution Required", "type": "given"}, {"value": rand_fmt(fc + target_profit), "type": "given"}, {"value": "FC + Target Profit", "type": "given"}],
            [{"value": "Contribution per unit", "type": "given"}, {"value": rand_fmt(cm), "type": "given"}, {"value": f"{rand_fmt(sp)} - {rand_fmt(vc)}", "type": "given"}],
            [{"value": "Required Production Volume", "type": "required"}, {"value": f"{req_units:,} units", "type": "required"}, {"value": "Units to reach target profit", "type": "given"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, fc, vc, sp, fc // cm), table)
    return finish(seed, 37, "37_target_profit_production_volume", item, "tabular_calculation", ["misconception_dividing_target_profit_by_selling_price"])


def b38_cash_flow_vs_profit_forecast_reconciliation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"In managerial forecasting at {biz}, explain why the projected Net Profit in the budgeted Income Statement "
        f"rarely equals the Net Cash Flow in the Cash Budget for the same period."
    )
    c = "The Income Statement applies accrual accounting (recognizing revenues when earned and expenses when incurred, including non-cash depreciation), whereas the Cash Budget tracks only actual physical cash inflows and outflows."
    d = [
        "The Cash Budget is an informal planning draft prohibited under South African GAAP and contains arbitrary guesses rather than financial projections.",
        "Both financial documents must always report identical rand-for-rand profit and cash balances at month-end under accrual accounting rules.",
        "The Cash Budget records only the owner's personal cash drawings and loan repayments while excluding all operating cash sales revenues.",
    ]
    exp = (
        f"Reconciliation between Profit and Cash Flow:\n"
        f"1. Non-cash expenses (e.g. depreciation of R40 000) reduce profit but do not reduce cash.\n"
        f"2. Credit sales create accounting revenue immediately, but cash is only received weeks later when debtors pay.\n"
        f"3. Capital expenditures (buying a delivery bakkie for R200 000 cash) drain cash immediately but do not appear as an expense in the Income Statement."
    )
    hint = "Accrual profit includes non-cash items and credit sales; cash budgets only record physical money in and out."
    item = T(q, c, d, exp, hint, build_budget_control_cycle_svg(seed, "Record Actual Transactions"))
    return finish(seed, 38, "38_cash_flow_vs_profit_forecast_reconciliation", item, "multiple_choice", ["misconception_confusing_accounting_profit_with_cash_surplus"])


def b39_make_or_buy_decision_analysis(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    dm = r.randint(18, 30)
    dl = r.randint(14, 24)
    var_foh = r.randint(6, 12)
    tot_var_cost = dm + dl + var_foh
    allocated_fc = r.randint(15, 25)  # Sunk / unavoidable!
    external_price = tot_var_cost + r.randint(4, 12)

    q = (
        f"{biz} manufactures a wooden drawer handle. Current in-house costs per handle:\n"
        f"- Direct Materials: {rand_fmt(dm)}\n"
        f"- Direct Labour: {rand_fmt(dl)}\n"
        f"- Variable Factory Overheads: {rand_fmt(var_foh)}\n"
        f"- Allocated Fixed Factory Overheads: {rand_fmt(allocated_fc)}\n"
        f"An outside supplier offers to supply the handles for {rand_fmt(external_price)} each. "
        f"Assuming existing fixed costs cannot be avoided, what is the relevant cost to make the handle in-house, and should management Make or Buy?"
    )
    c = f"Relevant cost to make = {rand_fmt(tot_var_cost)} per unit; management should Make in-house, because the relevant in-house cost ({rand_fmt(tot_var_cost)}) is lower than the outside price ({rand_fmt(external_price)})."
    d = [
        f"Relevant cost to make = {rand_fmt(tot_var_cost + allocated_fc)} per unit; management should Buy from the outside supplier ({rand_fmt(external_price)}).",
        f"Relevant cost to make = {rand_fmt(dm + dl)} per unit; management should Buy.",
        f"Relevant cost to make = {rand_fmt(allocated_fc)} per unit; management should Make.",
    ]
    exp = (
        f"Make or Buy Decision Rule:\n"
        f"Only avoidable relevant costs matter. Fixed overheads ({rand_fmt(allocated_fc)}) are sunk/unavoidable and will be paid regardless.\n"
        f"Relevant Cost to Make = Direct Materials ({rand_fmt(dm)}) + Direct Labour ({rand_fmt(dl)}) + Variable Overheads ({rand_fmt(var_foh)}) = {rand_fmt(tot_var_cost)}.\n"
        f"Since Making in-house ({rand_fmt(tot_var_cost)}) is cheaper than Buying ({rand_fmt(external_price)}), {biz} saves {rand_fmt(external_price - tot_var_cost)} per unit by making."
    )
    hint = "Ignore unavoidable fixed costs; compare total variable cost to make with the external purchase price."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Prime Cost", dm * 1000, dl * 1000, var_foh * 1000))
    return finish(seed, 39, "39_make_or_buy_decision_analysis", item, "multiple_choice", ["misconception_including_unavoidable_fixed_overheads_in_make_or_buy"])


def b40_special_order_pricing_decision(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    normal_sp = r.randint(180, 260)
    var_cost = int(normal_sp * 0.55)
    special_offer_price = var_cost + r.randint(15, 35)
    order_units = r.randint(4, 9) * 100
    incremental_profit = (special_offer_price - var_cost) * order_units

    q = (
        f"{biz} has spare production capacity. A hotel chain offers to buy a one-off batch of {order_units:,} custom chairs "
        f"at a discounted price of {rand_fmt(special_offer_price)} per unit (normal retail price is {rand_fmt(normal_sp)}). "
        f"The variable cost to produce each chair is {rand_fmt(var_cost)}. Existing fixed costs will not change. "
        f"Should {biz} accept the special order, and what is the incremental operating profit?"
    )
    c = f"Accept the order; it generates an incremental contribution margin and increases operating profit by {rand_fmt(incremental_profit)}."
    d = [
        f"Reject the order; selling below normal price ({rand_fmt(normal_sp)}) always causes an automatic financial loss.",
        f"Accept the order; incremental profit is {rand_fmt(order_units * special_offer_price)}.",
        f"Reject the order; fixed costs will double immediately.",
    ]
    exp = (
        f"Special Order Decision Rule:\n"
        f"When idle capacity exists and existing regular sales are not cannibalized, accept if Special Price > Variable Cost:\n"
        f"Special Price ({rand_fmt(special_offer_price)}) - Variable Cost ({rand_fmt(var_cost)}) = Contribution of {rand_fmt(special_offer_price - var_cost)} per unit.\n"
        f"Total Incremental Profit = {order_units:,} units x {rand_fmt(special_offer_price - var_cost)} = {rand_fmt(incremental_profit)}."
    )
    hint = "When spare capacity exists, accept any order priced above variable cost."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, 160000, var_cost, special_offer_price, 160000 // (special_offer_price - var_cost)))
    return finish(seed, 40, "40_special_order_pricing_decision", item, "multiple_choice", ["misconception_rejecting_profitable_special_order_due_to_normal_price"])


def b41_budgetary_control_cycle_mechanics(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Describe the 5-stage sequential cycle of 'Budgetary Control' applied in managerial accounting at {biz}."
    )
    c = "1. Establish operational objectives and set budgets -> 2. Execute business operations -> 3. Record actual financial and cost results -> 4. Analyze variances (Actual vs Budget) -> 5. Take corrective management action and revise future plans."
    d = [
        "1. Pay tax to SARS -> 2. Audit balance sheet -> 3. Fire staff -> 4. Publish newspaper advert -> 5. Close company.",
        "1. Guess sales -> 2. Spend cash -> 3. Blame suppliers -> 4. Borrow loan -> 5. Repeat.",
        "1. Balance general ledger -> 2. Post trial balance -> 3. Close nominal accounts -> 4. Prepare balance sheet -> 5. File returns.",
    ]
    exp = (
        f"The Budgetary Control Cycle provides continuous operational governance:\n"
        f"Planning (setting standard targets) -> Execution -> Measurement (recording actuals) -> Variance Analysis (investigating deviations) -> Corrective Action (feedback loop into next cycle)."
    )
    hint = "Plan -> Execute -> Record actuals -> Analyze variances -> Take corrective action."
    item = T(q, c, d, exp, hint, build_budget_control_cycle_svg(seed, "Variance Analysis"))
    return finish(seed, 41, "41_budgetary_control_cycle_mechanics", item, "multiple_choice", ["misconception_omitting_corrective_action_from_budget_cycle"])


def b42_calculating_cost_and_revenue_variances(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    budget_sales = r.randint(400, 600) * 1000
    actual_sales = budget_sales + r.choice([-30000, -15000, 25000, 40000])
    sales_var = actual_sales - budget_sales

    budget_mat = r.randint(120, 180) * 1000
    actual_mat = budget_mat + r.choice([-12000, -8000, 15000, 22000])
    mat_var = actual_mat - budget_mat

    q = (
        f"In June, the management accounting report of {biz} reflects:\n"
        f"- Sales Revenue: Budgeted {rand_fmt(budget_sales)}, Actual {rand_fmt(actual_sales)}\n"
        f"- Direct Materials Cost: Budgeted {rand_fmt(budget_mat)}, Actual {rand_fmt(actual_mat)}\n\n"
        f"Calculate the Sales Revenue variance and the Direct Materials cost variance."
    )
    sales_var_str = f"{rand_fmt(abs(sales_var))} ({'Favourable' if sales_var > 0 else 'Unfavourable'})"
    mat_var_str = f"{rand_fmt(abs(mat_var))} ({'Unfavourable' if mat_var > 0 else 'Favourable'})"

    c = f"Sales Variance: {sales_var_str}; Materials Variance: {mat_var_str}."
    d = [
        f"Sales Variance: {rand_fmt(abs(sales_var))} (Unfavourable); Materials Variance: {rand_fmt(abs(mat_var))} (Unfavourable).",
        f"Sales Variance: {rand_fmt(budget_sales + actual_sales)}; Materials Variance: {rand_fmt(budget_mat + actual_mat)}.",
        f"Sales Variance: {sales_var_str}; Materials Variance: {rand_fmt(abs(mat_var) + 5000)} (Favourable).",
    ]
    exp = (
        f"Variance Analysis:\n"
        f"1. Sales Revenue Variance = Actual ({rand_fmt(actual_sales)}) - Budgeted ({rand_fmt(budget_sales)}) = {rand_fmt(sales_var)}. "
        f"{'Actual revenue exceeded budget (Favourable)' if sales_var > 0 else 'Actual revenue fell short of budget (Unfavourable)'}.\n"
        f"2. Materials Cost Variance = Actual ({rand_fmt(actual_mat)}) - Budgeted ({rand_fmt(budget_mat)}) = {rand_fmt(mat_var)}. "
        f"{'Actual spending exceeded cost budget (Unfavourable)' if mat_var > 0 else 'Actual spending was below cost budget (Favourable)'}."
    )
    hint = "Higher revenue than budget is Favourable; higher cost than budget is Unfavourable."
    item = T(q, c, d, exp, hint, build_budget_control_cycle_svg(seed, "Variance Analysis"))
    return finish(seed, 42, "42_calculating_cost_and_revenue_variances", item, "multiple_choice", ["misconception_treating_cost_overruns_as_favourable"])


def b43_classifying_variances_favourable_vs_unfavourable(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"In managerial performance evaluation at {biz}, what fundamental rule determines whether a variance "
        f"is classified as Favourable (F) or Unfavourable (U)?"
    )
    c = "A variance is Favourable if it increases operating profit relative to the budget (higher revenue or lower cost); it is Unfavourable if it decreases operating profit (lower revenue or higher cost)."
    d = [
        "A variance is Favourable whenever the actual number is bigger than the budgeted number, regardless of whether it is revenue or expense.",
        "Variances are always Unfavourable because budgets must be followed without any deviation.",
        "A variance is Favourable only if approved in writing by SARS.",
    ]
    exp = (
        f"The Profit Rule for Variances:\n"
        f"- Revenues: Actual > Budget = Favourable (F); Actual < Budget = Unfavourable (U).\n"
        f"- Costs/Expenses: Actual < Budget = Favourable (F); Actual > Budget = Unfavourable (U)."
    )
    hint = "Favourable means it increases profit; unfavourable means it reduces profit."
    table = {
        "headers": ["Variance Item", "Budget Condition", "Impact on Profit", "Classification"],
        "rows": [
            [{"value": "Actual Sales > Budgeted Sales", "type": "given"}, {"value": "Revenue Exceeded", "type": "given"}, {"value": "Increases Net Profit", "type": "given"}, {"value": "Favourable (F)", "type": "required"}],
            [{"value": "Actual Cost > Budgeted Cost", "type": "given"}, {"value": "Cost Overrun", "type": "given"}, {"value": "Reduces Net Profit", "type": "given"}, {"value": "Unfavourable (U)", "type": "required"}],
            [{"value": "Actual Cost < Budgeted Cost", "type": "given"}, {"value": "Cost Savings", "type": "given"}, {"value": "Increases Net Profit", "type": "given"}, {"value": "Favourable (F)", "type": "required"}],
            [{"value": "Actual Sales < Budgeted Sales", "type": "given"}, {"value": "Revenue Shortfall", "type": "given"}, {"value": "Reduces Net Profit", "type": "given"}, {"value": "Unfavourable (U)", "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_budget_control_cycle_svg(seed, "Variance Analysis"), table)
    return finish(seed, 43, "43_classifying_variances_favourable_vs_unfavourable", item, "tabular_calculation", ["misconception_confusing_favourable_and_unfavourable_cost_variances"])


def b44_investigating_material_cost_variances(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    mat_var_amt = r.randint(20, 50) * 1000

    q = (
        f"The July cost report of {biz} reveals an Unfavourable Direct Materials variance of {rand_fmt(mat_var_amt)}. "
        f"Which two distinct operational root causes should the management accountant investigate?"
    )
    c = "1. Material Price Variance: paying higher purchase prices per kg than budgeted (supplier price increases, freight, loss of bulk discounts); 2. Material Quantity/Usage Variance: using more raw materials than budgeted (excessive workshop scrap, offcuts, worker inexperience, or defective stock)."
    d = [
        "1. Commercial bank overdraft interest rate increases (affecting financing costs); 2. Factory building property insurance premium hikes.",
        "1. Corporate income tax bracket adjustments announced by SARS (affecting net profit); 2. Owner personal cash and stock drawings.",
        "1. Credit customer bad debt defaults (affecting debtors' allowances); 2. Straight-line depreciation on commercial delivery vehicles.",
    ]
    exp = (
        f"A materials cost overrun stems from either Price (paying too much per unit of input) or Quantity (wasting raw materials during production). "
        f"Management must isolate price factors from shopfloor operational waste to take corrective action."
    )
    hint = "Material variance splits into price paid per unit vs quantity of materials consumed."
    item = T(q, c, d, exp, hint, build_budget_control_cycle_svg(seed, "Analyze"))
    return finish(seed, 44, "44_investigating_material_cost_variances", item, "multiple_choice", ["misconception_blaming_general_overheads_for_materials_variance"])


def b45_investigating_labour_cost_variances(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    lab_var_amt = r.randint(15, 40) * 1000

    q = (
        f"Direct Labour costs at {biz} exceeded the budget by {rand_fmt(lab_var_amt)} (Unfavourable). "
        f"Which operational factors explain this labour cost variance?"
    )
    c = "Labour Rate factors (paying unplanned overtime wage premiums, union wage increases) or Labour Efficiency factors (machine breakdowns, power outages, poor supervision, or worker slowness resulting in more hours worked per unit)."
    d = [
        "Municipal rate factors (paying higher annual commercial property taxes) or insurance adjustments on factory buildings.",
        "Commercial discount factors (offering higher prompt settlement or trade discounts to cash customers on finished stock).",
        "Credit control factors (writing off irrecoverable bad debts from overdue credit customers in the Debtors Ledger).",
    ]
    exp = (
        f"Labour variances split into Rate (wages paid per hour vs budgeted rate) and Efficiency (hours required to produce each unit vs standard hours). "
        f"Overtime premiums and production downtime are the primary culprits for labour overruns."
    )
    hint = "Labour variance is driven by wage rates (overtime) and worker efficiency (hours per unit)."
    item = T(q, c, d, exp, hint, build_budget_control_cycle_svg(seed, "Corrective Action"))
    return finish(seed, 45, "45_investigating_labour_cost_variances", item, "multiple_choice", ["misconception_confusing_labour_rate_with_labour_efficiency"])


def b46_investigating_overhead_spending_variances(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    foh_var_amt = r.randint(18, 45) * 1000

    q = (
        f"Factory Overheads at {biz} exceeded the monthly budget by {rand_fmt(foh_var_amt)}. "
        f"Which operational causes are most likely responsible for this overhead spending variance?"
    )
    c = "Unexpected municipal electricity tariff increases, emergency machinery maintenance call-out fees, factory heating costs, or price increases in indirect lubricants and cleaning supplies."
    d = [
        "Increased sales volume of finished dining suites to retail customers during seasonal promotional campaigns.",
        "Lower raw material timber purchases from primary forestry suppliers during the quieter winter trading month.",
        "Reduced commercial bank overdraft balances resulting from accelerated collections from credit debtors.",
    ]
    exp = (
        f"Factory Overheads represent indirect support costs. Variances are commonly triggered by municipal utility tariff hikes (Eskom electricity rates), "
        f"unplanned plant repairs, and rising costs of workshop consumables."
    )
    hint = "Look for indirect cost drivers like municipal utility increases and machine repair bills."
    item = T(q, c, d, exp, hint, build_budget_control_cycle_svg(seed, "Analyze"))
    return finish(seed, 46, "46_investigating_overhead_spending_variances", item, "multiple_choice", ["misconception_blaming_direct_materials_for_overhead_variances"])


def b47_responsibility_accounting_centres(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"In responsibility accounting at {biz}, differentiate between a 'Cost Centre', a 'Profit Centre', "
        f"and an 'Investment Centre'."
    )
    c = "A Cost Centre manager is accountable only for controlling costs (e.g. factory workshop); a Profit Centre manager is accountable for both revenues and costs (e.g. retail boutique); an Investment Centre manager is accountable for revenues, costs, and capital investment in assets (e.g. an autonomous regional division)."
    d = [
        "All three responsibility centres are identical commercial bank accounts maintained separately for salaries, suppliers, and capital tax reserves.",
        "A Cost Centre maximizes advertising reach; a Profit Centre files provisional SARS tax returns; an Investment Centre trades listed shares on the JSE.",
        "Cost Centres exist exclusively in national government departments, whereas private companies operate only Profit Centres and Investment Centres.",
    ]
    exp = (
        f"Responsibility accounting aligns authority with accountability:\n"
        f"- Cost Centre: Focuses purely on minimizing resource waste and controlling budgeted costs.\n"
        f"- Profit Centre: Generates sales revenue and controls associated expenses to deliver an operating margin.\n"
        f"- Investment Centre: Has capital expenditure authority and is judged on return on invested assets."
    )
    hint = "Cost centres control expenses; profit centres manage revenues and expenses; investment centres oversee capital assets."
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Information Scope"))
    return finish(seed, 47, "47_responsibility_accounting_centres", item, "multiple_choice", ["misconception_holding_cost_centre_managers_accountable_for_sales_revenue"])


def b48_ethical_dimensions_in_managerial_accounting(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    mgr = pick(r, MANAGER_NAMES)

    q = (
        f"{mgr} is preparing the annual production budget for {biz}. To ensure a performance bonus, "
        f"the manager deliberately inflates cost estimates by 15% and artificially depresses projected sales targets. "
        f"What unethical managerial accounting practice does this illustrate, and why is it detrimental to the business?"
    )
    c = "Budgetary Slack (Budget Padding); it conceals operating inefficiencies, distorts resource allocation, and leads to sub-optimal company planning."
    d = [
        "Straight-line depreciation; it accelerates wear and tear on machines.",
        "Zero-base budgeting; it forces departments to justify every expense from zero.",
        "Favourable material variance; it improves the financial position of the company.",
    ]
    exp = (
        f"Budgetary slack (padding) occurs when managers intentionally underestimate revenues or overestimate expenses to make performance targets easily achievable. "
        f"It undermines the integrity of managerial planning, wastes company funds, and breaches professional ethics."
    )
    hint = "Intentionally inflating cost estimates to make targets easy to hit is called budgetary slack or padding."
    item = T(q, c, d, exp, hint, build_budget_control_cycle_svg(seed, "Plan"))
    return finish(seed, 48, "48_ethical_dimensions_in_managerial_accounting", item, "multiple_choice", ["misconception_considering_budget_padding_as_prudent_financial_planning"])


def b49_integration_of_managerial_records_into_financial_statements(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    unit_cost = r.randint(45, 95)
    unsold_units = r.randint(600, 1500)
    inventory_val = unit_cost * unsold_units

    q = (
        f"{biz} manufactures products at a cost of {rand_fmt(unit_cost)} per unit determined by the managerial cost accounting system. "
        f"At year-end, {unsold_units:,} finished units remain unsold in the warehouse. "
        f"Explain how this managerial cost accounting figure directly integrates into the annual Financial Statements."
    )
    c = f"The {unsold_units:,} unsold units are valued at {rand_fmt(inventory_val)} ({unsold_units:,} x {rand_fmt(unit_cost)}) and disclosed as Trading Stock under Current Assets (Note 4) on the Balance Sheet, while sold units form Cost of Sales in the Income Statement."
    d = [
        f"The {rand_fmt(inventory_val)} is deducted from Owner's Equity as personal drawings.",
        f"Managerial cost records are forbidden from ever appearing in the financial statements by GAAP.",
        f"The entire {rand_fmt(inventory_val)} is recorded as a Non-Current Liability owed to suppliers.",
    ]
    exp = (
        f"Managerial accounting feeds financial statements directly:\n"
        f"1. Finished goods inventory on the Balance Sheet is valued at manufacturing cost per unit: {unsold_units:,} units x {rand_fmt(unit_cost)} = {rand_fmt(inventory_val)}.\n"
        f"2. When sold, the same unit cost determines Cost of Sales in the Statement of Comprehensive Income."
    )
    hint = "Manufacturing cost per unit determines the value of unsold stock in Note 4 and Cost of Sales in the Income Statement."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Total Cost", int(inventory_val * 0.5), int(inventory_val * 0.3), int(inventory_val * 0.2)))
    return finish(seed, 49, "49_integration_of_managerial_records_into_financial_statements", item, "multiple_choice", ["misconception_believing_managerial_cost_data_never_affects_financial_statements"])


def b50_comprehensive_financial_vs_managerial_master_case(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    mgr = pick(r, MANAGER_NAMES)

    units_prod = r.choice([4000, 5000, 6000])
    sp = 150
    dm = 45 * units_prod
    dl = 35 * units_prod
    foh_fixed = 120000
    foh_var = 10 * units_prod

    tot_var_cost = dm + dl + foh_var
    vc_unit = tot_var_cost // units_prod
    cm_unit = sp - vc_unit
    bep_units = foh_fixed // cm_unit
    bep_rands = bep_units * sp

    q = (
        f"Comprehensive Master Case for {biz} under operational review by {mgr}:\n"
        f"- Planned annual output: {units_prod:,} units selling at {rand_fmt(sp)} per unit\n"
        f"- Direct Materials: {rand_fmt(dm)}, Direct Labour: {rand_fmt(dl)}\n"
        f"- Variable Factory Overheads: {rand_fmt(foh_var)}\n"
        f"- Fixed Factory Overheads: {rand_fmt(foh_fixed)}\n\n"
        f"Calculate the Contribution Margin per unit, the Break-Even Point in units, and the Break-Even Point in Rands."
    )
    c = f"Contribution Margin = {rand_fmt(cm_unit)} per unit; BEP = {bep_units:,} units; BEP in Rands = {rand_fmt(bep_rands)}."
    d = [
        f"Contribution Margin = {rand_fmt(cm_unit - 10)} per unit; BEP = {bep_units + 500:,} units; BEP in Rands = {rand_fmt(bep_rands + 50000)}.",
        f"Contribution Margin = {rand_fmt(sp)} per unit; BEP = {foh_fixed // sp:,} units; BEP in Rands = {rand_fmt(foh_fixed)}.",
        f"Contribution Margin = {rand_fmt(cm_unit)} per unit; BEP = {units_prod:,} units; BEP in Rands = {rand_fmt(units_prod * sp)}.",
    ]
    exp = (
        f"Master Solution Integration:\n"
        f"1. Variable Cost per unit = [Direct Material ({rand_fmt(dm)}) + Direct Labour ({rand_fmt(dl)}) + Variable Overheads ({rand_fmt(foh_var)})] / {units_prod:,} units\n"
        f"= {rand_fmt(tot_var_cost)} / {units_prod:,} = {rand_fmt(vc_unit)} per unit.\n"
        f"2. Contribution Margin per unit = Selling Price ({rand_fmt(sp)}) - Variable Cost ({rand_fmt(vc_unit)}) = {rand_fmt(cm_unit)} per unit.\n"
        f"3. Break-Even Point in Units = Fixed Overheads ({rand_fmt(foh_fixed)}) / Contribution per unit ({rand_fmt(cm_unit)}) = {bep_units:,} units.\n"
        f"4. Break-Even Point in Rands = {bep_units:,} units x {rand_fmt(sp)} = {rand_fmt(bep_rands)}."
    )
    hint = "Find variable cost per unit, subtract from selling price for contribution margin, then divide fixed overheads by contribution."
    table = {
        "headers": ["Management Metric", "Formula & Calculation", "Value"],
        "rows": [
            [{"value": "Variable Cost per unit", "type": "given"}, {"value": f"{rand_fmt(tot_var_cost)} / {units_prod:,} units", "type": "given"}, {"value": rand_fmt(vc_unit), "type": "given"}],
            [{"value": "Contribution Margin per unit", "type": "required"}, {"value": f"{rand_fmt(sp)} - {rand_fmt(vc_unit)}", "type": "given"}, {"value": rand_fmt(cm_unit), "type": "required"}],
            [{"value": "Break-Even Point (Units)", "type": "required"}, {"value": f"{rand_fmt(foh_fixed)} / {rand_fmt(cm_unit)}", "type": "given"}, {"value": f"{bep_units:,} units", "type": "required"}],
            [{"value": "Break-Even Point (Rands)", "type": "required"}, {"value": f"{bep_units:,} units x {rand_fmt(sp)}", "type": "given"}, {"value": rand_fmt(bep_rands), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, foh_fixed, vc_unit, sp, bep_units), table)
    return finish(seed, 50, "50_comprehensive_financial_vs_managerial_master_case", item, "tabular_calculation", ["misconception_including_fixed_costs_in_unit_variable_cost", "misconception_bep_rand_calculation_error"])


BUILDERS_26_50: Dict[str, Callable[[int, str], Dict[str, Any]]] = {
    "26_linear_total_cost_model": b26_linear_total_cost_model,
    "27_cost_projection_at_differing_production_levels": b27_cost_projection_at_differing_production_levels,
    "28_high_low_method_cost_separation": b28_high_low_method_cost_separation,
    "29_relevant_range_concept_and_boundaries": b29_relevant_range_concept_and_boundaries,
    "30_step_fixed_costs_in_capacity_expansion": b30_step_fixed_costs_in_capacity_expansion,
    "31_contribution_margin_per_unit_calculation": b31_contribution_margin_per_unit_calculation,
    "32_contribution_margin_ratio_calculation": b32_contribution_margin_ratio_calculation,
    "33_break_even_point_in_units_calculation": b33_break_even_point_in_units_calculation,
    "34_break_even_point_in_rands_calculation": b34_break_even_point_in_rands_calculation,
    "35_margin_of_safety_in_units_calculation": b35_margin_of_safety_in_units_calculation,
    "36_margin_of_safety_percentage_calculation": b36_margin_of_safety_percentage_calculation,
    "37_target_profit_production_volume": b37_target_profit_production_volume,
    "38_cash_flow_vs_profit_forecast_reconciliation": b38_cash_flow_vs_profit_forecast_reconciliation,
    "39_make_or_buy_decision_analysis": b39_make_or_buy_decision_analysis,
    "40_special_order_pricing_decision": b40_special_order_pricing_decision,
    "41_budgetary_control_cycle_mechanics": b41_budgetary_control_cycle_mechanics,
    "42_calculating_cost_and_revenue_variances": b42_calculating_cost_and_revenue_variances,
    "43_classifying_variances_favourable_vs_unfavourable": b43_classifying_variances_favourable_vs_unfavourable,
    "44_investigating_material_cost_variances": b44_investigating_material_cost_variances,
    "45_investigating_labour_cost_variances": b45_investigating_labour_cost_variances,
    "46_investigating_overhead_spending_variances": b46_investigating_overhead_spending_variances,
    "47_responsibility_accounting_centres": b47_responsibility_accounting_centres,
    "48_ethical_dimensions_in_managerial_accounting": b48_ethical_dimensions_in_managerial_accounting,
    "49_integration_of_managerial_records_into_financial_statements": b49_integration_of_managerial_records_into_financial_statements,
    "50_comprehensive_financial_vs_managerial_master_case": b50_comprehensive_financial_vs_managerial_master_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

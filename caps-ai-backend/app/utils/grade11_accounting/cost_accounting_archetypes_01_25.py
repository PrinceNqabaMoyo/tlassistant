"""Grade 11 Accounting: Cost Accounting (Manufacturing) — Archetypes 01 to 25.

Covers:
- Cost Concepts, Classifications & 3 Cost Elements (01–10)
- Direct Material & Direct Labour Cost Calculations (11–20)
- Factory Overhead Cost (FOC) Part 1: Indirect Costs & Departmental Allocations (21–25)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 3/01. Cost accounting Manufacturing.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.cost_accounting_common import (
    MANUFACTURERS,
    build_break_even_chart_svg,
    build_cost_classification_wheel_svg,
    build_production_cost_flow_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# 01–10: COST CONCEPTS, CLASSIFICATIONS & 3 COST ELEMENTS
# =====================================================================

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


def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Manufacturing vs Retail business: purchasing raw materials to transform into finished goods."""
    r = random.Random(seed)
    firm, prod, city = pick(r, MANUFACTURERS)

    q_text = (
        f"**{firm}** in {city} manufactures {prod}. "
        f"Which statement best explains the fundamental operational and accounting difference "
        f"between a **manufacturing business** and a **retail (trading) business**?"
    )

    options = [
        "A manufacturing business purchases raw materials and converts them into finished goods through factory labour and machinery, whereas a retail business buys ready-made merchandise from suppliers and resells it at a mark-up without physical transformation.",
        "A manufacturing business is exempt from keeping inventory accounts, whereas a retail business must keep three separate inventory accounts.",
        "A manufacturing business sells exclusively on credit, whereas a retail business operates solely as a cash enterprise.",
        "A manufacturing business does not incur operating expenses, whereas a retail business incurs only variable production costs.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "A manufacturing business purchases raw materials and converts them into finished goods through factory labour and machinery, whereas a retail business buys ready-made merchandise from suppliers and resells it at a mark-up without physical transformation."
    )

    worked = (
        f"**Manufacturing vs Retail Business Nature**\n\n"
        f"- **Manufacturing Firm**: Incurs three categories of costs (Direct Material, Direct Labour, Factory Overheads) to fabricate finished products ({prod}). Maintains three inventory accounts: Raw Materials, Work-in-Process (WIP), and Finished Goods.\n"
        f"- **Retail (Trading) Firm**: Simply buys finished inventory ready for resale (Trading Stock) and sells it to consumers without altering the item."
    )

    hints = make_hints(
        "Does a manufacturer make goods from raw materials or buy ready-made goods?",
        "A manufacturer converts raw materials into finished products through factory processes.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("01_manufacturing_vs_retail_business_nature", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Classification: Direct Costs vs Indirect Costs."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)

    q_text = (
        f"In analyzing factory expenditures at **{firm}**, how does an accountant distinguish "
        f"between a **Direct Cost** and an **Indirect Cost**?"
    )

    options = [
        "A direct cost can be easily, accurately, and economically traced directly to a specific unit of the manufactured product, whereas an indirect cost is a shared factory expense that cannot be traced to an individual unit.",
        "A direct cost is always paid in physical cash, whereas an indirect cost is settled via electronic bank transfer.",
        "A direct cost only occurs at financial year-end, whereas an indirect cost occurs daily.",
        "A direct cost is classified under Administration, whereas an indirect cost is classified under Selling.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "A direct cost can be easily, accurately, and economically traced directly to a specific unit of the manufactured product, whereas an indirect cost is a shared factory expense that cannot be traced to an individual unit."
    )

    worked = (
        f"**Direct vs Indirect Costs**\n\n"
        f"- **Direct Costs**: Can be directly identified with the finished product (e.g., leather and soles for boots, wages of assembly line workers).\n"
        f"- **Indirect Costs**: Necessary for production but cannot be traced to a single unit (e.g., factory supervisor salary, factory lighting, machine oil, rent).\n"
        f"- All indirect manufacturing costs are pooled into **Factory Overhead Cost**."
    )

    hints = make_hints(
        "Can you trace a direct cost directly into a single product?",
        "Yes; direct costs trace directly into the product, while indirect costs are shared factory expenses.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("02_direct_vs_indirect_costs_classification", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Classification: Fixed Costs vs Variable Costs behavior."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)

    q_text = (
        f"When production output increases from 10 000 units to 20 000 units at **{firm}**, "
        f"how do **Total Fixed Costs** and **Variable Cost per unit** behave?"
    )

    options = [
        "Total Fixed Costs remain constant in total, while Variable Cost per unit remains constant per unit (meaning total variable costs double).",
        "Total Fixed Costs double, while Variable Cost per unit drops to zero.",
        "Both Total Fixed Costs and Variable Cost per unit decline by 50%.",
        "Total Fixed Costs fluctuate randomly, while Variable Cost per unit increases exponentially.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "Total Fixed Costs remain constant in total, while Variable Cost per unit remains constant per unit (meaning total variable costs double)."
    )

    worked = (
        f"**Cost Behavior Principles**\n\n"
        f"- **Fixed Costs (Total)**: Remain unchanged regardless of output within relevant capacity (e.g., factory rent).\n"
        f"- **Fixed Cost per unit**: Declines as output expands (economies of scale).\n"
        f"- **Variable Cost (Total)**: Increases in direct proportion to production volume.\n"
        f"- **Variable Cost per unit**: Remains constant per unit produced (e.g., raw material per boot)."
    )

    hints = make_hints(
        "Does factory rent change if you make 10 000 or 20 000 units?",
        "No; total fixed costs stay constant, and variable cost per unit stays constant.",
        worked,
    )

    d_spec = build_break_even_chart_svg(r, business_name=firm)
    return finish("03_fixed_vs_variable_costs_behavior", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Product Costs (inventoriable production costs) vs Period Costs."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)

    q_text = (
        f"In cost accounting at **{firm}**, which items are classified as **Product Costs** "
        f"and which are classified as **Period Costs**?"
    )

    options = [
        "Direct Materials, Direct Labour, and Factory Overheads are Product Costs (inventoriable in WIP and Finished Goods), while Administration and Selling & Distribution expenses are Period Costs (expensed immediately in the Income Statement).",
        "Head office administrative salaries and marketing advertising are inventoriable Product Costs, while direct raw materials are Period Costs.",
        "All factory and office expenses incurred by a manufacturing firm remain capitalized as Product Costs until the business is liquidated.",
        "Carriage inwards on direct raw materials is a Period Cost, while finished-goods delivery vehicle fuel is capitalized as a Product Cost.",
    ]
    options = _ensure_distinct_mcq_options(options, None)
    r.shuffle(options)
    ans_idx = options.index(
        "Direct Materials, Direct Labour, and Factory Overheads are Product Costs (inventoriable in WIP and Finished Goods), while Administration and Selling & Distribution expenses are Period Costs (expensed immediately in the Income Statement)."
    )

    worked = (
        f"**Product Costs vs Period Costs**\n\n"
        f"- **Product Costs**: All manufacturing costs (Direct Material, Direct Labour, Factory Overheads). They attach to the inventory and are capitalized into the Cost of Finished Goods.\n"
        f"- **Period Costs**: Non-manufacturing costs (Administrative salaries, office rent, advertising, sales commission). They expire with time and are expensed in full in the period incurred."
    )

    hints = make_hints(
        "Are factory costs product costs or period costs?",
        "Factory costs are Product Costs; office and sales expenses are Period Costs.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("04_product_costs_vs_period_costs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: The 3 core manufacturing cost elements."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    dm = r.choice([350000, 480000, 620000])
    dl = r.choice([250000, 320000, 400000])
    foc = r.choice([150000, 200000, 260000])
    tmc = dm + dl + foc

    q_text = (
        f"For the financial year, the accounting records of **{firm}** show:\n"
        f"- Direct Material Cost: **{rand_fmt(dm)}**\n"
        f"- Direct Labour Cost: **{rand_fmt(dl)}**\n"
        f"- Factory Overhead Cost: **{rand_fmt(foc)}**\n"
        f"What is the **Total Manufacturing Cost (TMC)** incurred during the year?"
    )

    options = [
        f"{rand_fmt(tmc)} (sum of all 3 core manufacturing cost elements)",
        f"{rand_fmt(dm + dl)} (Prime Cost only)",
        f"{rand_fmt(dl + foc)} (Conversion Cost only)",
        f"{rand_fmt(tmc + 100000)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tmc)} (sum of all 3 core manufacturing cost elements)")

    worked = (
        f"**Total Manufacturing Cost (TMC) Calculation**\n\n"
        f"- **Direct Material Cost**: {rand_fmt(dm)}\n"
        f"- **Direct Labour Cost**: {rand_fmt(dl)}\n"
        f"- **Factory Overhead Cost**: {rand_fmt(foc)}\n"
        f"- **Total Manufacturing Cost**: {rand_fmt(dm)} + {rand_fmt(dl)} + {rand_fmt(foc)} = **{rand_fmt(tmc)}**."
    )

    hints = make_hints(
        "Add the three manufacturing cost elements together: Direct Material + Direct Labour + Factory Overheads.",
        f"Evaluate {rand_fmt(dm)} + {rand_fmt(dl)} + {rand_fmt(foc)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=dm, direct_lab=dl, factory_oh=foc)
    return finish("05_three_core_manufacturing_cost_elements", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Primary Cost definition: Direct Material Cost + Direct Labour Cost."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    dm = r.choice([380000, 450000, 520000])
    dl = r.choice([280000, 340000, 410000])
    prime = dm + dl

    q_text = (
        f"At **{firm}**, Direct Raw Material Cost for the period was **{rand_fmt(dm)}** "
        f"and Direct Labour Cost was **{rand_fmt(dl)}**. Factory Overheads totaled R180 000. "
        f"What was the **Primary Cost (Prime Cost)** of production?"
    )

    options = [
        f"{rand_fmt(prime)} (Direct Material + Direct Labour)",
        f"{rand_fmt(prime + 180000)} (Total Manufacturing Cost)",
        f"{rand_fmt(dl + 180000)} (Conversion Cost)",
        f"{rand_fmt(dm)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(prime)} (Direct Material + Direct Labour)")

    worked = (
        f"**Primary Cost (Prime Cost) Calculation**\n\n"
        f"- **Definition**: Primary cost represents the aggregate of all direct production costs.\n"
        f"- **Formula**: $\\text{{Primary Cost}} = \\text{{Direct Material Cost}} + \\text{{Direct Labour Cost}}$\n"
        f"- **Calculation**: {rand_fmt(dm)} + {rand_fmt(dl)} = **{rand_fmt(prime)}**.\n\n"
        f"Note: Factory Overheads are excluded from Prime Cost."
    )

    hints = make_hints(
        "Prime cost is the sum of direct materials and direct labour only.",
        f"Evaluate {rand_fmt(dm)} + {rand_fmt(dl)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=dm, direct_lab=dl)
    return finish("06_prime_cost_primary_cost_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Conversion Cost definition: Direct Labour Cost + Factory Overhead Cost."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    dl = r.choice([310000, 390000, 470000])
    foc = r.choice([160000, 210000, 270000])
    conv = dl + foc

    q_text = (
        f"In evaluating factory efficiency at **{firm}**, the financial controller determines that "
        f"Direct Labour Cost is **{rand_fmt(dl)}** and Factory Overhead Cost is **{rand_fmt(foc)}** "
        f"(Direct Material was R550 000). What is the total **Conversion Cost**?"
    )

    options = [
        f"{rand_fmt(conv)} (Direct Labour + Factory Overheads)",
        f"{rand_fmt(conv + 550000)} (Total Manufacturing Cost)",
        f"{rand_fmt(550000 + dl)} (Prime Cost)",
        f"{rand_fmt(foc)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(conv)} (Direct Labour + Factory Overheads)")

    worked = (
        f"**Conversion Cost Calculation**\n\n"
        f"- **Definition**: The total cost required to convert raw materials into finished products.\n"
        f"- **Formula**: $\\text{{Conversion Cost}} = \\text{{Direct Labour Cost}} + \\text{{Factory Overhead Cost}}$\n"
        f"- **Calculation**: {rand_fmt(dl)} + {rand_fmt(foc)} = **{rand_fmt(conv)}**.\n\n"
        f"Direct materials are excluded because Conversion Cost reflects the transformation process."
    )

    hints = make_hints(
        "Conversion cost is the cost to transform materials: Direct Labour + Factory Overheads.",
        f"Evaluate {rand_fmt(dl)} + {rand_fmt(foc)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("07_conversion_cost_definition_and_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Administration Cost classification: office expenses (Period Cost)."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    off_sal = r.choice([180000, 220000, 260000])
    off_rent = r.choice([60000, 80000, 95000])
    audit = r.choice([35000, 45000, 55000])
    stationery = r.choice([12000, 15000, 18000])
    tot_admin = off_sal + off_rent + audit + stationery

    q_text = (
        f"The accounting records of **{firm}** reflect:\n"
        f"- Office Salaries: **{rand_fmt(off_sal)}**\n"
        f"- Head Office Rent: **{rand_fmt(off_rent)}**\n"
        f"- Audit and Legal Fees: **{rand_fmt(audit)}**\n"
        f"- Office Stationery: **{rand_fmt(stationery)}**\n"
        f"What is the total amount disclosed under **Administration Costs** in the financial statements?"
    )

    options = [
        f"{rand_fmt(tot_admin)}",
        f"{rand_fmt(tot_admin - stationery)}",
        f"{rand_fmt(off_sal + off_rent)}",
        f"{rand_fmt(tot_admin * 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, f"{rand_fmt(tot_admin)}")
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_admin)}")

    worked = (
        f"**Administration Costs Compilation**\n\n"
        f"- **Office Salaries**: {rand_fmt(off_sal)}\n"
        f"- **Head Office Rent**: {rand_fmt(off_rent)}\n"
        f"- **Audit & Legal Fees**: {rand_fmt(audit)}\n"
        f"- **Office Stationery**: {rand_fmt(stationery)}\n"
        f"- **Total Administration Costs**: {rand_fmt(off_sal)} + {rand_fmt(off_rent)} + {rand_fmt(audit)} + {rand_fmt(stationery)} = **{rand_fmt(tot_admin)}**.\n\n"
        f"Administration costs relate strictly to general office management and are never added to the Production Cost of Finished Goods."
    )

    hints = make_hints(
        "Sum all office and administrative expenses.",
        f"Evaluate {rand_fmt(off_sal)} + {rand_fmt(off_rent)} + {rand_fmt(audit)} + {rand_fmt(stationery)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("08_administration_costs_classification", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Selling and Distribution Cost classification: sales and marketing expenses."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    comm = r.choice([95000, 130000, 160000])
    ad = r.choice([45000, 60000, 75000])
    fuel = r.choice([35000, 48000, 58000])
    depr_van = r.choice([25000, 35000, 45000])
    tot_sell = comm + ad + fuel + depr_van

    q_text = (
        f"At **{firm}**, marketing and sales expenditures were:\n"
        f"- Sales Representatives' Commission: **{rand_fmt(comm)}**\n"
        f"- National Advertising Campaigns: **{rand_fmt(ad)}**\n"
        f"- Delivery Van Fuel and Maintenance: **{rand_fmt(fuel)}**\n"
        f"- Depreciation on Delivery Vans: **{rand_fmt(depr_van)}**\n"
        f"What is the total disclosed under **Selling and Distribution Costs**?"
    )

    options = [
        f"{rand_fmt(tot_sell)}",
        f"{rand_fmt(comm + ad)}",
        f"{rand_fmt(tot_sell - depr_van)}",
        f"{rand_fmt(tot_sell * 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_sell)}")

    worked = (
        f"**Selling and Distribution Costs Compilation**\n\n"
        f"- **Sales Commission**: {rand_fmt(comm)}\n"
        f"- **Advertising**: {rand_fmt(ad)}\n"
        f"- **Delivery Van Running Costs**: {rand_fmt(fuel)}\n"
        f"- **Delivery Van Depreciation**: {rand_fmt(depr_van)}\n"
        f"- **Total Selling & Distribution Costs**: {rand_fmt(comm)} + {rand_fmt(ad)} + {rand_fmt(fuel)} + {rand_fmt(depr_van)} = **{rand_fmt(tot_sell)}**."
    )

    hints = make_hints(
        "Add together sales commission, advertising, delivery fuel, and delivery vehicle depreciation.",
        f"Evaluate {rand_fmt(comm)} + {rand_fmt(ad)} + {rand_fmt(fuel)} + {rand_fmt(depr_van)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("09_selling_and_distribution_costs_classification", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Total Cost of Production vs Total Cost of the Business."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    pcfg = r.choice([950000, 1200000, 1500000])
    admin = r.choice([180000, 240000, 300000])
    selling = r.choice([140000, 190000, 250000])
    tot_bus = pcfg + admin + selling

    q_text = (
        f"At **{firm}**, the Production Cost of Finished Goods was **{rand_fmt(pcfg)}**, "
        f"Administration Costs were **{rand_fmt(admin)}**, and Selling and Distribution Costs were **{rand_fmt(selling)}**. "
        f"What was the **Total Cost of the Business** for the financial year?"
    )

    options = [
        f"{rand_fmt(tot_bus)} (Production + Administration + Selling)",
        f"{rand_fmt(pcfg)} (Production Cost only)",
        f"{rand_fmt(admin + selling)} (Commercial overheads only)",
        f"{rand_fmt(tot_bus - selling)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_bus)} (Production + Administration + Selling)")

    worked = (
        f"**Total Cost of the Business Calculation**\n\n"
        f"- **Production Cost of Finished Goods**: {rand_fmt(pcfg)}\n"
        f"- **Administration Costs**: {rand_fmt(admin)}\n"
        f"- **Selling and Distribution Costs**: {rand_fmt(selling)}\n"
        f"- **Total Business Cost**: {rand_fmt(pcfg)} + {rand_fmt(admin)} + {rand_fmt(selling)} = **{rand_fmt(tot_bus)}**.\n\n"
        f"Total Cost of the Business encompasses both manufacturing costs and non-manufacturing period costs."
    )

    hints = make_hints(
        "Total business cost is the sum of production cost, administration cost, and selling cost.",
        f"Evaluate {rand_fmt(pcfg)} + {rand_fmt(admin)} + {rand_fmt(selling)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("10_total_production_cost_vs_total_business_cost", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 11–20: DIRECT MATERIAL & DIRECT LABOUR COST CALCULATIONS
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Direct Raw Material Cost calculation: Note 1 to Production Cost Statement."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    open_rm = r.choice([65000, 85000, 110000])
    purch_rm = r.choice([380000, 460000, 550000])
    carriage = r.choice([15000, 22000, 30000])
    close_rm = r.choice([55000, 75000, 95000])
    dm_cost = open_rm + purch_rm + carriage - close_rm

    q_text = (
        f"The raw material records of **{firm}** show:\n"
        f"- Raw materials on hand at beginning of year: **{rand_fmt(open_rm)}**\n"
        f"- Net purchases of raw materials during the year: **{rand_fmt(purch_rm)}**\n"
        f"- Carriage on raw materials purchased: **{rand_fmt(carriage)}**\n"
        f"- Raw materials on hand at end of year: **{rand_fmt(close_rm)}**\n"
        f"What is the **Direct Material Cost** (raw materials issued to production) for the year?"
    )

    options = [
        f"{rand_fmt(dm_cost)}",
        f"{rand_fmt(open_rm + purch_rm - close_rm)} (omitting carriage)",
        f"{rand_fmt(dm_cost + close_rm)} (omitting closing stock deduction)",
        f"{rand_fmt(purch_rm + carriage)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(dm_cost)}")

    worked = (
        f"**Direct Material Cost (Note 1) Calculation**\n\n"
        f"1. Opening stock of raw materials: {rand_fmt(open_rm)}\n"
        f"2. Add: Net purchases of raw materials: {rand_fmt(purch_rm)}\n"
        f"3. Add: Carriage on raw materials: {rand_fmt(carriage)}\n"
        f"   Cost of raw materials available: {rand_fmt(open_rm + purch_rm + carriage)}\n"
        f"4. Less: Closing stock of raw materials: {rand_bracket_fmt(close_rm)}\n"
        f"- **Direct Material Cost**: **{rand_fmt(dm_cost)}**."
    )

    hints = make_hints(
        "Formula: Opening Stock + Purchases + Carriage - Closing Stock = Direct Materials Used.",
        f"Evaluate {rand_fmt(open_rm)} + {rand_fmt(purch_rm)} + {rand_fmt(carriage)} - {rand_fmt(close_rm)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=dm_cost)
    return finish("11_direct_material_cost_note_1_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Direct Raw Material ledger account: compiling Raw Materials Inventory Account."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    open_bal = r.choice([50000, 70000, 90000])
    purch = r.choice([320000, 420000, 520000])
    returns = r.choice([12000, 18000, 24000])
    issued = r.choice([300000, 380000, 470000])
    # Close = Open + Purch - Returns - Issued
    close_bal = open_bal + purch - returns - issued

    q_text = (
        f"In the General Ledger of **{firm}**, the **Raw Material Stock Account** has the following entries:\n"
        f"- Debit: Opening Balance **{rand_fmt(open_bal)}**\n"
        f"- Debit: Bank / Creditors Control (Purchases) **{rand_fmt(purch)}**\n"
        f"- Credit: Creditors Control (Returns to suppliers) **{rand_fmt(returns)}**\n"
        f"- Credit: Work-in-Process Stock (Raw materials issued to factory) **{rand_fmt(issued)}**\n"
        f"What is the **closing balance (Balance c/d)** on the Raw Material Stock Account?"
    )

    options = [
        f"{rand_fmt(close_bal)}",
        f"{rand_fmt(open_bal + purch)}",
        f"{rand_fmt(issued - returns)}",
        f"{rand_fmt(close_bal + returns)}",
    ]
    options = _ensure_distinct_mcq_options(options, f"{rand_fmt(close_bal)}")
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(close_bal)}")

    worked = (
        f"**Balancing the Raw Material Stock T-Account**\n\n"
        f"1. **Total Debits**: {rand_fmt(open_bal)} + {rand_fmt(purch)} = **{rand_fmt(open_bal + purch)}**\n"
        f"2. **Less Credits**: Returns ({rand_fmt(returns)}) + Issued to WIP ({rand_fmt(issued)}) = **{rand_fmt(returns + issued)}**\n"
        f"3. **Closing Balance (Balance c/d)**: {rand_fmt(open_bal + purch)} - {rand_fmt(returns + issued)} = **{rand_fmt(close_bal)}**."
    )

    hints = make_hints(
        "Subtract returns and issues to factory from opening balance plus purchases.",
        f"Evaluate {rand_fmt(open_bal)} + {rand_fmt(purch)} - {rand_fmt(returns)} - {rand_fmt(issued)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=issued)
    return finish("12_raw_materials_inventory_taccount_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Carriage on raw materials and customs import duties capitalization."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    invoice = r.choice([300000, 450000, 600000])
    customs = r.choice([30000, 45000, 60000])
    carriage = r.choice([15000, 25000, 35000])
    total_cost = invoice + customs + carriage

    q_text = (
        f"**{firm}** imports specialized raw materials with an invoice price of **{rand_fmt(invoice)}**. "
        f"The firm pays **{rand_fmt(customs)}** in customs import duties and **{rand_fmt(carriage)}** for freight delivery "
        f"to the factory warehouse. How are customs duties and carriage on purchases treated in cost accounting?"
    )

    options = [
        f"Both customs duties and freight carriage are capitalized as part of Direct Material Cost, giving a total acquisition cost of {rand_fmt(total_cost)}.",
        f"Customs duties are expensed as Administration Cost, and carriage is expensed under Selling and Distribution.",
        f"Only the invoice price ({rand_fmt(invoice)}) is recorded; freight is ignored under the prudence concept.",
        f"Both items are deducted from the partner Current Accounts.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Both customs duties and freight carriage are capitalized as part of Direct Material Cost, giving a total acquisition cost of {rand_fmt(total_cost)}."
    )

    worked = (
        f"**Capitalization of Acquisition Expenses (IAS 2 / CAPS)**\n\n"
        f"- **Historical Cost Rule**: The cost of inventory includes all costs incurred in bringing the raw materials to their present location and condition ready for manufacturing.\n"
        f"- **Total Direct Material Cost**: Invoice ({rand_fmt(invoice)}) + Customs ({rand_fmt(customs)}) + Carriage ({rand_fmt(carriage)}) = **{rand_fmt(total_cost)}**."
    )

    hints = make_hints(
        "Does the cost of raw materials include freight and customs duties to get them to the factory?",
        "Yes; freight carriage and customs duties are added directly to the cost of raw materials.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=total_cost)
    return finish("13_carriage_and_customs_duties_capitalization", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Direct Labour Cost calculation: Note 2 to Production Cost Statement."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    workers = r.choice([10, 15, 20])
    hours = 1800
    hourly_rate = r.choice([60, 75, 90])
    basic_wages = workers * hours * hourly_rate

    q_text = (
        f"At **{firm}**, **{workers}** assembly line production workers worked **{hours:,}** normal hours each "
        f"during the year at a basic rate of **R{hourly_rate}** per hour. (There were no overtime or bonus payments). "
        f"What is the total basic **Direct Labour Cost** before employer contributions?"
    )

    options = [
        f"{rand_fmt(basic_wages)} ({workers} workers x {hours:,} hours x R{hourly_rate})",
        f"{rand_fmt(basic_wages // workers)} (one worker's wages)",
        f"{rand_fmt(basic_wages * 2)}",
        f"{rand_fmt(basic_wages - 100000)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(basic_wages)} ({workers} workers x {hours:,} hours x R{hourly_rate})")

    worked = (
        f"**Direct Labour Basic Wage Calculation**\n\n"
        f"- **Total Worker Hours**: {workers} workers x {hours:,} hours = **{workers * hours:,} hours**\n"
        f"- **Basic Direct Wages**: {workers * hours:,} hours x R{hourly_rate}/hour = **{rand_fmt(basic_wages)}**\n\n"
        f"Direct labour encompasses workers directly transforming materials on the factory line."
    )

    hints = make_hints(
        f"Multiply workers ({workers}) by hours ({hours:,}) by the hourly rate (R{hourly_rate}).",
        f"Evaluate {workers} x {hours:,} x R{hourly_rate} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_lab=basic_wages)
    return finish("14_direct_labour_cost_note_2_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Direct Labour overtime: basic rate + overtime premium accounting treatment."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    basic_rate = r.choice([80, 100, 120])
    ot_hours = r.choice([200, 300, 400])
    # Overtime at 1.5x basic rate
    normal_element = ot_hours * basic_rate
    premium_element = ot_hours * int(basic_rate * 0.5)
    total_ot_pay = normal_element + premium_element

    q_text = (
        f"Production line workers at **{firm}** worked **{ot_hours}** overtime hours at time-and-a-half (1,5 times the basic rate of R{basic_rate}/hour). "
        f"Under standard cost accounting principles, if overtime is worked due to general production volume increases, "
        f"what is the total overtime payment, and how is it classified in the Production Cost Statement?"
    )

    options = [
        f"Total overtime pay is {rand_fmt(total_ot_pay)}; the normal rate portion ({rand_fmt(normal_element)}) is Direct Labour, and the overtime premium ({rand_fmt(premium_element)}) is classified under Factory Overhead Cost.",
        f"The entire {rand_fmt(total_ot_pay)} must be classified under Administration Costs.",
        f"The entire {rand_fmt(total_ot_pay)} is deducted from raw material inventory.",
        f"Overtime payments are illegal under South African labour law and cannot be recorded.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Total overtime pay is {rand_fmt(total_ot_pay)}; the normal rate portion ({rand_fmt(normal_element)}) is Direct Labour, and the overtime premium ({rand_fmt(premium_element)}) is classified under Factory Overhead Cost."
    )

    worked = (
        f"**Overtime Accounting Treatment in Manufacturing**\n\n"
        f"1. **Total Overtime Rate**: R{basic_rate} x 1.5 = R{int(basic_rate * 1.5)}/hour\n"
        f"2. **Total Overtime Pay**: {ot_hours} hours x R{int(basic_rate * 1.5)} = **{rand_fmt(total_ot_pay)}**\n"
        f"3. **Cost Classification Rule**:\n"
        f"   • Basic wage element ({ot_hours} x R{basic_rate} = **{rand_fmt(normal_element)}**): **Direct Labour Cost**\n"
        f"   • Overtime premium ({ot_hours} x R{int(basic_rate * 0.5)} = **{rand_fmt(premium_element)}**): **Factory Overhead Cost**."
    )

    hints = make_hints(
        "Is the overtime bonus premium treated as direct labour or factory overhead?",
        "The normal wage part is Direct Labour, while the overtime premium is treated as Factory Overhead.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_lab=normal_element, factory_oh=premium_element + 150000)
    return finish("15_direct_labour_overtime_accounting_treatment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Direct Labour employer contributions: UIF, SDL, pension, medical aid."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    basic_wages = r.choice([400000, 500000, 600000])
    uif_pct = 1  # 1%
    sdl_pct = 1  # 1%
    pension_pct = 8  # 8%
    tot_contrib_pct = uif_pct + sdl_pct + pension_pct  # 10%
    contrib_amt = int(basic_wages * tot_contrib_pct / 100)
    total_dlc = basic_wages + contrib_amt

    q_text = (
        f"At **{firm}**, basic gross wages paid to direct assembly workers totaled **{rand_fmt(basic_wages)}**. "
        f"The employer contributes 1% for UIF, 1% for Skills Development Levy (SDL), and 8% towards the workers' pension fund. "
        f"What is the total **Direct Labour Cost** disclosed in **Note 2**?"
    )

    options = [
        f"{rand_fmt(total_dlc)} (Basic wages {rand_fmt(basic_wages)} + 10% employer contributions {rand_fmt(contrib_amt)})",
        f"{rand_fmt(basic_wages)} (Basic wages only)",
        f"{rand_fmt(contrib_amt)} (Contributions only)",
        f"{rand_fmt(total_dlc + 50000)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"{rand_fmt(total_dlc)} (Basic wages {rand_fmt(basic_wages)} + 10% employer contributions {rand_fmt(contrib_amt)})"
    )

    worked = (
        f"**Direct Labour Cost (Note 2) Compilation**\n\n"
        f"- **Basic Gross Wages**: {rand_fmt(basic_wages)}\n"
        f"- **Add Employer Contributions ({tot_contrib_pct}%)**:\n"
        f"  • UIF (1%): {rand_fmt(basic_wages * 0.01)}\n"
        f"  • SDL (1%): {rand_fmt(basic_wages * 0.01)}\n"
        f"  • Pension Fund (8%): {rand_fmt(basic_wages * 0.08)}\n"
        f"  • Total Contributions: **{rand_fmt(contrib_amt)}**\n"
        f"- **Total Direct Labour Cost**: {rand_fmt(basic_wages)} + {rand_fmt(contrib_amt)} = **{rand_fmt(total_dlc)}**."
    )

    hints = make_hints(
        f"Add the {tot_contrib_pct}% employer contributions to the basic gross wages.",
        f"Evaluate {rand_fmt(basic_wages)} + {tot_contrib_pct}% ({rand_fmt(contrib_amt)}) carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_lab=total_dlc)
    return finish("16_direct_labour_employer_contributions_uif_sdl_pension", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Compiling Direct Material Cost Note (Note 1 to Production Cost Statement)."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    open_s = r.choice([70000, 90000])
    purch = r.choice([420000, 500000])
    carriage = r.choice([18000, 24000])
    customs = r.choice([25000, 35000])
    close_s = r.choice([60000, 80000])
    tot_dm = open_s + purch + carriage + customs - close_s

    q_text = (
        f"Compile **Note 1: Direct Material Cost** for **{firm}** from the following data:\n"
        f"- Opening stock of raw materials: **{rand_fmt(open_s)}**\n"
        f"- Purchases of raw materials: **{rand_fmt(purch)}**\n"
        f"- Carriage on purchases: **{rand_fmt(carriage)}**\n"
        f"- Customs import duty: **{rand_fmt(customs)}**\n"
        f"- Closing stock of raw materials: **{rand_fmt(close_s)}**\n"
        f"What is the final Direct Material Cost figure to be transferred to the Production Cost Statement?"
    )

    options = [
        f"{rand_fmt(tot_dm)}",
        f"{rand_fmt(tot_dm + close_s)}",
        f"{rand_fmt(purch + carriage)}",
        f"{rand_fmt(tot_dm - customs)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_dm)}")

    worked = (
        f"**Note 1: Direct Material Cost**\n\n"
        f"| Details | Amount |\n"
        f"| :--- | :--- |\n"
        f"| Balance at beginning of year | {rand_fmt(open_s)} |\n"
        f"| Add: Purchases of raw materials | {rand_fmt(purch)} |\n"
        f"| Add: Carriage on purchases | {rand_fmt(carriage)} |\n"
        f"| Add: Customs duty on raw materials | {rand_fmt(customs)} |\n"
        f"| Less: Balance at end of year | {rand_bracket_fmt(close_s)} |\n"
        f"| **Direct Material Cost** | **{rand_fmt(tot_dm)}** |\n"
    )

    hints = make_hints(
        "Add opening stock, purchases, carriage, and customs duty, then subtract closing stock.",
        f"Evaluate {rand_fmt(open_s)} + {rand_fmt(purch)} + {rand_fmt(carriage)} + {rand_fmt(customs)} - {rand_fmt(close_s)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=tot_dm)
    return finish("17_compiling_direct_material_cost_note_1", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Compiling Direct Labour Cost Note (Note 2 to Production Cost Statement)."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    wages = r.choice([360000, 440000, 520000])
    uif = int(wages * 0.01)
    pension = int(wages * 0.07)
    med_aid = int(wages * 0.04)
    tot_dl = wages + uif + pension + med_aid

    q_text = (
        f"In compiling **Note 2: Direct Labour Cost** for **{firm}**, the bookkeeper records:\n"
        f"- Direct production wages: **{rand_fmt(wages)}**\n"
        f"- Employer UIF contribution (1%): **{rand_fmt(uif)}**\n"
        f"- Employer Pension contribution (7%): **{rand_fmt(pension)}**\n"
        f"- Employer Medical Aid contribution (4%): **{rand_fmt(med_aid)}**\n"
        f"What is the total Direct Labour Cost transferred to the Production Cost Statement?"
    )

    options = [
        f"{rand_fmt(tot_dl)}",
        f"{rand_fmt(wages)} (excluding contributions)",
        f"{rand_fmt(tot_dl - uif)}",
        f"{rand_fmt(tot_dl * 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_dl)}")

    worked = (
        f"**Note 2: Direct Labour Cost**\n\n"
        f"| Details | Amount |\n"
        f"| :--- | :--- |\n"
        f"| Gross production wages | {rand_fmt(wages)} |\n"
        f"| Add: UIF contribution (1%) | {rand_fmt(uif)} |\n"
        f"| Add: Pension contribution (7%) | {rand_fmt(pension)} |\n"
        f"| Add: Medical aid contribution (4%) | {rand_fmt(med_aid)} |\n"
        f"| **Direct Labour Cost** | **{rand_fmt(tot_dl)}** |\n"
    )

    hints = make_hints(
        "Sum the gross production wages and all employer contributions.",
        f"Evaluate {rand_fmt(wages)} + {rand_fmt(uif)} + {rand_fmt(pension)} + {rand_fmt(med_aid)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_lab=tot_dl)
    return finish("18_compiling_direct_labour_cost_note_2", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Primary Cost calculation and direct cost ratio analysis (Direct Material : Direct Labour)."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    # 3:2 ratio
    unit = r.choice([100000, 150000, 200000])
    dm = unit * 3
    dl = unit * 2
    prime = dm + dl

    q_text = (
        f"At **{firm}**, Direct Material Cost is **{rand_fmt(dm)}** and Direct Labour Cost is **{rand_fmt(dl)}**. "
        f"What is the Primary Cost, and what is the simplified ratio of **Direct Material Cost to Direct Labour Cost**?"
    )

    options = [
        f"Primary Cost: {rand_fmt(prime)} | Ratio: 3 : 2",
        f"Primary Cost: {rand_fmt(prime)} | Ratio: 2 : 3",
        f"Primary Cost: {rand_fmt(dm)} | Ratio: 1 : 1",
        f"Primary Cost: {rand_fmt(prime + 100000)} | Ratio: 5 : 1",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"Primary Cost: {rand_fmt(prime)} | Ratio: 3 : 2")

    worked = (
        f"**Primary Cost & Cost Ratio Analysis**\n\n"
        f"1. **Primary Cost**: {rand_fmt(dm)} + {rand_fmt(dl)} = **{rand_fmt(prime)}**\n"
        f"2. **Cost Ratio**: {dm} : {dl} -> Divide both by {unit} -> **3 : 2**\n\n"
        f"Significance: Indicates that material costs make up 60% of prime cost while labour accounts for 40%."
    )

    hints = make_hints(
        "Add DM and DL for Primary Cost, then reduce the ratio to simplest form.",
        f"Evaluate {rand_fmt(dm)} + {rand_fmt(dl)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=dm, direct_lab=dl)
    return finish("19_primary_cost_and_direct_cost_ratios", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Deducing missing figures in Direct Material or Direct Labour notes."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    open_s = 60000
    carriage = 18000
    close_s = 55000
    dm_cost = 450000
    # Purchases = DM Cost + Close - Open - Carriage
    purch = dm_cost + close_s - open_s - carriage

    q_text = (
        f"In **Note 1: Direct Material Cost** for **{firm}**, the following data is provided:\n"
        f"- Opening stock of raw materials: **{rand_fmt(open_s)}**\n"
        f"- Carriage on purchases: **{rand_fmt(carriage)}**\n"
        f"- Closing stock of raw materials: **{rand_fmt(close_s)}**\n"
        f"- Total Direct Material Cost used: **{rand_fmt(dm_cost)}**\n"
        f"What was the amount of **Purchases of raw materials** for the year?"
    )

    options = [
        f"{rand_fmt(purch)}",
        f"{rand_fmt(purch + carriage)}",
        f"{rand_fmt(dm_cost - open_s)}",
        f"{rand_fmt(dm_cost + close_s)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(purch)}")

    worked = (
        f"**Deducing Missing Purchases Figure**\n\n"
        f"- Formula: $\\text{{Opening Stock}} + \\text{{Purchases}} + \\text{{Carriage}} - \\text{{Closing Stock}} = \\text{{Direct Material Cost}}$\n"
        f"- Substituting: {rand_fmt(open_s)} + \\text{{Purchases}} + {rand_fmt(carriage)} - {rand_fmt(close_s)} = {rand_fmt(dm_cost)}\n"
        f"- $\\text{{Purchases}} = {rand_fmt(dm_cost)} + {rand_fmt(close_s)} - {rand_fmt(open_s)} - {rand_fmt(carriage)} = **{rand_fmt(purch)}**$."
    )

    hints = make_hints(
        "Work backwards from Direct Material Cost: add closing stock, then subtract opening stock and carriage.",
        f"Evaluate {rand_fmt(dm_cost)} + {rand_fmt(close_s)} - {rand_fmt(open_s)} - {rand_fmt(carriage)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=dm_cost)
    return finish("20_deducing_missing_figures_in_direct_cost_notes", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 21–25: FACTORY OVERHEAD COST (FOC) PART 1
# =====================================================================

def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Identification and nature of Factory Overhead Costs (indirect production expenses)."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)

    q_text = (
        f"Which collection of expense items at **{firm}** consists **strictly of Factory Overhead Costs**?"
    )

    options = [
        "Factory rent, factory supervisor salary, machine lubricants/consumables, depreciation on factory equipment, and factory water & electricity.",
        "Direct raw materials, direct assembly wages, and head office stationery.",
        "Advertising, sales commissions, delivery driver wages, and office audit fees.",
        "Finished goods transport, dividend payments to partners, and bank interest on loans.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "Factory rent, factory supervisor salary, machine lubricants/consumables, depreciation on factory equipment, and factory water & electricity."
    )

    worked = (
        f"**Factory Overhead Cost Nature**\n\n"
        f"- **Definition**: All indirect costs incurred inside the factory building during the manufacturing process.\n"
        f"- **Included**: Factory rent, factory supervisor/security salaries, machine maintenance/repairs, machine depreciation, indirect materials (cleaning rags, thread, glue, lubricants), factory electricity.\n"
        f"- **Excluded**: Raw materials and direct line labour (Prime Cost); office and sales costs (Period Costs)."
    )

    hints = make_hints(
        "Are factory overheads indirect costs incurred inside the factory?",
        "Yes; indirect costs like factory supervisor pay, machine depreciation, and factory rent are Factory Overheads.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("21_factory_overhead_cost_identification_and_nature", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Indirect Materials calculation: consumable factory stores used."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    open_stores = r.choice([8000, 12000, 15000])
    purch_stores = r.choice([38000, 48000, 58000])
    close_stores = r.choice([6000, 9000, 11000])
    stores_used = open_stores + purch_stores - close_stores

    q_text = (
        f"At **{firm}**, the records for indirect consumables (factory cleaning materials, machine lubricants, sandpaper) reflect:\n"
        f"- Consumable stores on hand at start of year: **{rand_fmt(open_stores)}**\n"
        f"- Purchases of consumable stores during year: **{rand_fmt(purch_stores)}**\n"
        f"- Consumable stores on hand at end of year: **{rand_fmt(close_stores)}**\n"
        f"What is the amount of **Indirect Materials (consumable stores used)** included in Factory Overhead Cost?"
    )

    options = [
        f"{rand_fmt(stores_used)}",
        f"{rand_fmt(purch_stores)} (purchases only)",
        f"{rand_fmt(stores_used + close_stores)}",
        f"{rand_fmt(open_stores + purch_stores)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(stores_used)}")

    worked = (
        f"**Indirect Materials / Consumable Stores Used**\n\n"
        f"- **Opening stores on hand**: {rand_fmt(open_stores)}\n"
        f"- **Add Purchases during year**: {rand_fmt(purch_stores)}\n"
        f"- **Less Closing stores on hand**: {rand_bracket_fmt(close_stores)}\n"
        f"- **Consumables Used**: {rand_fmt(open_stores)} + {rand_fmt(purch_stores)} - {rand_fmt(close_stores)} = **{rand_fmt(stores_used)}**.\n\n"
        f"This expense is entered under Note 3: Factory Overhead Cost."
    )

    hints = make_hints(
        "Formula: Opening consumables + Purchases - Closing consumables = Consumables used.",
        f"Evaluate {rand_fmt(open_stores)} + {rand_fmt(purch_stores)} - {rand_fmt(close_stores)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, factory_oh=stores_used + 120000)
    return finish("22_indirect_materials_consumable_stores_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Indirect Labour calculation: salaries of factory supervisor, security, cleaners."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    sup_sal = r.choice([180000, 220000, 250000])
    sec_wages = r.choice([75000, 90000, 110000])
    clean_wages = r.choice([48000, 60000, 72000])
    tot_ind_lab = sup_sal + sec_wages + clean_wages

    q_text = (
        f"At **{firm}**, the factory payroll reflects the following indirect factory personnel costs:\n"
        f"- Factory Production Supervisor's Salary: **{rand_fmt(sup_sal)}**\n"
        f"- Factory Gate Security Guards' Wages: **{rand_fmt(sec_wages)}**\n"
        f"- Factory Floor Cleaners' Wages: **{rand_fmt(clean_wages)}**\n"
        f"What is the total **Indirect Labour Cost** included under Factory Overhead Cost (Note 3)?"
    )

    options = [
        f"{rand_fmt(tot_ind_lab)}",
        f"{rand_fmt(sup_sal)}",
        f"{rand_fmt(sec_wages + clean_wages)}",
        f"{rand_fmt(tot_ind_lab * 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_ind_lab)}")

    worked = (
        f"**Indirect Labour Cost Compilation**\n\n"
        f"- **Factory Supervisor**: {rand_fmt(sup_sal)}\n"
        f"- **Factory Security**: {rand_fmt(sec_wages)}\n"
        f"- **Factory Cleaners**: {rand_fmt(clean_wages)}\n"
        f"- **Total Indirect Labour**: {rand_fmt(sup_sal)} + {rand_fmt(sec_wages)} + {rand_fmt(clean_wages)} = **{rand_fmt(tot_ind_lab)}**.\n\n"
        f"These workers support the factory operations but do not physically assemble the finished product."
    )

    hints = make_hints(
        "Sum all indirect factory staff costs: supervisor + security + factory cleaners.",
        f"Evaluate {rand_fmt(sup_sal)} + {rand_fmt(sec_wages)} + {rand_fmt(clean_wages)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, factory_oh=tot_ind_lab + 80000)
    return finish("23_indirect_labour_factory_supervisor_salaries", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Factory municipal utilities: allocating electricity and water between Factory and Office."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    tot_power = r.choice([120000, 160000, 200000])
    # Factory uses 75%, Office uses 25% (3:1 ratio)
    fact_power = int(tot_power * 0.75)
    off_power = tot_power - fact_power

    q_text = (
        f"During the year, **{firm}** paid a total municipal water and electricity bill of **{rand_fmt(tot_power)}**. "
        f"Meter readings indicate that **75%** of the power was consumed by heavy factory production machinery, "
        f"with the remaining 25% consumed by the administrative sales office. "
        f"How much is allocated to **Factory Overhead Cost** and how much to **Administration Costs**?"
    )

    options = [
        f"Factory Overhead: {rand_fmt(fact_power)} (75%) | Administration: {rand_fmt(off_power)} (25%)",
        f"Factory Overhead: {rand_fmt(tot_power)} | Administration: R0",
        f"Factory Overhead: {rand_fmt(off_power)} (25%) | Administration: {rand_fmt(fact_power)} (75%)",
        f"Factory Overhead: {rand_fmt(tot_power // 2)} | Administration: {rand_fmt(tot_power // 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"Factory Overhead: {rand_fmt(fact_power)} (75%) | Administration: {rand_fmt(off_power)} (25%)")

    worked = (
        f"**Departmental Utility Cost Allocation**\n\n"
        f"- **Total Water & Electricity**: {rand_fmt(tot_power)}\n"
        f"- **Factory Share (75%)**: {rand_fmt(tot_power)} x 75% = **{rand_fmt(fact_power)}** -> Factory Overhead Cost (Note 3)\n"
        f"- **Office Share (25%)**: {rand_fmt(tot_power)} x 25% = **{rand_fmt(off_power)}** -> Administration Cost (Income Statement)."
    )

    hints = make_hints(
        f"Calculate 75% of {rand_fmt(tot_power)} for the factory and 25% for the office.",
        f"Evaluate {rand_fmt(tot_power)} x 75% carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("24_factory_municipal_utilities_floor_area_allocation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Factory rent and insurance: proportional floor area allocation between Factory and Office."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    tot_rent = r.choice([240000, 300000, 360000])
    # Floor area: Factory 800 m2, Office 200 m2 (total 1000 m2 -> 80% and 20%)
    fact_rent = int(tot_rent * 0.8)
    off_rent = tot_rent - fact_rent

    q_text = (
        f"**{firm}** rents a commercial building for **{rand_fmt(tot_rent)}** per year. "
        f"The premises have a total floor area of 1 000 m², of which **800 m² (80%)** is occupied by the factory workshop "
        f"and **200 m² (20%)** by the administration office. "
        f"What amount of rent must be debited to **Factory Overhead Cost**?"
    )

    options = [
        f"{rand_fmt(fact_rent)} (80% of {rand_fmt(tot_rent)})",
        f"{rand_fmt(off_rent)} (20% of {rand_fmt(tot_rent)})",
        f"{rand_fmt(tot_rent)} (100% of rent)",
        f"{rand_fmt(tot_rent // 2)} (50% equal split)",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(fact_rent)} (80% of {rand_fmt(tot_rent)})")

    worked = (
        f"**Floor Area Rent Allocation**\n\n"
        f"- **Total Annual Rent**: {rand_fmt(tot_rent)}\n"
        f"- **Factory Floor Proportion**: 800 m² / 1 000 m² = **80%**\n"
        f"- **Factory Overhead Rent**: {rand_fmt(tot_rent)} x 80% = **{rand_fmt(fact_rent)}**\n"
        f"- **Administration Rent**: {rand_fmt(tot_rent)} x 20% = **{rand_fmt(off_rent)}**."
    )

    hints = make_hints(
        f"Multiply the total rent ({rand_fmt(tot_rent)}) by 800/1000 (80%).",
        f"Evaluate {rand_fmt(tot_rent)} x 80% carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, factory_oh=fact_rent)
    return finish("25_factory_rent_and_insurance_proportional_split", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_manufacturing_vs_retail_business_nature": arch_01,
    "02_direct_vs_indirect_costs_classification": arch_02,
    "03_fixed_vs_variable_costs_behavior": arch_03,
    "04_product_costs_vs_period_costs": arch_04,
    "05_three_core_manufacturing_cost_elements": arch_05,
    "06_prime_cost_primary_cost_calculation": arch_06,
    "07_conversion_cost_definition_and_calculation": arch_07,
    "08_administration_costs_classification": arch_08,
    "09_selling_and_distribution_costs_classification": arch_09,
    "10_total_production_cost_vs_total_business_cost": arch_10,
    "11_direct_material_cost_note_1_calculation": arch_11,
    "12_raw_materials_inventory_taccount_ledger": arch_12,
    "13_carriage_and_customs_duties_capitalization": arch_13,
    "14_direct_labour_cost_note_2_calculation": arch_14,
    "15_direct_labour_overtime_accounting_treatment": arch_15,
    "16_direct_labour_employer_contributions_uif_sdl_pension": arch_16,
    "17_compiling_direct_material_cost_note_1": arch_17,
    "18_compiling_direct_labour_cost_note_2": arch_18,
    "19_primary_cost_and_direct_cost_ratios": arch_19,
    "20_deducing_missing_figures_in_direct_cost_notes": arch_20,
    "21_factory_overhead_cost_identification_and_nature": arch_21,
    "22_indirect_materials_consumable_stores_calculation": arch_22,
    "23_indirect_labour_factory_supervisor_salaries": arch_23,
    "24_factory_municipal_utilities_floor_area_allocation": arch_24,
    "25_factory_rent_and_insurance_proportional_split": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

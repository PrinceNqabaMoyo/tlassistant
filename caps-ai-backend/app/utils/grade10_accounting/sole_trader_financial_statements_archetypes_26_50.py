"""Financial Statements of a Sole Trader - Archetypes 26 to 50
Notes 4 to 8, Year-End Adjustments Integration, Balance Sheet Equilibrium, and Master Integration Case.

Strictly aligned with South African South African National Curriculum Standards for Grade 10 Accounting Term 3 Topic 4.
6-Pillar Generator Contract compliance. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_accounting.sole_trader_financial_statements_common import (
    BUSINESS_NAMES,
    FINANCIAL_YEARS,
    OWNER_NAMES,
    T,
    build_balance_sheet_structure_svg,
    build_income_statement_waterfall_svg,
    build_tangible_assets_note_grid_svg,
    build_working_capital_breakdown_svg,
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


def b26_tangible_assets_closing_carrying_value_reconciliation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    open_cv = r.randint(160, 240) * 1000
    additions = r.randint(30, 70) * 1000
    disposals_cv = r.randint(15, 35) * 1000
    depreciation = r.randint(20, 45) * 1000
    closing_cv = open_cv + additions - disposals_cv - depreciation

    q = (
        f"In the Vehicles column of Note 3 for {biz}, the following movements are recorded for the year:\n"
        f"- Carrying value at beginning of year: {rand_fmt(open_cv)}\n"
        f"- Additions at cost: {rand_fmt(additions)}\n"
        f"- Disposals at carrying value: {rand_fmt(disposals_cv, bracket_negative=True)}\n"
        f"- Depreciation for the year: {rand_fmt(depreciation, bracket_negative=True)}\n\n"
        f"Calculate the Carrying Value of Vehicles at the end of the financial year."
    )
    c = rand_fmt(closing_cv)
    d = [
        rand_fmt(open_cv + additions + disposals_cv + depreciation),
        rand_fmt(open_cv + additions - depreciation),
        rand_fmt(closing_cv - 15000),
    ]
    exp = (
        f"Carrying Value at end of year = Opening Carrying Value + Additions - Disposals - Depreciation\n"
        f"= {rand_fmt(open_cv)} + {rand_fmt(additions)} - {rand_fmt(disposals_cv)} - {rand_fmt(depreciation)} = {rand_fmt(closing_cv)}."
    )
    hint = "Add additions; deduct disposals at carrying value and depreciation expense."
    table = {
        "headers": ["Vehicles Movement", "Calculation", "Amount"],
        "rows": [
            [{"value": "Carrying value at beginning of year", "type": "given"}, {"value": "Opening Balance", "type": "given"}, {"value": rand_fmt(open_cv), "type": "given"}],
            [{"value": "Additions at cost", "type": "given"}, {"value": "Add", "type": "given"}, {"value": rand_fmt(additions), "type": "given"}],
            [{"value": "Disposals at carrying value", "type": "given"}, {"value": "Less", "type": "given"}, {"value": rand_fmt(disposals_cv, bracket_negative=True), "type": "given"}],
            [{"value": "Depreciation for the year", "type": "given"}, {"value": "Less", "type": "given"}, {"value": rand_fmt(depreciation, bracket_negative=True), "type": "given"}],
            [{"value": "Carrying value at end of year", "type": "required"}, {"value": "Reconciled Balance", "type": "given"}, {"value": rand_fmt(closing_cv), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_tangible_assets_note_grid_svg(seed, "Vehicles", 250000, open_cv + additions, disposals_cv + depreciation, 60000, 15000), table)
    return finish(seed, 26, "26_tangible_assets_closing_carrying_value_reconciliation", item, "tabular_calculation", ["misconception_adding_depreciation_to_carrying_value"])


def b27_land_and_buildings_rule(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    land_cost = r.randint(300, 600) * 1000

    q = (
        f"{biz} owns commercial property (Land and buildings) purchased 5 years ago for {rand_fmt(land_cost)}. "
        f"Which statement correctly reflects the South African CAPS accounting rule regarding depreciation "
        f"and disclosure for Land and buildings in Note 3?"
    )
    c = "Land has an indefinite useful life and is not depreciated; Land and buildings are maintained at original historical cost (or fair value if officially revalued)."
    d = [
        "Land and buildings must be depreciated at 20% per annum on the straight-line method.",
        "Land is depreciated on the diminishing balance method while buildings are not depreciated.",
        "Land and buildings are classified as current assets because property can be sold at any time.",
    ]
    exp = (
        f"In South African CAPS accounting, Land does not depreciate because it does not wear out or have a finite useful life. "
        f"Note 3 reflects Accumulated Depreciation on Land and buildings as R0 (or nil), and carrying value equals cost ({rand_fmt(land_cost)})."
    )
    hint = "Remember that land has an indefinite lifespan and is therefore exempt from depreciation."
    item = T(q, c, d, exp, hint, build_tangible_assets_note_grid_svg(seed, "Land & Bldgs", land_cost, 180000, 50000, 90000, 25000))
    return finish(seed, 27, "27_land_and_buildings_rule", item, "multiple_choice", ["misconception_depreciating_land_and_buildings"])


def b28_note_4_inventories_components(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    stock_count = r.randint(60, 120) * 1000
    consumables = r.randint(4, 12) * 1000
    goods_in_transit = r.randint(8, 20) * 1000
    tot_inventories = stock_count + consumables + goods_in_transit

    q = (
        f"At the physical stocktake on year-end, {biz} determined:\n"
        f"- Trading inventory on hand: {rand_fmt(stock_count)}\n"
        f"- Consumable stores on hand (stationery & packaging): {rand_fmt(consumables)}\n"
        f"- Goods purchased in transit (FOB shipping point, invoice received): {rand_fmt(goods_in_transit)}\n\n"
        f"Calculate the total amount to be disclosed in Note 4 (Inventories) on the Balance Sheet."
    )
    c = rand_fmt(tot_inventories)
    d = [
        rand_fmt(stock_count),
        rand_fmt(stock_count + consumables),
        rand_fmt(tot_inventories - goods_in_transit),
    ]
    exp = (
        f"Note 4 (Inventories) combines all unsold inventories and unconsumed stores on hand at year-end:\n"
        f"Trading Inventory ({rand_fmt(stock_count)}) + Consumable Stores on hand ({rand_fmt(consumables)}) "
        f"+ Goods in Transit ({rand_fmt(goods_in_transit)}) = {rand_fmt(tot_inventories)}."
    )
    hint = "Note 4 includes trading stock, consumable stores on hand, and goods in transit."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, tot_inventories + 90000, 80000, tot_inventories, 60000, 30000))
    return finish(seed, 28, "28_note_4_inventories_components", item, "single_choice", ["misconception_omitting_consumable_stores_from_inventories"])


def b29_trading_stock_valuation_rule(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cost_val = r.randint(80, 150) * 1000
    nrv_val = cost_val - r.randint(6, 18) * 1000

    q = (
        f"At year-end, {biz} holds seasonal stock with an original cost price of {rand_fmt(cost_val)}. "
        f"Due to fashion obsolescence and minor water damage, its Net Realisable Value (estimated selling price less selling expenses) "
        f"is only {rand_fmt(nrv_val)}. At what value must this trading stock be presented in Note 4?"
    )
    c = rand_fmt(nrv_val)
    d = [
        rand_fmt(cost_val),
        rand_fmt((cost_val + nrv_val) // 2),
        rand_fmt(cost_val + (cost_val - nrv_val)),
    ]
    exp = (
        f"Under GAAP prudence / conservatism, inventories must be valued at the LOWER of cost and net realisable value (NRV).\n"
        f"Since NRV ({rand_fmt(nrv_val)}) is lower than Cost ({rand_fmt(cost_val)}), the inventory is valued at {rand_fmt(nrv_val)}, "
        f"and the write-down of {rand_fmt(cost_val - nrv_val)} is recorded as an operating expense (Trading stock deficit/write-off)."
    )
    hint = "Inventories must be valued at the lower of cost and net realisable value."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, nrv_val + 100000, 75000, nrv_val, 65000, 35000))
    return finish(seed, 29, "29_trading_stock_valuation_rule", item, "single_choice", ["misconception_valuing_inventory_at_cost_when_nrv_is_lower"])


def b30_consumable_stores_on_hand_disclosure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    purchased_stat = r.randint(18, 36) * 1000
    unused_stat = r.randint(3, 8) * 1000
    consumed_stat = purchased_stat - unused_stat

    q = (
        f"The stationery account of {biz} showed total purchases of {rand_fmt(purchased_stat)} in the Pre-Adjustment Trial Balance. "
        f"A physical count on 28 February showed stationery on hand of {rand_fmt(unused_stat)}. "
        f"Explain the dual effect of this adjustment in the financial statements."
    )
    c = f"Stationery expense in the Income Statement is reduced to {rand_fmt(consumed_stat)}, and Consumable stores on hand of {rand_fmt(unused_stat)} is disclosed as a Current Asset in Note 4."
    d = [
        f"Stationery expense in the Income Statement is increased to {rand_fmt(purchased_stat + unused_stat)}, with no effect on the Balance Sheet.",
        f"Consumable stores on hand of {rand_fmt(unused_stat)} is recorded under Non-Current Assets, and no change is made to the Income Statement.",
        f"The entire {rand_fmt(purchased_stat)} is removed from the Income Statement and credited to Capital directly.",
    ]
    exp = (
        f"Stationery consumed = Purchases ({rand_fmt(purchased_stat)}) - Unused stock ({rand_fmt(unused_stat)}) = {rand_fmt(consumed_stat)} (Income Statement expense).\n"
        f"The unused portion ({rand_fmt(unused_stat)}) represents an unused economic resource owned at year-end, disclosed in Note 4 (Inventories) as a Current Asset."
    )
    hint = "Only consumed stores are an expense; unused stores become a current asset in Note 4."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, 140000, 60000, 70000 + unused_stat, 45000, 25000))
    return finish(seed, 30, "30_consumable_stores_on_hand_disclosure", item, "multiple_choice", ["misconception_treating_unused_stationery_as_an_expense"])


def b31_note_5_trade_and_other_receivables_components(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    debtors_ctrl = r.randint(45, 95) * 1000
    bad_debts = r.randint(2, 6) * 1000
    net_debtors = debtors_ctrl - bad_debts

    q = (
        f"The Debtors Control balance of {biz} was {rand_fmt(debtors_ctrl)} before year-end adjustments. "
        f"A debtor who owed {rand_fmt(bad_debts)} was declared insolvent and must be written off as irrecoverable. "
        f"Calculate the net Trade Debtors amount to be included in Note 5 (Trade and other receivables)."
    )
    c = rand_fmt(net_debtors)
    d = [
        rand_fmt(debtors_ctrl),
        rand_fmt(debtors_ctrl + bad_debts),
        rand_fmt(net_debtors - 3000),
    ]
    exp = (
        f"Trade Debtors in Note 5 represents collectable accounts receivable:\n"
        f"Debtors Control ({rand_fmt(debtors_ctrl)}) - Bad Debts written off ({rand_fmt(bad_debts)}) = {rand_fmt(net_debtors)}."
    )
    hint = "Subtract bad debts written off from the debtors control balance."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, net_debtors + 110000, 70000, 60000, net_debtors, 50000))
    return finish(seed, 31, "31_note_5_trade_and_other_receivables_components", item, "single_choice", ["misconception_adding_bad_debts_to_debtors"])


def b32_receivables_prepayments_and_accrued_income(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    net_debtors = r.randint(50, 90) * 1000
    prepaid_exp = r.randint(3, 9) * 1000  # Prepaid insurance
    accrued_inc = r.randint(4, 12) * 1000  # Accrued rent income
    tot_receivables = net_debtors + prepaid_exp + accrued_inc

    q = (
        f"In preparing Note 5 for {biz}, the accountant identified:\n"
        f"- Net Trade Debtors: {rand_fmt(net_debtors)}\n"
        f"- Prepaid Insurance (paid for March of next year): {rand_fmt(prepaid_exp)}\n"
        f"- Accrued Rent Income (tenant owes February rent): {rand_fmt(accrued_inc)}\n\n"
        f"Calculate the total for Note 5 (Trade and other receivables) to be shown on the Balance Sheet."
    )
    c = rand_fmt(tot_receivables)
    d = [
        rand_fmt(net_debtors),
        rand_fmt(net_debtors + prepaid_exp - accrued_inc),
        rand_fmt(tot_receivables + 5000),
    ]
    exp = (
        f"Note 5 (Trade and other receivables) aggregates:\n"
        f"Net Trade Debtors ({rand_fmt(net_debtors)}) + Prepaid Expenses ({rand_fmt(prepaid_exp)}) "
        f"+ Accrued Income ({rand_fmt(accrued_inc)}) = {rand_fmt(tot_receivables)}."
    )
    hint = "Both prepaid expenses and accrued income are current assets added to Note 5."
    table = {
        "headers": ["Receivable Category", "Status", "Amount"],
        "rows": [
            [{"value": "Net Trade Debtors", "type": "given"}, {"value": "Debtors Control less Bad Debts", "type": "given"}, {"value": rand_fmt(net_debtors), "type": "given"}],
            [{"value": "Prepaid Expenses (Insurance)", "type": "given"}, {"value": "Benefit in future period", "type": "given"}, {"value": rand_fmt(prepaid_exp), "type": "given"}],
            [{"value": "Accrued Income (Rent)", "type": "given"}, {"value": "Earned but not yet received", "type": "given"}, {"value": rand_fmt(accrued_inc), "type": "given"}],
            [{"value": "Total Trade and other receivables", "type": "required"}, {"value": "Note 5 Total", "type": "given"}, {"value": rand_fmt(tot_receivables), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, tot_receivables + 120000, 85000, 75000, tot_receivables, 45000), table)
    return finish(seed, 32, "32_receivables_prepayments_and_accrued_income", item, "tabular_calculation", ["misconception_classifying_accrued_income_as_liability", "misconception_classifying_prepaid_expense_as_liability"])


def b33_note_6_cash_and_cash_equivalents_components(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    savings_acc = r.randint(20, 50) * 1000
    bank_fav = r.randint(15, 45) * 1000
    cash_float = r.randint(1500, 4000)
    petty_cash = r.randint(800, 2500)
    tot_cash = savings_acc + bank_fav + cash_float + petty_cash

    q = (
        f"At year-end, the liquid cash records of {biz} show:\n"
        f"- 32-day Notice Savings Account: {rand_fmt(savings_acc)}\n"
        f"- Bank account (favourable balance): {rand_fmt(bank_fav)}\n"
        f"- Cash Float in till: {rand_fmt(cash_float)}\n"
        f"- Petty Cash on hand: {rand_fmt(petty_cash)}\n\n"
        f"Calculate the total Cash and cash equivalents to be disclosed in Note 6."
    )
    c = rand_fmt(tot_cash)
    d = [
        rand_fmt(bank_fav + savings_acc),
        rand_fmt(tot_cash - savings_acc),
        rand_fmt(bank_fav + cash_float + petty_cash),
    ]
    exp = (
        f"Note 6 (Cash and cash equivalents) aggregates all readily accessible liquid funds:\n"
        f"Savings account ({rand_fmt(savings_acc)}) + Favourable Bank ({rand_fmt(bank_fav)}) "
        f"+ Cash Float ({rand_fmt(cash_float)}) + Petty Cash ({rand_fmt(petty_cash)}) = {rand_fmt(tot_cash)}."
    )
    hint = "Combine bank, savings account, cash float, and petty cash."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, tot_cash + 150000, 70000, 80000, 70000, tot_cash))
    return finish(seed, 33, "33_note_6_cash_and_cash_equivalents_components", item, "single_choice", ["misconception_omitting_petty_cash_and_cash_float"])


def b34_note_7_owners_equity_reconciliation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    start_bal = r.randint(220, 380) * 1000
    net_profit = r.randint(55, 125) * 1000

    q = (
        f"{owner} of {biz} had Capital of {rand_fmt(start_bal)} on 1 March. "
        f"The Income Statement for the financial year reflected a Net Profit of {rand_fmt(net_profit)}. "
        f"If no additional capital was contributed and no drawings took place, what is the closing equity balance in Note 7?"
    )
    c = rand_fmt(start_bal + net_profit)
    d = [
        rand_fmt(start_bal - net_profit),
        rand_fmt(start_bal),
        rand_fmt(net_profit),
    ]
    exp = (
        f"Net Profit represents the owner's return and increases capital:\n"
        f"Closing Balance = Opening Capital ({rand_fmt(start_bal)}) + Net Profit ({rand_fmt(net_profit)}) = {rand_fmt(start_bal + net_profit)}."
    )
    hint = "Add net profit to the opening capital balance."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Owner's Equity", 350000, 150000, start_bal + net_profit, 80000, 60000))
    return finish(seed, 34, "34_note_7_owners_equity_reconciliation", item, "single_choice", ["misconception_subtracting_net_profit_from_capital"])


def b35_owners_equity_additional_capital_contributions(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    cash_contrib = r.randint(30, 80) * 1000
    vehicle_contrib = r.randint(40, 90) * 1000
    tot_addition = cash_contrib + vehicle_contrib

    q = (
        f"During the financial year, {owner} deposited {rand_fmt(cash_contrib)} personal funds into the business bank account (CRJ) "
        f"and also transferred a private delivery vehicle valued at {rand_fmt(vehicle_contrib)} to {biz} (General Journal). "
        f"What total amount must be recorded as 'Additional capital contributed' in Note 7?"
    )
    c = rand_fmt(tot_addition)
    d = [
        rand_fmt(cash_contrib),
        rand_fmt(vehicle_contrib),
        rand_fmt(tot_addition - 10000),
    ]
    exp = (
        f"Additional capital contributions include all new equity introduced by the proprietor, "
        f"whether in cash ({rand_fmt(cash_contrib)}) or in tangible assets ({rand_fmt(vehicle_contrib)}) = {rand_fmt(tot_addition)}."
    )
    hint = "Capital additions include both cash deposits and personal assets donated to the business."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Owner's Equity", 450000, 180000, 360000 + tot_addition, 110000, 70000))
    return finish(seed, 35, "35_owners_equity_additional_capital_contributions", item, "single_choice", ["misconception_excluding_asset_contributions_from_capital"])


def b36_owners_equity_drawings_deductions(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    cash_draw = r.randint(20, 50) * 1000
    merchandise_draw = r.randint(5, 15) * 1000  # at cost price!
    tot_drawings = cash_draw + merchandise_draw

    q = (
        f"During the year, {owner} withdrew {rand_fmt(cash_draw)} in cash from the business for private household expenses (CPJ) "
        f"and took trading merchandise with a cost price of {rand_fmt(merchandise_draw)} for personal family use (GJ). "
        f"Calculate the total Drawings to be deducted in Note 7 (Owner's Equity)."
    )
    c = rand_fmt(tot_drawings)
    d = [
        rand_fmt(cash_draw),
        rand_fmt(tot_drawings + 5000),
        rand_fmt(cash_draw - merchandise_draw),
    ]
    exp = (
        f"Total Drawings includes all owner withdrawals for non-business use valued at cost:\n"
        f"Cash Drawings ({rand_fmt(cash_draw)}) + Merchandise Drawings at cost ({rand_fmt(merchandise_draw)}) = {rand_fmt(tot_drawings)}."
    )
    hint = "Goods taken for personal use are recorded at cost price and added to total drawings."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Owner's Equity", 400000, 160000, 320000 - tot_drawings, 100000, 70000))
    return finish(seed, 36, "36_owners_equity_drawings_deductions", item, "single_choice", ["misconception_omitting_goods_drawings_from_drawings"])


def b37_owners_equity_closing_balance(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cap_open = r.randint(280, 420) * 1000
    add_cap = r.randint(25, 50) * 1000
    net_profit = r.randint(70, 140) * 1000
    drawings = r.randint(30, 60) * 1000
    closing_cap = cap_open + add_cap + net_profit - drawings

    q = (
        f"The accounts of {biz} reflect:\n"
        f"- Capital at 1 March 2023: {rand_fmt(cap_open)}\n"
        f"- Additional capital contributed: {rand_fmt(add_cap)}\n"
        f"- Net Profit for the year ended 28 February 2024: {rand_fmt(net_profit)}\n"
        f"- Drawings during the year: {rand_fmt(drawings)}\n\n"
        f"Calculate the closing balance of Owner's Equity at 28 February 2024."
    )
    c = rand_fmt(closing_cap)
    d = [
        rand_fmt(cap_open + add_cap + net_profit + drawings),
        rand_fmt(cap_open + net_profit - drawings),
        rand_fmt(closing_cap - 20000),
    ]
    exp = (
        f"Closing Capital = Opening Capital ({rand_fmt(cap_open)}) + Additional Capital ({rand_fmt(add_cap)}) "
        f"+ Net Profit ({rand_fmt(net_profit)}) - Drawings ({rand_fmt(drawings)}) = {rand_fmt(closing_cap)}."
    )
    hint = "Opening capital + additions + net profit - drawings = closing equity."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Owner's Equity", 420000, 170000, closing_cap, 95000, 65000))
    return finish(seed, 37, "37_owners_equity_closing_balance", item, "single_choice", ["misconception_adding_drawings_in_closing_equity"])


def b38_note_8_trade_and_other_payables_components(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    creditors_ctrl = r.randint(35, 75) * 1000

    q = (
        f"In compiling Note 8 (Trade and other payables) for {biz}, what is the primary component representing "
        f"outstanding balances owed to merchandise suppliers on credit?"
    )
    c = f"Trade Creditors (Creditors Control balance of {rand_fmt(creditors_ctrl)})."
    d = [
        f"Debtors Control balance of {rand_fmt(creditors_ctrl)}.",
        f"Mortgage Loan balance of {rand_fmt(creditors_ctrl)}.",
        f"Capital contributed by the proprietor of {rand_fmt(creditors_ctrl)}.",
    ]
    exp = (
        f"The primary line item in Note 8 is Trade Creditors, sourced directly from the Creditors Control account "
        f"in the General Ledger ({rand_fmt(creditors_ctrl)}), reflecting short-term trade debts for merchandise and supplies."
    )
    hint = "Creditors control represents amounts owed to trade suppliers."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, 160000, creditors_ctrl + 30000, 70000, 60000, 30000))
    return finish(seed, 38, "38_note_8_trade_and_other_payables_components", item, "multiple_choice", ["misconception_confusing_creditors_control_with_debtors_control"])


def b39_payables_accruals_and_deferred_income(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    trade_creditors = r.randint(40, 80) * 1000
    accrued_exp = r.randint(4, 12) * 1000  # Accrued telephone/electricity
    deferred_inc = r.randint(3, 9) * 1000  # Rent received in advance
    tot_payables = trade_creditors + accrued_exp + deferred_inc

    q = (
        f"The bookkeeper of {biz} identified the following year-end liabilities:\n"
        f"- Trade Creditors: {rand_fmt(trade_creditors)}\n"
        f"- Accrued Water and Electricity (invoice received, unpaid): {rand_fmt(accrued_exp)}\n"
        f"- Income Received in Advance / Deferred Income (tenant paid March rent in February): {rand_fmt(deferred_inc)}\n\n"
        f"Calculate the total Trade and other payables to be presented in Note 8."
    )
    c = rand_fmt(tot_payables)
    d = [
        rand_fmt(trade_creditors),
        rand_fmt(trade_creditors + accrued_exp - deferred_inc),
        rand_fmt(tot_payables + 5000),
    ]
    exp = (
        f"Note 8 aggregates all current trade obligations:\n"
        f"Trade Creditors ({rand_fmt(trade_creditors)}) + Accrued Expenses ({rand_fmt(accrued_exp)}) "
        f"+ Income Received in Advance ({rand_fmt(deferred_inc)}) = {rand_fmt(tot_payables)}.\n"
        f"Income received in advance is a liability because the service has not yet been rendered."
    )
    hint = "Both accrued expenses and income received in advance are current liabilities in Note 8."
    table = {
        "headers": ["Payable Category", "Description", "Amount"],
        "rows": [
            [{"value": "Trade Creditors", "type": "given"}, {"value": "Suppliers on credit", "type": "given"}, {"value": rand_fmt(trade_creditors), "type": "given"}],
            [{"value": "Accrued Expenses", "type": "given"}, {"value": "Water & Electricity due", "type": "given"}, {"value": rand_fmt(accrued_exp), "type": "given"}],
            [{"value": "Income Received in Advance", "type": "given"}, {"value": "Rent received for future period", "type": "given"}, {"value": rand_fmt(deferred_inc), "type": "given"}],
            [{"value": "Total Trade and other payables", "type": "required"}, {"value": "Note 8 Total", "type": "given"}, {"value": rand_fmt(tot_payables), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, 180000, tot_payables, 80000, 60000, 40000), table)
    return finish(seed, 39, "39_payables_accruals_and_deferred_income", item, "tabular_calculation", ["misconception_classifying_income_received_in_advance_as_asset", "misconception_classifying_accrued_expense_as_asset"])


def b40_payables_statutory_and_payroll_liabilities(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cred_salaries = r.randint(18, 40) * 1000
    sars_paye = r.randint(6, 16) * 1000
    uif_sdl = r.randint(1200, 3500)
    pension_fund = r.randint(3000, 8000)
    tot_payroll_liab = cred_salaries + sars_paye + uif_sdl + pension_fund

    q = (
        f"At 28 February, the Salaries and Wages Journal of {biz} shows the following unsettled obligations:\n"
        f"- Creditors for Salaries (net salaries to be paid on 1 March): {rand_fmt(cred_salaries)}\n"
        f"- SARS (PAYE deducted from employees): {rand_fmt(sars_paye)}\n"
        f"- SARS (UIF & SDL contributions): {rand_fmt(uif_sdl)}\n"
        f"- Pension Fund (employee & employer contributions): {rand_fmt(pension_fund)}\n\n"
        f"Calculate the total statutory and payroll obligations to be included in Note 8."
    )
    c = rand_fmt(tot_payroll_liab)
    d = [
        rand_fmt(cred_salaries + sars_paye),
        rand_fmt(tot_payroll_liab - pension_fund),
        rand_fmt(tot_payroll_liab + 4000),
    ]
    exp = (
        f"All unpaid employee compensation and statutory payroll deductions are current liabilities in Note 8:\n"
        f"Creditors for Salaries ({rand_fmt(cred_salaries)}) + SARS PAYE ({rand_fmt(sars_paye)}) "
        f"+ SARS UIF/SDL ({rand_fmt(uif_sdl)}) + Pension Fund ({rand_fmt(pension_fund)}) = {rand_fmt(tot_payroll_liab)}."
    )
    hint = "Sum all unpaid salaries, SARS obligations, and benefit fund payables."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, 150000, tot_payroll_liab + 45000, 65000, 55000, 30000))
    return finish(seed, 40, "40_payables_statutory_and_payroll_liabilities", item, "single_choice", ["misconception_omitting_sars_payroll_liabilities"])


def b41_accounting_worksheet_compilation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"In compiling the 8-column or 10-column Accounting Worksheet for {biz}, how are adjusted account balances "
        f"routed from the Adjustments columns into the final financial statements?"
    )
    c = "Nominal accounts (Incomes and Expenses) are extended to the Income Statement columns, while Balance Sheet accounts (Assets, Liabilities, Capital, Drawings) are extended to the Balance Sheet columns."
    d = [
        "All accounts are extended to the Balance Sheet columns, and the Income Statement is compiled separately.",
        "Assets and Expenses go to the Income Statement, while Incomes and Liabilities go to the Balance Sheet.",
        "Only cash transactions are extended to the final columns, ignoring credit transactions.",
    ]
    exp = (
        f"The Accounting Worksheet acts as a bridge between the Trial Balance and Financial Statements:\n"
        f"1. Nominal accounts (Sales, Cost of Sales, Operating expenses, Operating income) route to the Income Statement columns.\n"
        f"2. Balance Sheet accounts (Fixed assets, Inventories, Debtors, Bank, Capital, Drawings, Loans, Creditors) route to the Balance Sheet columns."
    )
    hint = "Nominal accounts go to the Income Statement; real/financial accounts go to the Balance Sheet."
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Turnover", 500000, 200000, 95000, 80000))
    return finish(seed, 41, "41_accounting_worksheet_compilation", item, "multiple_choice", ["misconception_confusing_nominal_and_balance_sheet_accounts"])


def b42_impact_of_adjustments_on_net_profit(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    draft_np = r.randint(90, 160) * 1000
    depr_adj = r.randint(12, 24) * 1000  # Expense: decreases profit
    bad_debt_adj = r.randint(2, 6) * 1000  # Expense: decreases profit
    rent_accrued = r.randint(4, 10) * 1000  # Income: increases profit
    prepaid_ins = r.randint(3, 7) * 1000  # Reduces insurance expense: increases profit

    net_adj = -depr_adj - bad_debt_adj + rent_accrued + prepaid_ins
    final_np = draft_np + net_adj

    q = (
        f"The preliminary draft Net Profit of {biz} was {rand_fmt(draft_np)}. The following year-end adjustments were omitted:\n"
        f"1. Depreciation expense: {rand_fmt(depr_adj)}\n"
        f"2. Additional bad debts written off: {rand_fmt(bad_debt_adj)}\n"
        f"3. Accrued rent income: {rand_fmt(rent_accrued)}\n"
        f"4. Prepaid insurance at year-end: {rand_fmt(prepaid_ins)}\n\n"
        f"Calculate the corrected Net Profit for the year."
    )
    c = rand_fmt(final_np)
    d = [
        rand_fmt(draft_np - depr_adj - bad_debt_adj - rent_accrued - prepaid_ins),
        rand_fmt(draft_np + depr_adj + bad_debt_adj - rent_accrued - prepaid_ins),
        rand_fmt(final_np + 10000),
    ]
    exp = (
        f"Calculation of corrected Net Profit:\n"
        f"Draft Net Profit: {rand_fmt(draft_np)}\n"
        f"- Depreciation: -{rand_fmt(depr_adj)}\n"
        f"- Bad Debts: -{rand_fmt(bad_debt_adj)}\n"
        f"+ Accrued Rent Income: +{rand_fmt(rent_accrued)}\n"
        f"+ Prepaid Insurance: +{rand_fmt(prepaid_ins)}\n"
        f"= Corrected Net Profit: {rand_fmt(final_np)}."
    )
    hint = "Expenses reduce net profit; income and prepaid expense adjustments increase net profit."
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Net Profit for Year", 450000, 190000, 95000, final_np))
    return finish(seed, 42, "42_impact_of_adjustments_on_net_profit", item, "single_choice", ["misconception_subtracting_accrued_income_from_profit", "misconception_subtracting_prepaid_expense_from_profit"])


def b43_tracing_net_profit_into_equity_and_balance_sheet(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    net_profit = r.randint(65, 135) * 1000

    q = (
        f"After finalizing the Statement of Comprehensive Income showing Net Profit of {rand_fmt(net_profit)}, "
        f"how does this amount flow through the accounting records to the Balance Sheet of {biz}?"
    )
    c = f"It is transferred to the Capital account via Note 7 (Owner's Equity), thereby increasing the proprietor's equity on the Balance Sheet."
    d = [
        f"It is transferred directly into Cash and cash equivalents in Note 6 as physical money in the bank.",
        f"It is recorded under Current Liabilities as an obligation owed to SARS for company tax.",
        f"It is deducted from Non-Current Assets as depreciation on plant and equipment.",
    ]
    exp = (
        f"Net profit represents the earned surplus of the sole proprietorship. Through closing entries, "
        f"it transfers from the Profit and Loss account into Capital (Note 7), expanding owner's equity on the Balance Sheet."
    )
    hint = "Net profit increases owner's equity in Note 7."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Owner's Equity", 380000, 160000, 310000 + net_profit, 90000, 60000))
    return finish(seed, 43, "43_tracing_net_profit_into_equity_and_balance_sheet", item, "multiple_choice", ["misconception_confusing_net_profit_with_cash_in_bank"])


def b44_current_portion_of_long_term_loan_reclassification(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    loan_total = r.randint(200, 360) * 1000
    monthly_repay = r.randint(3, 7) * 1000
    annual_repay = monthly_repay * 12
    ncl_loan = loan_total - annual_repay

    q = (
        f"{biz} has a long-term loan of {rand_fmt(loan_total)} from Absa Bank. "
        f"Under the agreement, monthly capital repayments of {rand_fmt(monthly_repay)} will be made during the next financial year. "
        f"Explain how this loan must be split and presented on the Balance Sheet."
    )
    c = f"Non-Current Liabilities: {rand_fmt(ncl_loan)}; Current Liabilities (Current portion of loan): {rand_fmt(annual_repay)}."
    d = [
        f"Non-Current Liabilities: {rand_fmt(loan_total)}; Current Liabilities: R0.",
        f"Current Liabilities: {rand_fmt(loan_total)}; Non-Current Liabilities: R0.",
        f"Non-Current Liabilities: {rand_fmt(loan_total - monthly_repay)}; Current Liabilities: {rand_fmt(monthly_repay)}.",
    ]
    exp = (
        f"Loan reclassification rule:\n"
        f"The capital repayment due over the next 12 months = {rand_fmt(monthly_repay)} x 12 = {rand_fmt(annual_repay)} (Current Liability).\n"
        f"The remaining balance = {rand_fmt(loan_total)} - {rand_fmt(annual_repay)} = {rand_fmt(ncl_loan)} (Non-Current Liability)."
    )
    hint = "Multiply monthly repayment by 12 to find the current portion of the loan."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Non-Current Liabilities", 440000, 170000, 350000, ncl_loan, 60000 + annual_repay))
    return finish(seed, 44, "44_current_portion_of_long_term_loan_reclassification", item, "multiple_choice", ["misconception_reclassifying_only_one_month_loan_repayment"])


def b45_bank_overdraft_balance_sheet_disclosure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    overdraft = r.randint(18, 55) * 1000

    q = (
        f"On the last day of the financial year, the Bank account of {biz} has an unfavourable (credit) balance "
        f"of {rand_fmt(overdraft)} (bank overdraft). How must this balance be disclosed on the Balance Sheet?"
    )
    c = f"Disclosed as a Current Liability (Bank overdraft / Short-term borrowings) of {rand_fmt(overdraft)}."
    d = [
        f"Disclosed under Current Assets as negative Cash and cash equivalents: -{rand_fmt(overdraft)}.",
        f"Deducted from Owner's Equity as personal drawings of the owner.",
        f"Disclosed as a Non-Current Liability because the bank facility is permanent.",
    ]
    exp = (
        f"An unfavourable bank balance (overdraft) is a short-term liability owed to the commercial bank, repayable on demand. "
        f"Under South African CAPS standards, it is presented on the Balance Sheet under Current Liabilities."
    )
    hint = "An overdraft is a short-term bank debt classified under current liabilities."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, 140000, overdraft + 50000, 70000, 55000, 15000))
    return finish(seed, 45, "45_bank_overdraft_balance_sheet_disclosure", item, "multiple_choice", ["misconception_disclosing_overdraft_as_negative_current_asset"])


def b46_fixed_deposit_maturing_within_12_months(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    fd_maturing = r.randint(25, 75) * 1000

    q = (
        f"{biz} holds a Fixed Deposit of {rand_fmt(fd_maturing)} with Nedbank that matures in 5 months' time. "
        f"How must this investment be classified and disclosed in the Balance Sheet?"
    )
    c = f"Classified under Current Assets (Cash and cash equivalents or short-term financial assets) because it matures within 12 months."
    d = [
        f"Classified under Non-Current Assets as a Financial Asset because it is a fixed deposit.",
        f"Credited directly to Capital as an additional investment by the owner.",
        f"Recorded in Note 3 as a tangible productive asset.",
    ]
    exp = (
        f"GAAP 12-month rule:\n"
        f"Financial assets maturing within 12 months of the balance sheet date are reclassified from Non-Current Assets "
        f"to Current Assets (Cash and cash equivalents or other short-term investments)."
    )
    hint = "Any investment converting to cash within 12 months is a current asset."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Current Assets", 320000, 160000 + fd_maturing, 330000, 90000, 60000))
    return finish(seed, 46, "46_fixed_deposit_maturing_within_12_months", item, "multiple_choice", ["misconception_retaining_maturing_fixed_deposit_in_non_current_assets"])


def b47_missing_figure_deduction_balance_sheet_equilibrium(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    nca = r.randint(320, 520) * 1000
    ca = r.randint(110, 210) * 1000
    tot_assets = nca + ca

    ncl = r.randint(80, 160) * 1000
    cl = r.randint(45, 95) * 1000
    tot_liab = ncl + cl
    oe = tot_assets - tot_liab

    cap_open = oe - r.randint(20, 50) * 1000
    net_profit = r.randint(40, 90) * 1000
    # Drawings = cap_open + net_profit - oe
    drawings = cap_open + net_profit - oe
    if drawings < 5000:
        drawings = 15000
        cap_open = oe + drawings - net_profit

    q = (
        f"In the completed Balance Sheet of {biz}, Total Assets equal {rand_fmt(tot_assets)}. "
        f"Liabilities consist of Non-Current Liabilities of {rand_fmt(ncl)} and Current Liabilities of {rand_fmt(cl)}. "
        f"In Note 7, opening Capital was {rand_fmt(cap_open)} and Net Profit for the year was {rand_fmt(net_profit)}. "
        f"Deduce the missing Drawings figure that makes the Balance Sheet balance."
    )
    c = rand_fmt(drawings)
    d = [
        rand_fmt(drawings + 15000),
        rand_fmt(abs(drawings - 10000)),
        rand_fmt(cap_open + net_profit - tot_assets),
    ]
    exp = (
        f"Equilibrium deduction:\n"
        f"1. Total Equity and Liabilities must equal Total Assets ({rand_fmt(tot_assets)}).\n"
        f"2. Owner's Equity = Total Assets ({rand_fmt(tot_assets)}) - Total Liabilities ({rand_fmt(tot_liab)}) = {rand_fmt(oe)}.\n"
        f"3. Note 7 equation: Opening Capital ({rand_fmt(cap_open)}) + Net Profit ({rand_fmt(net_profit)}) - Drawings = {rand_fmt(oe)}.\n"
        f"   Drawings = {rand_fmt(cap_open)} + {rand_fmt(net_profit)} - {rand_fmt(oe)} = {rand_fmt(drawings)}."
    )
    hint = "Use Total Assets = Owner's Equity + Liabilities to find Owner's Equity, then solve for Drawings."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Owner's Equity", nca, ca, oe, ncl, cl))
    return finish(seed, 47, "47_missing_figure_deduction_balance_sheet_equilibrium", item, "single_choice", ["misconception_adding_equity_to_total_assets"])


def b48_identifying_and_rectifying_presentation_errors(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"An inexperienced bookkeeper prepared a draft Balance Sheet for {biz} with the following entries:\n"
        f"1. Land and buildings showed accumulated depreciation of R45 000.\n"
        f"2. A bank overdraft was listed under Current Assets as a negative figure.\n"
        f"3. Drawings were listed under Current Liabilities.\n\n"
        f"Identify the correct South African CAPS compliant adjustments required to rectify these presentation errors."
    )
    c = "Remove accumulated depreciation on land (nil depreciation); move bank overdraft to Current Liabilities; and deduct drawings from owner's equity in Note 7."
    d = [
        "Increase depreciation on land to 20%; leave bank overdraft under Current Assets; and add drawings to capital.",
        "Move Land and buildings to Current Assets; move drawings to Non-Current Liabilities; and delete bank overdraft.",
        "Combine bank overdraft with debtors control; capitalize drawings as plant; and depreciate land on diminishing balance.",
    ]
    exp = (
        f"CAPS Presentation Rectifications:\n"
        f"1. Land does not depreciate under South African GAAP (nil accumulated depreciation).\n"
        f"2. Bank overdraft is a short-term obligation and belongs strictly under Current Liabilities.\n"
        f"3. Drawings is a personal reduction of capital, deducted inside Note 7 (Owner's Equity), not an external liability."
    )
    hint = "Land is not depreciated, overdraft is a current liability, and drawings reduce equity in Note 7."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Equity & Liabilities", 360000, 150000, 310000, 100000, 65000))
    return finish(seed, 48, "48_identifying_and_rectifying_presentation_errors", item, "multiple_choice", ["misconception_treating_drawings_as_liability"])


def b49_users_of_sole_trader_financial_statements(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Various stakeholders evaluate the financial statements of {biz}. "
        f"Match the stakeholder to their primary informational interest in the financial statements:\n"
        f"- SARS (South African Revenue Service)\n"
        f"- Commercial Lending Bank\n"
        f"- Trade Creditors (Suppliers)"
    )
    c = "SARS evaluates taxable net profit; the Bank evaluates solvency and ability to service loan interest; Trade Creditors evaluate short-term liquidity and working capital."
    d = [
        "SARS evaluates working capital; the Bank evaluates taxable turnover; Trade Creditors evaluate return on equity.",
        "All three stakeholders only inspect the owner's personal drawings and ignore profitability.",
        "SARS evaluates tangible asset depreciation; the Bank evaluates sales returns; Trade Creditors evaluate advertising costs.",
    ]
    exp = (
        f"Stakeholder Information Needs:\n"
        f"1. SARS: Verifies taxable income and Net Profit for income tax assessment.\n"
        f"2. Commercial Bank: Assesses debt coverage, gearing, solvency, and collateral security.\n"
        f"3. Trade Creditors: Assesses short-term liquidity (current and acid-test ratios) and ability to pay for goods within 30 days."
    )
    hint = "SARS assesses tax, banks assess loan repayment ability, and suppliers assess short-term liquidity."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, 175000, 85000, 75000, 65000, 35000))
    return finish(seed, 49, "49_users_of_sole_trader_financial_statements", item, "multiple_choice", ["misconception_confusing_stakeholder_information_needs"])


def b50_comprehensive_financial_statements_master_case(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    turnover = r.randint(450, 750) * 1000
    cost_of_sales = int(turnover * 0.60)
    gross_profit = turnover - cost_of_sales
    other_inc = r.randint(25, 55) * 1000
    goi = gross_profit + other_inc
    opex = r.randint(90, 160) * 1000
    op_profit = goi - opex
    int_inc = r.randint(4, 10) * 1000
    int_exp = r.randint(10, 25) * 1000
    net_profit = op_profit + int_inc - int_exp

    nca = r.randint(340, 520) * 1000
    ca = r.randint(130, 230) * 1000
    tot_assets = nca + ca

    ncl = r.randint(90, 160) * 1000
    cl = r.randint(55, 115) * 1000
    tot_eq_liab = tot_assets
    oe = tot_eq_liab - ncl - cl

    q = (
        f"Comprehensive Master Financial Statements Case for {biz} owned by {owner}:\n"
        f"- Turnover: {rand_fmt(turnover)}, Cost of Sales: {rand_fmt(cost_of_sales)}\n"
        f"- Other Operating Income: {rand_fmt(other_inc)}, Operating Expenses: {rand_fmt(opex)}\n"
        f"- Interest Income: {rand_fmt(int_inc)}, Interest Expense: {rand_fmt(int_exp)}\n"
        f"- Non-Current Assets: {rand_fmt(nca)}, Current Assets: {rand_fmt(ca)}\n"
        f"- Non-Current Liabilities: {rand_fmt(ncl)}, Current Liabilities: {rand_fmt(cl)}\n\n"
        f"Calculate the Net Profit for the year and the closing Owner's Equity in the balanced Balance Sheet."
    )
    c = f"Net Profit = {rand_fmt(net_profit)}; Owner's Equity = {rand_fmt(oe)} (Total Assets = Total Equity & Liabilities = {rand_fmt(tot_assets)})."
    d = [
        f"Net Profit = {rand_fmt(net_profit + 15000)}; Owner's Equity = {rand_fmt(oe - 15000)}.",
        f"Net Profit = {rand_fmt(op_profit)}; Owner's Equity = {rand_fmt(tot_assets - ncl)}.",
        f"Net Profit = {rand_fmt(gross_profit)}; Owner's Equity = {rand_fmt(oe + 25000)}.",
    ]
    exp = (
        f"Master Solution Integration:\n"
        f"1. Income Statement:\n"
        f"   Gross Profit = {rand_fmt(turnover)} - {rand_fmt(cost_of_sales)} = {rand_fmt(gross_profit)}.\n"
        f"   Gross Operating Income = {rand_fmt(gross_profit)} + {rand_fmt(other_inc)} = {rand_fmt(goi)}.\n"
        f"   Operating Profit = {rand_fmt(goi)} - {rand_fmt(opex)} = {rand_fmt(op_profit)}.\n"
        f"   Net Profit = {rand_fmt(op_profit)} + {rand_fmt(int_inc)} - {rand_fmt(int_exp)} = {rand_fmt(net_profit)}.\n"
        f"2. Balance Sheet Equilibrium:\n"
        f"   Total Assets = Non-Current Assets ({rand_fmt(nca)}) + Current Assets ({rand_fmt(ca)}) = {rand_fmt(tot_assets)}.\n"
        f"   Owner's Equity = Total Assets ({rand_fmt(tot_assets)}) - Non-Current Liabilities ({rand_fmt(ncl)}) - Current Liabilities ({rand_fmt(cl)}) = {rand_fmt(oe)}."
    )
    hint = "Calculate Net Profit through the Income Statement, then apply Assets = Equity + Liabilities."
    table = {
        "headers": ["Financial Statement Section", "Calculation Details", "Amount"],
        "rows": [
            [{"value": "Gross Profit", "type": "given"}, {"value": f"{rand_fmt(turnover)} - {rand_fmt(cost_of_sales)}", "type": "given"}, {"value": rand_fmt(gross_profit), "type": "given"}],
            [{"value": "Operating Profit", "type": "given"}, {"value": f"{rand_fmt(goi)} - {rand_fmt(opex)}", "type": "given"}, {"value": rand_fmt(op_profit), "type": "given"}],
            [{"value": "Net Profit for the year", "type": "required"}, {"value": f"{rand_fmt(op_profit)} + {rand_fmt(int_inc)} - {rand_fmt(int_exp)}", "type": "given"}, {"value": rand_fmt(net_profit), "type": "required"}],
            [{"value": "Total Assets", "type": "given"}, {"value": f"{rand_fmt(nca)} + {rand_fmt(ca)}", "type": "given"}, {"value": rand_fmt(tot_assets), "type": "given"}],
            [{"value": "Owner's Equity", "type": "required"}, {"value": f"{rand_fmt(tot_assets)} - {rand_fmt(ncl + cl)}", "type": "given"}, {"value": rand_fmt(oe), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Equity & Liabilities", nca, ca, oe, ncl, cl), table)
    return finish(seed, 50, "50_comprehensive_financial_statements_master_case", item, "tabular_calculation", ["misconception_confusing_operating_profit_with_net_profit", "misconception_balance_sheet_disequilibrium"])


BUILDERS_26_50: Dict[str, Callable[[int, str], Dict[str, Any]]] = {
    "26_tangible_assets_closing_carrying_value_reconciliation": b26_tangible_assets_closing_carrying_value_reconciliation,
    "27_land_and_buildings_rule": b27_land_and_buildings_rule,
    "28_note_4_inventories_components": b28_note_4_inventories_components,
    "29_trading_stock_valuation_rule": b29_trading_stock_valuation_rule,
    "30_consumable_stores_on_hand_disclosure": b30_consumable_stores_on_hand_disclosure,
    "31_note_5_trade_and_other_receivables_components": b31_note_5_trade_and_other_receivables_components,
    "32_receivables_prepayments_and_accrued_income": b32_receivables_prepayments_and_accrued_income,
    "33_note_6_cash_and_cash_equivalents_components": b33_note_6_cash_and_cash_equivalents_components,
    "34_note_7_owners_equity_reconciliation": b34_note_7_owners_equity_reconciliation,
    "35_owners_equity_additional_capital_contributions": b35_owners_equity_additional_capital_contributions,
    "36_owners_equity_drawings_deductions": b36_owners_equity_drawings_deductions,
    "37_owners_equity_closing_balance": b37_owners_equity_closing_balance,
    "38_note_8_trade_and_other_payables_components": b38_note_8_trade_and_other_payables_components,
    "39_payables_accruals_and_deferred_income": b39_payables_accruals_and_deferred_income,
    "40_payables_statutory_and_payroll_liabilities": b40_payables_statutory_and_payroll_liabilities,
    "41_accounting_worksheet_compilation": b41_accounting_worksheet_compilation,
    "42_impact_of_adjustments_on_net_profit": b42_impact_of_adjustments_on_net_profit,
    "43_tracing_net_profit_into_equity_and_balance_sheet": b43_tracing_net_profit_into_equity_and_balance_sheet,
    "44_current_portion_of_long_term_loan_reclassification": b44_current_portion_of_long_term_loan_reclassification,
    "45_bank_overdraft_balance_sheet_disclosure": b45_bank_overdraft_balance_sheet_disclosure,
    "46_fixed_deposit_maturing_within_12_months": b46_fixed_deposit_maturing_within_12_months,
    "47_missing_figure_deduction_balance_sheet_equilibrium": b47_missing_figure_deduction_balance_sheet_equilibrium,
    "48_identifying_and_rectifying_presentation_errors": b48_identifying_and_rectifying_presentation_errors,
    "49_users_of_sole_trader_financial_statements": b49_users_of_sole_trader_financial_statements,
    "50_comprehensive_financial_statements_master_case": b50_comprehensive_financial_statements_master_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

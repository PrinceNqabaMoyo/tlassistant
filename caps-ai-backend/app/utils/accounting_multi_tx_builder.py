"""Specialized FET Accounting Edge-Case Templates, Progressive 1->6->12 Multi-Transaction
Scaling, and Authentic Source Document Stimulus Mapping (`HPS-9`, `HPS-10`, `HPS-11`).
"""
from __future__ import annotations

import random
import re
from typing import Any, Dict, List, Optional, Tuple

from app.utils.accounting_source_docs_svg import build_source_document_svg


def _fmt_sa(val: float, decimals: int = 2) -> str:
    neg = val < 0
    abs_v = abs(float(val))
    if decimals == 0:
        int_part = f"{int(round(abs_v)):,}".replace(",", " ")
        return f"-{int_part}" if neg else int_part
    raw = f"{abs_v:,.{decimals}f}"
    int_s, dec_s = raw.split(".")
    int_s = int_s.replace(",", " ")
    out = f"{int_s},{dec_s}"
    return f"-{out}" if neg else out


def _canon_num(val: float, decimals: int = 2) -> str:
    if decimals == 0:
        return str(int(round(val)))
    return f"{float(val):.{decimals}f}"


def _cell(cid: str, val: str, editable: bool = False) -> Dict[str, Any]:
    if editable:
        return {"cell_id": cid, "value": "", "editable": True}
    return {"cell_id": cid, "value": val, "editable": False, "prefilled": True}


def build_specialized_edge_case_spec(
    rng: random.Random,
    grade: int,
    kind: str,
    biz: str,
    meta_owner: str,
) -> Optional[Dict[str, Any]]:
    """Build specialized FET Accounting edge-case stationery (`HPS-11`)."""
    if kind == "petty_cash_imprest":
        imprest = rng.choice([2000, 2500, 3000])
        postage = rng.choice([240, 310, 380])
        stationery = rng.choice([420, 560, 640])
        refresh = rng.choice([180, 250, 320])
        tot_paid = postage + stationery + refresh
        cash_left = imprest - tot_paid
        restore_eft = tot_paid
        headers = ["PCV / Ref", "Details", "Petty Cash Outflow (R)", "Imprest Float Balance (R)"]
        rows = [
            [_cell("r0_c0", "01"), _cell("r0_c1", "Opening Imprest Float"), _cell("r0_c2", "0,00"), _cell("r0_c3", _fmt_sa(imprest))],
            [_cell("r1_c0", "PCV11-13"), _cell("r1_c1", f"Postage R{postage} + Stationery R{stationery} + Tea R{refresh}"), _cell("r1_c2", "", True), _cell("r1_c3", "", True)],
            [_cell("r2_c0", "EFT88"), _cell("r2_c1", "Imprest Restoration from Bank"), _cell("r2_c2", "", True), _cell("r2_c3", _fmt_sa(imprest))],
        ]
        cmap = {"r1_c2": _canon_num(tot_paid), "r1_c3": _canon_num(cash_left), "r2_c2": _canon_num(restore_eft)}
        cmarks = {"r1_c2": 1, "r1_c3": 2, "r2_c2": 1}
        chints = {
            "r1_c2": f"Sum all petty cash vouchers: R{postage} + R{stationery} + R{refresh}.",
            "r1_c3": f"Remaining cash in petty cash box = Imprest R{_fmt_sa(imprest)} minus total vouchers.",
            "r2_c2": "Under the imprest system, the restoration amount equals total vouchers spent.",
        }
        brief = (
            f"**{biz}** maintains a monthly Petty Cash imprest float of **R{_fmt_sa(imprest)}**. "
            f"Vouchers PCV11-13 comprised Postage **R{_fmt_sa(postage)}**, Stationery **R{_fmt_sa(stationery)}**, and Refreshments **R{_fmt_sa(refresh)}**."
        )
        workings = [
            f"**Total Petty Cash Paid (r1_c2):** R{_fmt_sa(postage)} + R{_fmt_sa(stationery)} + R{_fmt_sa(refresh)} = **R{_fmt_sa(tot_paid)}** ✓ `[1A]`",
            f"**Cash Remaining Before Restoration (r1_c3):** R{_fmt_sa(imprest)} − R{_fmt_sa(tot_paid)} = **R{_fmt_sa(cash_left)}** ✓✓ `[1M + 1A]`",
            f"**Imprest Restoration Amount (r2_c2):** Restores float to R{_fmt_sa(imprest)} = **R{_fmt_sa(restore_eft)}** ☑ `[1CA]`",
        ]
        md_rows = [
            ["01", "Opening Imprest Float", "0,00", _fmt_sa(imprest)],
            ["PCV11-13", "Total Petty Cash Vouchers", f"**{_fmt_sa(tot_paid)}** ✓", f"**{_fmt_sa(cash_left)}** ✓✓"],
            ["EFT88", "Imprest Restoration", f"**{_fmt_sa(restore_eft)}** ☑", _fmt_sa(imprest)],
        ]
        return {"title": f"Petty Cash Journal & Imprest Schedule of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "bad_debts_provision":
        debtors_pre = rng.choice([64000, 82000, 96000])
        write_off = rng.choice([2000, 3000, 4000])
        debtors_net = debtors_pre - write_off
        prov_open = rng.choice([2600, 3400])
        prov_close = round(debtors_net * 0.05, 2)
        prov_adj = round(prov_close - prov_open, 2)
        headers = ["Year-End Debtors & Provision Line", "Basis", "Amount (R)"]
        rows = [
            [_cell("r0_c0", "Net Trade Debtors after Write-Off"), _cell("r0_c1", f"R{_fmt_sa(debtors_pre)} − R{_fmt_sa(write_off)} insolvent"), _cell("r0_c2", "", True)],
            [_cell("r1_c0", "Closing Provision for Bad Debts (5%)"), _cell("r1_c1", "5% of Net Trade Debtors"), _cell("r1_c2", "", True)],
            [_cell("r2_c0", "Provision for Bad Debts Adjustment"), _cell("r2_c1", f"Closing Prov. − Opening R{_fmt_sa(prov_open)}"), _cell("r2_c2", "", True)],
        ]
        cmap = {"r0_c2": _canon_num(debtors_net), "r1_c2": _canon_num(prov_close), "r2_c2": _canon_num(prov_adj)}
        cmarks = {"r0_c2": 1, "r1_c2": 2, "r2_c2": 2}
        chints = {
            "r0_c2": f"Deduct insolvent debtor write-off (R{_fmt_sa(write_off)}) from pre-adjustment Debtors Control (R{_fmt_sa(debtors_pre)}).",
            "r1_c2": "Calculate 5% of Net Trade Debtors.",
            "r2_c2": f"Compare Closing Provision against Opening Provision (R{_fmt_sa(prov_open)}).",
        }
        brief = (
            f"Pre-adjustment Debtors Control at **{biz}** is **R{_fmt_sa(debtors_pre)}** and opening Provision for Bad Debts is **R{_fmt_sa(prov_open)}**. "
            f"Write off an irrecoverable debt of **R{_fmt_sa(write_off)}** and adjust Provision for Bad Debts to **5% of good debtors**."
        )
        workings = [
            f"**Net Trade Debtors (r0_c2):** R{_fmt_sa(debtors_pre)} − R{_fmt_sa(write_off)} = **R{_fmt_sa(debtors_net)}** ✓ `[1A]`",
            f"**Closing Provision 5% (r1_c2):** R{_fmt_sa(debtors_net)} × 5% = **R{_fmt_sa(prov_close)}** ✓✓ `[1M + 1A]`",
            f"**Provision Adjustment (r2_c2):** R{_fmt_sa(prov_close)} − R{_fmt_sa(prov_open)} = **R{_fmt_sa(prov_adj)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [
            ["Net Trade Debtors", "Pre-adj − Write-off", f"**{_fmt_sa(debtors_net)}** ✓"],
            ["Closing Provision (5%)", "5% of Net Debtors", f"**{_fmt_sa(prov_close)}** ✓✓"],
            ["Provision Adjustment", "Closing − Opening", f"**{_fmt_sa(prov_adj)}** ✓☑"],
        ]
        return {"title": f"Trade Debtors & Provision Adjustment Note of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "partnership_appropriation":
        net_prof = rng.choice([480000, 560000, 640000])
        sal_tot = rng.choice([220000, 260000])
        cap_a = rng.choice([400000, 500000])
        cap_b = rng.choice([300000, 400000])
        int_rate = 10
        int_tot = round((cap_a + cap_b) * int_rate / 100.0, 2)
        rem_prof = round(net_prof - sal_tot - int_tot, 2)
        share_a = round(rem_prof * 0.60, 2)
        headers = ["Appropriation Account Particulars", "Allocation Basis", "Amount (R)"]
        rows = [
            [_cell("r0_c0", "Net Profit per Income Statement"), _cell("r0_c1", "Transferred to Appropriation"), _cell("r0_c2", _fmt_sa(net_prof))],
            [_cell("r1_c0", "Partners' Salaries (Combined)"), _cell("r1_c1", "Primary distribution"), _cell("r1_c2", _fmt_sa(sal_tot))],
            [_cell("r2_c0", "Interest on Capital (10% p.a.)"), _cell("r2_c1", f"10% on (R{_fmt_sa(cap_a)} + R{_fmt_sa(cap_b)})"), _cell("r2_c2", "", True)],
            [_cell("r3_c0", "Remaining Distributable Profit"), _cell("r3_c1", "Net Profit − Salaries − Interest"), _cell("r3_c2", "", True)],
            [_cell("r4_c0", "Partner A Final Share (60% : 40%)"), _cell("r4_c1", "60% of Remaining Profit"), _cell("r4_c2", "", True)],
        ]
        cmap = {"r2_c2": _canon_num(int_tot), "r3_c2": _canon_num(rem_prof), "r4_c2": _canon_num(share_a)}
        cmarks = {"r2_c2": 2, "r3_c2": 1, "r4_c2": 2}
        chints = {
            "r2_c2": f"Calculate 10% interest on combined capital (R{_fmt_sa(cap_a)} + R{_fmt_sa(cap_b)}).",
            "r3_c2": f"Subtract Partners' Salaries (R{_fmt_sa(sal_tot)}) and Interest on Capital from Net Profit (R{_fmt_sa(net_prof)}).",
            "r4_c2": "Multiply Remaining Profit by Partner A's 60% profit-sharing ratio.",
        }
        brief = (
            f"**{biz}** earned Net Profit of **R{_fmt_sa(net_prof)}**. Combined Partners' Salaries are **R{_fmt_sa(sal_tot)}**, "
            f"Interest on Capital is **10% p.a.** on capitals of **R{_fmt_sa(cap_a)}** and **R{_fmt_sa(cap_b)}**, and remaining profit is shared **60% : 40%**."
        )
        workings = [
            f"**Interest on Capital (r2_c2):** (R{_fmt_sa(cap_a)} + R{_fmt_sa(cap_b)}) × 10% = **R{_fmt_sa(int_tot)}** ✓✓ `[1M + 1A]`",
            f"**Remaining Profit (r3_c2):** R{_fmt_sa(net_prof)} − R{_fmt_sa(sal_tot)} − R{_fmt_sa(int_tot)} = **R{_fmt_sa(rem_prof)}** ☑ `[1CA]`",
            f"**Partner A 60% Share (r4_c2):** R{_fmt_sa(rem_prof)} × 60% = **R{_fmt_sa(share_a)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [
            ["Net Profit", "Income Statement", _fmt_sa(net_prof)],
            ["Partners' Salaries", "Combined", _fmt_sa(sal_tot)],
            ["Interest on Capital (10%)", "10% of Total Capital", f"**{_fmt_sa(int_tot)}** ✓✓"],
            ["Remaining Profit", "Residual", f"**{_fmt_sa(rem_prof)}** ☑"],
            ["Partner A Share (60%)", "60% of Residual", f"**{_fmt_sa(share_a)}** ✓☑"],
        ]
        return {"title": f"Appropriation Account Schedule of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "share_buy_back":
        shares_open = rng.choice([400000, 500000])
        avg_price = rng.choice([6.0, 7.5, 8.0])
        osc_open = round(shares_open * avg_price, 2)
        bb_shares = rng.choice([40000, 50000])
        prem = rng.choice([1.5, 2.0])
        bb_price = avg_price + prem
        osc_red = round(bb_shares * avg_price, 2)
        ri_red = round(bb_shares * prem, 2)
        tot_cash = round(osc_red + ri_red, 2)
        headers = ["Share Buy-Back Note Component", "Shares × Rate", "Amount (R)"]
        rows = [
            [_cell("r0_c0", "Ordinary Share Capital Reduction (Avg Price)"), _cell("r0_c1", f"{_fmt_sa(bb_shares, 0)} shares @ avg price"), _cell("r0_c2", "", True)],
            [_cell("r1_c0", "Retained Income Charge (Above Avg Price)"), _cell("r1_c1", f"{_fmt_sa(bb_shares, 0)} shares @ premium"), _cell("r1_c2", "", True)],
            [_cell("r2_c0", "Total Cash Outflow for Repurchase"), _cell("r2_c1", f"{_fmt_sa(bb_shares, 0)} shares @ R{_fmt_sa(bb_price)}"), _cell("r2_c2", "", True)],
        ]
        cmap = {"r0_c2": _canon_num(osc_red), "r1_c2": _canon_num(ri_red), "r2_c2": _canon_num(tot_cash)}
        cmarks = {"r0_c2": 2, "r1_c2": 2, "r2_c2": 1}
        chints = {
            "r0_c2": f"Average issue price = R{_fmt_sa(osc_open)} ÷ {_fmt_sa(shares_open, 0)} = R{_fmt_sa(avg_price)}. Multiply by {_fmt_sa(bb_shares, 0)} shares.",
            "r1_c2": f"Repurchase premium above average issue price = (R{_fmt_sa(bb_price)} − R{_fmt_sa(avg_price)}) × {_fmt_sa(bb_shares, 0)} shares.",
            "r2_c2": f"Total EFT paid = {_fmt_sa(bb_shares, 0)} shares × R{_fmt_sa(bb_price)}.",
        }
        brief = (
            f"**{biz}** had **{_fmt_sa(shares_open, 0)}** ordinary shares in issue with Ordinary Share Capital of **R{_fmt_sa(osc_open)}**. "
            f"The directors repurchased **{_fmt_sa(bb_shares, 0)} shares** at **R{_fmt_sa(bb_price)} per share**."
        )
        workings = [
            f"**Ordinary Share Capital Reduction (r0_c2):** Avg price R{_fmt_sa(avg_price)} × {_fmt_sa(bb_shares, 0)} = **R{_fmt_sa(osc_red)}** ✓✓ `[1M + 1A]`",
            f"**Retained Income Charge (r1_c2):** (R{_fmt_sa(bb_price)} − R{_fmt_sa(avg_price)}) × {_fmt_sa(bb_shares, 0)} = **R{_fmt_sa(ri_red)}** ✓✓ `[1M + 1A]`",
            f"**Total Repurchase Outflow (r2_c2):** R{_fmt_sa(osc_red)} + R{_fmt_sa(ri_red)} = **R{_fmt_sa(tot_cash)}** ☑ `[1CA]`",
        ]
        md_rows = [
            ["OSC Reduction (Avg Price)", f"{_fmt_sa(bb_shares, 0)} @ R{_fmt_sa(avg_price)}", f"**{_fmt_sa(osc_red)}** ✓✓"],
            ["Retained Income Premium", f"{_fmt_sa(bb_shares, 0)} @ R{_fmt_sa(prem)}", f"**{_fmt_sa(ri_red)}** ✓✓"],
            ["Total Cash Repurchase", f"{_fmt_sa(bb_shares, 0)} @ R{_fmt_sa(bb_price)}", f"**{_fmt_sa(tot_cash)}** ☑"],
        ]
        return {"title": f"Share Capital & Retained Income Buy-Back Schedule of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "weighted_average_stock":
        u_open, c_open = rng.choice([(200, 45), (300, 50)])
        u_purch, c_purch = rng.choice([(600, 55), (700, 60)])
        carriage = rng.choice([2000, 3000])
        tot_units = u_open + u_purch
        tot_val = u_open * c_open + u_purch * c_purch + carriage
        wa_cost = round(tot_val / float(tot_units), 2)
        u_close = rng.choice([160, 200])
        v_close = round(u_close * wa_cost, 2)
        headers = ["Weighted-Average Stock Schedule", "Units / Formula", "Value / Rate (R)"]
        rows = [
            [_cell("r0_c0", "Total Cost of Goods Available (incl. Carriage)"), _cell("r0_c1", f"{tot_units} total units"), _cell("r0_c2", "", True)],
            [_cell("r1_c0", "Weighted-Average Cost per Unit"), _cell("r1_c1", f"Total Cost ÷ {tot_units} units"), _cell("r1_c2", "", True)],
            [_cell("r2_c0", "Closing Stock Value (Weighted Average)"), _cell("r2_c1", f"{u_close} units × WA unit cost"), _cell("r2_c2", "", True)],
        ]
        cmap = {"r0_c2": _canon_num(tot_val), "r1_c2": _canon_num(wa_cost), "r2_c2": _canon_num(v_close)}
        cmarks = {"r0_c2": 1, "r1_c2": 2, "r2_c2": 2}
        chints = {
            "r0_c2": f"Sum Opening Stock (R{_fmt_sa(u_open * c_open)}) + Purchases (R{_fmt_sa(u_purch * c_purch)}) + Carriage on Purchases (R{_fmt_sa(carriage)}).",
            "r1_c2": f"Divide Total Cost Available by {tot_units} total units (round to 2 decimals).",
            "r2_c2": f"Multiply {u_close} closing units by the Weighted-Average unit cost.",
        }
        brief = (
            f"**{biz}** values inventory using the **Weighted-Average** method: Opening stock **{u_open} units @ R{c_open}** (R{_fmt_sa(u_open * c_open)}), "
            f"net purchases **{u_purch} units @ R{c_purch}** (R{_fmt_sa(u_purch * c_purch)}), carriage on purchases **R{_fmt_sa(carriage)}**, and **{u_close} closing units**."
        )
        workings = [
            f"**Total Goods Available (r0_c2):** R{_fmt_sa(u_open * c_open)} + R{_fmt_sa(u_purch * c_purch)} + R{_fmt_sa(carriage)} = **R{_fmt_sa(tot_val)}** ✓ `[1A]`",
            f"**Weighted-Average Unit Cost (r1_c2):** R{_fmt_sa(tot_val)} ÷ {tot_units} = **R{_fmt_sa(wa_cost)}** ✓✓ `[1M + 1A]`",
            f"**Closing Stock Value (r2_c2):** {u_close} × R{_fmt_sa(wa_cost)} = **R{_fmt_sa(v_close)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [
            ["Total Cost Available", f"{tot_units} units", f"**{_fmt_sa(tot_val)}** ✓"],
            ["Weighted-Average Unit Cost", f"Total ÷ {tot_units}", f"**{_fmt_sa(wa_cost)}** ✓✓"],
            ["Closing Stock (WA)", f"{u_close} units", f"**{_fmt_sa(v_close)}** ✓☑"],
        ]
        return {"title": f"Weighted-Average Inventory Valuation of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    return None


def build_scaled_multi_tx_stationery(
    rng: random.Random,
    grade: int,
    biz: str,
    meta_owner: str,
    stage: Optional[str],
) -> Optional[Dict[str, Any]]:
    """Build Tier 2 (`stage='practice'`, 6 rows) or Tier 3 (`stage in ('assessment','exam')`, 12 rows)
    chronological multi-transaction Cash Receipts Journal & General Ledger posting stationery (`HPS-9`).
    """
    st = str(stage or "").strip().lower()
    if st not in ("practice", "assessment", "exam"):
        return None

    markup = rng.choice([25, 50, 60, 100])
    distractor_inv = rng.choice([4600, 5800, 7200])
    open_bank = rng.choice([34000, 48000, 62000])
    headers = ["Doc", "Day", "Details", "Bank (R)", "Sales (R)", "Cost of Sales (R)", "Sundry / Debtors (R)"]

    tx_count = 5 if st == "practice" else 10
    tx_pool = [
        ("REC01", "02", f"Capital ({meta_owner})", "sundry", rng.choice([40000, 60000, 80000])),
        ("CRR01", "05", "Cash Sales", "sales", rng.choice([8000, 12000, 16000])),
        ("EFT12", "08", "T. Nkosi (Debtor)", "sundry", rng.choice([4500, 6200, 7800])),
        ("CRR02", "11", "Cash Sales", "sales", rng.choice([10000, 14000, 20000])),
        ("REC02", "14", "Rent Income", "sundry", rng.choice([7500, 9000, 11500])),
        ("CRR03", "17", "Cash Sales", "sales", rng.choice([6000, 9600, 15000])),
        ("EFT19", "20", "M. Pillay (Debtor)", "sundry", rng.choice([3800, 5400, 6900])),
        ("CRR04", "23", "Cash Sales", "sales", rng.choice([12000, 18000, 24000])),
        ("REC03", "26", "Commission Income", "sundry", rng.choice([3200, 4400, 5600])),
        ("EFT27", "28", "L. Botha (Debtor)", "sundry", rng.choice([5100, 6700, 8300])),
    ][:tx_count]

    rows: List[List[Dict[str, Any]]] = []
    md_rows: List[List[str]] = []
    cmap: Dict[str, str] = {}
    cmarks: Dict[str, int] = {}
    chints: Dict[str, str] = {}
    workings: List[str] = []
    brief_parts: List[str] = []

    tot_bank = 0.0
    tot_sales = 0.0
    tot_cos = 0.0
    tot_sundry = 0.0

    for idx, (doc, day, det, tx_type, amt) in enumerate(tx_pool):
        if tx_type == "sales":
            s_val = float(amt)
            cos_val = round(s_val * 100.0 / (100.0 + markup), 2)
            b_val = s_val
            sun_val = 0.0
            brief_parts.append(f"Day {day} ({doc}): Cash merchandise sales R{_fmt_sa(s_val)}")
            # Make alternate rows editable so learner records realistic multi-row entries
            edit_this = idx < 3 or idx % 2 == 1
            if edit_this:
                rows.append([
                    _cell(f"r{idx}_c0", doc), _cell(f"r{idx}_c1", day), _cell(f"r{idx}_c2", det),
                    _cell(f"r{idx}_c3", "", True), _cell(f"r{idx}_c4", _fmt_sa(s_val)),
                    _cell(f"r{idx}_c5", "", True), _cell(f"r{idx}_c6", "0,00"),
                ])
                cmap[f"r{idx}_c3"] = _canon_num(b_val)
                cmap[f"r{idx}_c5"] = _canon_num(cos_val)
                cmarks[f"r{idx}_c3"] = 1
                cmarks[f"r{idx}_c5"] = 2 if idx == 1 else 1
                chints[f"r{idx}_c3"] = f"Bank cash banked on Day {day} ({doc}) = R{_fmt_sa(b_val)}."
                chints[f"r{idx}_c5"] = f"Cost of Sales on Day {day} ({markup}% mark-up): R{_fmt_sa(s_val)} × 100 / {100 + markup}."
                workings.append(f"**Day {day} ({doc}) COS (r{idx}_c5):** R{_fmt_sa(s_val)} × 100 / {100 + markup} = **R{_fmt_sa(cos_val)}** ✓")
                md_rows.append([doc, day, det, f"**{_fmt_sa(b_val)}** ✓", _fmt_sa(s_val), f"**{_fmt_sa(cos_val)}** ✓", "0,00"])
            else:
                rows.append([
                    _cell(f"r{idx}_c0", doc), _cell(f"r{idx}_c1", day), _cell(f"r{idx}_c2", det),
                    _cell(f"r{idx}_c3", _fmt_sa(b_val)), _cell(f"r{idx}_c4", _fmt_sa(s_val)),
                    _cell(f"r{idx}_c5", "", True), _cell(f"r{idx}_c6", "0,00"),
                ])
                cmap[f"r{idx}_c5"] = _canon_num(cos_val)
                cmarks[f"r{idx}_c5"] = 1
                chints[f"r{idx}_c5"] = f"Cost of Sales on Day {day} = R{_fmt_sa(s_val)} × 100 / {100 + markup}."
                md_rows.append([doc, day, det, _fmt_sa(b_val), _fmt_sa(s_val), f"**{_fmt_sa(cos_val)}** ✓", "0,00"])
        else:
            b_val = float(amt)
            s_val = 0.0
            cos_val = 0.0
            sun_val = float(amt)
            brief_parts.append(f"Day {day} ({doc}): {det} receipt R{_fmt_sa(amt)}")
            edit_bank = idx % 2 == 0
            rows.append([
                _cell(f"r{idx}_c0", doc), _cell(f"r{idx}_c1", day), _cell(f"r{idx}_c2", det),
                _cell(f"r{idx}_c3", "" if edit_bank else _fmt_sa(b_val), edit_bank),
                _cell(f"r{idx}_c4", "0,00"), _cell(f"r{idx}_c5", "0,00"),
                _cell(f"r{idx}_c6", "", True),
            ])
            if edit_bank:
                cmap[f"r{idx}_c3"] = _canon_num(b_val)
                cmarks[f"r{idx}_c3"] = 1
                chints[f"r{idx}_c3"] = f"Direct receipt banked on Day {day} ({doc}): R{_fmt_sa(b_val)}."
            cmap[f"r{idx}_c6"] = _canon_num(sun_val)
            cmarks[f"r{idx}_c6"] = 1
            chints[f"r{idx}_c6"] = f"Allocate non-sales receipt ({det}) to Sundry/Debtors column: R{_fmt_sa(sun_val)}."
            md_rows.append([
                doc, day, det,
                f"**{_fmt_sa(b_val)}** ✓" if edit_bank else _fmt_sa(b_val),
                "0,00", "0,00", f"**{_fmt_sa(sun_val)}** ✓",
            ])

        tot_bank += b_val
        tot_sales += s_val
        tot_cos += cos_val
        tot_sundry += sun_val

    # Journal Column Totals Footing Row ([CA])
    t_idx = len(rows)
    rows.append([
        _cell(f"r{t_idx}_c0", ""), _cell(f"r{t_idx}_c1", "30"), _cell(f"r{t_idx}_c2", "Monthly Journal Totals [CA]"),
        _cell(f"r{t_idx}_c3", "", True), _cell(f"r{t_idx}_c4", "", True),
        _cell(f"r{t_idx}_c5", "", True), _cell(f"r{t_idx}_c6", "", True),
    ])
    cmap[f"r{t_idx}_c3"] = _canon_num(tot_bank)
    cmap[f"r{t_idx}_c4"] = _canon_num(tot_sales)
    cmap[f"r{t_idx}_c5"] = _canon_num(tot_cos)
    cmap[f"r{t_idx}_c6"] = _canon_num(tot_sundry)
    cmarks[f"r{t_idx}_c3"] = 1
    cmarks[f"r{t_idx}_c4"] = 1
    cmarks[f"r{t_idx}_c5"] = 1
    cmarks[f"r{t_idx}_c6"] = 1
    chints[f"r{t_idx}_c3"] = "Sum the Bank column across all cash receipts (exclude credit invoice INV78)."
    chints[f"r{t_idx}_c4"] = "Sum the Sales column across all CRR cash sales rows."
    chints[f"r{t_idx}_c5"] = "Sum the Cost of Sales column across all CRR cash sales rows."
    chints[f"r{t_idx}_c6"] = "Sum the Sundry / Debtors column across all non-sales receipt rows."
    workings.append(
        f"**Journal Column Totals (r{t_idx}):** Bank = **R{_fmt_sa(tot_bank)}** ☑ (cross-cast Sales R{_fmt_sa(tot_sales)} + Sundry R{_fmt_sa(tot_sundry)}), "
        f"Cost of Sales = **R{_fmt_sa(tot_cos)}** ☑ `[4CA]` (Credit Invoice INV78 of R{_fmt_sa(distractor_inv)} excluded — belongs in DJ)."
    )
    md_rows.append([
        "", "30", "Monthly Journal Totals",
        f"**{_fmt_sa(tot_bank)}** ☑", f"**{_fmt_sa(tot_sales)}** ☑",
        f"**{_fmt_sa(tot_cos)}** ☑", f"**{_fmt_sa(tot_sundry)}** ☑",
    ])

    # Exam Tier 3: General Ledger Bank Closing Balance Posting Row (12th row)
    if st in ("assessment", "exam"):
        g_idx = len(rows)
        close_bank = round(open_bank + tot_bank, 2)
        rows.append([
            _cell(f"r{g_idx}_c0", "GL-B1"), _cell(f"r{g_idx}_c1", "30"),
            _cell(f"r{g_idx}_c2", f"Bank Ledger Closing Debit (b/d R{_fmt_sa(open_bank)} + CRJ)"),
            _cell(f"r{g_idx}_c3", "", True),
            _cell(f"r{g_idx}_c4", "0,00"), _cell(f"r{g_idx}_c5", "0,00"), _cell(f"r{g_idx}_c6", "0,00"),
        ])
        cmap[f"r{g_idx}_c3"] = _canon_num(close_bank)
        cmarks[f"r{g_idx}_c3"] = 2
        chints[f"r{g_idx}_c3"] = f"Post Total CRJ Bank Receipts to Opening Bank Balance (R{_fmt_sa(open_bank)} + Total Bank)."
        workings.append(
            f"**General Ledger Bank Closing Debit (r{g_idx}_c3):** R{_fmt_sa(open_bank)} + R{_fmt_sa(tot_bank)} = **R{_fmt_sa(close_bank)}** ✓☑ `[1M + 1CA]`"
        )
        md_rows.append(["GL-B1", "30", "Bank Ledger Closing Debit", f"**{_fmt_sa(close_bank)}** ✓☑", "0,00", "0,00", "0,00"])

    extra_bank_note = f" Opening Bank Debit balance on day 01 was **R{_fmt_sa(open_bank)}**." if st in ("assessment", "exam") else ""
    brief = (
        f"Monthly Cash Receipts source batch for **{biz}** (constant mark-up **{markup}% on cost**): "
        + "; ".join(brief_parts)
        + f". *(Note: On day 19, credit invoice INV78 for **R{_fmt_sa(distractor_inv)}** was issued to a credit customer — exclude non-cash credit sales from the CRJ.)*"
        + extra_bank_note
    )
    tier_lbl = "Multi-Transaction Practice CRJ" if st == "practice" else "Comprehensive Examination CRJ & Bank Ledger Posting"
    return {
        "title": f"{tier_lbl} of {biz}",
        "headers": headers,
        "rows": rows,
        "cmap": cmap,
        "cmarks": cmarks,
        "chints": chints,
        "brief": brief,
        "workings": workings,
        "md_rows": md_rows,
    }


_DOC_TYPE_BY_KIND: Dict[str, Tuple[str, str]] = {
    "crj_vat": ("CASH REGISTER ROLL", "VAT-Registered Point-of-Sale Batch"),
    "cpj_vat": ("TAX INVOICE & EFT", "Supplier VAT Invoice & Payment Advice"),
    "dj_sales": ("CREDIT TAX INVOICE", "Duplicate Credit Sales Invoice Batch"),
    "cj_purchases": ("SUPPLIER INVOICE", "Original Credit Purchases Invoice"),
    "salaries_wages": ("PAYROLL ADVICE", "Monthly Remuneration & Statutory Schedule"),
    "petty_cash_imprest": ("PETTY CASH VOUCHER", "Authorized Imprest Voucher Summary"),
    "general_ledger": ("JOURNAL SUMMARY", "Month-End Subsidiary Totals for Posting"),
    "bank_recon": ("BANK STATEMENT", "Commercial Bank Monthly Statement Extract"),
    "creditors_recon": ("CREDITOR STATEMENT", "Supplier Monthly Account Statement"),
    "age_analysis": ("DEBTOR STATEMENT", "Aged Customer Remittance & Invoice Extract"),
    "fixed_assets": ("FIXED ASSET CARD", "Tangible Asset Register & Policy Extract"),
    "bad_debts_provision": ("YEAR-END ADJUSTMENT", "Insolvency Notice & Provision Policy"),
    "cost_manufacturing": ("FACTORY COST SHEET", "Raw Material & Direct Labour Schedule"),
    "inventory": ("STOCK COUNT SHEET", "Periodic FIFO Inventory Valuation Card"),
    "weighted_average_stock": ("STOCK COUNT SHEET", "Weighted-Average Inventory Valuation Card"),
    "partnership_appropriation": ("PARTNERSHIP DEED", "Appropriation Terms & Capital Balances"),
    "share_buy_back": ("BOARD RESOLUTION", "Share Register & Repurchase Authorization"),
    "financial_statements": ("TRIAL BALANCE", "Pre-Adjustment Trial Balance & Audit Notes"),
    "indicators": ("AFS EXTRACT", "Published Financial Ratios & Balance Sheet Figures"),
    "budget_variance": ("BUDGET SCHEDULE", "Monthly Budgeted vs Actual Cash Figures"),
    "cash_flow": ("AFS NOTE 1 EXTRACT", "Operating Cash Flow & Working Capital Figures"),
}


def build_accounting_stimulus_svg_for_spec(
    eff_seed: int,
    grade: int,
    kind: str,
    spec: Dict[str, Any],
) -> Dict[str, str]:
    """Build an authentic 2D Source Document SVG strictly from given source figures (`HPS-10`)."""
    doc_type, subtitle = _DOC_TYPE_BY_KIND.get(kind, ("ACCOUNTING EXTRACT", f"Grade {grade} Source Schedule"))
    title = str(spec.get("title") or "Accounting Schedule")
    m_biz = re.search(r"of\s+([^(—]+)", title)
    biz_name = m_biz.group(1).strip() if m_biz else "South African Enterprise"

    brief_clean = str(spec.get("brief") or "").replace("**", "").replace("*", "")
    amounts = re.findall(r"R\d[\d\s]*(?:,\d{2})?|\d+\s*units|\d+%", brief_clean)
    given_lines: List[Tuple[str, str]] = []
    for idx, amt in enumerate(amounts[:4], 1):
        given_lines.append((f"Source Extract Figure {idx}", amt.strip()))
    if not given_lines:
        given_lines.append(("Accounting Period", f"Grade {grade} Financial Extract"))

    doc_ref = f"DOC-{100 + (eff_seed % 899)}"
    date_label = f"2026-0{(eff_seed % 9) + 1}-{10 + (eff_seed % 18)}"
    return build_source_document_svg(
        doc_type=doc_type,
        biz_name=biz_name,
        doc_ref=doc_ref,
        date_label=date_label,
        subtitle=subtitle,
        given_lines=given_lines,
    )

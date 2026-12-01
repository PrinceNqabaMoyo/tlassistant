"""Specialized FET Accounting Edge-Case Templates, Progressive 1->6->12 Multi-Transaction
Scaling Across Journals, and Named Source Document Stimulus Mapping (`MAS-5`, `MAS-6`).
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
    """Build specialized FET Accounting edge-case stationery with named source extracts and cell workings."""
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
        cell_workings = {
            "r1_c2": f"R{_fmt_sa(postage)} + R{_fmt_sa(stationery)} + R{_fmt_sa(refresh)} = R{_fmt_sa(tot_paid)}",
            "r1_c3": f"R{_fmt_sa(imprest)} − R{_fmt_sa(tot_paid)} = R{_fmt_sa(cash_left)}",
            "r2_c2": f"Target Imprest R{_fmt_sa(imprest)} − Cash on Hand R{_fmt_sa(cash_left)} = R{_fmt_sa(restore_eft)}",
        }
        source_lines = [
            ("Monthly Petty Cash Imprest Float", f"R{_fmt_sa(imprest)}"),
            ("Voucher PCV11 — Postage", f"R{_fmt_sa(postage)}"),
            ("Voucher PCV12 — Office Stationery", f"R{_fmt_sa(stationery)}"),
            ("Voucher PCV13 — Staff Refreshments", f"R{_fmt_sa(refresh)}"),
        ]
        brief = (
            f"**{biz}** maintains a monthly Petty Cash imprest float of **R{_fmt_sa(imprest)}**. "
            f"Vouchers PCV11–13 comprised Postage **R{_fmt_sa(postage)}**, Stationery **R{_fmt_sa(stationery)}**, and Refreshments **R{_fmt_sa(refresh)}**."
        )
        workings = [
            f"**Total Petty Cash Paid:** R{_fmt_sa(postage)} + R{_fmt_sa(stationery)} + R{_fmt_sa(refresh)} = **R{_fmt_sa(tot_paid)}** ✓ [A]",
            f"**Cash Remaining Before Restoration:** R{_fmt_sa(imprest)} − R{_fmt_sa(tot_paid)} = **R{_fmt_sa(cash_left)}** ✓✓ [M] [A]",
            f"**Imprest Restoration Amount:** Restores float to R{_fmt_sa(imprest)} = **R{_fmt_sa(restore_eft)}** ☑ [CA]",
        ]
        md_rows = [
            ["01", "Opening Imprest Float", "0,00", _fmt_sa(imprest)],
            ["PCV11-13", "Total Petty Cash Vouchers", f"**{_fmt_sa(tot_paid)}** ✓", f"**{_fmt_sa(cash_left)}** ✓✓"],
            ["EFT88", "Imprest Restoration", f"**{_fmt_sa(restore_eft)}** ☑", _fmt_sa(imprest)],
        ]
        return {
            "title": f"Petty Cash Journal & Imprest Schedule of {biz}",
            "principle": "Under the Petty Cash imprest system, total authorised vouchers reduce the cash float on hand, and an EFT from Bank restores the float to its fixed imprest balance.",
            "headers": headers,
            "rows": rows,
            "cmap": cmap,
            "cmarks": cmarks,
            "chints": chints,
            "cell_workings": cell_workings,
            "source_lines": source_lines,
            "brief": brief,
            "workings": workings,
            "md_rows": md_rows,
        }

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
        cell_workings = {
            "r0_c2": f"R{_fmt_sa(debtors_pre)} − R{_fmt_sa(write_off)} = R{_fmt_sa(debtors_net)}",
            "r1_c2": f"R{_fmt_sa(debtors_net)} × 5% = R{_fmt_sa(prov_close)}",
            "r2_c2": f"R{_fmt_sa(prov_close)} − R{_fmt_sa(prov_open)} = R{_fmt_sa(prov_adj)}",
        }
        source_lines = [
            ("Debtors Control (Pre-Adjustment)", f"R{_fmt_sa(debtors_pre)}"),
            ("Provision for Bad Debts (Opening)", f"R{_fmt_sa(prov_open)}"),
            ("Irrecoverable Debt Written Off", f"R{_fmt_sa(write_off)}"),
            ("Provision Policy Rate on Good Debtors", "5%"),
        ]
        brief = (
            f"Pre-adjustment Debtors Control at **{biz}** is **R{_fmt_sa(debtors_pre)}** and opening Provision for Bad Debts is **R{_fmt_sa(prov_open)}**. "
            f"Write off an irrecoverable debt of **R{_fmt_sa(write_off)}** and adjust Provision for Bad Debts to **5% of good debtors**."
        )
        workings = [
            f"**Net Trade Debtors:** R{_fmt_sa(debtors_pre)} − R{_fmt_sa(write_off)} = **R{_fmt_sa(debtors_net)}** ✓ [A]",
            f"**Closing Provision (5%):** R{_fmt_sa(debtors_net)} × 5% = **R{_fmt_sa(prov_close)}** ✓✓ [M] [A]",
            f"**Provision Adjustment:** R{_fmt_sa(prov_close)} − R{_fmt_sa(prov_open)} = **R{_fmt_sa(prov_adj)}** ✓☑ [M] [CA]",
        ]
        md_rows = [
            ["Net Trade Debtors", "Pre-adj − Write-off", f"**{_fmt_sa(debtors_net)}** ✓"],
            ["Closing Provision (5%)", "5% of Net Debtors", f"**{_fmt_sa(prov_close)}** ✓✓"],
            ["Provision Adjustment", "Closing − Opening", f"**{_fmt_sa(prov_adj)}** ✓☑"],
        ]
        return {
            "title": f"Trade Debtors & Provision Adjustment Note of {biz}",
            "principle": "Apply the Prudence principle: deduct actual irrecoverable bad debts from Debtors Control before calculating the 5% closing Provision for Bad Debts.",
            "headers": headers,
            "rows": rows,
            "cmap": cmap,
            "cmarks": cmarks,
            "chints": chints,
            "cell_workings": cell_workings,
            "source_lines": source_lines,
            "brief": brief,
            "workings": workings,
            "md_rows": md_rows,
        }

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
        cell_workings = {
            "r2_c2": f"(R{_fmt_sa(cap_a)} + R{_fmt_sa(cap_b)}) × 10% = R{_fmt_sa(int_tot)}",
            "r3_c2": f"R{_fmt_sa(net_prof)} − R{_fmt_sa(sal_tot)} − R{_fmt_sa(int_tot)} = R{_fmt_sa(rem_prof)}",
            "r4_c2": f"R{_fmt_sa(rem_prof)} × 60% = R{_fmt_sa(share_a)}",
        }
        source_lines = [
            ("Net Profit per Income Statement", f"R{_fmt_sa(net_prof)}"),
            ("Combined Partners' Salaries", f"R{_fmt_sa(sal_tot)}"),
            ("Partner A Capital Balance", f"R{_fmt_sa(cap_a)}"),
            ("Partner B Capital Balance", f"R{_fmt_sa(cap_b)}"),
            ("Interest on Capital & Profit Ratio", "10% p.a. · 60% : 40%"),
        ]
        brief = (
            f"**{biz}** earned Net Profit of **R{_fmt_sa(net_prof)}**. Combined Partners' Salaries are **R{_fmt_sa(sal_tot)}**, "
            f"Interest on Capital is **10% p.a.** on capitals of **R{_fmt_sa(cap_a)}** and **R{_fmt_sa(cap_b)}**, and remaining profit is shared **60% : 40%**."
        )
        workings = [
            f"**Interest on Capital:** (R{_fmt_sa(cap_a)} + R{_fmt_sa(cap_b)}) × 10% = **R{_fmt_sa(int_tot)}** ✓✓ [M] [A]",
            f"**Remaining Distributable Profit:** R{_fmt_sa(net_prof)} − R{_fmt_sa(sal_tot)} − R{_fmt_sa(int_tot)} = **R{_fmt_sa(rem_prof)}** ☑ [CA]",
            f"**Partner A Final Share (60%):** R{_fmt_sa(rem_prof)} × 60% = **R{_fmt_sa(share_a)}** ✓☑ [M] [CA]",
        ]
        md_rows = [
            ["Net Profit", "Income Statement", _fmt_sa(net_prof)],
            ["Partners' Salaries", "Combined", _fmt_sa(sal_tot)],
            ["Interest on Capital (10%)", "10% of Total Capital", f"**{_fmt_sa(int_tot)}** ✓✓"],
            ["Remaining Profit", "Residual", f"**{_fmt_sa(rem_prof)}** ☑"],
            ["Partner A Share (60%)", "60% of Residual", f"**{_fmt_sa(share_a)}** ✓☑"],
        ]
        return {
            "title": f"Appropriation Account Schedule of {biz}",
            "principle": "In a partnership Appropriation Account, primary distributions (salaries and interest on capital) are deducted from Net Profit before splitting residual profit in the agreed ratio.",
            "headers": headers,
            "rows": rows,
            "cmap": cmap,
            "cmarks": cmarks,
            "chints": chints,
            "cell_workings": cell_workings,
            "source_lines": source_lines,
            "brief": brief,
            "workings": workings,
            "md_rows": md_rows,
        }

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
            [_cell("r1_c0", "Retained Income Charge (Above Avg Price)"), _cell("r1_c1", f"{_fmt_sa(bb_shares, 0)} shares @ premium"), _cell("r2_c1" if False else "r1_c2", "", True)],
            [_cell("r2_c0", "Total Cash Outflow for Repurchase"), _cell("r2_c1", f"{_fmt_sa(bb_shares, 0)} shares @ R{_fmt_sa(bb_price)}"), _cell("r2_c2", "", True)],
        ]
        cmap = {"r0_c2": _canon_num(osc_red), "r1_c2": _canon_num(ri_red), "r2_c2": _canon_num(tot_cash)}
        cmarks = {"r0_c2": 2, "r1_c2": 2, "r2_c2": 1}
        chints = {
            "r0_c2": f"Average issue price = R{_fmt_sa(osc_open)} ÷ {_fmt_sa(shares_open, 0)} = R{_fmt_sa(avg_price)}. Multiply by {_fmt_sa(bb_shares, 0)} shares.",
            "r1_c2": f"Repurchase premium above average issue price = (R{_fmt_sa(bb_price)} − R{_fmt_sa(avg_price)}) × {_fmt_sa(bb_shares, 0)} shares.",
            "r2_c2": f"Total EFT paid = {_fmt_sa(bb_shares, 0)} shares × R{_fmt_sa(bb_price)}.",
        }
        cell_workings = {
            "r0_c2": f"(R{_fmt_sa(osc_open)} ÷ {_fmt_sa(shares_open, 0)}) × {_fmt_sa(bb_shares, 0)} = R{_fmt_sa(osc_red)}",
            "r1_c2": f"(R{_fmt_sa(bb_price)} − R{_fmt_sa(avg_price)}) × {_fmt_sa(bb_shares, 0)} = R{_fmt_sa(ri_red)}",
            "r2_c2": f"R{_fmt_sa(osc_red)} + R{_fmt_sa(ri_red)} = R{_fmt_sa(tot_cash)}",
        }
        source_lines = [
            ("Ordinary Shares in Issue (Opening)", f"{_fmt_sa(shares_open, 0)} shares"),
            ("Ordinary Share Capital (Opening)", f"R{_fmt_sa(osc_open)}"),
            ("Shares Repurchased by Company", f"{_fmt_sa(bb_shares, 0)} shares"),
            ("Board Repurchase Price per Share", f"R{_fmt_sa(bb_price)}"),
        ]
        brief = (
            f"**{biz}** had **{_fmt_sa(shares_open, 0)}** ordinary shares in issue with Ordinary Share Capital of **R{_fmt_sa(osc_open)}**. "
            f"The directors repurchased **{_fmt_sa(bb_shares, 0)} shares** at **R{_fmt_sa(bb_price)} per share**."
        )
        workings = [
            f"**Ordinary Share Capital Reduction:** Avg price R{_fmt_sa(avg_price)} × {_fmt_sa(bb_shares, 0)} = **R{_fmt_sa(osc_red)}** ✓✓ [M] [A]",
            f"**Retained Income Charge:** (R{_fmt_sa(bb_price)} − R{_fmt_sa(avg_price)}) × {_fmt_sa(bb_shares, 0)} = **R{_fmt_sa(ri_red)}** ✓✓ [M] [A]",
            f"**Total Repurchase Outflow:** R{_fmt_sa(osc_red)} + R{_fmt_sa(ri_red)} = **R{_fmt_sa(tot_cash)}** ☑ [CA]",
        ]
        md_rows = [
            ["OSC Reduction (Avg Price)", f"{_fmt_sa(bb_shares, 0)} @ R{_fmt_sa(avg_price)}", f"**{_fmt_sa(osc_red)}** ✓✓"],
            ["Retained Income Premium", f"{_fmt_sa(bb_shares, 0)} @ R{_fmt_sa(prem)}", f"**{_fmt_sa(ri_red)}** ✓✓"],
            ["Total Cash Repurchase", f"{_fmt_sa(bb_shares, 0)} @ R{_fmt_sa(bb_price)}", f"**{_fmt_sa(tot_cash)}** ☑"],
        ]
        return {
            "title": f"Share Capital & Retained Income Buy-Back Schedule of {biz}",
            "principle": "When a company repurchases shares above the average issue price, Ordinary Share Capital decreases at the average issue price and the excess premium reduces Retained Income.",
            "headers": headers,
            "rows": rows,
            "cmap": cmap,
            "cmarks": cmarks,
            "chints": chints,
            "cell_workings": cell_workings,
            "source_lines": source_lines,
            "brief": brief,
            "workings": workings,
            "md_rows": md_rows,
        }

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
        cell_workings = {
            "r0_c2": f"R{_fmt_sa(u_open * c_open)} + R{_fmt_sa(u_purch * c_purch)} + R{_fmt_sa(carriage)} = R{_fmt_sa(tot_val)}",
            "r1_c2": f"R{_fmt_sa(tot_val)} ÷ {tot_units} units = R{_fmt_sa(wa_cost)}",
            "r2_c2": f"{u_close} units × R{_fmt_sa(wa_cost)} = R{_fmt_sa(v_close)}",
        }
        source_lines = [
            (f"Opening Stock ({u_open} units @ R{c_open})", f"R{_fmt_sa(u_open * c_open)}"),
            (f"Net Purchases ({u_purch} units @ R{c_purch})", f"R{_fmt_sa(u_purch * c_purch)}"),
            ("Carriage on Purchases", f"R{_fmt_sa(carriage)}"),
            ("Unsold Closing Units on Hand", f"{u_close} units"),
        ]
        brief = (
            f"**{biz}** values inventory using the **Weighted-Average** method: Opening stock **{u_open} units @ R{c_open}** (R{_fmt_sa(u_open * c_open)}), "
            f"net purchases **{u_purch} units @ R{c_purch}** (R{_fmt_sa(u_purch * c_purch)}), carriage on purchases **R{_fmt_sa(carriage)}**, and **{u_close} closing units**."
        )
        workings = [
            f"**Total Goods Available:** R{_fmt_sa(u_open * c_open)} + R{_fmt_sa(u_purch * c_purch)} + R{_fmt_sa(carriage)} = **R{_fmt_sa(tot_val)}** ✓ [A]",
            f"**Weighted-Average Unit Cost:** R{_fmt_sa(tot_val)} ÷ {tot_units} = **R{_fmt_sa(wa_cost)}** ✓✓ [M] [A]",
            f"**Closing Stock Value:** {u_close} × R{_fmt_sa(wa_cost)} = **R{_fmt_sa(v_close)}** ✓☑ [M] [CA]",
        ]
        md_rows = [
            ["Total Cost Available", f"{tot_units} units", f"**{_fmt_sa(tot_val)}** ✓"],
            ["Weighted-Average Unit Cost", f"Total ÷ {tot_units}", f"**{_fmt_sa(wa_cost)}** ✓✓"],
            ["Closing Stock (WA)", f"{u_close} units", f"**{_fmt_sa(v_close)}** ✓☑"],
        ]
        return {
            "title": f"Weighted-Average Inventory Valuation of {biz}",
            "principle": "Under the Weighted-Average periodic inventory system, total cost of goods available (including carriage on purchases) is divided by total units available to establish the unit valuation rate.",
            "headers": headers,
            "rows": rows,
            "cmap": cmap,
            "cmarks": cmarks,
            "chints": chints,
            "cell_workings": cell_workings,
            "source_lines": source_lines,
            "brief": brief,
            "workings": workings,
            "md_rows": md_rows,
        }

    return None


def build_scaled_multi_tx_stationery(
    rng: random.Random,
    grade: int,
    biz: str,
    meta_owner: str,
    stage: Optional[str],
    kind: str = "crj_vat",
) -> Optional[Dict[str, Any]]:
    """Build Tier 2 (`stage='practice'`, 6 rows) or Tier 3 (`stage in ('assessment','exam')`, 11-12 rows)
    chronological multi-transaction stationery matched to `kind` (`crj_vat`, `cpj_vat`, `dj_sales`, `cj_purchases`, `equation_trial_balance`).
    """
    st = str(stage or "").strip().lower()
    if st not in ("practice", "assessment", "exam"):
        return None

    tx_count = 5 if st == "practice" else 10

    # Kind-matched Cash Payments Journal (CPJ with 15% Input VAT)
    if kind in ("cpj_vat", "cj_purchases"):
        open_bank = rng.choice([72000, 88000, 105000])
        distractor_quote = rng.choice([5400, 6800])
        headers = ["Doc", "Day", "Payee / Supplier", "Bank (R)", "Trading Stock (R)", "Sundry Accounts (R)", "Input VAT (R)"]
        cpj_pool = [
            ("EFT01", "03", "Makro Wholesalers", "stock_vat", rng.choice([9200, 11500, 13800])),
            ("EFT02", "06", "City Power Municipality", "sundry_no_vat", rng.choice([2400, 3100])),
            ("EFT03", "09", "Apex Stockists", "stock_vat", rng.choice([16100, 18400, 20700])),
            ("EFT04", "12", "Telkom Business", "sundry_vat", rng.choice([1725, 2300])),
            ("EFT05", "15", f"Drawings ({meta_owner})", "sundry_no_vat", rng.choice([4000, 5500])),
            ("EFT06", "18", "Crown Distributors", "stock_vat", rng.choice([10350, 14950])),
            ("EFT07", "21", "Metro Insurers", "sundry_vat", rng.choice([3450, 4600])),
            ("EFT08", "24", "S. Nkosi (Wages)", "sundry_no_vat", rng.choice([6200, 7500])),
            ("EFT09", "26", "Vanguard Suppliers", "stock_vat", rng.choice([12650, 17250])),
            ("EFT10", "28", "Speedy Couriers", "sundry_vat", rng.choice([1150, 1725])),
        ][:tx_count]

        rows, md_rows, workings, brief_parts = [], [], [], []
        cmap, cmarks, chints, cell_workings = {}, {}, {}, {}
        tot_bank = tot_stock = tot_sundry = tot_vat = 0.0

        for idx, (doc, day, payee, ptype, incl_amt) in enumerate(cpj_pool):
            b_val = float(incl_amt)
            if ptype == "stock_vat":
                excl = round(b_val * 100.0 / 115.0, 2)
                vat = round(b_val - excl, 2)
                st_val, sun_val = excl, 0.0
                brief_parts.append(f"Day {day} ({doc}): Paid {payee} R{_fmt_sa(b_val)} (incl. 15% VAT) for trading stock")
                edit_row = idx < 3 or idx % 2 == 0
                rows.append([
                    _cell(f"r{idx}_c0", doc), _cell(f"r{idx}_c1", day), _cell(f"r{idx}_c2", payee),
                    _cell(f"r{idx}_c3", "" if edit_row else _fmt_sa(b_val), edit_row),
                    _cell(f"r{idx}_c4", "", True),
                    _cell(f"r{idx}_c5", "0,00"),
                    _cell(f"r{idx}_c6", "", True),
                ])
                if edit_row:
                    cmap[f"r{idx}_c3"] = _canon_num(b_val)
                    cmarks[f"r{idx}_c3"] = 1
                    chints[f"r{idx}_c3"] = f"Total EFT paid on Day {day} ({doc}) = R{_fmt_sa(b_val)}."
                    cell_workings[f"r{idx}_c3"] = f"Gross EFT payment = R{_fmt_sa(b_val)}"
                cmap[f"r{idx}_c4"] = _canon_num(st_val)
                cmap[f"r{idx}_c6"] = _canon_num(vat)
                cmarks[f"r{idx}_c4"] = 2 if idx == 0 else 1
                cmarks[f"r{idx}_c6"] = 1
                chints[f"r{idx}_c4"] = f"Strip 15% VAT from R{_fmt_sa(b_val)}: R{_fmt_sa(b_val)} × 100 ÷ 115."
                chints[f"r{idx}_c6"] = f"Input VAT on Day {day} = R{_fmt_sa(b_val)} − R{_fmt_sa(st_val)}."
                cell_workings[f"r{idx}_c4"] = f"R{_fmt_sa(b_val)} × 100 ÷ 115 = R{_fmt_sa(st_val)}"
                cell_workings[f"r{idx}_c6"] = f"R{_fmt_sa(b_val)} − R{_fmt_sa(st_val)} = R{_fmt_sa(vat)}"
                workings.append(f"**Day {day} ({doc} — {payee}):** Stock Excl. = R{_fmt_sa(b_val)} × 100 ÷ 115 = **R{_fmt_sa(st_val)}** ✓✓ [M] [A]; Input VAT = **R{_fmt_sa(vat)}** ☑ [CA]")
                md_rows.append([doc, day, payee, f"**{_fmt_sa(b_val)}** ✓" if edit_row else _fmt_sa(b_val), f"**{_fmt_sa(st_val)}** ✓✓", "0,00", f"**{_fmt_sa(vat)}** ☑"])
            elif ptype == "sundry_vat":
                excl = round(b_val * 100.0 / 115.0, 2)
                vat = round(b_val - excl, 2)
                st_val, sun_val = 0.0, excl
                brief_parts.append(f"Day {day} ({doc}): Paid {payee} R{_fmt_sa(b_val)} (incl. 15% VAT)")
                rows.append([
                    _cell(f"r{idx}_c0", doc), _cell(f"r{idx}_c1", day), _cell(f"r{idx}_c2", payee),
                    _cell(f"r{idx}_c3", _fmt_sa(b_val)), _cell(f"r{idx}_c4", "0,00"),
                    _cell(f"r{idx}_c5", "", True), _cell(f"r{idx}_c6", _fmt_sa(vat)),
                ])
                cmap[f"r{idx}_c5"] = _canon_num(sun_val)
                cmarks[f"r{idx}_c5"] = 1
                chints[f"r{idx}_c5"] = f"VAT-exclusive sundry expense = R{_fmt_sa(b_val)} − R{_fmt_sa(vat)}."
                cell_workings[f"r{idx}_c5"] = f"R{_fmt_sa(b_val)} − R{_fmt_sa(vat)} = R{_fmt_sa(sun_val)}"
                md_rows.append([doc, day, payee, _fmt_sa(b_val), "0,00", f"**{_fmt_sa(sun_val)}** ✓", _fmt_sa(vat)])
            else:
                st_val, sun_val, vat = 0.0, b_val, 0.0
                brief_parts.append(f"Day {day} ({doc}): Paid {payee} R{_fmt_sa(b_val)} (exempt / zero-VAT item)")
                rows.append([
                    _cell(f"r{idx}_c0", doc), _cell(f"r{idx}_c1", day), _cell(f"r{idx}_c2", payee),
                    _cell(f"r{idx}_c3", _fmt_sa(b_val)), _cell(f"r{idx}_c4", "0,00"),
                    _cell(f"r{idx}_c5", "", True), _cell(f"r{idx}_c6", "0,00"),
                ])
                cmap[f"r{idx}_c5"] = _canon_num(sun_val)
                cmarks[f"r{idx}_c5"] = 1
                chints[f"r{idx}_c5"] = f"No Input VAT applies on {payee}; post full R{_fmt_sa(b_val)} to Sundry Accounts."
                cell_workings[f"r{idx}_c5"] = f"Zero-VAT / non-supply item = R{_fmt_sa(sun_val)}"
                md_rows.append([doc, day, payee, _fmt_sa(b_val), "0,00", f"**{_fmt_sa(sun_val)}** ✓", "0,00"])

            tot_bank += b_val
            tot_stock += st_val
            tot_sundry += sun_val
            tot_vat += vat

        t_idx = len(rows)
        rows.append([
            _cell(f"r{t_idx}_c0", ""), _cell(f"r{t_idx}_c1", "30"), _cell(f"r{t_idx}_c2", "Monthly CPJ Totals"),
            _cell(f"r{t_idx}_c3", "", True), _cell(f"r{t_idx}_c4", "", True),
            _cell(f"r{t_idx}_c5", "", True), _cell(f"r{t_idx}_c6", "", True),
        ])
        for c_i, tot_v, lbl_h in [(3, tot_bank, "Bank"), (4, tot_stock, "Trading Stock"), (5, tot_sundry, "Sundry Accounts"), (6, tot_vat, "Input VAT")]:
            cmap[f"r{t_idx}_c{c_i}"] = _canon_num(tot_v)
            cmarks[f"r{t_idx}_c{c_i}"] = 1
            chints[f"r{t_idx}_c{c_i}"] = f"Sum the {lbl_h} column (exclude unaccepted supplier quote of R{_fmt_sa(distractor_quote)})."
            cell_workings[f"r{t_idx}_c{c_i}"] = f"Column total ({lbl_h}) = R{_fmt_sa(tot_v)}"
        workings.append(
            f"**Monthly CPJ Column Totals:** Bank = **R{_fmt_sa(tot_bank)}** ☑ (cross-casts Trading Stock R{_fmt_sa(tot_stock)} + Sundry R{_fmt_sa(tot_sundry)} + Input VAT R{_fmt_sa(tot_vat)}) [CA]"
        )
        md_rows.append(["", "30", "Monthly CPJ Totals", f"**{_fmt_sa(tot_bank)}** ☑", f"**{_fmt_sa(tot_stock)}** ☑", f"**{_fmt_sa(tot_sundry)}** ☑", f"**{_fmt_sa(tot_vat)}** ☑"])

        if st in ("assessment", "exam"):
            g_idx = len(rows)
            close_bank = round(open_bank - tot_bank, 2)
            rows.append([
                _cell(f"r{g_idx}_c0", "GL-B1"), _cell(f"r{g_idx}_c1", "30"),
                _cell(f"r{g_idx}_c2", f"Bank Closing Balance (b/d R{_fmt_sa(open_bank)} − CPJ)"),
                _cell(f"r{g_idx}_c3", "", True), _cell(f"r{g_idx}_c4", "0,00"), _cell(f"r{g_idx}_c5", "0,00"), _cell(f"r{g_idx}_c6", "0,00"),
            ])
            cmap[f"r{g_idx}_c3"] = _canon_num(close_bank)
            cmarks[f"r{g_idx}_c3"] = 2
            chints[f"r{g_idx}_c3"] = f"Deduct Total CPJ Bank Outflow from Opening Bank Balance (R{_fmt_sa(open_bank)} − R{_fmt_sa(tot_bank)})."
            cell_workings[f"r{g_idx}_c3"] = f"R{_fmt_sa(open_bank)} − R{_fmt_sa(tot_bank)} = R{_fmt_sa(close_bank)}"
            workings.append(f"**Bank Ledger Closing Balance:** R{_fmt_sa(open_bank)} − R{_fmt_sa(tot_bank)} = **R{_fmt_sa(close_bank)}** ✓☑ [M] [CA]")
            md_rows.append(["GL-B1", "30", "Bank Closing Balance", f"**{_fmt_sa(close_bank)}** ✓☑", "0,00", "0,00", "0,00"])

        extra_note = f" Opening Bank balance on day 01 was **R{_fmt_sa(open_bank)}**." if st in ("assessment", "exam") else ""
        brief = (
            f"Monthly EFT payment batch for **{biz}** (registered 15% VAT vendor): "
            + "; ".join(brief_parts)
            + f". *(Note: On day 20, a quotation Q-44 for **R{_fmt_sa(distractor_quote)}** was received — exclude quotations from the CPJ.)*"
            + extra_note
        )
        tier_lbl = "Multi-Transaction Practice CPJ" if st == "practice" else "Comprehensive Examination CPJ & Bank Ledger Posting"
        source_lines = [(f"Batch Size ({tx_count} EFT Payments)", "15% Standard VAT"), ("Excluded Quotation Q-44", f"R{_fmt_sa(distractor_quote)}")]
        if st in ("assessment", "exam"):
            source_lines.insert(0, ("Opening Bank Debit Balance (Day 01)", f"R{_fmt_sa(open_bank)}"))
        return {
            "title": f"{tier_lbl} of {biz}",
            "principle": "Record only completed cash/EFT outflows in the Cash Payments Journal; strip 15/115 Input VAT on standard-rated tax invoices, record zero Input VAT on wages/drawings, and cross-cast totals.",
            "headers": headers,
            "rows": rows,
            "cmap": cmap,
            "cmarks": cmarks,
            "chints": chints,
            "cell_workings": cell_workings,
            "source_lines": source_lines,
            "brief": brief,
            "workings": workings,
            "md_rows": md_rows,
        }

    # Default scaled multi-tx Cash Receipts Journal (CRJ / DJ / Equation progression)
    markup = rng.choice([25, 50, 60, 100])
    distractor_inv = rng.choice([4600, 5800, 7200])
    open_bank = rng.choice([34000, 48000, 62000])
    headers = ["Doc", "Day", "Details", "Bank (R)", "Sales (R)", "Cost of Sales (R)", "Sundry / Debtors (R)"]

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
    cell_workings: Dict[str, str] = {}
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
                chints[f"r{idx}_c5"] = f"Cost of Sales on Day {day} ({markup}% mark-up): R{_fmt_sa(s_val)} × 100 ÷ {100 + markup}."
                cell_workings[f"r{idx}_c3"] = f"Cash banked per {doc} = R{_fmt_sa(b_val)}"
                cell_workings[f"r{idx}_c5"] = f"R{_fmt_sa(s_val)} × 100 ÷ {100 + markup} = R{_fmt_sa(cos_val)}"
                workings.append(f"**Day {day} ({doc} Cost of Sales):** R{_fmt_sa(s_val)} × 100 ÷ {100 + markup} = **R{_fmt_sa(cos_val)}** ✓✓ [M] [A]")
                md_rows.append([doc, day, det, f"**{_fmt_sa(b_val)}** ✓", _fmt_sa(s_val), f"**{_fmt_sa(cos_val)}** ✓", "0,00"])
            else:
                rows.append([
                    _cell(f"r{idx}_c0", doc), _cell(f"r{idx}_c1", day), _cell(f"r{idx}_c2", det),
                    _cell(f"r{idx}_c3", _fmt_sa(b_val)), _cell(f"r{idx}_c4", _fmt_sa(s_val)),
                    _cell(f"r{idx}_c5", "", True), _cell(f"r{idx}_c6", "0,00"),
                ])
                cmap[f"r{idx}_c5"] = _canon_num(cos_val)
                cmarks[f"r{idx}_c5"] = 1
                chints[f"r{idx}_c5"] = f"Cost of Sales on Day {day} = R{_fmt_sa(s_val)} × 100 ÷ {100 + markup}."
                cell_workings[f"r{idx}_c5"] = f"R{_fmt_sa(s_val)} × 100 ÷ {100 + markup} = R{_fmt_sa(cos_val)}"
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
                cell_workings[f"r{idx}_c3"] = f"Receipt banked per {doc} = R{_fmt_sa(b_val)}"
            cmap[f"r{idx}_c6"] = _canon_num(sun_val)
            cmarks[f"r{idx}_c6"] = 1
            chints[f"r{idx}_c6"] = f"Allocate non-sales receipt ({det}) to Sundry/Debtors column: R{_fmt_sa(sun_val)}."
            cell_workings[f"r{idx}_c6"] = f"Allocate {det} receipt = R{_fmt_sa(sun_val)}"
            md_rows.append([
                doc, day, det,
                f"**{_fmt_sa(b_val)}** ✓" if edit_bank else _fmt_sa(b_val),
                "0,00", "0,00", f"**{_fmt_sa(sun_val)}** ✓",
            ])

        tot_bank += b_val
        tot_sales += s_val
        tot_cos += cos_val
        tot_sundry += sun_val

    t_idx = len(rows)
    rows.append([
        _cell(f"r{t_idx}_c0", ""), _cell(f"r{t_idx}_c1", "30"), _cell(f"r{t_idx}_c2", "Monthly Journal Totals"),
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
    cell_workings[f"r{t_idx}_c3"] = f"Sales R{_fmt_sa(tot_sales)} + Sundry R{_fmt_sa(tot_sundry)} = R{_fmt_sa(tot_bank)}"
    cell_workings[f"r{t_idx}_c4"] = f"Sum of Cash Sales column = R{_fmt_sa(tot_sales)}"
    cell_workings[f"r{t_idx}_c5"] = f"R{_fmt_sa(tot_sales)} × 100 ÷ {100 + markup} = R{_fmt_sa(tot_cos)}"
    cell_workings[f"r{t_idx}_c6"] = f"Sum of Sundry / Debtors column = R{_fmt_sa(tot_sundry)}"
    workings.append(
        f"**Monthly Journal Column Totals:** Bank = **R{_fmt_sa(tot_bank)}** ☑ (cross-cast Sales R{_fmt_sa(tot_sales)} + Sundry R{_fmt_sa(tot_sundry)}), "
        f"Cost of Sales = **R{_fmt_sa(tot_cos)}** ☑ [CA] (Credit Invoice INV78 of R{_fmt_sa(distractor_inv)} excluded — belongs in Debtors Journal)."
    )
    md_rows.append([
        "", "30", "Monthly Journal Totals",
        f"**{_fmt_sa(tot_bank)}** ☑", f"**{_fmt_sa(tot_sales)}** ☑",
        f"**{_fmt_sa(tot_cos)}** ☑", f"**{_fmt_sa(tot_sundry)}** ☑",
    ])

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
        cell_workings[f"r{g_idx}_c3"] = f"R{_fmt_sa(open_bank)} + R{_fmt_sa(tot_bank)} = R{_fmt_sa(close_bank)}"
        workings.append(
            f"**General Ledger Bank Closing Debit:** R{_fmt_sa(open_bank)} + R{_fmt_sa(tot_bank)} = **R{_fmt_sa(close_bank)}** ✓☑ [M] [CA]"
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
    source_lines = [
        ("Constant Profit Mark-Up on Cost", f"{markup}%"),
        ("Cash Receipts Batch Entries", f"{tx_count} chronological receipts"),
        ("Excluded Credit Invoice INV78 (DJ)", f"R{_fmt_sa(distractor_inv)}"),
    ]
    if st in ("assessment", "exam"):
        source_lines.insert(0, ("Opening Bank Debit Balance (Day 01)", f"R{_fmt_sa(open_bank)}"))
    return {
        "title": f"{tier_lbl} of {biz}",
        "principle": "Record all cash and EFT receipts chronologically in the Cash Receipts Journal, exclude credit sales invoices (recorded in the Debtors Journal), and verify that Bank equals Sales plus Sundry Accounts.",
        "headers": headers,
        "rows": rows,
        "cmap": cmap,
        "cmarks": cmarks,
        "chints": chints,
        "cell_workings": cell_workings,
        "source_lines": source_lines,
        "brief": brief,
        "workings": workings,
        "md_rows": md_rows,
    }


_DOC_TYPE_BY_KIND: Dict[str, Tuple[str, str]] = {
    "crj_vat": ("CASH REGISTER ROLL", "VAT-Registered Point-of-Sale Batch"),
    "cpj_vat": ("TAX INVOICE & EFT", "Supplier VAT Invoice & Payment Advice"),
    "vat_statutory": ("SARS VAT SCHEDULE", "Value-Added Tax Statutory & Supply Extract"),
    "gaap_control": ("INTERNAL AUDIT NOTE", "GAAP & Internal Control Verification Extract"),
    "dj_sales": ("DUPLICATE TAX INVOICE", "Credit Sales Invoice Batch"),
    "cj_purchases": ("SUPPLIER TAX INVOICE", "Original Credit Purchases Invoice"),
    "salaries_wages": ("PAYROLL ADVICE", "Monthly Remuneration & Statutory Schedule"),
    "petty_cash_imprest": ("PETTY CASH VOUCHER", "Authorized Imprest Voucher Summary"),
    "general_ledger": ("JOURNAL SUMMARY", "Month-End Subsidiary Totals for Posting"),
    "bank_recon": ("BANK STATEMENT EXTRACT", "Commercial Bank Monthly Statement"),
    "creditors_recon": ("CREDITOR STATEMENT", "Supplier Monthly Account Statement"),
    "age_analysis": ("DEBTOR AGE EXTRACT", "Aged Customer Remittance & Invoice Extract"),
    "fixed_assets": ("FIXED ASSET REGISTER", "Tangible Asset Cost & Depreciation Policy"),
    "bad_debts_provision": ("YEAR-END ADJUSTMENT", "Insolvency Notice & Provision Policy"),
    "cost_manufacturing": ("FACTORY COST SHEET", "Raw Material & Direct Labour Schedule"),
    "inventory": ("STOCK COUNT CARD", "Periodic FIFO Inventory Valuation Extract"),
    "weighted_average_stock": ("STOCK COUNT CARD", "Weighted-Average Inventory Valuation Extract"),
    "partnership_appropriation": ("PARTNERSHIP DEED", "Appropriation Terms & Capital Balances"),
    "share_buy_back": ("BOARD RESOLUTION", "Share Register & Repurchase Authorization"),
    "financial_statements": ("TRIAL BALANCE EXTRACT", "Pre-Adjustment Balances & Year-End Notes"),
    "indicators": ("FINANCIAL STATEMENT EXTRACT", "Income Statement & Balance Sheet Figures"),
    "budget_variance": ("CASH BUDGET EXTRACT", "Monthly Budgeted vs Actual Cash Figures"),
    "cash_flow": ("CASH FLOW NOTE 1", "Operating Cash Flow & Working Capital Extract"),
}


def build_accounting_stimulus_svg_for_spec(
    eff_seed: int,
    grade: int,
    kind: str,
    spec: Dict[str, Any],
) -> Dict[str, str]:
    """Build an authentic 2D Source Document or Financial Statement Extract SVG using named line items (`MAS-6`)."""
    doc_type, subtitle = _DOC_TYPE_BY_KIND.get(kind, ("ACCOUNTING SCHEDULE", f"Grade {grade} Financial Information"))
    title = str(spec.get("title") or "Accounting Schedule")
    m_biz = re.search(r"of\s+([^(—]+)", title)
    biz_name = m_biz.group(1).strip() if m_biz else "South African Enterprise"

    explicit_lines = spec.get("source_lines")
    given_lines: List[Tuple[str, str]] = []
    if isinstance(explicit_lines, list) and explicit_lines:
        for item in explicit_lines[:6]:
            if isinstance(item, (tuple, list)) and len(item) >= 2:
                given_lines.append((str(item[0]), str(item[1])))

    if not given_lines:
        for r in (spec.get("rows") or []):
            if isinstance(r, list) and len(r) >= 2:
                c0 = r[0].get("value") if isinstance(r[0], dict) else str(r[0])
                for cell in r[1:]:
                    if isinstance(cell, dict) and not cell.get("editable") and cell.get("value") and str(cell.get("value")) not in ("0,00", ""):
                        given_lines.append((str(c0), str(cell["value"])))
                        break
            if len(given_lines) >= 5:
                break

    if not given_lines:
        given_lines.append(("Financial Reporting Period", f"Grade {grade} Accounting Year-End"))

    doc_ref = f"REF-{100 + (eff_seed % 899)}"
    date_label = f"2026-0{(eff_seed % 9) + 1}-{10 + (eff_seed % 18)}"
    return build_source_document_svg(
        doc_type=doc_type,
        biz_name=biz_name,
        doc_ref=doc_ref,
        date_label=date_label,
        subtitle=subtitle,
        given_lines=given_lines,
    )

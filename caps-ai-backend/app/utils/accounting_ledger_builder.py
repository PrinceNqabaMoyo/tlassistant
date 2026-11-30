"""Deterministic 2D South African Accounting Stationery Builder (Grades 10-12).

Grounded in `curriculum_source_files/` FET Accounting examination stationery and
`docs/mark_allocation_doctrine.md`:
  - Grade 10: Sole Trader journals (CRJ, CPJ, DJ, DAJ, CJ, CAJ, Salaries & Wages),
    General/Subsidiary Ledgers, Trial Balance, Accounting Equation, Year-End Adjustments,
    Sole Trader Financial Statements, Indicators, Cash Budgets & Costing Schedules.
  - Grade 11: Partnerships, Bank & Creditors Reconciliations, Control Accounts,
    Debtors Age Analysis, Fixed Assets & Asset Disposal, Manufacturing, Inventory
    Systems, Non-Profit Clubs & Cash Budgets.
  - Grade 12: Companies (Share Capital, Retained Income, Tax & Dividends), Cash Flow
    Statements, Company Indicators, FIFO/Weighted-Average Inventory Valuation,
    Production Cost, Reconciliations & Cash Budget Variance Schedules.

100% deterministic (`random.Random`), zero LLM calls, zero central normalizer shims.
"""
from __future__ import annotations

import functools
import hashlib
import inspect
import random
import re
from typing import Any, Dict, List, Optional, Tuple

from app.utils.accounting_multi_tx_builder import (
    build_accounting_stimulus_svg_for_spec,
    build_scaled_multi_tx_stationery,
    build_specialized_edge_case_spec,
)

SOLE_TRADER_ENTITIES: List[Tuple[str, str]] = [
    ("Phambili Traders", "S. Dlamini"),
    ("Karoo Hardware Supplies", "L. van Wyk"),
    ("Ndlovu Outfitters", "T. Ndlovu"),
    ("Algoa Electrical Services", "M. Pillay"),
    ("Highveld Fresh Mart", "K. Mokoena"),
    ("uMhlanga Stationers", "Z. Khumalo"),
]

PARTNERSHIP_ENTITIES: List[Tuple[str, str]] = [
    ("Mokoena & Dlamini Traders", "Partners K. Mokoena and S. Dlamini"),
    ("Naidoo & Jacobs Associates", "Partners R. Naidoo and C. Jacobs"),
    ("Khumalo & Sithole Wholesalers", "Partners B. Khumalo and P. Sithole"),
    ("Algoa & Karoo Distributors", "Partners T. Mahlangu and L. Botha"),
]

COMPANY_ENTITIES: List[Tuple[str, str]] = [
    ("Horizon Logistics Ltd", "Johannesburg"),
    ("iSimangaliso Foods Ltd", "Durban"),
    ("Table Bay Tech Ltd", "Cape Town"),
    ("Highveld Manufacturing Ltd", "Pretoria"),
]

_MCQ_STEM_PREFIX_RE = re.compile(
    r"\b(?:Which\s+(?:of\s+the\s+following\s+statements?\s+|statement\s+|option\s+|list\s+|entry\s+|classification\s+|principle\s+|formula\s+|calculation\s+|interpretation\s+|treatment\s+|conclusion\s+|action\s+)(?:correctly\s+|best\s+|accurately\s+)?(?:describes|explains|contrasts|orders|identifies|represents|defines|applies|shows|calculates|reflects)?|"
    r"Select\s+the\s+correct\s+(?:statement|option|entry|treatment)\s*(?:for|regarding|that)?|"
    r"Choose\s+the\s+correct\s+(?:statement|option|entry|treatment)\s*(?:for|regarding|that)?)",
    re.IGNORECASE,
)

_LTD_CLEAN_RE = re.compile(r"\s*(?:\(Pty\)\s*Ltd|Pty\s+Ltd|Public\s+Company|\bLtd\b)", re.IGNORECASE)


def _fmt_sa(val: float, decimals: int = 2) -> str:
    """Format number with South African space thousands and comma decimal separator."""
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


def _entity_for_grade(rng: random.Random, grade: int) -> Tuple[str, str]:
    if grade <= 10:
        return rng.choice(SOLE_TRADER_ENTITIES)
    if grade == 11:
        return rng.choice(PARTNERSHIP_ENTITIES)
    return rng.choice(COMPANY_ENTITIES)


def _cell(cid: str, val: str, editable: bool = False) -> Dict[str, Any]:
    if editable:
        return {"cell_id": cid, "value": "", "editable": True}
    return {"cell_id": cid, "value": val, "editable": False, "prefilled": True}


def _select_template_kind(grade: int, topic_family: str, subskill: str) -> str:
    tf = topic_family.lower()
    sub = subskill.lower()

    # Specialized FET Accounting edge-case subskills (HPS-11)
    if "petty_cash" in sub or "imprest" in sub:
        return "petty_cash_imprest"
    if "bad_debt" in sub or ("provision" in sub and ("debt" in sub or "doubtful" in sub or "final_account" in tf or "sole_trader" in tf)):
        return "bad_debts_provision"
    if "appropriation" in sub or ("interest_on_capital" in sub and grade == 11):
        return "partnership_appropriation"
    if "buy_back" in sub or "buyback" in sub or "repurchase" in sub:
        return "share_buy_back"
    if "weighted_average" in sub:
        return "weighted_average_stock"

    if "salaries" in tf or "wages" in tf or "uif" in sub or "paye" in sub:
        return "salaries_wages"
    if "cash_flow" in tf or ("cash_flow" in sub and grade == 12):
        return "cash_flow"
    if "creditor" in tf and "recon" in tf:
        return "creditors_recon"
    if "recon" in tf or "bank_statement" in sub or "reconcil" in sub:
        return "bank_recon"
    if "age_analysis" in tf or "aging" in sub or "credit_limit" in sub:
        return "age_analysis"
    if "disposal" in tf or "fixed_asset" in tf or "depreciation" in tf or "tangible" in tf:
        return "fixed_assets"
    if "cost_accounting" in tf or "production_cost" in tf or "manufacturing" in sub or "prime_cost" in sub or "factory" in sub:
        return "cost_manufacturing"
    if "inventor" in tf or "cost_of_sales" in tf or "fifo" in sub or "weighted_average" in sub or "trading_stock" in sub:
        return "inventory"
    if "variance" in tf or "budget" in tf or "clubs" in tf:
        return "budget_variance"
    if "analysis" in tf or "indicator" in tf or "ratio" in sub or "percentage" in tf or "liquidity" in sub:
        return "indicators"
    if "vat" in tf:
        return "cpj_vat" if ("input" in sub or "payment" in sub or "cpj" in sub) else "crj_vat"
    if "statement" in tf or "final_account" in tf or "partnership" in tf or "companies" in tf:
        if "ledger" in tf or "ledger" in sub or "t_account" in sub:
            return "general_ledger"
        return "financial_statements"
    if "control_account" in tf:
        return "general_ledger"

    # Subskill-level dispatch inside broad topics (e.g. sole_trader, concepts, equation, ethics, internal_control)
    if any(k in sub for k in ("crj", "cash_receipt", "receipt")):
        return "crj_vat"
    if any(k in sub for k in ("cpj", "cash_payment", "petty_cash", "payment")):
        return "cpj_vat"
    if any(k in sub for k in ("debtors_journal", "debtors_allowances", "credit_sales")):
        return "dj_sales"
    if any(k in sub for k in ("creditors_journal", "creditors_allowances", "credit_purchases")):
        return "cj_purchases"
    if any(k in sub for k in ("ledger", "control_account", "balancing", "ruling_off", "capital_and_drawings", "bank_account", "operating_income", "operating_expense")):
        return "general_ledger"
    if any(k in sub for k in ("tangible_fixed", "depreciation", "asset_disposal")):
        return "fixed_assets"
    return "equation_trial_balance"


def _build_stationery_spec(rng: random.Random, grade: int, kind: str, stage: Optional[str] = None) -> Dict[str, Any]:
    biz, meta_owner = _entity_for_grade(rng, grade)

    # Progressive Multi-Transaction Scaling (HPS-9): Tier 2 (Practice 5-6 rows) & Tier 3 (Exam 10-12 rows)
    if kind in ("crj_vat", "cpj_vat", "dj_sales", "cj_purchases", "equation_trial_balance") and str(stage or "").lower() in ("practice", "assessment", "exam"):
        scaled = build_scaled_multi_tx_stationery(rng, grade, biz, meta_owner, stage)
        if scaled is not None:
            return scaled

    # Specialized Edge-Case Templates (HPS-11)
    edge_spec = build_specialized_edge_case_spec(rng, grade, kind, biz, meta_owner)
    if edge_spec is not None:
        return edge_spec

    if kind == "crj_vat":
        sales_excl = rng.choice([8000, 10000, 12000, 14000, 16000, 20000, 24000])
        vat_amt = round(sales_excl * 0.15, 2)
        bank_incl = round(sales_excl + vat_amt, 2)
        markup_pct = rng.choice([25, 50, 60, 100])
        cos_amt = round(sales_excl * 100.0 / (100.0 + markup_pct), 2)
        day = rng.randint(4, 27)
        doc = f"CRR{rng.randint(11, 89)}"
        headers = ["Doc No", "Day", "Details", "Bank (R)", "Sales (R)", "Cost of Sales (R)", "Output VAT (R)"]
        rows = [[
            _cell("r0_c0", doc), _cell("r0_c1", str(day)), _cell("r0_c2", "Cash Sales"),
            _cell("r0_c3", "", True), _cell("r0_c4", "", True), _cell("r0_c5", "", True), _cell("r0_c6", "", True),
        ]]
        cmap = {
            "r0_c3": _canon_num(bank_incl),
            "r0_c4": _canon_num(sales_excl),
            "r0_c5": _canon_num(cos_amt),
            "r0_c6": _canon_num(vat_amt),
        }
        cmarks = {"r0_c3": 1, "r0_c4": 2, "r0_c5": 1, "r0_c6": 1}
        chints = {
            "r0_c3": f"Record total cash banked inclusive of 15% VAT: R{_fmt_sa(bank_incl)}.",
            "r0_c4": f"Strip 15% VAT from cash banked: R{_fmt_sa(bank_incl)} × 100 / 115.",
            "r0_c5": f"Apply {markup_pct}% mark-up on cost to VAT-exclusive Sales: Sales × 100 / {100 + markup_pct}.",
            "r0_c6": f"Output VAT = Bank inclusive minus VAT-exclusive Sales (or × 15 / 115).",
        }
        brief = (
            f"On day {day} (Document {doc}), **{biz}** recorded cash merchandise sales of **R{_fmt_sa(bank_incl)}** "
            f"(inclusive of **15% VAT**). The business maintains a constant profit mark-up of **{markup_pct}% on cost**."
        )
        workings = [
            f"**Bank (r0_c3):** Direct cash banked inclusive of VAT = **R{_fmt_sa(bank_incl)}** ✓ `[1A]`",
            f"**Sales (r0_c4):** R{_fmt_sa(bank_incl)} × 100 / 115 = **R{_fmt_sa(sales_excl)}** ✓✓ `[1M + 1A]`",
            f"**Cost of Sales (r0_c5):** R{_fmt_sa(sales_excl)} × 100 / {100 + markup_pct} = **R{_fmt_sa(cos_amt)}** ☑ `[1CA]`",
            f"**Output VAT (r0_c6):** R{_fmt_sa(bank_incl)} − R{_fmt_sa(sales_excl)} = **R{_fmt_sa(vat_amt)}** ☑ `[1CA]`",
        ]
        md_rows = [[doc, str(day), "Cash Sales", f"**{_fmt_sa(bank_incl)}** ✓", f"**{_fmt_sa(sales_excl)}** ✓✓", f"**{_fmt_sa(cos_amt)}** ☑", f"**{_fmt_sa(vat_amt)}** ☑"]]
        return {"title": f"Cash Receipts Journal of {biz} (15% VAT)", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "cpj_vat":
        stock_excl = rng.choice([6000, 8000, 12000, 15000, 18000, 22000])
        vat_amt = round(stock_excl * 0.15, 2)
        bank_incl = round(stock_excl + vat_amt, 2)
        day = rng.randint(3, 26)
        doc = f"EFT{rng.randint(101, 299)}"
        headers = ["Doc No", "Day", "Name of Payee", "Bank (R)", "Trading Stock (R)", "Input VAT (R)"]
        rows = [[
            _cell("r0_c0", doc), _cell("r0_c1", str(day)), _cell("r0_c2", "Makro Wholesalers"),
            _cell("r0_c3", "", True), _cell("r0_c4", "", True), _cell("r0_c5", "", True),
        ]]
        cmap = {"r0_c3": _canon_num(bank_incl), "r0_c4": _canon_num(stock_excl), "r0_c5": _canon_num(vat_amt)}
        cmarks = {"r0_c3": 1, "r0_c4": 2, "r0_c5": 1}
        chints = {
            "r0_c3": f"Total EFT outflow from Bank is the VAT-inclusive invoice total: R{_fmt_sa(bank_incl)}.",
            "r0_c4": f"Trading Stock is recorded exclusive of VAT: R{_fmt_sa(bank_incl)} × 100 / 115.",
            "r0_c5": f"Claimable Input VAT = R{_fmt_sa(bank_incl)} × 15 / 115.",
        }
        brief = (
            f"On day {day} ({doc}), **{biz}** paid Makro Wholesalers **R{_fmt_sa(bank_incl)}** (inclusive of **15% VAT**) "
            f"by EFT for trading inventory purchased."
        )
        workings = [
            f"**Bank (r0_c3):** Total EFT payment inclusive of VAT = **R{_fmt_sa(bank_incl)}** ✓ `[1A]`",
            f"**Trading Stock (r0_c4):** R{_fmt_sa(bank_incl)} × 100 / 115 = **R{_fmt_sa(stock_excl)}** ✓✓ `[1M + 1A]`",
            f"**Input VAT (r0_c5):** R{_fmt_sa(bank_incl)} − R{_fmt_sa(stock_excl)} = **R{_fmt_sa(vat_amt)}** ☑ `[1CA]`",
        ]
        md_rows = [[doc, str(day), "Makro Wholesalers", f"**{_fmt_sa(bank_incl)}** ✓", f"**{_fmt_sa(stock_excl)}** ✓✓", f"**{_fmt_sa(vat_amt)}** ☑"]]
        return {"title": f"Cash Payments Journal of {biz} (15% VAT)", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "dj_sales":
        markup = rng.choice([25, 50, 60, 100])
        cost1 = rng.choice([4000, 6000, 8000, 10000])
        sales1 = round(cost1 * (100 + markup) / 100.0, 2)
        sales2 = rng.choice([5000, 7500, 9000])
        tot_sales = round(sales1 + sales2, 2)
        headers = ["Inv No", "Day", "Debtor", "Sales (R)", "Cost of Sales (R)"]
        rows = [
            [_cell("r0_c0", "INV41"), _cell("r0_c1", "08"), _cell("r0_c2", "P. Nkosi"), _cell("r0_c3", "", True), _cell("r0_c4", "", True)],
            [_cell("r1_c0", "INV42"), _cell("r1_c1", "19"), _cell("r1_c2", "M. Willemse"), _cell("r1_c3", _fmt_sa(sales2)), _cell("r1_c4", _fmt_sa(round(sales2 * 100.0 / (100 + markup), 2)))],
            [_cell("r2_c0", ""), _cell("r2_c1", "30"), _cell("r2_c2", "Journal Total"), _cell("r2_c3", "", True), _cell("r2_c4", _fmt_sa(cost1 + round(sales2 * 100.0 / (100 + markup), 2)))],
        ]
        cmap = {"r0_c3": _canon_num(sales1), "r0_c4": _canon_num(cost1), "r2_c3": _canon_num(tot_sales)}
        cmarks = {"r0_c3": 1, "r0_c4": 2, "r2_c3": 1}
        chints = {
            "r0_c3": f"Enter the credit invoice selling price issued to P. Nkosi: R{_fmt_sa(sales1)}.",
            "r0_c4": f"Calculate Cost of Sales using {markup}% mark-up: R{_fmt_sa(sales1)} × 100 / {100 + markup}.",
            "r2_c3": f"Sum the Sales column (INV41 + INV42).",
        }
        brief = (
            f"On day 08 (INV41), **{biz}** sold merchandise on credit to P. Nkosi for **R{_fmt_sa(sales1)}** "
            f"(profit mark-up **{markup}% on cost**). INV42 on day 19 amounted to R{_fmt_sa(sales2)}."
        )
        workings = [
            f"**INV41 Sales (r0_c3):** Credit invoice selling price = **R{_fmt_sa(sales1)}** ✓ `[1A]`",
            f"**INV41 Cost of Sales (r0_c4):** R{_fmt_sa(sales1)} × 100 / {100 + markup} = **R{_fmt_sa(cost1)}** ✓✓ `[1M + 1A]`",
            f"**Total Sales (r2_c3):** R{_fmt_sa(sales1)} + R{_fmt_sa(sales2)} = **R{_fmt_sa(tot_sales)}** ☑ `[1CA]`",
        ]
        md_rows = [
            ["INV41", "08", "P. Nkosi", f"**{_fmt_sa(sales1)}** ✓", f"**{_fmt_sa(cost1)}** ✓✓"],
            ["INV42", "19", "M. Willemse", _fmt_sa(sales2), _fmt_sa(round(sales2 * 100.0 / (100 + markup), 2))],
            ["", "30", "Journal Total", f"**{_fmt_sa(tot_sales)}** ☑", _fmt_sa(cost1 + round(sales2 * 100.0 / (100 + markup), 2))],
        ]
        return {"title": f"Debtors Journal of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "cj_purchases":
        list_price = rng.choice([10000, 15000, 20000, 25000])
        disc_pct = rng.choice([10, 15, 20])
        net_stock = round(list_price * (100 - disc_pct) / 100.0, 2)
        equip = rng.choice([3500, 4800, 6200])
        cred_tot = round(net_stock + equip, 2)
        headers = ["Inv No", "Day", "Creditor", "Creditors Control (R)", "Trading Stock (R)", "Equipment (R)"]
        rows = [[
            _cell("r0_c0", "CJ14"), _cell("r0_c1", "12"), _cell("r0_c2", "Apex Suppliers"),
            _cell("r0_c3", "", True), _cell("r0_c4", "", True), _cell("r0_c5", "", True),
        ]]
        cmap = {"r0_c3": _canon_num(cred_tot), "r0_c4": _canon_num(net_stock), "r0_c5": _canon_num(equip)}
        cmarks = {"r0_c3": 1, "r0_c4": 2, "r0_c5": 1}
        chints = {
            "r0_c4": f"Deduct {disc_pct}% trade discount from catalogue stock price: R{_fmt_sa(list_price)} × {100 - disc_pct}%.",
            "r0_c5": f"Record office equipment purchased on credit at cost: R{_fmt_sa(equip)}.",
            "r0_c3": "Creditors Control equals Net Trading Stock plus Equipment.",
        }
        brief = (
            f"On day 12 (Invoice CJ14), **{biz}** bought trading stock with a catalogue price of **R{_fmt_sa(list_price)}** "
            f"less **{disc_pct}% trade discount**, plus display equipment for **R{_fmt_sa(equip)}** on credit from Apex Suppliers."
        )
        workings = [
            f"**Trading Stock (r0_c4):** R{_fmt_sa(list_price)} × {100 - disc_pct}% = **R{_fmt_sa(net_stock)}** ✓✓ `[1M + 1A]`",
            f"**Equipment (r0_c5):** Direct cost price = **R{_fmt_sa(equip)}** ✓ `[1A]`",
            f"**Creditors Control (r0_c3):** R{_fmt_sa(net_stock)} + R{_fmt_sa(equip)} = **R{_fmt_sa(cred_tot)}** ☑ `[1CA]`",
        ]
        md_rows = [["CJ14", "12", "Apex Suppliers", f"**{_fmt_sa(cred_tot)}** ☑", f"**{_fmt_sa(net_stock)}** ✓✓", f"**{_fmt_sa(equip)}** ✓"]]
        return {"title": f"Creditors Journal of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "salaries_wages":
        gross = rng.choice([18000, 22000, 25000, 30000, 36000])
        paye_pct = rng.choice([15, 18, 20])
        pens_pct = 8
        paye = round(gross * paye_pct / 100.0, 2)
        pens = round(gross * pens_pct / 100.0, 2)
        uif = round(gross * 0.01, 2)
        tot_ded = round(paye + pens + uif, 2)
        net_sal = round(gross - tot_ded, 2)
        headers = ["Employee", "Gross Salary (R)", "PAYE (R)", "Pension 8% (R)", "UIF 1% (R)", "Total Deductions (R)", "Net Salary (R)"]
        rows = [[
            _cell("r0_c0", "N. Mabuza"), _cell("r0_c1", _fmt_sa(gross)),
            _cell("r0_c2", "", True), _cell("r0_c3", _fmt_sa(pens)),
            _cell("r0_c4", "", True), _cell("r0_c5", "", True), _cell("r0_c6", "", True),
        ]]
        cmap = {"r0_c2": _canon_num(paye), "r0_c4": _canon_num(uif), "r0_c5": _canon_num(tot_ded), "r0_c6": _canon_num(net_sal)}
        cmarks = {"r0_c2": 1, "r0_c4": 1, "r0_c5": 1, "r0_c6": 2}
        chints = {
            "r0_c2": f"PAYE = {paye_pct}% of Gross Salary (R{_fmt_sa(gross)}).",
            "r0_c4": f"Statutory employee UIF = 1% of Gross Salary (R{_fmt_sa(gross)}).",
            "r0_c5": "Sum PAYE + Pension (8%) + UIF (1%).",
            "r0_c6": "Net Salary = Gross Salary minus Total Deductions.",
        }
        brief = (
            f"In **{biz}**, employee N. Mabuza earns a monthly Gross Salary of **R{_fmt_sa(gross)}**. "
            f"Deductions comprise **PAYE at {paye_pct}%**, **Pension Fund at {pens_pct}%** (R{_fmt_sa(pens)}), and **statutory UIF at 1%**."
        )
        workings = [
            f"**PAYE (r0_c2):** R{_fmt_sa(gross)} × {paye_pct}% = **R{_fmt_sa(paye)}** ✓ `[1A]`",
            f"**UIF 1% (r0_c4):** R{_fmt_sa(gross)} × 1% = **R{_fmt_sa(uif)}** ✓ `[1A]`",
            f"**Total Deductions (r0_c5):** R{_fmt_sa(paye)} + R{_fmt_sa(pens)} + R{_fmt_sa(uif)} = **R{_fmt_sa(tot_ded)}** ☑ `[1CA]`",
            f"**Net Salary (r0_c6):** R{_fmt_sa(gross)} − R{_fmt_sa(tot_ded)} = **R{_fmt_sa(net_sal)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [["N. Mabuza", _fmt_sa(gross), f"**{_fmt_sa(paye)}** ✓", _fmt_sa(pens), f"**{_fmt_sa(uif)}** ✓", f"**{_fmt_sa(tot_ded)}** ☑", f"**{_fmt_sa(net_sal)}** ✓☑"]]
        return {"title": f"Salaries Journal of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "general_ledger":
        open_bal = rng.choice([28000, 35000, 42000, 56000])
        credit_sales = rng.choice([19000, 24000, 31000, 38000])
        receipts = rng.choice([15000, 21000, 26000])
        returns = rng.choice([1500, 2400, 3200])
        close_bal = round(open_bal + credit_sales - receipts - returns, 2)
        headers = ["Date", "Details / Contra Account", "Fol", "Debit (R)", "Credit (R)"]
        rows = [
            [_cell("r0_c0", "01"), _cell("r0_c1", "Balance b/d"), _cell("r0_c2", "b/d"), _cell("r0_c3", _fmt_sa(open_bal)), _cell("r0_c4", "0,00")],
            [_cell("r1_c0", "31"), _cell("r1_c1", "Sales (Debtors Journal)"), _cell("r1_c2", "DJ"), _cell("r1_c3", "", True), _cell("r1_c4", "0,00")],
            [_cell("r2_c0", "31"), _cell("r2_c1", "Bank & Discount (CRJ)"), _cell("r2_c2", "CRJ"), _cell("r2_c3", "0,00"), _cell("r2_c4", "", True)],
            [_cell("r3_c0", "31"), _cell("r3_c1", "Debtors Allowances (DAJ)"), _cell("r3_c2", "DAJ"), _cell("r3_c3", "0,00"), _cell("r3_c4", _fmt_sa(returns))],
            [_cell("r4_c0", "31"), _cell("r4_c1", "Closing Balance c/d"), _cell("r4_c2", "c/d"), _cell("r4_c3", "0,00"), _cell("r4_c4", "", True)],
        ]
        cmap = {"r1_c3": _canon_num(credit_sales), "r2_c4": _canon_num(receipts), "r4_c4": _canon_num(close_bal)}
        cmarks = {"r1_c3": 1, "r2_c4": 1, "r4_c4": 2}
        chints = {
            "r1_c3": f"Credit sales increase the asset Debtors Control on the Debit side: R{_fmt_sa(credit_sales)}.",
            "r2_c4": f"Cash receipts from debtors reduce Debtors Control on the Credit side: R{_fmt_sa(receipts)}.",
            "r4_c4": "Closing Balance c/d = Opening Debit + DJ Sales − CRJ Receipts − DAJ Allowances.",
        }
        brief = (
            f"Extract for **{biz}** Debtors Control Account: Opening balance **R{_fmt_sa(open_bal)}**, "
            f"credit sales per DJ **R{_fmt_sa(credit_sales)}**, receipts from debtors per CRJ **R{_fmt_sa(receipts)}**, "
            f"and returns per DAJ **R{_fmt_sa(returns)}**."
        )
        workings = [
            f"**Sales DJ Debit (r1_c3):** Increases Debtors Control = **R{_fmt_sa(credit_sales)}** ✓ `[1A]`",
            f"**Bank CRJ Credit (r2_c4):** Reduces Debtors Control = **R{_fmt_sa(receipts)}** ✓ `[1A]`",
            f"**Closing Balance c/d (r4_c4):** R{_fmt_sa(open_bal)} + R{_fmt_sa(credit_sales)} − R{_fmt_sa(receipts)} − R{_fmt_sa(returns)} = **R{_fmt_sa(close_bal)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [
            ["01", "Balance b/d", "b/d", _fmt_sa(open_bal), "0,00"],
            ["31", "Sales (Debtors Journal)", "DJ", f"**{_fmt_sa(credit_sales)}** ✓", "0,00"],
            ["31", "Bank & Discount (CRJ)", "CRJ", "0,00", f"**{_fmt_sa(receipts)}** ✓"],
            ["31", "Debtors Allowances (DAJ)", "DAJ", "0,00", _fmt_sa(returns)],
            ["31", "Closing Balance c/d", "c/d", "0,00", f"**{_fmt_sa(close_bal)}** ✓☑"],
        ]
        return {"title": f"General Ledger of {biz} — Debtors Control Account", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind in ("bank_recon", "creditors_recon"):
        stmt_bal = rng.choice([32000, 44500, 51200, 63800])
        out_dep = rng.choice([8400, 11200, 14500])
        out_eft1 = rng.choice([4200, 5600, 6900])
        out_eft2 = rng.choice([2300, 3100, 4400])
        tot_eft = out_eft1 + out_eft2
        rec_bal = round(stmt_bal + out_dep - tot_eft, 2)
        label_doc = "Creditor Statement" if kind == "creditors_recon" else "Bank Statement"
        headers = ["Reconciliation Particulars", "Additions / Cr (R)", "Deductions / Dr (R)", "Balance (R)"]
        rows = [
            [_cell("r0_c0", f"Favourable balance per {label_doc}"), _cell("r0_c1", "0,00"), _cell("r0_c2", "0,00"), _cell("r0_c3", _fmt_sa(stmt_bal))],
            [_cell("r1_c0", "Outstanding deposit / Unrecorded credit note"), _cell("r1_c1", "", True), _cell("r1_c2", "0,00"), _cell("r1_c3", _fmt_sa(stmt_bal + out_dep))],
            [_cell("r2_c0", "Outstanding EFTs / Unrecorded payments"), _cell("r2_c1", "0,00"), _cell("r2_c2", "", True), _cell("r2_c3", "")],
            [_cell("r3_c0", "Reconciled Ledger Account Balance"), _cell("r3_c1", "0,00"), _cell("r3_c2", "0,00"), _cell("r3_c3", "", True)],
        ]
        cmap = {"r1_c1": _canon_num(out_dep), "r2_c2": _canon_num(tot_eft), "r3_c3": _canon_num(rec_bal)}
        cmarks = {"r1_c1": 1, "r2_c2": 1, "r3_c3": 2}
        chints = {
            "r1_c1": f"Enter the outstanding addition not yet on the statement: R{_fmt_sa(out_dep)}.",
            "r2_c2": f"Sum both outstanding EFTs: R{_fmt_sa(out_eft1)} + R{_fmt_sa(out_eft2)}.",
            "r3_c3": f"Reconciled Balance = Statement Balance + Additions − Deductions.",
        }
        brief = (
            f"At month-end, **{biz}** received a {label_doc} showing a balance of **R{_fmt_sa(stmt_bal)}**. "
            f"An outstanding addition of **R{_fmt_sa(out_dep)}** and two outstanding EFTs (**R{_fmt_sa(out_eft1)}** and **R{_fmt_sa(out_eft2)}**) had not yet appeared."
        )
        workings = [
            f"**Outstanding Addition (r1_c1):** **R{_fmt_sa(out_dep)}** ✓ `[1A]`",
            f"**Outstanding EFTs (r2_c2):** R{_fmt_sa(out_eft1)} + R{_fmt_sa(out_eft2)} = **R{_fmt_sa(tot_eft)}** ✓ `[1A]`",
            f"**Reconciled Balance (r3_c3):** R{_fmt_sa(stmt_bal)} + R{_fmt_sa(out_dep)} − R{_fmt_sa(tot_eft)} = **R{_fmt_sa(rec_bal)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [
            [f"Balance per {label_doc}", "0,00", "0,00", _fmt_sa(stmt_bal)],
            ["Outstanding deposit / credit", f"**{_fmt_sa(out_dep)}** ✓", "0,00", _fmt_sa(stmt_bal + out_dep)],
            ["Outstanding EFTs", "0,00", f"**{_fmt_sa(tot_eft)}** ✓", ""],
            ["Reconciled Ledger Balance", "0,00", "0,00", f"**{_fmt_sa(rec_bal)}** ✓☑"],
        ]
        return {"title": f"Reconciliation Statement of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "age_analysis":
        curr = rng.choice([6500, 8200, 9400])
        d30 = rng.choice([4100, 5300, 6800])
        d60 = rng.choice([2500, 3600, 4900])
        payment = rng.choice([1500, 2000])
        net_60 = d60 - payment
        tot = curr + d30 + net_60
        headers = ["Debtor", "Current (R)", "30 Days (R)", "60+ Days (R)", "Total Owed (R)"]
        rows = [[
            _cell("r0_c0", "T. Mthembu"), _cell("r0_c1", "", True),
            _cell("r0_c2", _fmt_sa(d30)), _cell("r0_c3", "", True), _cell("r0_c4", "", True),
        ]]
        cmap = {"r0_c1": _canon_num(curr), "r0_c3": _canon_num(net_60), "r0_c4": _canon_num(tot)}
        cmarks = {"r0_c1": 1, "r0_c3": 2, "r0_c4": 1}
        chints = {
            "r0_c1": f"Current month credit sales invoice = R{_fmt_sa(curr)}.",
            "r0_c3": f"Apply the R{_fmt_sa(payment)} receipt against the oldest 60+ day balance (R{_fmt_sa(d60)} − R{_fmt_sa(payment)}).",
            "r0_c4": "Sum Current + 30 Days + net 60+ Days.",
        }
        brief = (
            f"Prepare the Debtors Age Analysis line for T. Mthembu at **{biz}**: current month invoice **R{_fmt_sa(curr)}**, "
            f"30-day balance **R{_fmt_sa(d30)}**, and prior 60+ day balance **R{_fmt_sa(d60)}** reduced by an EFT receipt of **R{_fmt_sa(payment)}**."
        )
        workings = [
            f"**Current (r0_c1):** **R{_fmt_sa(curr)}** ✓ `[1A]`",
            f"**60+ Days (r0_c3):** R{_fmt_sa(d60)} − R{_fmt_sa(payment)} = **R{_fmt_sa(net_60)}** ✓✓ `[1M + 1A]`",
            f"**Total Owed (r0_c4):** R{_fmt_sa(curr)} + R{_fmt_sa(d30)} + R{_fmt_sa(net_60)} = **R{_fmt_sa(tot)}** ☑ `[1CA]`",
        ]
        md_rows = [["T. Mthembu", f"**{_fmt_sa(curr)}** ✓", _fmt_sa(d30), f"**{_fmt_sa(net_60)}** ✓✓", f"**{_fmt_sa(tot)}** ☑"]]
        return {"title": f"Debtors Age Analysis of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "fixed_assets":
        cost = rng.choice([240000, 300000, 360000, 420000])
        acc_dep = rng.choice([60000, 90000, 120000])
        cv_open = cost - acc_dep
        rate = rng.choice([15, 20])
        dep_yr = round(cv_open * rate / 100.0, 2)
        cv_close = round(cv_open - dep_yr, 2)
        headers = ["Tangible Asset Note Line", "Basis / Rate", "Vehicles (R)"]
        rows = [
            [_cell("r0_c0", "Cost at beginning of year"), _cell("r0_c1", "Historical Cost"), _cell("r0_c2", _fmt_sa(cost))],
            [_cell("r1_c0", "Accumulated depreciation (beginning)"), _cell("r1_c1", "Opening Accum."), _cell("r1_c2", _fmt_sa(acc_dep))],
            [_cell("r2_c0", "Carrying value at beginning of year"), _cell("r2_c1", "Cost − Accum. Dep."), _cell("r2_c2", "", True)],
            [_cell("r3_c0", "Depreciation for the current year"), _cell("r3_c1", f"{rate}% p.a. diminishing"), _cell("r3_c2", "", True)],
            [_cell("r4_c0", "Carrying value at end of year"), _cell("r4_c1", "Opening CV − Dep."), _cell("r4_c2", "", True)],
        ]
        cmap = {"r2_c2": _canon_num(cv_open), "r3_c2": _canon_num(dep_yr), "r4_c2": _canon_num(cv_close)}
        cmarks = {"r2_c2": 1, "r3_c2": 2, "r4_c2": 2}
        chints = {
            "r2_c2": f"Carrying Value (beginning) = Cost (R{_fmt_sa(cost)}) minus Accumulated Depreciation (R{_fmt_sa(acc_dep)}).",
            "r3_c2": f"Diminishing-balance depreciation = {rate}% × Opening Carrying Value.",
            "r4_c2": "Closing Carrying Value = Opening Carrying Value minus current year Depreciation.",
        }
        brief = (
            f"At the start of the financial year, **{biz}** held Vehicles with a Cost of **R{_fmt_sa(cost)}** and "
            f"Accumulated Depreciation of **R{_fmt_sa(acc_dep)}** (no additions or disposals). Depreciation is provided at **{rate}% p.a. on carrying value**."
        )
        workings = [
            f"**Opening Carrying Value (r2_c2):** R{_fmt_sa(cost)} − R{_fmt_sa(acc_dep)} = **R{_fmt_sa(cv_open)}** ✓ `[1A]`",
            f"**Depreciation (r3_c2):** R{_fmt_sa(cv_open)} × {rate}% = **R{_fmt_sa(dep_yr)}** ✓✓ `[1M + 1A]`",
            f"**Closing Carrying Value (r4_c2):** R{_fmt_sa(cv_open)} − R{_fmt_sa(dep_yr)} = **R{_fmt_sa(cv_close)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [
            ["Cost at beginning", "Historical Cost", _fmt_sa(cost)],
            ["Accumulated depreciation", "Opening Accum.", _fmt_sa(acc_dep)],
            ["Carrying value (beginning)", "Cost − Accum. Dep.", f"**{_fmt_sa(cv_open)}** ✓"],
            ["Depreciation for the year", f"{rate}% diminishing", f"**{_fmt_sa(dep_yr)}** ✓✓"],
            ["Carrying value (end)", "Opening CV − Dep.", f"**{_fmt_sa(cv_close)}** ✓☑"],
        ]
        return {"title": f"Tangible Assets Note of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "cost_manufacturing":
        dm_open = rng.choice([25000, 32000, 40000])
        dm_purch = rng.choice([85000, 110000, 135000])
        dm_close = rng.choice([18000, 24000, 30000])
        dm_used = dm_open + dm_purch - dm_close
        dl = rng.choice([95000, 120000, 145000])
        prime = dm_used + dl
        foh = rng.choice([54000, 68000, 82000])
        tot_prod = prime + foh
        headers = ["Production Cost Component", "Note / Working", "Amount (R)"]
        rows = [
            [_cell("r0_c0", "Direct Material Cost"), _cell("r0_c1", "Opening + Purchases − Closing"), _cell("r0_c2", "", True)],
            [_cell("r1_c0", "Direct Labour Cost"), _cell("r1_c1", "Factory wages & benefits"), _cell("r1_c2", _fmt_sa(dl))],
            [_cell("r2_c0", "Prime Cost"), _cell("r2_c1", "Direct Material + Direct Labour"), _cell("r2_c2", "", True)],
            [_cell("r3_c0", "Factory Overhead Cost"), _cell("r3_c1", "Indirect factory expenses"), _cell("r3_c2", _fmt_sa(foh))],
            [_cell("r4_c0", "Total Cost of Production"), _cell("r4_c1", "Prime Cost + Factory Overheads"), _cell("r4_c2", "", True)],
        ]
        cmap = {"r0_c2": _canon_num(dm_used), "r2_c2": _canon_num(prime), "r4_c2": _canon_num(tot_prod)}
        cmarks = {"r0_c2": 2, "r2_c2": 1, "r4_c2": 1}
        chints = {
            "r0_c2": f"Direct Material Cost = R{_fmt_sa(dm_open)} + R{_fmt_sa(dm_purch)} − R{_fmt_sa(dm_close)}.",
            "r2_c2": "Prime Cost = Direct Material Cost + Direct Labour Cost.",
            "r4_c2": "Total Cost of Production = Prime Cost + Factory Overhead Cost.",
        }
        brief = (
            f"Manufacturing records of **{biz}**: Raw material opening stock **R{_fmt_sa(dm_open)}**, net raw material purchases "
            f"**R{_fmt_sa(dm_purch)}**, raw material closing stock **R{_fmt_sa(dm_close)}**, Direct Labour **R{_fmt_sa(dl)}**, and Factory Overheads **R{_fmt_sa(foh)}**."
        )
        workings = [
            f"**Direct Material Cost (r0_c2):** R{_fmt_sa(dm_open)} + R{_fmt_sa(dm_purch)} − R{_fmt_sa(dm_close)} = **R{_fmt_sa(dm_used)}** ✓✓ `[1M + 1A]`",
            f"**Prime Cost (r2_c2):** R{_fmt_sa(dm_used)} + R{_fmt_sa(dl)} = **R{_fmt_sa(prime)}** ☑ `[1CA]`",
            f"**Total Cost of Production (r4_c2):** R{_fmt_sa(prime)} + R{_fmt_sa(foh)} = **R{_fmt_sa(tot_prod)}** ☑ `[1CA]`",
        ]
        md_rows = [
            ["Direct Material Cost", "Opening + Purchases − Closing", f"**{_fmt_sa(dm_used)}** ✓✓"],
            ["Direct Labour Cost", "Factory wages", _fmt_sa(dl)],
            ["Prime Cost", "Direct Material + Direct Labour", f"**{_fmt_sa(prime)}** ☑"],
            ["Factory Overhead Cost", "Indirect factory expenses", _fmt_sa(foh)],
            ["Total Cost of Production", "Prime Cost + Overheads", f"**{_fmt_sa(tot_prod)}** ☑"],
        ]
        return {"title": f"Production Cost Statement of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "inventory":
        u_open, c_open = rng.choice([(200, 50), (300, 60), (250, 80)])
        u_purch, c_purch = rng.choice([(500, 60), (600, 75), (450, 90)])
        u_close = rng.choice([150, 180, 220])
        v_open = u_open * c_open
        v_purch = u_purch * c_purch
        v_avail = v_open + v_purch
        v_close = u_close * c_purch  # FIFO: closing units from latest purchase batch
        cos = v_avail - v_close
        headers = ["Inventory Schedule Line", "Units / Basis", "Amount (R)"]
        rows = [
            [_cell("r0_c0", "Opening Inventory"), _cell("r0_c1", f"{u_open} units @ R{c_open}"), _cell("r0_c2", _fmt_sa(v_open))],
            [_cell("r1_c0", "Net Purchases"), _cell("r1_c1", f"{u_purch} units @ R{c_purch}"), _cell("r1_c2", _fmt_sa(v_purch))],
            [_cell("r2_c0", "Goods Available for Sale"), _cell("r2_c1", f"{u_open + u_purch} total units"), _cell("r2_c2", "", True)],
            [_cell("r3_c0", "Closing Inventory (FIFO)"), _cell("r3_c1", f"{u_close} units from latest batch"), _cell("r3_c2", "", True)],
            [_cell("r4_c0", "Cost of Sales"), _cell("r4_c1", "Available − Closing Stock"), _cell("r4_c2", "", True)],
        ]
        cmap = {"r2_c2": _canon_num(v_avail), "r3_c2": _canon_num(v_close), "r4_c2": _canon_num(cos)}
        cmarks = {"r2_c2": 1, "r3_c2": 2, "r4_c2": 2}
        chints = {
            "r2_c2": f"Goods Available = Opening Stock (R{_fmt_sa(v_open)}) + Net Purchases (R{_fmt_sa(v_purch)}).",
            "r3_c2": f"Under FIFO, all {u_close} closing units come from the latest purchase batch @ R{c_purch}.",
            "r4_c2": "Cost of Sales = Goods Available for Sale minus Closing Inventory.",
        }
        brief = (
            f"Stock records of **{biz}** (FIFO valuation): Opening stock **{u_open} units @ R{c_open}** (R{_fmt_sa(v_open)}), "
            f"purchases **{u_purch} units @ R{c_purch}** (R{_fmt_sa(v_purch)}), and **{u_close} unsold units** on hand at year-end."
        )
        workings = [
            f"**Goods Available (r2_c2):** R{_fmt_sa(v_open)} + R{_fmt_sa(v_purch)} = **R{_fmt_sa(v_avail)}** ✓ `[1A]`",
            f"**Closing Stock FIFO (r3_c2):** {u_close} units × R{c_purch} = **R{_fmt_sa(v_close)}** ✓✓ `[1M + 1A]`",
            f"**Cost of Sales (r4_c2):** R{_fmt_sa(v_avail)} − R{_fmt_sa(v_close)} = **R{_fmt_sa(cos)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [
            ["Opening Inventory", f"{u_open} @ R{c_open}", _fmt_sa(v_open)],
            ["Net Purchases", f"{u_purch} @ R{c_purch}", _fmt_sa(v_purch)],
            ["Goods Available for Sale", f"{u_open + u_purch} units", f"**{_fmt_sa(v_avail)}** ✓"],
            ["Closing Inventory (FIFO)", f"{u_close} @ R{c_purch}", f"**{_fmt_sa(v_close)}** ✓✓"],
            ["Cost of Sales", "Available − Closing", f"**{_fmt_sa(cos)}** ✓☑"],
        ]
        return {"title": f"Inventory Valuation & Cost of Sales Schedule of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "financial_statements":
        if grade == 12:
            pbt = rng.choice([800000, 1000000, 1200000, 1500000])
            tax_rate = 27
            tax = round(pbt * tax_rate / 100.0, 2)
            pat = round(pbt - tax, 2)
            divs = rng.choice([220000, 280000, 350000])
            ret_open = rng.choice([410000, 520000, 640000])
            ret_close = round(ret_open + pat - divs, 2)
            headers = ["Retained Income & Tax Note Line", "Basis", "Amount (R)"]
            rows = [
                [_cell("r0_c0", "Retained Income at beginning of year"), _cell("r0_c1", "Opening balance"), _cell("r0_c2", _fmt_sa(ret_open))],
                [_cell("r1_c0", "Income Tax (27% corporate rate)"), _cell("r1_c1", f"27% of R{_fmt_sa(pbt)}"), _cell("r1_c2", "", True)],
                [_cell("r2_c0", "Net Profit after Tax"), _cell("r2_c1", "Profit before Tax − Tax"), _cell("r2_c2", "", True)],
                [_cell("r3_c0", "Ordinary Share Dividends"), _cell("r3_c1", "Interim + Final declared"), _cell("r3_c2", _fmt_sa(divs))],
                [_cell("r4_c0", "Retained Income at end of year"), _cell("r4_c1", "Opening + NPAT − Dividends"), _cell("r4_c2", "", True)],
            ]
            cmap = {"r1_c2": _canon_num(tax), "r2_c2": _canon_num(pat), "r4_c2": _canon_num(ret_close)}
            cmarks = {"r1_c2": 1, "r2_c2": 2, "r4_c2": 2}
            chints = {
                "r1_c2": f"Corporate Income Tax = 27% × R{_fmt_sa(pbt)}.",
                "r2_c2": f"Net Profit after Tax = R{_fmt_sa(pbt)} − Income Tax.",
                "r4_c2": "Closing Retained Income = Opening Retained Income + NPAT − Ordinary Share Dividends.",
            }
            brief = (
                f"**{biz}** reported opening Retained Income of **R{_fmt_sa(ret_open)}**, Net Profit before Tax of **R{_fmt_sa(pbt)}** "
                f"(corporate tax rate **27%**), and total Ordinary Share Dividends of **R{_fmt_sa(divs)}**."
            )
            workings = [
                f"**Income Tax (r1_c2):** R{_fmt_sa(pbt)} × 27% = **R{_fmt_sa(tax)}** ✓ `[1A]`",
                f"**Net Profit after Tax (r2_c2):** R{_fmt_sa(pbt)} − R{_fmt_sa(tax)} = **R{_fmt_sa(pat)}** ✓✓ `[1M + 1A]`",
                f"**Closing Retained Income (r4_c2):** R{_fmt_sa(ret_open)} + R{_fmt_sa(pat)} − R{_fmt_sa(divs)} = **R{_fmt_sa(ret_close)}** ✓☑ `[1M + 1CA]`",
            ]
            md_rows = [
                ["Opening Retained Income", "Opening balance", _fmt_sa(ret_open)],
                ["Income Tax (27%)", f"27% of R{_fmt_sa(pbt)}", f"**{_fmt_sa(tax)}** ✓"],
                ["Net Profit after Tax", "PBT − Tax", f"**{_fmt_sa(pat)}** ✓✓"],
                ["Ordinary Share Dividends", "Interim + Final", _fmt_sa(divs)],
                ["Closing Retained Income", "Opening + NPAT − Divs", f"**{_fmt_sa(ret_close)}** ✓☑"],
            ]
            return {"title": f"Retained Income Note of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

        sales = rng.choice([450000, 560000, 680000, 750000])
        cos = round(sales * 0.60, 2)
        gp = round(sales - cos, 2)
        op_exp = rng.choice([92000, 115000, 134000])
        accrued_exp = rng.choice([4500, 6000, 7500])
        tot_exp = round(op_exp + accrued_exp, 2)
        op_prof = round(gp - tot_exp, 2)
        headers = ["Statement of Comprehensive Income Line", "Working / Adjustment", "Amount (R)"]
        rows = [
            [_cell("r0_c0", "Sales (Net of Debtors Allowances)"), _cell("r0_c1", "Turnover"), _cell("r0_c2", _fmt_sa(sales))],
            [_cell("r1_c0", "Cost of Sales"), _cell("r1_c1", "60% of Sales"), _cell("r1_c2", _fmt_sa(cos))],
            [_cell("r2_c0", "Gross Profit"), _cell("r2_c1", "Sales − Cost of Sales"), _cell("r2_c2", "", True)],
            [_cell("r3_c0", "Operating Expenses (Adjusted)"), _cell("r3_c1", f"R{_fmt_sa(op_exp)} + R{_fmt_sa(accrued_exp)} accrued"), _cell("r3_c2", "", True)],
            [_cell("r4_c0", "Operating Profit"), _cell("r4_c1", "Gross Profit − Operating Expenses"), _cell("r4_c2", "", True)],
        ]
        cmap = {"r2_c2": _canon_num(gp), "r3_c2": _canon_num(tot_exp), "r4_c2": _canon_num(op_prof)}
        cmarks = {"r2_c2": 1, "r3_c2": 2, "r4_c2": 2}
        chints = {
            "r2_c2": f"Gross Profit = Sales (R{_fmt_sa(sales)}) minus Cost of Sales (R{_fmt_sa(cos)}).",
            "r3_c2": f"Add year-end accrued expense (R{_fmt_sa(accrued_exp)}) to pre-adjustment Operating Expenses (R{_fmt_sa(op_exp)}).",
            "r4_c2": "Operating Profit = Gross Profit minus adjusted Operating Expenses.",
        }
        brief = (
            f"Year-end extract for **{biz}**: Net Sales **R{_fmt_sa(sales)}**, Cost of Sales **R{_fmt_sa(cos)}**, "
            f"pre-adjustment Operating Expenses **R{_fmt_sa(op_exp)}**, and unpaid accrued electricity of **R{_fmt_sa(accrued_exp)}**."
        )
        workings = [
            f"**Gross Profit (r2_c2):** R{_fmt_sa(sales)} − R{_fmt_sa(cos)} = **R{_fmt_sa(gp)}** ✓ `[1A]`",
            f"**Operating Expenses (r3_c2):** R{_fmt_sa(op_exp)} + R{_fmt_sa(accrued_exp)} = **R{_fmt_sa(tot_exp)}** ✓✓ `[1M + 1A]`",
            f"**Operating Profit (r4_c2):** R{_fmt_sa(gp)} − R{_fmt_sa(tot_exp)} = **R{_fmt_sa(op_prof)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [
            ["Sales", "Turnover", _fmt_sa(sales)],
            ["Cost of Sales", "60% of Sales", _fmt_sa(cos)],
            ["Gross Profit", "Sales − COS", f"**{_fmt_sa(gp)}** ✓"],
            ["Operating Expenses", "Pre-adj + Accrued", f"**{_fmt_sa(tot_exp)}** ✓✓"],
            ["Operating Profit", "GP − Expenses", f"**{_fmt_sa(op_prof)}** ✓☑"],
        ]
        return {"title": f"Income Statement Extract of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "indicators":
        sales = rng.choice([400000, 500000, 600000, 800000])
        gp_pct = rng.choice([35, 40, 45])
        gp = round(sales * gp_pct / 100.0, 2)
        ca = rng.choice([180000, 240000, 300000])
        cl = rng.choice([60000, 80000, 100000])
        curr_ratio = round(ca / float(cl), 2)
        stock = rng.choice([60000, 80000])
        acid_ratio = round((ca - stock) / float(cl), 2)
        headers = ["Financial Indicator", "Formula Basis", "Calculated Value"]
        rows = [
            [_cell("r0_c0", "Gross Profit on Sales (%)"), _cell("r0_c1", "(Gross Profit / Sales) × 100"), _cell("r0_c2", "", True)],
            [_cell("r1_c0", "Current Ratio (X : 1 — enter X)"), _cell("r1_c1", "Current Assets / Current Liabilities"), _cell("r1_c2", "", True)],
            [_cell("r2_c0", "Acid-Test Ratio (X : 1 — enter X)"), _cell("r2_c1", "(Current Assets − Stock) / Current Liabilities"), _cell("r2_c2", "", True)],
        ]
        cmap = {"r0_c2": _canon_num(gp_pct), "r1_c2": _canon_num(curr_ratio), "r2_c2": _canon_num(acid_ratio)}
        cmarks = {"r0_c2": 1, "r1_c2": 2, "r2_c2": 2}
        chints = {
            "r0_c2": f"(R{_fmt_sa(gp)} / R{_fmt_sa(sales)}) × 100.",
            "r1_c2": f"Divide Current Assets (R{_fmt_sa(ca)}) by Current Liabilities (R{_fmt_sa(cl)}).",
            "r2_c2": f"Subtract Trading Stock (R{_fmt_sa(stock)}) from Current Assets first, then divide by R{_fmt_sa(cl)}.",
        }
        brief = (
            f"Financial figures for **{biz}**: Sales **R{_fmt_sa(sales)}**, Gross Profit **R{_fmt_sa(gp)}**, "
            f"Current Assets **R{_fmt_sa(ca)}** (including Trading Stock of **R{_fmt_sa(stock)}**), and Current Liabilities **R{_fmt_sa(cl)}**."
        )
        workings = [
            f"**Gross Profit on Sales % (r0_c2):** (R{_fmt_sa(gp)} ÷ R{_fmt_sa(sales)}) × 100 = **{_fmt_sa(gp_pct)}%** ✓ `[1A]`",
            f"**Current Ratio (r1_c2):** R{_fmt_sa(ca)} ÷ R{_fmt_sa(cl)} = **{_fmt_sa(curr_ratio)}** (: 1) ✓✓ `[1M + 1A]`",
            f"**Acid-Test Ratio (r2_c2):** (R{_fmt_sa(ca)} − R{_fmt_sa(stock)}) ÷ R{_fmt_sa(cl)} = **{_fmt_sa(acid_ratio)}** (: 1) ✓✓ `[1M + 1A]`",
        ]
        md_rows = [
            ["Gross Profit on Sales (%)", "(GP / Sales) × 100", f"**{_fmt_sa(gp_pct)}** ✓"],
            ["Current Ratio (X : 1)", "CA / CL", f"**{_fmt_sa(curr_ratio)}** ✓✓"],
            ["Acid-Test Ratio (X : 1)", "(CA − Stock) / CL", f"**{_fmt_sa(acid_ratio)}** ✓✓"],
        ]
        return {"title": f"Financial Indicators Schedule of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "budget_variance":
        b_sales = rng.choice([120000, 150000, 180000, 200000])
        a_sales = b_sales + rng.choice([12000, 18000, 24000])
        var_sales = a_sales - b_sales
        b_exp = rng.choice([45000, 60000, 75000])
        a_exp = b_exp + rng.choice([4500, 6000, 9000])
        var_exp = a_exp - b_exp
        net_actual = a_sales - a_exp
        headers = ["Cash Budget Line Item", "Budgeted (R)", "Actual (R)", "Variance Magnitude (R)"]
        rows = [
            [_cell("r0_c0", "Cash Receipts from Operations"), _cell("r0_c1", _fmt_sa(b_sales)), _cell("r0_c2", _fmt_sa(a_sales)), _cell("r0_c3", "", True)],
            [_cell("r1_c0", "Cash Operating Payments"), _cell("r1_c1", _fmt_sa(b_exp)), _cell("r1_c2", _fmt_sa(a_exp)), _cell("r1_c3", "", True)],
            [_cell("r2_c0", "Actual Net Cash Surplus"), _cell("r2_c1", _fmt_sa(b_sales - b_exp)), _cell("r2_c2", "", True), _cell("r2_c3", _fmt_sa(abs(var_sales - var_exp)))],
        ]
        cmap = {"r0_c3": _canon_num(var_sales), "r1_c3": _canon_num(var_exp), "r2_c2": _canon_num(net_actual)}
        cmarks = {"r0_c3": 1, "r1_c3": 1, "r2_c2": 2}
        chints = {
            "r0_c3": f"Receipts variance = Actual (R{_fmt_sa(a_sales)}) minus Budgeted (R{_fmt_sa(b_sales)}).",
            "r1_c3": f"Payments variance = Actual (R{_fmt_sa(a_exp)}) minus Budgeted (R{_fmt_sa(b_exp)}).",
            "r2_c2": "Actual Net Cash Surplus = Actual Receipts minus Actual Operating Payments.",
        }
        brief = (
            f"Monthly Cash Budget vs Actual performance for **{biz}**: Budgeted receipts **R{_fmt_sa(b_sales)}** vs Actual **R{_fmt_sa(a_sales)}**; "
            f"Budgeted payments **R{_fmt_sa(b_exp)}** vs Actual **R{_fmt_sa(a_exp)}**."
        )
        workings = [
            f"**Receipts Variance (r0_c3):** R{_fmt_sa(a_sales)} − R{_fmt_sa(b_sales)} = **R{_fmt_sa(var_sales)}** ✓ `[1A]`",
            f"**Payments Variance (r1_c3):** R{_fmt_sa(a_exp)} − R{_fmt_sa(b_exp)} = **R{_fmt_sa(var_exp)}** ✓ `[1A]`",
            f"**Actual Net Surplus (r2_c2):** R{_fmt_sa(a_sales)} − R{_fmt_sa(a_exp)} = **R{_fmt_sa(net_actual)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [
            ["Cash Receipts", _fmt_sa(b_sales), _fmt_sa(a_sales), f"**{_fmt_sa(var_sales)}** ✓"],
            ["Cash Payments", _fmt_sa(b_exp), _fmt_sa(a_exp), f"**{_fmt_sa(var_exp)}** ✓"],
            ["Net Cash Surplus", _fmt_sa(b_sales - b_exp), f"**{_fmt_sa(net_actual)}** ✓☑", _fmt_sa(abs(var_sales - var_exp))],
        ]
        return {"title": f"Cash Budget & Variance Schedule of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    if kind == "cash_flow":
        op_prof = rng.choice([620000, 780000, 940000])
        dep = rng.choice([110000, 140000, 175000])
        op_before_wc = op_prof + dep
        wc_inflow = rng.choice([45000, 68000, 84000])
        cash_gen = op_before_wc + wc_inflow
        outflows = rng.choice([210000, 260000, 310000])
        net_op_cf = cash_gen - outflows
        headers = ["Cash Flow Statement (Note 1 & Operating)", "Working", "Amount (R)"]
        rows = [
            [_cell("r0_c0", "Operating profit before working capital"), _cell("r0_c1", f"R{_fmt_sa(op_prof)} + R{_fmt_sa(dep)} Dep."), _cell("r0_c2", "", True)],
            [_cell("r1_c0", "Net working capital cash inflow"), _cell("r1_c1", "Stock / Debtors / Creditors movements"), _cell("r1_c2", _fmt_sa(wc_inflow))],
            [_cell("r2_c0", "Cash generated from operations"), _cell("r2_c1", "Operating cash + Working capital"), _cell("r2_c2", "", True)],
            [_cell("r3_c0", "Interest, Taxation & Dividends paid"), _cell("r3_c1", "Total statutory & finance outflows"), _cell("r3_c2", _fmt_sa(outflows))],
            [_cell("r4_c0", "Net cash inflow from operating activities"), _cell("r4_c1", "Cash generated − Outflows"), _cell("r4_c2", "", True)],
        ]
        cmap = {"r0_c2": _canon_num(op_before_wc), "r2_c2": _canon_num(cash_gen), "r4_c2": _canon_num(net_op_cf)}
        cmarks = {"r0_c2": 2, "r2_c2": 1, "r4_c2": 2}
        chints = {
            "r0_c2": f"Add non-cash Depreciation (R{_fmt_sa(dep)}) back to Operating Profit (R{_fmt_sa(op_prof)}).",
            "r2_c2": f"Add net working capital inflow (R{_fmt_sa(wc_inflow)}) to Operating cash before working capital.",
            "r4_c2": f"Subtract Interest, Tax & Dividends paid (R{_fmt_sa(outflows)}) from Cash generated from operations.",
        }
        brief = (
            f"Cash Flow Note 1 extract for **{biz}**: Operating Profit **R{_fmt_sa(op_prof)}**, non-cash Depreciation **R{_fmt_sa(dep)}**, "
            f"net working capital cash inflow **R{_fmt_sa(wc_inflow)}**, and combined Interest, Tax & Dividends paid **R{_fmt_sa(outflows)}**."
        )
        workings = [
            f"**Operating Profit before WC (r0_c2):** R{_fmt_sa(op_prof)} + R{_fmt_sa(dep)} = **R{_fmt_sa(op_before_wc)}** ✓✓ `[1M + 1A]`",
            f"**Cash Generated from Operations (r2_c2):** R{_fmt_sa(op_before_wc)} + R{_fmt_sa(wc_inflow)} = **R{_fmt_sa(cash_gen)}** ☑ `[1CA]`",
            f"**Net Operating Cash Inflow (r4_c2):** R{_fmt_sa(cash_gen)} − R{_fmt_sa(outflows)} = **R{_fmt_sa(net_op_cf)}** ✓☑ `[1M + 1CA]`",
        ]
        md_rows = [
            ["Operating profit before WC", "Profit + Depreciation", f"**{_fmt_sa(op_before_wc)}** ✓✓"],
            ["Working capital inflow", "Net WC inflow", _fmt_sa(wc_inflow)],
            ["Cash generated from operations", "Sub-total", f"**{_fmt_sa(cash_gen)}** ☑"],
            ["Interest, Tax & Dividends paid", "Outflows", _fmt_sa(outflows)],
            ["Net operating cash inflow", "Cash gen. − Outflows", f"**{_fmt_sa(net_op_cf)}** ✓☑"],
        ]
        return {"title": f"Cash Flow Statement Extract of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}

    # Default: Accounting Equation & Trial Balance Double-Entry Schedule
    cap_Label = "Ordinary Share Capital" if grade == 12 else ("Partners' Capital" if grade == 11 else f"Capital ({meta_owner})")
    cap_amt = rng.choice([150000, 200000, 250000, 320000])
    loan_amt = rng.choice([60000, 80000, 100000])
    equip_amt = rng.choice([75000, 95000, 115000])
    bank_bal = cap_amt + loan_amt - equip_amt
    tot_tb = cap_amt + loan_amt
    headers = ["General Ledger Account", "Section", "Debit (R)", "Credit (R)"]
    rows = [
        [_cell("r0_c0", cap_Label), _cell("r0_c1", "Equity"), _cell("r0_c2", "0,00"), _cell("r0_c3", "", True)],
        [_cell("r1_c0", "Long-Term Mortgage / Loan"), _cell("r1_c1", "Liabilities"), _cell("r1_c2", "0,00"), _cell("r1_c3", _fmt_sa(loan_amt))],
        [_cell("r2_c0", "Equipment at Cost"), _cell("r2_c1", "Assets"), _cell("r2_c2", _fmt_sa(equip_amt)), _cell("r2_c3", "0,00")],
        [_cell("r3_c0", "Bank (Favourable)"), _cell("r3_c1", "Assets"), _cell("r3_c2", "", True), _cell("r3_c3", "0,00")],
        [_cell("r4_c0", "Trial Balance Totals (A = OE + L)"), _cell("r4_c1", "Control Total"), _cell("r4_c2", "", True), _cell("r4_c3", _fmt_sa(tot_tb))],
    ]
    cmap = {"r0_c3": _canon_num(cap_amt), "r3_c2": _canon_num(bank_bal), "r4_c2": _canon_num(tot_tb)}
    cmarks = {"r0_c3": 1, "r3_c2": 2, "r4_c2": 1}
    chints = {
        "r0_c3": f"Equity ({cap_Label}) carries a Credit balance: R{_fmt_sa(cap_amt)}.",
        "r3_c2": f"Remaining cash in Bank = Total Funds (R{_fmt_sa(cap_amt)} + R{_fmt_sa(loan_amt)}) minus Equipment paid (R{_fmt_sa(equip_amt)}).",
        "r4_c2": "Total Debits must equal Total Credits in the Trial Balance.",
    }
    brief = (
        f"In **{biz}**, {cap_Label} contributed is **R{_fmt_sa(cap_amt)}**, a long-term loan of **R{_fmt_sa(loan_amt)}** was received, "
        f"and **R{_fmt_sa(equip_amt)}** cash was paid for Equipment, leaving the remaining cash in Bank."
    )
    workings = [
        f"**{cap_Label} Credit (r0_c3):** **R{_fmt_sa(cap_amt)}** ✓ `[1A]`",
        f"**Bank Debit (r3_c2):** R{_fmt_sa(cap_amt)} + R{_fmt_sa(loan_amt)} − R{_fmt_sa(equip_amt)} = **R{_fmt_sa(bank_bal)}** ✓✓ `[1M + 1A]`",
        f"**Total Debits (r4_c2):** R{_fmt_sa(equip_amt)} + R{_fmt_sa(bank_bal)} = **R{_fmt_sa(tot_tb)}** ☑ `[1CA]`",
    ]
    md_rows = [
        [cap_Label, "Equity", "0,00", f"**{_fmt_sa(cap_amt)}** ✓"],
        ["Long-Term Loan", "Liabilities", "0,00", _fmt_sa(loan_amt)],
        ["Equipment at Cost", "Assets", _fmt_sa(equip_amt), "0,00"],
        ["Bank (Favourable)", "Assets", f"**{_fmt_sa(bank_bal)}** ✓✓", "0,00"],
        ["Trial Balance Totals", "A = OE + L", f"**{_fmt_sa(tot_tb)}** ☑", _fmt_sa(tot_tb)],
    ]
    return {"title": f"Trial Balance & Accounting Equation Schedule of {biz}", "headers": headers, "rows": rows, "cmap": cmap, "cmarks": cmarks, "chints": chints, "brief": brief, "workings": workings, "md_rows": md_rows}


def _normalize_hints(raw_hints: Any, chints: Dict[str, str]) -> Dict[str, str]:
    vals = list(chints.values())
    if isinstance(raw_hints, dict):
        t1 = str(raw_hints.get("tier_1") or raw_hints.get("tier1") or (vals[0] if vals else "Identify the source entry."))
        t2 = str(raw_hints.get("tier_2") or raw_hints.get("tier2") or (vals[1] if len(vals) > 1 else t1))
        t3 = str(raw_hints.get("tier_3") or raw_hints.get("tier3") or (vals[-1] if vals else t2))
        return {"tier_1": t1, "tier_2": t2, "tier_3": t3}
    if isinstance(raw_hints, list) and len(raw_hints) >= 2:
        return {
            "tier_1": str(raw_hints[0]),
            "tier_2": str(raw_hints[1]),
            "tier_3": str(raw_hints[2]) if len(raw_hints) >= 3 else (vals[-1] if vals else str(raw_hints[-1])),
        }
    return {
        "tier_1": vals[0] if vals else "Classify each line item using DEAD CLIC double-entry rules.",
        "tier_2": vals[1] if len(vals) > 1 else "Apply the percentage or balancing formula step by step.",
        "tier_3": " ".join(vals),
    }


def enrich_accounting_question_with_ledger(
    raw_q: Dict[str, Any],
    *,
    grade: int,
    topic_family: str,
    seed: Optional[int] = None,
    stage: Optional[str] = None,
) -> Dict[str, Any]:
    """Convert an FET Accounting archetype dict into an interactive 2D Ledger stationery question."""
    if not isinstance(raw_q, dict):
        return raw_q
    eff_stage = str(stage or raw_q.get("stage") or "").strip().lower() or None
    if (
        raw_q.get("modality") == "ledger"
        and isinstance(raw_q.get("correct_map"), dict)
        and raw_q.get("correct_map")
        and (eff_stage or "scaffold") == raw_q.get("_ledger_stage", "scaffold")
    ):
        return raw_q

    q = dict(raw_q)
    sub = str(q.get("subskill") or q.get("subskill_id") or q.get("archetype") or "01_accounting")
    if seed is not None:
        eff_seed = int(seed)
    elif q.get("seed") is not None:
        eff_seed = int(q["seed"])
    else:
        eff_seed = random.randint(1000, 999999)
    salt = int(hashlib.md5(f"acct_ledger:{grade}:{topic_family}:{sub}:{eff_seed}:{eff_stage or 'default'}".encode("utf-8")).hexdigest()[:8], 16)
    rng = random.Random(salt)

    kind = _select_template_kind(grade, topic_family, sub)
    spec = _build_stationery_spec(rng, grade, kind, stage=eff_stage)

    orig_prompt = str(q.get("prompt") or q.get("question_text") or q.get("question") or "").strip()
    if grade <= 10:
        orig_prompt = _LTD_CLEAN_RE.sub(" Traders", orig_prompt)
    cleaned_stem = _MCQ_STEM_PREFIX_RE.sub("Accounting focus —", orig_prompt).strip()
    if cleaned_stem.endswith("?") and "Accounting focus —" in cleaned_stem:
        cleaned_stem = cleaned_stem[:-1] + "."

    full_prompt = (
        f"{cleaned_stem}\n\n"
        f"**Accounting Stationery Task:** {spec['brief']} "
        f"Complete all blank cells in the **{spec['title']}** below."
    ).strip()

    orig_rule = str(q.get("worked_solution") or q.get("explanation") or q.get("correct_answer") or "").strip()
    if grade <= 10:
        orig_rule = _LTD_CLEAN_RE.sub(" Traders", orig_rule)
    rule_summary = orig_rule.splitlines()[0] if orig_rule else "Apply South African double-entry and accrual principles."

    total_marks = int(sum(spec["cmarks"].values()))
    hdr_md = "| " + " | ".join(spec["headers"]) + " |"
    sep_md = "|" + "|".join(["---"] * len(spec["headers"])) + "|"
    body_md = "\n".join("| " + " | ".join(r) + " |" for r in spec["md_rows"])
    workings_md = "\n".join(f"- {w}" for w in spec["workings"])

    memo_4_layer = (
        f"**Official Marking Memorandum & Completed Table** [{total_marks} marks]\n\n"
        f"**Accounting Principle & Double-Entry Rule:**\n{rule_summary}\n"
        f"{orig_rule}\n\n"
        f"**Step-by-Step Working & Formulas:**\n{workings_md}\n\n"
        f"**Completed Accounting Stationery ({spec['title']}):**\n"
        f"{hdr_md}\n{sep_md}\n{body_md}\n\n"
        f"**Mark Allocation Summary:** Total = **{total_marks} marks** (`✓` Accuracy `[A]`, `✓✓` Method + Accuracy `[M][A]`, `☑` Method with Consequential Accuracy `[CA]`)."
    )

    for mcq_key in ("options", "options_latex", "correct_index", "answer_index"):
        q.pop(mcq_key, None)

    journal_obj = {
        "title": spec["title"],
        "headers": spec["headers"],
        "rows": spec["rows"],
        "correct_map": spec["cmap"],
        "cell_marks": spec["cmarks"],
        "cell_hints": spec["chints"],
    }

    q["grade"] = str(grade)
    q["subject"] = "Accounting"
    q["modality"] = "ledger"
    q["_ledger_stage"] = eff_stage or "scaffold"
    q["question_type"] = "journal"
    q["solution_type"] = "ledger"
    q["prompt"] = full_prompt
    q["question_text"] = full_prompt
    q["question"] = full_prompt
    q["marks"] = total_marks
    q["journal"] = journal_obj
    q["headers"] = spec["headers"]
    q["rows"] = spec["rows"]
    q["correct_map"] = spec["cmap"]
    q["cell_marks"] = spec["cmarks"]
    q["cell_hints"] = spec["chints"]
    q["correct_answer"] = f"Completed {spec['title']} ({total_marks} marks)"
    q["expected_answer"] = q["correct_answer"]
    q["sample_answer"] = q["correct_answer"]
    q["worked_solution"] = memo_4_layer
    q["explanation"] = memo_4_layer
    q["hints"] = _normalize_hints(q.get("hints"), spec["chints"])
    q["marking_schema"] = [
        {"criterion": f"Cell {cid}: {spec['chints'].get(cid, 'Accurate accounting entry')}", "marks": int(cm)}
        for cid, cm in spec["cmarks"].items()
    ]
    q["canonical_solution"] = {
        "steps": [
            {"step": idx + 1, "justification": w.replace("**", ""), "to_latex": w.replace("**", "")[:120]}
            for idx, w in enumerate(spec["workings"])
        ]
    }
    q["diagram_spec"] = build_accounting_stimulus_svg_for_spec(eff_seed, grade, kind, spec)
    return q


def wrap_accounting_module_exports(mod_globals: Dict[str, Any], *, grade: int, topic_family: str) -> None:
    """Wrap public generation entrypoints in an FET Accounting generator module to emit 2D ledgers."""
    target_fn_names = [
        name for name, obj in list(mod_globals.items())
        if callable(obj)
        and (
            name in ("generate", "generate_questions", "generate_variant", "generate_single_archetype", "generate_batch")
            or (name.startswith("generate_") and name.endswith("_questions"))
        )
    ]

    for fn_name in target_fn_names:
        orig_fn = mod_globals[fn_name]
        if getattr(orig_fn, "_ledger_enriched", False):
            continue

        def _make_wrapper(_fn: Any):
            orig_sig = inspect.signature(_fn)
            has_var_kw = any(p.kind == inspect.Parameter.VAR_KEYWORD for p in orig_sig.parameters.values())
            accepts_stage = "stage" in orig_sig.parameters or has_var_kw

            @functools.wraps(_fn)
            def _wrapped(*args: Any, **kwargs: Any) -> Any:
                seed_kw = kwargs.get("seed")
                stage_kw = kwargs.get("stage")
                call_kwargs = dict(kwargs)
                if not accepts_stage:
                    call_kwargs.pop("stage", None)
                res = _fn(*args, **call_kwargs)
                if isinstance(res, list):
                    return [
                        enrich_accounting_question_with_ledger(
                            item, grade=grade, topic_family=topic_family,
                            seed=(int(seed_kw) + idx) if isinstance(seed_kw, int) else None,
                            stage=stage_kw,
                        )
                        if isinstance(item, dict) else item
                        for idx, item in enumerate(res)
                    ]
                if isinstance(res, dict):
                    return enrich_accounting_question_with_ledger(
                        res, grade=grade, topic_family=topic_family,
                        seed=int(seed_kw) if isinstance(seed_kw, int) else None,
                        stage=stage_kw,
                    )
                return res

            if not accepts_stage:
                new_params = list(orig_sig.parameters.values()) + [
                    inspect.Parameter("stage", inspect.Parameter.KEYWORD_ONLY, default=None)
                ]
                _wrapped.__signature__ = orig_sig.replace(parameters=new_params)
            _wrapped._ledger_enriched = True
            _wrapped._wrapped_func = getattr(_fn, "_wrapped_func", _fn)
            return _wrapped

        mod_globals[fn_name] = _make_wrapper(orig_fn)

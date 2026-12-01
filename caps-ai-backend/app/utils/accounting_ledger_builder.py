"""Deterministic 2D South African Accounting Stationery Builder (Grades 10-12).

Grounded in `curriculum_docs_auto/` and `curriculum_source_files/` FET Accounting stationery:
  - Grade 10: Sole Trader journals (CRJ, CPJ, DJ, DAJ, CJ, CAJ, Salaries & Wages),
    SARS VAT Statutory & Supply Schedules, GAAP & Internal Control Schedules,
    General/Subsidiary Ledgers, Trial Balance, Accounting Equation, Year-End Adjustments,
    Sole Trader Financial Statements, Financial Indicators, Cash Budgets & Costing.
  - Grade 11: Partnerships, Bank & Creditors Reconciliations, Control Accounts,
    Debtors Age Analysis, Fixed Assets & Asset Disposal, Manufacturing, Inventory
    Systems, Non-Profit Clubs & Cash Budgets.
  - Grade 12: Companies (Share Capital, Retained Income, Tax & Dividends), Cash Flow
    Statements, Company Indicators, FIFO/Weighted-Average Inventory Valuation,
    Production Cost, Reconciliations & Cash Budget Variance Schedules.

100% deterministic (`random.Random`), single-entity coherent, zero `(r0_c2)` leaks, zero LLM calls.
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


def _tokens(text: str) -> set[str]:
    return {t for t in re.split(r"[^a-z0-9]+", str(text or "").lower()) if t}


def _humanize_subskill_focus(sub: str) -> str:
    cleaned = re.sub(r"^\d+[_-]+", "", str(sub or "").strip())
    if not cleaned:
        return "Accounting Application"
    acronyms = {"vat", "gaap", "crj", "cpj", "dj", "daj", "cj", "caj", "pcj", "uif", "paye", "sars", "fifo", "eft", "afs"}
    words = []
    for idx, w in enumerate(re.split(r"[_\s-]+", cleaned)):
        if not w:
            continue
        low = w.lower()
        if low in acronyms:
            words.append(low.upper())
        elif idx > 0 and low in {"and", "of", "in", "to", "for", "on", "vs", "from", "with"}:
            words.append("vs." if low == "vs" else low)
        else:
            words.append(low.capitalize())
    return " ".join(words[:8])


def _select_template_kind(grade: int, topic_family: str, subskill: str) -> str:
    """Route `(grade, topic_family, subskill)` using strict token boundaries (zero substring collisions)."""
    tf = topic_family.lower()
    sub = subskill.lower()
    tf_toks = _tokens(tf)
    sub_toks = _tokens(sub)
    all_toks = tf_toks | sub_toks

    # 1. Specialized FET Accounting edge-case subskills
    if "imprest" in sub_toks or ("petty" in sub_toks and "cash" in sub_toks):
        return "petty_cash_imprest"
    if ("bad" in sub_toks and ("debt" in sub_toks or "debts" in sub_toks)) or (
        "provision" in sub_toks and ({"debt", "debts", "doubtful"} & all_toks)
    ):
        return "bad_debts_provision"
    if "appropriation" in sub_toks or ("interest" in sub_toks and "capital" in sub_toks and grade == 11):
        return "partnership_appropriation"
    if ("buy" in sub_toks and "back" in sub_toks) or "buyback" in sub_toks or "repurchase" in sub_toks:
        return "share_buy_back"
    if "weighted" in sub_toks and "average" in sub_toks:
        return "weighted_average_stock"

    # 2. VAT Topic Routing (before any generic keyword checks!)
    if "vat" in tf_toks or "vat" in sub_toks:
        vat_statutory_tokens = {
            "registration", "threshold", "thresholds", "compulsory", "voluntary",
            "unregistered", "evasion", "avoidance", "zero", "exempt", "categories",
            "invoice", "abridged", "vendor", "indirect", "prohibited", "deadlines", "vat201",
        }
        if sub_toks & vat_statutory_tokens and not ({"crj", "cpj", "calculate", "journal"} & sub_toks):
            return "vat_statutory"
        if {"input", "payment", "payments", "cpj", "purchases"} & sub_toks:
            return "cpj_vat"
        return "crj_vat"

    # 3. GAAP, Ethics, Internal Control & Indigenous Bookkeeping
    if tf_toks & {"gaap", "ethics", "indigenous"} or ("internal" in tf_toks and "control" in tf_toks):
        if not ({"crj", "cpj", "recon", "reconciliation", "ledger"} & sub_toks):
            return "gaap_control"

    # 4. Topic-Family & Token-Boundary Routing
    if tf_toks & {"salaries", "wages"} or sub_toks & {"uif", "paye", "salaries", "wages"}:
        return "salaries_wages"
    if ("cash" in tf_toks and "flow" in tf_toks) or ("cash" in sub_toks and "flow" in sub_toks and grade == 12):
        return "cash_flow"
    if "creditor" in tf_toks or "creditors" in tf_toks:
        if {"recon", "reconciliation", "reconciliations"} & all_toks:
            return "creditors_recon"
    if {"recon", "reconciliation", "reconciliations"} & all_toks or ("bank" in sub_toks and "statement" in sub_toks):
        return "bank_recon"
    if ("age" in all_toks and "analysis" in all_toks) or "aging" in sub_toks:
        return "age_analysis"
    if all_toks & {"disposal", "depreciation", "tangible"} or ("fixed" in all_toks and ("asset" in all_toks or "assets" in all_toks)):
        return "fixed_assets"
    if ("cost" in tf_toks and "accounting" in tf_toks) or ("production" in tf_toks and "cost" in tf_toks) or (
        sub_toks & {"manufacturing", "prime", "factory", "overhead", "overheads"}
    ):
        return "cost_manufacturing"
    if tf_toks & {"inventory", "inventories"} or ("cost" in tf_toks and "sales" in tf_toks) or sub_toks & {"fifo", "periodic", "perpetual"}:
        return "inventory"
    if all_toks & {"variance", "budget", "budgeting", "clubs"}:
        return "budget_variance"
    if tf_toks & {"analysis", "indicator", "indicators"} or sub_toks & {"ratio", "ratios", "liquidity", "solvency", "gearing"}:
        return "indicators"
    if tf_toks & {"statement", "statements", "partnership", "partnerships", "companies"} or ("final" in tf_toks and ("account" in tf_toks or "accounts" in tf_toks)):
        if sub_toks & {"ledger", "posting"}:
            return "general_ledger"
        return "financial_statements"
    if "control" in tf_toks and ("account" in tf_toks or "accounts" in tf_toks):
        return "general_ledger"

    # 5. Subskill-level dispatch inside broad topics (e.g. sole_trader, concepts, equation)
    if sub_toks & {"crj", "receipt", "receipts"}:
        return "crj_vat"
    if sub_toks & {"cpj", "payment", "payments"}:
        return "cpj_vat"
    if "debtors" in sub_toks and ("journal" in sub_toks or "allowances" in sub_toks):
        return "dj_sales"
    if "creditors" in sub_toks and ("journal" in sub_toks or "allowances" in sub_toks):
        return "cj_purchases"
    if sub_toks & {"ledger", "balancing", "posting"}:
        return "general_ledger"
    return "equation_trial_balance"


def _build_stationery_spec(
    rng: random.Random,
    grade: int,
    kind: str,
    stage: Optional[str] = None,
    subskill: str = "",
) -> Dict[str, Any]:
    biz, meta_owner = _entity_for_grade(rng, grade)

    # Progressive Multi-Transaction Scaling: Tier 2 (Practice 6 rows) & Tier 3 (Exam 11-12 rows)
    if kind in ("crj_vat", "cpj_vat", "dj_sales", "cj_purchases", "equation_trial_balance") and str(stage or "").lower() in ("practice", "assessment", "exam"):
        scaled = build_scaled_multi_tx_stationery(rng, grade, biz, meta_owner, stage, kind=kind)
        if scaled is not None:
            return scaled

    # Specialized Edge-Case Templates
    edge_spec = build_specialized_edge_case_spec(rng, grade, kind, biz, meta_owner)
    if edge_spec is not None:
        return edge_spec

    if kind == "vat_statutory":
        std_sales_excl = rng.choice([12000, 16000, 20000, 24000])
        zero_bread_milk = rng.choice([3500, 4800, 6200])
        std_vat = round(std_sales_excl * 0.15, 2)
        zero_vat = 0
        tot_vat_out = std_vat
        headers = ["SARS VAT Statutory Item / Supply", "Statutory Rule / Basis", "Required Figure"]
        rows = [
            [_cell("r0_c0", "Minimum Voluntary VAT Registration Turnover (R)"), _cell("r0_c1", "12-month taxable supplies minimum"), _cell("r0_c2", "", True)],
            [_cell("r1_c0", "Compulsory VAT Registration Turnover (R)"), _cell("r1_c1", "Mandatory 12-month SARS threshold"), _cell("r1_c2", _fmt_sa(1000000, 0))],
            [_cell("r2_c0", f"Output VAT on Standard-Rated Goods (R{_fmt_sa(std_sales_excl)} excl.)"), _cell("r2_c1", "15% standard South African VAT rate"), _cell("r2_c2", "", True)],
            [_cell("r3_c0", f"Output VAT on Brown Bread & Fresh Milk (R{_fmt_sa(zero_bread_milk)})"), _cell("r3_c1", "Zero-rated basic foodstuffs (0%)"), _cell("r3_c2", "", True)],
        ]
        cmap = {"r0_c2": "50000", "r2_c2": _canon_num(std_vat), "r3_c2": _canon_num(zero_vat)}
        cmarks = {"r0_c2": 1, "r2_c2": 2, "r3_c2": 1}
        chints = {
            "r0_c2": "SARS permits voluntary VAT registration once 12-month taxable supplies exceed R50 000.",
            "r2_c2": f"Multiply standard-rated exclusive sales (R{_fmt_sa(std_sales_excl)}) by 15%.",
            "r3_c2": "Basic foodstuffs (brown bread, fresh milk, maize meal) are zero-rated at 0% VAT.",
        }
        cell_workings = {
            "r0_c2": "Statutory SARS voluntary threshold = R50 000",
            "r2_c2": f"R{_fmt_sa(std_sales_excl)} × 15% = R{_fmt_sa(std_vat)}",
            "r3_c2": f"R{_fmt_sa(zero_bread_milk)} × 0% (Zero-Rated) = R0,00",
        }
        source_lines = [
            ("Compulsory SARS Registration Threshold", "R1 000 000 (12 months)"),
            ("Standard-Rated Merchandise Sales (Excl. VAT)", f"R{_fmt_sa(std_sales_excl)}"),
            ("Basic Foodstuffs (Brown Bread & Milk)", f"R{_fmt_sa(zero_bread_milk)}"),
            ("Standard South African VAT Rate", "15%"),
        ]
        brief = (
            f"**{biz}** (owned by {meta_owner}) is reviewing its SARS Value-Added Tax obligations. "
            f"During the period, the store sold standard-rated merchandise of **R{_fmt_sa(std_sales_excl)}** (exclusive of 15% VAT) "
            f"and zero-rated basic foodstuffs (brown bread and fresh milk) of **R{_fmt_sa(zero_bread_milk)}**."
        )
        workings = [
            "**Voluntary VAT Registration Threshold:** Minimum 12-month taxable turnover = **R50 000** ✓ [A]",
            f"**Output VAT on Standard-Rated Sales:** R{_fmt_sa(std_sales_excl)} × 15% = **R{_fmt_sa(std_vat)}** ✓✓ [M] [A]",
            f"**Output VAT on Zero-Rated Foodstuffs:** R{_fmt_sa(zero_bread_milk)} × 0% = **R{_fmt_sa(tot_vat_out - std_vat)}** ✓ [A]",
        ]
        md_rows = [
            ["Voluntary Registration Minimum (R)", "12-month taxable supplies", "**50 000** ✓"],
            ["Compulsory Registration Threshold (R)", "Mandatory 12-month threshold", "1 000 000"],
            ["Output VAT — Standard-Rated Goods", f"15% of R{_fmt_sa(std_sales_excl)}", f"**{_fmt_sa(std_vat)}** ✓✓"],
            ["Output VAT — Zero-Rated Foodstuffs", f"0% of R{_fmt_sa(zero_bread_milk)}", "**0,00** ✓"],
        ]
        return {
            "title": f"SARS VAT Statutory & Supply Classification Schedule of {biz}",
            "principle": "In South Africa, compulsory VAT registration applies above R1 000 000 in 12-month taxable supplies and voluntary registration above R50 000; standard-rated supplies carry 15% VAT while basic foodstuffs are zero-rated (0%).",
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

    if kind == "gaap_control":
        crr_tot = rng.choice([14500, 18200, 22400])
        cash_banked = crr_tot - rng.choice([350, 480, 620])
        shortage = crr_tot - cash_banked
        owner_fuel = rng.choice([900, 1200, 1500])
        headers = ["Internal Control & GAAP Item", "Principle / Audit Evidence", "Verified Amount (R)"]
        rows = [
            [_cell("r0_c0", "Cash per Cash Register Roll (CRR)"), _cell("r0_c1", "Independent till-roll total"), _cell("r0_c2", _fmt_sa(crr_tot))],
            [_cell("r1_c0", "Actual Cash Counted & Banked"), _cell("r1_c1", "Verified deposit slip"), _cell("r1_c2", _fmt_sa(cash_banked))],
            [_cell("r2_c0", "Cash Shortage to Investigate"), _cell("r2_c1", "Division of duties / Cash control"), _cell("r2_c2", "", True)],
            [_cell("r3_c0", "Owner Personal Fuel Charged to Drawings"), _cell("r3_c1", "Business Entity GAAP Principle"), _cell("r3_c2", "", True)],
            [_cell("r4_c0", "Total Recoverable / Drawings Adjustment"), _cell("r4_c1", "Cash shortage + Owner drawings"), _cell("r4_c2", "", True)],
        ]
        cmap = {"r2_c2": _canon_num(shortage), "r3_c2": _canon_num(owner_fuel), "r4_c2": _canon_num(shortage + owner_fuel)}
        cmarks = {"r2_c2": 2, "r3_c2": 1, "r4_c2": 1}
        chints = {
            "r2_c2": f"Cash shortage = Cash Register Roll (R{_fmt_sa(crr_tot)}) minus Actual Cash Banked (R{_fmt_sa(cash_banked)}).",
            "r3_c2": f"Under the Business Entity principle, record the owner's personal fuel (R{_fmt_sa(owner_fuel)}) as Drawings, not a business expense.",
            "r4_c2": "Add the Cash Shortage and Owner Drawings adjustment.",
        }
        cell_workings = {
            "r2_c2": f"R{_fmt_sa(crr_tot)} − R{_fmt_sa(cash_banked)} = R{_fmt_sa(shortage)}",
            "r3_c2": f"Business Entity reclassification to Drawings = R{_fmt_sa(owner_fuel)}",
            "r4_c2": f"R{_fmt_sa(shortage)} + R{_fmt_sa(owner_fuel)} = R{_fmt_sa(shortage + owner_fuel)}",
        }
        source_lines = [
            ("Cash Register Roll (CRR) Daily Total", f"R{_fmt_sa(crr_tot)}"),
            ("Verified Bank Deposit Slip Total", f"R{_fmt_sa(cash_banked)}"),
            (f"Owner ({meta_owner}) Personal Fuel Voucher", f"R{_fmt_sa(owner_fuel)}"),
        ]
        brief = (
            f"Internal audit check at **{biz}**: daily Cash Register Roll total was **R{_fmt_sa(crr_tot)}**, "
            f"whereas actual cash banked per the deposit slip was **R{_fmt_sa(cash_banked)}**. In addition, personal fuel of **R{_fmt_sa(owner_fuel)}** "
            f"for {meta_owner} had been paid from business funds."
        )
        workings = [
            f"**Cash Shortage Identified:** R{_fmt_sa(crr_tot)} − R{_fmt_sa(cash_banked)} = **R{_fmt_sa(shortage)}** ✓✓ [M] [A]",
            f"**Business Entity Drawings Reclassification:** Owner personal fuel = **R{_fmt_sa(owner_fuel)}** ✓ [A]",
            f"**Total Audit Adjustment:** R{_fmt_sa(shortage)} + R{_fmt_sa(owner_fuel)} = **R{_fmt_sa(shortage + owner_fuel)}** ☑ [CA]",
        ]
        md_rows = [
            ["Cash per CRR", "Independent till-roll", _fmt_sa(crr_tot)],
            ["Actual Cash Banked", "Verified deposit slip", _fmt_sa(cash_banked)],
            ["Cash Shortage", "Internal cash control", f"**{_fmt_sa(shortage)}** ✓✓"],
            ["Owner Drawings Reclassification", "Business Entity rule", f"**{_fmt_sa(owner_fuel)}** ✓"],
            ["Total Audit Adjustment", "Combined adjustment", f"**{_fmt_sa(shortage + owner_fuel)}** ☑"],
        ]
        return {
            "title": f"GAAP & Internal Control Verification Schedule of {biz}",
            "principle": "Internal cash control requires reconciling independent Cash Register Rolls against bank deposit slips daily, while the GAAP Business Entity principle separates personal owner expenditure (Drawings) from business operating expenses.",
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
            "r0_c4": f"Strip 15% VAT from cash banked: R{_fmt_sa(bank_incl)} × 100 ÷ 115.",
            "r0_c5": f"Apply {markup_pct}% mark-up on cost to VAT-exclusive Sales: Sales × 100 ÷ {100 + markup_pct}.",
            "r0_c6": "Output VAT = Bank inclusive minus VAT-exclusive Sales (or × 15 ÷ 115).",
        }
        cell_workings = {
            "r0_c3": f"Gross cash banked (incl. 15% VAT) = R{_fmt_sa(bank_incl)}",
            "r0_c4": f"R{_fmt_sa(bank_incl)} × 100 ÷ 115 = R{_fmt_sa(sales_excl)}",
            "r0_c5": f"R{_fmt_sa(sales_excl)} × 100 ÷ {100 + markup_pct} = R{_fmt_sa(cos_amt)}",
            "r0_c6": f"R{_fmt_sa(bank_incl)} − R{_fmt_sa(sales_excl)} = R{_fmt_sa(vat_amt)}",
        }
        source_lines = [
            (f"Cash Register Roll ({doc}, Day {day})", f"R{_fmt_sa(bank_incl)} (incl. VAT)"),
            ("Standard VAT Rate", "15%"),
            ("Profit Mark-Up on Cost Policy", f"{markup_pct}%"),
        ]
        brief = (
            f"On day {day} (Document {doc}), **{biz}** recorded cash merchandise sales of **R{_fmt_sa(bank_incl)}** "
            f"(inclusive of **15% VAT**). The business maintains a constant profit mark-up of **{markup_pct}% on cost**."
        )
        workings = [
            f"**Bank:** Direct cash banked inclusive of VAT = **R{_fmt_sa(bank_incl)}** ✓ [A]",
            f"**Sales (Excl. VAT):** R{_fmt_sa(bank_incl)} × 100 ÷ 115 = **R{_fmt_sa(sales_excl)}** ✓✓ [M] [A]",
            f"**Cost of Sales:** R{_fmt_sa(sales_excl)} × 100 ÷ {100 + markup_pct} = **R{_fmt_sa(cos_amt)}** ☑ [CA]",
            f"**Output VAT:** R{_fmt_sa(bank_incl)} − R{_fmt_sa(sales_excl)} = **R{_fmt_sa(vat_amt)}** ☑ [CA]",
        ]
        md_rows = [[doc, str(day), "Cash Sales", f"**{_fmt_sa(bank_incl)}** ✓", f"**{_fmt_sa(sales_excl)}** ✓✓", f"**{_fmt_sa(cos_amt)}** ☑", f"**{_fmt_sa(vat_amt)}** ☑"]]
        return {
            "title": f"Cash Receipts Journal of {biz} (15% VAT)",
            "principle": "Bank records the full cash received (115%), Sales records the VAT-exclusive revenue (100/115), Output VAT records the 15% tax collected for SARS, and Cost of Sales is derived from VAT-exclusive Sales.",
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
            "r0_c4": f"Trading Stock is recorded exclusive of VAT: R{_fmt_sa(bank_incl)} × 100 ÷ 115.",
            "r0_c5": f"Claimable Input VAT = R{_fmt_sa(bank_incl)} × 15 ÷ 115.",
        }
        cell_workings = {
            "r0_c3": f"Total EFT outflow (incl. 15% VAT) = R{_fmt_sa(bank_incl)}",
            "r0_c4": f"R{_fmt_sa(bank_incl)} × 100 ÷ 115 = R{_fmt_sa(stock_excl)}",
            "r0_c5": f"R{_fmt_sa(bank_incl)} − R{_fmt_sa(stock_excl)} = R{_fmt_sa(vat_amt)}",
        }
        source_lines = [
            (f"Supplier Tax Invoice & {doc} (Day {day})", "Makro Wholesalers"),
            ("Total EFT Paid (Inclusive of 15% VAT)", f"R{_fmt_sa(bank_incl)}"),
            ("Standard Input VAT Rate", "15%"),
        ]
        brief = (
            f"On day {day} ({doc}), **{biz}** paid Makro Wholesalers **R{_fmt_sa(bank_incl)}** (inclusive of **15% VAT**) "
            f"by EFT for trading inventory purchased."
        )
        workings = [
            f"**Bank:** Total EFT payment inclusive of VAT = **R{_fmt_sa(bank_incl)}** ✓ [A]",
            f"**Trading Stock (Excl. VAT):** R{_fmt_sa(bank_incl)} × 100 ÷ 115 = **R{_fmt_sa(stock_excl)}** ✓✓ [M] [A]",
            f"**Input VAT:** R{_fmt_sa(bank_incl)} − R{_fmt_sa(stock_excl)} = **R{_fmt_sa(vat_amt)}** ☑ [CA]",
        ]
        md_rows = [[doc, str(day), "Makro Wholesalers", f"**{_fmt_sa(bank_incl)}** ✓", f"**{_fmt_sa(stock_excl)}** ✓✓", f"**{_fmt_sa(vat_amt)}** ☑"]]
        return {
            "title": f"Cash Payments Journal of {biz} (15% VAT)",
            "principle": "In the Cash Payments Journal, Bank is credited with the VAT-inclusive EFT total, Trading Stock is debited at its VAT-exclusive cost (100/115), and Input VAT records the 15% claimable from SARS.",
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

    if kind == "dj_sales":
        markup = rng.choice([25, 50, 60, 100])
        cost1 = rng.choice([4000, 6000, 8000, 10000])
        sales1 = round(cost1 * (100 + markup) / 100.0, 2)
        sales2 = rng.choice([5000, 7500, 9000])
        cos2 = round(sales2 * 100.0 / (100 + markup), 2)
        tot_sales = round(sales1 + sales2, 2)
        headers = ["Inv No", "Day", "Debtor", "Sales (R)", "Cost of Sales (R)"]
        rows = [
            [_cell("r0_c0", "INV41"), _cell("r0_c1", "08"), _cell("r0_c2", "P. Nkosi"), _cell("r0_c3", "", True), _cell("r0_c4", "", True)],
            [_cell("r1_c0", "INV42"), _cell("r1_c1", "19"), _cell("r1_c2", "M. Willemse"), _cell("r1_c3", _fmt_sa(sales2)), _cell("r1_c4", _fmt_sa(cos2))],
            [_cell("r2_c0", ""), _cell("r2_c1", "30"), _cell("r2_c2", "Journal Total"), _cell("r2_c3", "", True), _cell("r2_c4", _fmt_sa(cost1 + cos2))],
        ]
        cmap = {"r0_c3": _canon_num(sales1), "r0_c4": _canon_num(cost1), "r2_c3": _canon_num(tot_sales)}
        cmarks = {"r0_c3": 1, "r0_c4": 2, "r2_c3": 1}
        chints = {
            "r0_c3": f"Enter the credit invoice selling price issued to P. Nkosi: R{_fmt_sa(sales1)}.",
            "r0_c4": f"Calculate Cost of Sales using {markup}% mark-up: R{_fmt_sa(sales1)} × 100 ÷ {100 + markup}.",
            "r2_c3": "Sum the Sales column (INV41 + INV42).",
        }
        cell_workings = {
            "r0_c3": f"Duplicate credit invoice INV41 selling price = R{_fmt_sa(sales1)}",
            "r0_c4": f"R{_fmt_sa(sales1)} × 100 ÷ {100 + markup} = R{_fmt_sa(cost1)}",
            "r2_c3": f"R{_fmt_sa(sales1)} + R{_fmt_sa(sales2)} = R{_fmt_sa(tot_sales)}",
        }
        source_lines = [
            ("Duplicate Invoice INV41 (Day 08 — P. Nkosi)", f"R{_fmt_sa(sales1)}"),
            ("Duplicate Invoice INV42 (Day 19 — M. Willemse)", f"R{_fmt_sa(sales2)}"),
            ("Profit Mark-Up on Cost Policy", f"{markup}%"),
        ]
        brief = (
            f"On day 08 (INV41), **{biz}** sold merchandise on credit to P. Nkosi for **R{_fmt_sa(sales1)}** "
            f"(profit mark-up **{markup}% on cost**). INV42 on day 19 amounted to **R{_fmt_sa(sales2)}**."
        )
        workings = [
            f"**INV41 Sales:** Credit invoice selling price = **R{_fmt_sa(sales1)}** ✓ [A]",
            f"**INV41 Cost of Sales:** R{_fmt_sa(sales1)} × 100 ÷ {100 + markup} = **R{_fmt_sa(cost1)}** ✓✓ [M] [A]",
            f"**Total Credit Sales:** R{_fmt_sa(sales1)} + R{_fmt_sa(sales2)} = **R{_fmt_sa(tot_sales)}** ☑ [CA]",
        ]
        md_rows = [
            ["INV41", "08", "P. Nkosi", f"**{_fmt_sa(sales1)}** ✓", f"**{_fmt_sa(cost1)}** ✓✓"],
            ["INV42", "19", "M. Willemse", _fmt_sa(sales2), _fmt_sa(cos2)],
            ["", "30", "Journal Total", f"**{_fmt_sa(tot_sales)}** ☑", _fmt_sa(cost1 + cos2)],
        ]
        return {
            "title": f"Debtors Journal of {biz}",
            "principle": "Credit merchandise sales are recorded in the Debtors Journal from duplicate credit invoices at selling price, alongside the simultaneous Cost of Sales transfer from Trading Stock.",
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
        cell_workings = {
            "r0_c4": f"R{_fmt_sa(list_price)} × {100 - disc_pct}% = R{_fmt_sa(net_stock)}",
            "r0_c5": f"Equipment cost per invoice = R{_fmt_sa(equip)}",
            "r0_c3": f"R{_fmt_sa(net_stock)} + R{_fmt_sa(equip)} = R{_fmt_sa(cred_tot)}",
        }
        source_lines = [
            ("Trading Stock Catalogue Price", f"R{_fmt_sa(list_price)}"),
            ("Trade Discount Allowed on Stock", f"{disc_pct}%"),
            ("Display Equipment Purchased (Net)", f"R{_fmt_sa(equip)}"),
        ]
        brief = (
            f"On day 12 (Invoice CJ14), **{biz}** bought trading stock with a catalogue price of **R{_fmt_sa(list_price)}** "
            f"less **{disc_pct}% trade discount**, plus display equipment for **R{_fmt_sa(equip)}** on credit from Apex Suppliers."
        )
        workings = [
            f"**Trading Stock (Net of Trade Discount):** R{_fmt_sa(list_price)} × {100 - disc_pct}% = **R{_fmt_sa(net_stock)}** ✓✓ [M] [A]",
            f"**Equipment:** Direct cost price = **R{_fmt_sa(equip)}** ✓ [A]",
            f"**Creditors Control:** R{_fmt_sa(net_stock)} + R{_fmt_sa(equip)} = **R{_fmt_sa(cred_tot)}** ☑ [CA]",
        ]
        md_rows = [["CJ14", "12", "Apex Suppliers", f"**{_fmt_sa(cred_tot)}** ☑", f"**{_fmt_sa(net_stock)}** ✓✓", f"**{_fmt_sa(equip)}** ✓"]]
        return {
            "title": f"Creditors Journal of {biz}",
            "principle": "Trade discounts are deducted before recording credit purchases in the Creditors Journal; Creditors Control reflects the net liability payable to the supplier.",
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
        cell_workings = {
            "r0_c2": f"R{_fmt_sa(gross)} × {paye_pct}% = R{_fmt_sa(paye)}",
            "r0_c4": f"R{_fmt_sa(gross)} × 1% = R{_fmt_sa(uif)}",
            "r0_c5": f"R{_fmt_sa(paye)} + R{_fmt_sa(pens)} + R{_fmt_sa(uif)} = R{_fmt_sa(tot_ded)}",
            "r0_c6": f"R{_fmt_sa(gross)} − R{_fmt_sa(tot_ded)} = R{_fmt_sa(net_sal)}",
        }
        source_lines = [
            ("Employee — N. Mabuza (Gross Salary)", f"R{_fmt_sa(gross)}"),
            ("PAYE Tax Deduction Rate", f"{paye_pct}%"),
            ("Pension Fund Contribution (8%)", f"R{_fmt_sa(pens)}"),
            ("Statutory Employee UIF Rate", "1%"),
        ]
        brief = (
            f"In **{biz}**, employee N. Mabuza earns a monthly Gross Salary of **R{_fmt_sa(gross)}**. "
            f"Deductions comprise **PAYE at {paye_pct}%**, **Pension Fund at {pens_pct}%** (R{_fmt_sa(pens)}), and **statutory UIF at 1%**."
        )
        workings = [
            f"**PAYE ({paye_pct}%):** R{_fmt_sa(gross)} × {paye_pct}% = **R{_fmt_sa(paye)}** ✓ [A]",
            f"**UIF (1%):** R{_fmt_sa(gross)} × 1% = **R{_fmt_sa(uif)}** ✓ [A]",
            f"**Total Deductions:** R{_fmt_sa(paye)} + R{_fmt_sa(pens)} + R{_fmt_sa(uif)} = **R{_fmt_sa(tot_ded)}** ☑ [CA]",
            f"**Net Salary Payable:** R{_fmt_sa(gross)} − R{_fmt_sa(tot_ded)} = **R{_fmt_sa(net_sal)}** ✓☑ [M] [CA]",
        ]
        md_rows = [["N. Mabuza", _fmt_sa(gross), f"**{_fmt_sa(paye)}** ✓", _fmt_sa(pens), f"**{_fmt_sa(uif)}** ✓", f"**{_fmt_sa(tot_ded)}** ☑", f"**{_fmt_sa(net_sal)}** ✓☑"]]
        return {
            "title": f"Salaries Journal of {biz}",
            "principle": "Employee deductions (PAYE, Pension Fund, and 1% statutory UIF) are withheld from Gross Salary to determine Net Salary payable to the employee.",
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
        cell_workings = {
            "r1_c3": f"Credit sales per DJ (Asset + Debit) = R{_fmt_sa(credit_sales)}",
            "r2_c4": f"Receipts from debtors per CRJ (Asset − Credit) = R{_fmt_sa(receipts)}",
            "r4_c4": f"R{_fmt_sa(open_bal)} + R{_fmt_sa(credit_sales)} − R{_fmt_sa(receipts)} − R{_fmt_sa(returns)} = R{_fmt_sa(close_bal)}",
        }
        source_lines = [
            ("Debtors Control Opening Balance (Day 01)", f"R{_fmt_sa(open_bal)}"),
            ("Credit Sales Total per Debtors Journal (DJ)", f"R{_fmt_sa(credit_sales)}"),
            ("Receipts from Debtors per CRJ", f"R{_fmt_sa(receipts)}"),
            ("Returns & Rebates per DAJ", f"R{_fmt_sa(returns)}"),
        ]
        brief = (
            f"Extract for **{biz}** Debtors Control Account: Opening balance **R{_fmt_sa(open_bal)}**, "
            f"credit sales per DJ **R{_fmt_sa(credit_sales)}**, receipts from debtors per CRJ **R{_fmt_sa(receipts)}**, "
            f"and returns per DAJ **R{_fmt_sa(returns)}**."
        )
        workings = [
            f"**Sales (DJ Debit):** Increases Debtors Control = **R{_fmt_sa(credit_sales)}** ✓ [A]",
            f"**Bank & Discount (CRJ Credit):** Reduces Debtors Control = **R{_fmt_sa(receipts)}** ✓ [A]",
            f"**Closing Balance c/d:** R{_fmt_sa(open_bal)} + R{_fmt_sa(credit_sales)} − R{_fmt_sa(receipts)} − R{_fmt_sa(returns)} = **R{_fmt_sa(close_bal)}** ✓☑ [M] [CA]",
        ]
        md_rows = [
            ["01", "Balance b/d", "b/d", _fmt_sa(open_bal), "0,00"],
            ["31", "Sales (Debtors Journal)", "DJ", f"**{_fmt_sa(credit_sales)}** ✓", "0,00"],
            ["31", "Bank & Discount (CRJ)", "CRJ", "0,00", f"**{_fmt_sa(receipts)}** ✓"],
            ["31", "Debtors Allowances (DAJ)", "DAJ", "0,00", _fmt_sa(returns)],
            ["31", "Closing Balance c/d", "c/d", "0,00", f"**{_fmt_sa(close_bal)}** ✓☑"],
        ]
        return {
            "title": f"General Ledger of {biz} — Debtors Control Account",
            "principle": "Debtors Control is a Current Asset: it increases on the Debit side with credit sales (DJ) and decreases on the Credit side with receipts (CRJ) and allowances (DAJ).",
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
            "r3_c3": "Reconciled Balance = Statement Balance + Additions − Deductions.",
        }
        cell_workings = {
            "r1_c1": f"Outstanding deposit not yet credited = R{_fmt_sa(out_dep)}",
            "r2_c2": f"R{_fmt_sa(out_eft1)} + R{_fmt_sa(out_eft2)} = R{_fmt_sa(tot_eft)}",
            "r3_c3": f"R{_fmt_sa(stmt_bal)} + R{_fmt_sa(out_dep)} − R{_fmt_sa(tot_eft)} = R{_fmt_sa(rec_bal)}",
        }
        source_lines = [
            (f"Closing Balance per {label_doc}", f"R{_fmt_sa(stmt_bal)}"),
            ("Outstanding Deposit / Credit Note", f"R{_fmt_sa(out_dep)}"),
            ("Outstanding Payment #1", f"R{_fmt_sa(out_eft1)}"),
            ("Outstanding Payment #2", f"R{_fmt_sa(out_eft2)}"),
        ]
        brief = (
            f"At month-end, **{biz}** received a {label_doc} showing a balance of **R{_fmt_sa(stmt_bal)}**. "
            f"An outstanding addition of **R{_fmt_sa(out_dep)}** and two outstanding payments (**R{_fmt_sa(out_eft1)}** and **R{_fmt_sa(out_eft2)}**) had not yet appeared."
        )
        workings = [
            f"**Outstanding Addition:** **R{_fmt_sa(out_dep)}** ✓ [A]",
            f"**Outstanding Payments:** R{_fmt_sa(out_eft1)} + R{_fmt_sa(out_eft2)} = **R{_fmt_sa(tot_eft)}** ✓ [A]",
            f"**Reconciled Balance:** R{_fmt_sa(stmt_bal)} + R{_fmt_sa(out_dep)} − R{_fmt_sa(tot_eft)} = **R{_fmt_sa(rec_bal)}** ✓☑ [M] [CA]",
        ]
        md_rows = [
            [f"Balance per {label_doc}", "0,00", "0,00", _fmt_sa(stmt_bal)],
            ["Outstanding deposit / credit", f"**{_fmt_sa(out_dep)}** ✓", "0,00", _fmt_sa(stmt_bal + out_dep)],
            ["Outstanding payments", "0,00", f"**{_fmt_sa(tot_eft)}** ✓", ""],
            ["Reconciled Ledger Balance", "0,00", "0,00", f"**{_fmt_sa(rec_bal)}** ✓☑"],
        ]
        return {
            "title": f"Reconciliation Statement of {biz}",
            "principle": f"Timing differences recorded in the business journals but not yet reflected on the external {label_doc} are reconciled to verify the true month-end ledger balance.",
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
        cell_workings = {
            "r0_c1": f"Current month credit sales = R{_fmt_sa(curr)}",
            "r0_c3": f"R{_fmt_sa(d60)} − R{_fmt_sa(payment)} = R{_fmt_sa(net_60)}",
            "r0_c4": f"R{_fmt_sa(curr)} + R{_fmt_sa(d30)} + R{_fmt_sa(net_60)} = R{_fmt_sa(tot)}",
        }
        source_lines = [
            ("Debtor T. Mthembu — Current Month Invoice", f"R{_fmt_sa(curr)}"),
            ("30-Day Balance Owing", f"R{_fmt_sa(d30)}"),
            ("60+ Day Opening Balance", f"R{_fmt_sa(d60)}"),
            ("EFT Receipt Allocated to Oldest Debt", f"R{_fmt_sa(payment)}"),
        ]
        brief = (
            f"Prepare the Debtors Age Analysis line for T. Mthembu at **{biz}**: current month invoice **R{_fmt_sa(curr)}**, "
            f"30-day balance **R{_fmt_sa(d30)}**, and prior 60+ day balance **R{_fmt_sa(d60)}** reduced by an EFT receipt of **R{_fmt_sa(payment)}**."
        )
        workings = [
            f"**Current Month:** **R{_fmt_sa(curr)}** ✓ [A]",
            f"**60+ Days (After Receipt):** R{_fmt_sa(d60)} − R{_fmt_sa(payment)} = **R{_fmt_sa(net_60)}** ✓✓ [M] [A]",
            f"**Total Owed:** R{_fmt_sa(curr)} + R{_fmt_sa(d30)} + R{_fmt_sa(net_60)} = **R{_fmt_sa(tot)}** ☑ [CA]",
        ]
        md_rows = [["T. Mthembu", f"**{_fmt_sa(curr)}** ✓", _fmt_sa(d30), f"**{_fmt_sa(net_60)}** ✓✓", f"**{_fmt_sa(tot)}** ☑"]]
        return {
            "title": f"Debtors Age Analysis of {biz}",
            "principle": "Unallocated receipts from debtors are applied against the oldest outstanding age bucket first (60+ days) to reflect accurate credit risk.",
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
        cell_workings = {
            "r2_c2": f"R{_fmt_sa(cost)} − R{_fmt_sa(acc_dep)} = R{_fmt_sa(cv_open)}",
            "r3_c2": f"R{_fmt_sa(cv_open)} × {rate}% = R{_fmt_sa(dep_yr)}",
            "r4_c2": f"R{_fmt_sa(cv_open)} − R{_fmt_sa(dep_yr)} = R{_fmt_sa(cv_close)}",
        }
        source_lines = [
            ("Vehicles — Cost at Beginning of Year", f"R{_fmt_sa(cost)}"),
            ("Accumulated Depreciation (Beginning)", f"R{_fmt_sa(acc_dep)}"),
            ("Depreciation Policy (Diminishing Balance)", f"{rate}% p.a."),
        ]
        brief = (
            f"At the start of the financial year, **{biz}** held Vehicles with a Cost of **R{_fmt_sa(cost)}** and "
            f"Accumulated Depreciation of **R{_fmt_sa(acc_dep)}** (no additions or disposals). Depreciation is provided at **{rate}% p.a. on carrying value**."
        )
        workings = [
            f"**Opening Carrying Value:** R{_fmt_sa(cost)} − R{_fmt_sa(acc_dep)} = **R{_fmt_sa(cv_open)}** ✓ [A]",
            f"**Current Year Depreciation:** R{_fmt_sa(cv_open)} × {rate}% = **R{_fmt_sa(dep_yr)}** ✓✓ [M] [A]",
            f"**Closing Carrying Value:** R{_fmt_sa(cv_open)} − R{_fmt_sa(dep_yr)} = **R{_fmt_sa(cv_close)}** ✓☑ [M] [CA]",
        ]
        md_rows = [
            ["Cost at beginning", "Historical Cost", _fmt_sa(cost)],
            ["Accumulated depreciation", "Opening Accum.", _fmt_sa(acc_dep)],
            ["Carrying value (beginning)", "Cost − Accum. Dep.", f"**{_fmt_sa(cv_open)}** ✓"],
            ["Depreciation for the year", f"{rate}% diminishing", f"**{_fmt_sa(dep_yr)}** ✓✓"],
            ["Carrying value (end)", "Opening CV − Dep.", f"**{_fmt_sa(cv_close)}** ✓☑"],
        ]
        return {
            "title": f"Tangible Assets Note of {biz}",
            "principle": "Under the diminishing-balance (carrying-value) method, annual depreciation is calculated on Cost less Accumulated Depreciation.",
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
        cell_workings = {
            "r0_c2": f"R{_fmt_sa(dm_open)} + R{_fmt_sa(dm_purch)} − R{_fmt_sa(dm_close)} = R{_fmt_sa(dm_used)}",
            "r2_c2": f"R{_fmt_sa(dm_used)} + R{_fmt_sa(dl)} = R{_fmt_sa(prime)}",
            "r4_c2": f"R{_fmt_sa(prime)} + R{_fmt_sa(foh)} = R{_fmt_sa(tot_prod)}",
        }
        source_lines = [
            ("Raw Materials Stock (Opening)", f"R{_fmt_sa(dm_open)}"),
            ("Net Raw Material Purchases", f"R{_fmt_sa(dm_purch)}"),
            ("Raw Materials Stock (Closing)", f"R{_fmt_sa(dm_close)}"),
            ("Direct Factory Labour Cost", f"R{_fmt_sa(dl)}"),
            ("Factory Overhead Cost", f"R{_fmt_sa(foh)}"),
        ]
        brief = (
            f"Manufacturing records of **{biz}**: Raw material opening stock **R{_fmt_sa(dm_open)}**, net raw material purchases "
            f"**R{_fmt_sa(dm_purch)}**, raw material closing stock **R{_fmt_sa(dm_close)}**, Direct Labour **R{_fmt_sa(dl)}**, and Factory Overheads **R{_fmt_sa(foh)}**."
        )
        workings = [
            f"**Direct Material Cost:** R{_fmt_sa(dm_open)} + R{_fmt_sa(dm_purch)} − R{_fmt_sa(dm_close)} = **R{_fmt_sa(dm_used)}** ✓✓ [M] [A]",
            f"**Prime Cost:** R{_fmt_sa(dm_used)} + R{_fmt_sa(dl)} = **R{_fmt_sa(prime)}** ☑ [CA]",
            f"**Total Cost of Production:** R{_fmt_sa(prime)} + R{_fmt_sa(foh)} = **R{_fmt_sa(tot_prod)}** ☑ [CA]",
        ]
        md_rows = [
            ["Direct Material Cost", "Opening + Purchases − Closing", f"**{_fmt_sa(dm_used)}** ✓✓"],
            ["Direct Labour Cost", "Factory wages", _fmt_sa(dl)],
            ["Prime Cost", "Direct Material + Direct Labour", f"**{_fmt_sa(prime)}** ☑"],
            ["Factory Overhead Cost", "Indirect factory expenses", _fmt_sa(foh)],
            ["Total Cost of Production", "Prime Cost + Overheads", f"**{_fmt_sa(tot_prod)}** ☑"],
        ]
        return {
            "title": f"Production Cost Statement of {biz}",
            "principle": "In manufacturing accounting, Direct Material Issued plus Direct Labour equals Prime Cost, and adding Factory Overheads yields Total Cost of Production.",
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

    if kind == "inventory":
        u_open, c_open = rng.choice([(200, 50), (300, 60), (250, 80)])
        u_purch, c_purch = rng.choice([(500, 60), (600, 75), (450, 90)])
        u_close = rng.choice([150, 180, 220])
        v_open = u_open * c_open
        v_purch = u_purch * c_purch
        v_avail = v_open + v_purch
        v_close = u_close * c_purch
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
        cell_workings = {
            "r2_c2": f"R{_fmt_sa(v_open)} + R{_fmt_sa(v_purch)} = R{_fmt_sa(v_avail)}",
            "r3_c2": f"{u_close} units × R{c_purch} = R{_fmt_sa(v_close)}",
            "r4_c2": f"R{_fmt_sa(v_avail)} − R{_fmt_sa(v_close)} = R{_fmt_sa(cos)}",
        }
        source_lines = [
            (f"Opening Stock ({u_open} units @ R{c_open})", f"R{_fmt_sa(v_open)}"),
            (f"Net Purchases ({u_purch} units @ R{c_purch})", f"R{_fmt_sa(v_purch)}"),
            ("Unsold Units on Hand (FIFO)", f"{u_close} units"),
        ]
        brief = (
            f"Stock records of **{biz}** (FIFO valuation): Opening stock **{u_open} units @ R{c_open}** (R{_fmt_sa(v_open)}), "
            f"purchases **{u_purch} units @ R{c_purch}** (R{_fmt_sa(v_purch)}), and **{u_close} unsold units** on hand at year-end."
        )
        workings = [
            f"**Goods Available for Sale:** R{_fmt_sa(v_open)} + R{_fmt_sa(v_purch)} = **R{_fmt_sa(v_avail)}** ✓ [A]",
            f"**Closing Inventory (FIFO):** {u_close} units × R{c_purch} = **R{_fmt_sa(v_close)}** ✓✓ [M] [A]",
            f"**Cost of Sales:** R{_fmt_sa(v_avail)} − R{_fmt_sa(v_close)} = **R{_fmt_sa(cos)}** ✓☑ [M] [CA]",
        ]
        md_rows = [
            ["Opening Inventory", f"{u_open} @ R{c_open}", _fmt_sa(v_open)],
            ["Net Purchases", f"{u_purch} @ R{c_purch}", _fmt_sa(v_purch)],
            ["Goods Available for Sale", f"{u_open + u_purch} units", f"**{_fmt_sa(v_avail)}** ✓"],
            ["Closing Inventory (FIFO)", f"{u_close} @ R{c_purch}", f"**{_fmt_sa(v_close)}** ✓✓"],
            ["Cost of Sales", "Available − Closing", f"**{_fmt_sa(cos)}** ✓☑"],
        ]
        return {
            "title": f"Inventory Valuation & Cost of Sales Schedule of {biz}",
            "principle": "Under First-In-First-Out (FIFO), oldest units are sold first so closing inventory on hand is valued at the unit cost of the most recent purchase batch.",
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

    if kind == "financial_statements":
        if grade == 12:
            pbt = rng.choice([800000, 1000000, 1200000, 1500000])
            tax = round(pbt * 0.27, 2)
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
            cell_workings = {
                "r1_c2": f"R{_fmt_sa(pbt)} × 27% = R{_fmt_sa(tax)}",
                "r2_c2": f"R{_fmt_sa(pbt)} − R{_fmt_sa(tax)} = R{_fmt_sa(pat)}",
                "r4_c2": f"R{_fmt_sa(ret_open)} + R{_fmt_sa(pat)} − R{_fmt_sa(divs)} = R{_fmt_sa(ret_close)}",
            }
            source_lines = [
                ("Retained Income (Beginning of Year)", f"R{_fmt_sa(ret_open)}"),
                ("Net Profit Before Tax", f"R{_fmt_sa(pbt)}"),
                ("South African Corporate Tax Rate", "27%"),
                ("Ordinary Share Dividends (Interim + Final)", f"R{_fmt_sa(divs)}"),
            ]
            brief = (
                f"**{biz}** reported opening Retained Income of **R{_fmt_sa(ret_open)}**, Net Profit before Tax of **R{_fmt_sa(pbt)}** "
                f"(corporate tax rate **27%**), and total Ordinary Share Dividends of **R{_fmt_sa(divs)}**."
            )
            workings = [
                f"**Income Tax (27%):** R{_fmt_sa(pbt)} × 27% = **R{_fmt_sa(tax)}** ✓ [A]",
                f"**Net Profit After Tax:** R{_fmt_sa(pbt)} − R{_fmt_sa(tax)} = **R{_fmt_sa(pat)}** ✓✓ [M] [A]",
                f"**Closing Retained Income:** R{_fmt_sa(ret_open)} + R{_fmt_sa(pat)} − R{_fmt_sa(divs)} = **R{_fmt_sa(ret_close)}** ✓☑ [M] [CA]",
            ]
            md_rows = [
                ["Opening Retained Income", "Opening balance", _fmt_sa(ret_open)],
                ["Income Tax (27%)", f"27% of R{_fmt_sa(pbt)}", f"**{_fmt_sa(tax)}** ✓"],
                ["Net Profit after Tax", "PBT − Tax", f"**{_fmt_sa(pat)}** ✓✓"],
                ["Ordinary Share Dividends", "Interim + Final", _fmt_sa(divs)],
                ["Closing Retained Income", "Opening + NPAT − Divs", f"**{_fmt_sa(ret_close)}** ✓☑"],
            ]
            return {
                "title": f"Retained Income Note of {biz}",
                "principle": "In the Retained Income Note, 27% corporate Income Tax is deducted from Profit before Tax to obtain Net Profit after Tax, and Ordinary Share Dividends reduce cumulative Retained Income.",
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

        sales = rng.choice([450000, 560000, 680000, 750000])
        cos = round(sales * 0.60, 2)
        gp = round(sales - cos, 2)
        op_exp = rng.choice([92000, 115000, 134000])
        accrued_exp = rng.choice([4500, 6000, 7500])
        tot_exp = round(op_exp + accrued_exp, 2)
        op_prof = round(gp - tot_exp, 2)
        headers = ["Income Statement Line Item", "Working / Adjustment", "Amount (R)"]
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
        cell_workings = {
            "r2_c2": f"R{_fmt_sa(sales)} − R{_fmt_sa(cos)} = R{_fmt_sa(gp)}",
            "r3_c2": f"R{_fmt_sa(op_exp)} + R{_fmt_sa(accrued_exp)} = R{_fmt_sa(tot_exp)}",
            "r4_c2": f"R{_fmt_sa(gp)} − R{_fmt_sa(tot_exp)} = R{_fmt_sa(op_prof)}",
        }
        source_lines = [
            ("Net Sales (Turnover)", f"R{_fmt_sa(sales)}"),
            ("Cost of Sales", f"R{_fmt_sa(cos)}"),
            ("Operating Expenses (Pre-Adjustment)", f"R{_fmt_sa(op_exp)}"),
            ("Accrued Electricity (Year-End Adjustment)", f"R{_fmt_sa(accrued_exp)}"),
        ]
        brief = (
            f"Year-end extract for **{biz}**: Net Sales **R{_fmt_sa(sales)}**, Cost of Sales **R{_fmt_sa(cos)}**, "
            f"pre-adjustment Operating Expenses **R{_fmt_sa(op_exp)}**, and unpaid accrued electricity of **R{_fmt_sa(accrued_exp)}**."
        )
        workings = [
            f"**Gross Profit:** R{_fmt_sa(sales)} − R{_fmt_sa(cos)} = **R{_fmt_sa(gp)}** ✓ [A]",
            f"**Adjusted Operating Expenses:** R{_fmt_sa(op_exp)} + R{_fmt_sa(accrued_exp)} = **R{_fmt_sa(tot_exp)}** ✓✓ [M] [A]",
            f"**Operating Profit:** R{_fmt_sa(gp)} − R{_fmt_sa(tot_exp)} = **R{_fmt_sa(op_prof)}** ✓☑ [M] [CA]",
        ]
        md_rows = [
            ["Sales", "Turnover", _fmt_sa(sales)],
            ["Cost of Sales", "60% of Sales", _fmt_sa(cos)],
            ["Gross Profit", "Sales − COS", f"**{_fmt_sa(gp)}** ✓"],
            ["Operating Expenses", "Pre-adj + Accrued", f"**{_fmt_sa(tot_exp)}** ✓✓"],
            ["Operating Profit", "GP − Expenses", f"**{_fmt_sa(op_prof)}** ✓☑"],
        ]
        return {
            "title": f"Statement of Comprehensive Income (Income Statement) Extract of {biz}",
            "principle": "Under the Matching (Accrual) principle, unpaid accrued expenses incurred during the financial year are added to Operating Expenses before computing Operating Profit.",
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
            [_cell("r0_c0", "Gross Profit on Sales (%)"), _cell("r0_c1", "(Gross Profit ÷ Sales) × 100"), _cell("r0_c2", "", True)],
            [_cell("r1_c0", "Current Ratio (X : 1 — enter X)"), _cell("r1_c1", "Current Assets ÷ Current Liabilities"), _cell("r1_c2", "", True)],
            [_cell("r2_c0", "Acid-Test Ratio (X : 1 — enter X)"), _cell("r2_c1", "(Current Assets − Stock) ÷ Current Liabilities"), _cell("r2_c2", "", True)],
        ]
        cmap = {"r0_c2": _canon_num(gp_pct), "r1_c2": _canon_num(curr_ratio), "r2_c2": _canon_num(acid_ratio)}
        cmarks = {"r0_c2": 1, "r1_c2": 2, "r2_c2": 2}
        chints = {
            "r0_c2": f"(R{_fmt_sa(gp)} ÷ R{_fmt_sa(sales)}) × 100.",
            "r1_c2": f"Divide Current Assets (R{_fmt_sa(ca)}) by Current Liabilities (R{_fmt_sa(cl)}).",
            "r2_c2": f"Subtract Trading Stock (R{_fmt_sa(stock)}) from Current Assets first, then divide by R{_fmt_sa(cl)}.",
        }
        cell_workings = {
            "r0_c2": f"(R{_fmt_sa(gp)} ÷ R{_fmt_sa(sales)}) × 100 = {_fmt_sa(gp_pct)}%",
            "r1_c2": f"R{_fmt_sa(ca)} ÷ R{_fmt_sa(cl)} = {_fmt_sa(curr_ratio)} : 1",
            "r2_c2": f"(R{_fmt_sa(ca)} − R{_fmt_sa(stock)}) ÷ R{_fmt_sa(cl)} = {_fmt_sa(acid_ratio)} : 1",
        }
        source_lines = [
            ("Sales (Turnover)", f"R{_fmt_sa(sales)}"),
            ("Gross Profit", f"R{_fmt_sa(gp)}"),
            ("Current Assets", f"R{_fmt_sa(ca)}"),
            ("Trading Stock (included in Current Assets)", f"R{_fmt_sa(stock)}"),
            ("Current Liabilities", f"R{_fmt_sa(cl)}"),
        ]
        brief = (
            f"Extract from the Income Statement and Balance Sheet of **{biz}**: Sales **R{_fmt_sa(sales)}**, "
            f"Gross Profit **R{_fmt_sa(gp)}**, Current Assets **R{_fmt_sa(ca)}** (including Trading Stock of **R{_fmt_sa(stock)}**), "
            f"and Current Liabilities **R{_fmt_sa(cl)}**."
        )
        workings = [
            f"**Gross Profit on Sales (%):** (R{_fmt_sa(gp)} ÷ R{_fmt_sa(sales)}) × 100 = **{_fmt_sa(gp_pct)}%** ✓ [A]",
            f"**Current Ratio:** R{_fmt_sa(ca)} ÷ R{_fmt_sa(cl)} = **{_fmt_sa(curr_ratio)} : 1** ✓✓ [M] [A]",
            f"**Acid-Test Ratio:** (R{_fmt_sa(ca)} − R{_fmt_sa(stock)}) ÷ R{_fmt_sa(cl)} = **{_fmt_sa(acid_ratio)} : 1** ✓✓ [M] [A]",
        ]
        md_rows = [
            ["Gross Profit on Sales (%)", "(GP ÷ Sales) × 100", f"**{_fmt_sa(gp_pct)}** ✓"],
            ["Current Ratio (X : 1)", "CA ÷ CL", f"**{_fmt_sa(curr_ratio)}** ✓✓"],
            ["Acid-Test Ratio (X : 1)", "(CA − Stock) ÷ CL", f"**{_fmt_sa(acid_ratio)}** ✓✓"],
        ]
        return {
            "title": f"Financial Indicators Schedule of {biz}",
            "principle": "Profitability ratios express Gross Profit relative to Sales, while Liquidity ratios (Current Ratio and Acid-Test Ratio excluding less-liquid Trading Stock) measure short-term debt-paying ability.",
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
        cell_workings = {
            "r0_c3": f"R{_fmt_sa(a_sales)} − R{_fmt_sa(b_sales)} = R{_fmt_sa(var_sales)}",
            "r1_c3": f"R{_fmt_sa(a_exp)} − R{_fmt_sa(b_exp)} = R{_fmt_sa(var_exp)}",
            "r2_c2": f"R{_fmt_sa(a_sales)} − R{_fmt_sa(a_exp)} = R{_fmt_sa(net_actual)}",
        }
        source_lines = [
            ("Budgeted Cash Receipts", f"R{_fmt_sa(b_sales)}"),
            ("Actual Cash Receipts", f"R{_fmt_sa(a_sales)}"),
            ("Budgeted Operating Payments", f"R{_fmt_sa(b_exp)}"),
            ("Actual Operating Payments", f"R{_fmt_sa(a_exp)}"),
        ]
        brief = (
            f"Monthly Cash Budget vs Actual performance for **{biz}**: Budgeted receipts **R{_fmt_sa(b_sales)}** vs Actual **R{_fmt_sa(a_sales)}**; "
            f"Budgeted payments **R{_fmt_sa(b_exp)}** vs Actual **R{_fmt_sa(a_exp)}**."
        )
        workings = [
            f"**Receipts Variance:** R{_fmt_sa(a_sales)} − R{_fmt_sa(b_sales)} = **R{_fmt_sa(var_sales)}** ✓ [A]",
            f"**Payments Variance:** R{_fmt_sa(a_exp)} − R{_fmt_sa(b_exp)} = **R{_fmt_sa(var_exp)}** ✓ [A]",
            f"**Actual Net Cash Surplus:** R{_fmt_sa(a_sales)} − R{_fmt_sa(a_exp)} = **R{_fmt_sa(net_actual)}** ✓☑ [M] [CA]",
        ]
        md_rows = [
            ["Cash Receipts", _fmt_sa(b_sales), _fmt_sa(a_sales), f"**{_fmt_sa(var_sales)}** ✓"],
            ["Cash Payments", _fmt_sa(b_exp), _fmt_sa(a_exp), f"**{_fmt_sa(var_exp)}** ✓"],
            ["Net Cash Surplus", _fmt_sa(b_sales - b_exp), f"**{_fmt_sa(net_actual)}** ✓☑", _fmt_sa(abs(var_sales - var_exp))],
        ]
        return {
            "title": f"Cash Budget & Variance Schedule of {biz}",
            "principle": "Cash Budget control compares Actual cash receipts and payments against Budgeted targets to identify variances and monitor monthly liquidity.",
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
        cell_workings = {
            "r0_c2": f"R{_fmt_sa(op_prof)} + R{_fmt_sa(dep)} = R{_fmt_sa(op_before_wc)}",
            "r2_c2": f"R{_fmt_sa(op_before_wc)} + R{_fmt_sa(wc_inflow)} = R{_fmt_sa(cash_gen)}",
            "r4_c2": f"R{_fmt_sa(cash_gen)} − R{_fmt_sa(outflows)} = R{_fmt_sa(net_op_cf)}",
        }
        source_lines = [
            ("Operating Profit per Income Statement", f"R{_fmt_sa(op_prof)}"),
            ("Non-Cash Depreciation Added Back", f"R{_fmt_sa(dep)}"),
            ("Net Working Capital Cash Inflow", f"R{_fmt_sa(wc_inflow)}"),
            ("Interest, Tax & Dividends Paid", f"R{_fmt_sa(outflows)}"),
        ]
        brief = (
            f"Cash Flow Note 1 extract for **{biz}**: Operating Profit **R{_fmt_sa(op_prof)}**, non-cash Depreciation **R{_fmt_sa(dep)}**, "
            f"net working capital cash inflow **R{_fmt_sa(wc_inflow)}**, and combined Interest, Tax & Dividends paid **R{_fmt_sa(outflows)}**."
        )
        workings = [
            f"**Operating Profit Before Working Capital:** R{_fmt_sa(op_prof)} + R{_fmt_sa(dep)} = **R{_fmt_sa(op_before_wc)}** ✓✓ [M] [A]",
            f"**Cash Generated from Operations:** R{_fmt_sa(op_before_wc)} + R{_fmt_sa(wc_inflow)} = **R{_fmt_sa(cash_gen)}** ☑ [CA]",
            f"**Net Cash Inflow from Operating Activities:** R{_fmt_sa(cash_gen)} − R{_fmt_sa(outflows)} = **R{_fmt_sa(net_op_cf)}** ✓☑ [M] [CA]",
        ]
        md_rows = [
            ["Operating profit before WC", "Profit + Depreciation", f"**{_fmt_sa(op_before_wc)}** ✓✓"],
            ["Working capital inflow", "Net WC inflow", _fmt_sa(wc_inflow)],
            ["Cash generated from operations", "Sub-total", f"**{_fmt_sa(cash_gen)}** ☑"],
            ["Interest, Tax & Dividends paid", "Outflows", _fmt_sa(outflows)],
            ["Net operating cash inflow", "Cash gen. − Outflows", f"**{_fmt_sa(net_op_cf)}** ✓☑"],
        ]
        return {
            "title": f"Cash Flow Statement Extract of {biz}",
            "principle": "In Cash Flow Note 1, non-cash Depreciation is added back to Operating Profit before adjusting for working capital changes and deducting cash outflows for interest, taxation, and dividends.",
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

    # Default: Accounting Equation & Trial Balance Double-Entry Schedule
    cap_label = "Ordinary Share Capital" if grade == 12 else ("Partners' Capital" if grade == 11 else f"Capital ({meta_owner})")
    cap_amt = rng.choice([150000, 200000, 250000, 320000])
    loan_amt = rng.choice([60000, 80000, 100000])
    equip_amt = rng.choice([75000, 95000, 115000])
    bank_bal = cap_amt + loan_amt - equip_amt
    tot_tb = cap_amt + loan_amt
    headers = ["General Ledger Account", "Section", "Debit (R)", "Credit (R)"]
    rows = [
        [_cell("r0_c0", cap_label), _cell("r0_c1", "Equity"), _cell("r0_c2", "0,00"), _cell("r0_c3", "", True)],
        [_cell("r1_c0", "Long-Term Mortgage / Loan"), _cell("r1_c1", "Liabilities"), _cell("r1_c2", "0,00"), _cell("r1_c3", _fmt_sa(loan_amt))],
        [_cell("r2_c0", "Equipment at Cost"), _cell("r2_c1", "Assets"), _cell("r2_c2", _fmt_sa(equip_amt)), _cell("r2_c3", "0,00")],
        [_cell("r3_c0", "Bank (Favourable)"), _cell("r3_c1", "Assets"), _cell("r3_c2", "", True), _cell("r3_c3", "0,00")],
        [_cell("r4_c0", "Trial Balance Totals (A = OE + L)"), _cell("r4_c1", "Control Total"), _cell("r4_c2", "", True), _cell("r4_c3", _fmt_sa(tot_tb))],
    ]
    cmap = {"r0_c3": _canon_num(cap_amt), "r3_c2": _canon_num(bank_bal), "r4_c2": _canon_num(tot_tb)}
    cmarks = {"r0_c3": 1, "r3_c2": 2, "r4_c2": 1}
    chints = {
        "r0_c3": f"Equity ({cap_label}) carries a Credit balance: R{_fmt_sa(cap_amt)}.",
        "r3_c2": f"Remaining cash in Bank = Total Funds (R{_fmt_sa(cap_amt)} + R{_fmt_sa(loan_amt)}) minus Equipment paid (R{_fmt_sa(equip_amt)}).",
        "r4_c2": "Total Debits must equal Total Credits in the Trial Balance.",
    }
    cell_workings = {
        "r0_c3": f"Owner's Equity Credit balance = R{_fmt_sa(cap_amt)}",
        "r3_c2": f"R{_fmt_sa(cap_amt)} + R{_fmt_sa(loan_amt)} − R{_fmt_sa(equip_amt)} = R{_fmt_sa(bank_bal)}",
        "r4_c2": f"R{_fmt_sa(equip_amt)} + R{_fmt_sa(bank_bal)} = R{_fmt_sa(tot_tb)}",
    }
    source_lines = [
        (f"{cap_label} Contributed", f"R{_fmt_sa(cap_amt)}"),
        ("Long-Term Loan Received", f"R{_fmt_sa(loan_amt)}"),
        ("Equipment Purchased for Cash", f"R{_fmt_sa(equip_amt)}"),
    ]
    brief = (
        f"In **{biz}**, {cap_label} contributed is **R{_fmt_sa(cap_amt)}**, a long-term loan of **R{_fmt_sa(loan_amt)}** was received, "
        f"and **R{_fmt_sa(equip_amt)}** cash was paid for Equipment, leaving the remaining cash in Bank."
    )
    workings = [
        f"**{cap_label} (Credit):** **R{_fmt_sa(cap_amt)}** ✓ [A]",
        f"**Bank (Debit):** R{_fmt_sa(cap_amt)} + R{_fmt_sa(loan_amt)} − R{_fmt_sa(equip_amt)} = **R{_fmt_sa(bank_bal)}** ✓✓ [M] [A]",
        f"**Total Debits:** R{_fmt_sa(equip_amt)} + R{_fmt_sa(bank_bal)} = **R{_fmt_sa(tot_tb)}** ☑ [CA]",
    ]
    md_rows = [
        [cap_label, "Equity", "0,00", f"**{_fmt_sa(cap_amt)}** ✓"],
        ["Long-Term Loan", "Liabilities", "0,00", _fmt_sa(loan_amt)],
        ["Equipment at Cost", "Assets", _fmt_sa(equip_amt), "0,00"],
        ["Bank (Favourable)", "Assets", f"**{_fmt_sa(bank_bal)}** ✓✓", "0,00"],
        ["Trial Balance Totals", "A = OE + L", f"**{_fmt_sa(tot_tb)}** ☑", _fmt_sa(tot_tb)],
    ]
    return {
        "title": f"Trial Balance & Accounting Equation Schedule of {biz}",
        "principle": "Under the Double-Entry Accounting Equation (Assets = Owner's Equity + Liabilities), Assets carry normal Debit balances while Owner's Equity and Liabilities carry normal Credit balances.",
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


def _build_clean_hints(principle: str, chints: Dict[str, str], cell_workings: Dict[str, str]) -> Dict[str, str]:
    hint_vals = list(chints.values())
    work_vals = list(cell_workings.values())
    return {
        "tier_1": hint_vals[0] if hint_vals else "Inspect the source line items and pre-filled columns in the stationery.",
        "tier_2": principle or (hint_vals[1] if len(hint_vals) > 1 else "Apply South African double-entry rules step by step."),
        "tier_3": " ; ".join(work_vals[:3]) if work_vals else " ".join(hint_vals[:3]),
    }


def enrich_accounting_question_with_ledger(
    raw_q: Dict[str, Any],
    *,
    grade: int,
    topic_family: str,
    seed: Optional[int] = None,
    stage: Optional[str] = None,
) -> Dict[str, Any]:
    """Convert an FET Accounting archetype dict into a coherent, single-entity 2D Ledger stationery question."""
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
    spec = _build_stationery_spec(rng, grade, kind, stage=eff_stage, subskill=sub)

    focus_heading = _humanize_subskill_focus(sub)
    full_prompt = (
        f"**Accounting Scenario — {focus_heading}:** {spec['brief']}\n\n"
        f"**Required:** Complete all unshaded cells in the **{spec['title']}** below."
    ).strip()

    principle_text = str(spec.get("principle") or "Apply South African double-entry and accrual accounting principles.")
    total_marks = int(sum(spec["cmarks"].values()))
    hdr_md = "| " + " | ".join(spec["headers"]) + " |"
    sep_md = "| " + " | ".join(["---"] * len(spec["headers"])) + " |"
    body_md = "\n".join("| " + " | ".join(r) + " |" for r in spec["md_rows"])
    workings_md = "\n".join(f"- {w}" for w in spec["workings"])

    memo_single_source = (
        f"**Official Marking Memorandum & Completed Table** [{total_marks} marks]\n\n"
        f"**Governing Accounting Principle:**\n{principle_text}\n\n"
        f"**Step-by-Step Worked Calculations:**\n{workings_md}\n\n"
        f"**Completed Official Stationery ({spec['title']}):**\n"
        f"{hdr_md}\n{sep_md}\n{body_md}\n\n"
        f"**Mark Allocation Key:** Total = **{total_marks} marks** (✓ [A] Accuracy, ✓✓ [M] + [A] Method & Accuracy, ☑ [CA] Consequential Accuracy)."
    )

    for mcq_key in ("options", "options_latex", "correct_index", "answer_index", "canonical_solution"):
        q.pop(mcq_key, None)

    cell_workings = spec.get("cell_workings") or {}
    journal_obj = {
        "title": spec["title"],
        "headers": spec["headers"],
        "rows": spec["rows"],
        "correct_map": spec["cmap"],
        "cell_marks": spec["cmarks"],
        "cell_hints": spec["chints"],
        "derivation_map": cell_workings,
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
    q["derivation_map"] = cell_workings
    q["correct_answer"] = f"Completed {spec['title']} ({total_marks} marks)"
    q["expected_answer"] = q["correct_answer"]
    q["sample_answer"] = q["correct_answer"]
    q["worked_solution"] = memo_single_source
    q["explanation"] = memo_single_source
    q["hints"] = _build_clean_hints(principle_text, spec["chints"], cell_workings)
    q["marking_schema"] = {
        "total_marks": total_marks,
        "marking_points": [
            {
                "id": f"mp_{idx + 1}",
                "desc": f"{spec['chints'].get(cid, 'Accurate accounting entry')}",
                "marks": int(cm),
                "editable": True,
            }
            for idx, (cid, cm) in enumerate(spec["cmarks"].items())
        ],
        "carry_forward_rule": "consequential_accuracy",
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
                grade_kw = kwargs.get("grade")
                try:
                    eff_grade = int(str(grade_kw).strip()) if grade_kw is not None and str(grade_kw).strip().isdigit() else grade
                except Exception:
                    eff_grade = grade
                call_kwargs = dict(kwargs)
                if not accepts_stage:
                    call_kwargs.pop("stage", None)
                if "grade" not in orig_sig.parameters and not has_var_kw:
                    call_kwargs.pop("grade", None)
                res = _fn(*args, **call_kwargs)
                if isinstance(res, list):
                    return [
                        enrich_accounting_question_with_ledger(
                            item, grade=eff_grade, topic_family=topic_family,
                            seed=(int(seed_kw) + idx) if isinstance(seed_kw, int) else None,
                            stage=stage_kw,
                        )
                        if isinstance(item, dict) else item
                        for idx, item in enumerate(res)
                    ]
                if isinstance(res, dict):
                    return enrich_accounting_question_with_ledger(
                        res, grade=eff_grade, topic_family=topic_family,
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

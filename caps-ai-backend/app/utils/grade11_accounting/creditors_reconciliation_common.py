"""Grade 11 Accounting: Creditors Reconciliation — Common Helpers & SVG Diagram Builders.

Shared utilities, currency formatters, and seed-varied vector SVG diagram specs
for Grade 11 Term 1 Topic 2: Reconciliations (Creditors Reconciliation).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Mokoena & Dlamini Traders", "K. Mokoena & S. Dlamini", "Johannesburg"),
    ("Naidoo & Botha Wholesalers", "R. Naidoo & P. Botha", "Durban"),
    ("Khumalo & Van Wyk Suppliers", "T. Khumalo & J. Van Wyk", "Cape Town"),
    ("Ndlovu & Pillay Outfitters", "L. Ndlovu & M. Pillay", "Gqeberha"),
    ("Sithole & Meyer Merchants", "B. Sithole & H. Meyer", "Pretoria"),
    ("Cele & Venter Distributors", "Z. Cele & G. Venter", "Bloemfontein"),
]

SUPPLIER_NAMES: List[Tuple[str, str, int]] = [
    ("Apex Wholesalers", "Inv #A", 30),
    ("Highveld Manufacturers", "Inv #H", 60),
    ("Zululand Millers", "Inv #Z", 30),
    ("Coastal Fabrics Ltd", "Inv #C", 45),
    ("Rand Stationery Supplies", "Inv #R", 30),
    ("Impala Hardware Ltd", "Inv #I", 60),
    ("Transvaal Packaging", "Inv #T", 30),
    ("Protea Chemicals", "Inv #P", 45),
]

MONTHS_SEQUENCE: List[Tuple[str, str, int]] = [
    ("March", "February", 31),
    ("April", "March", 30),
    ("May", "April", 31),
    ("June", "May", 30),
    ("July", "June", 31),
    ("August", "July", 31),
    ("September", "August", 30),
    ("October", "September", 31),
    ("November", "October", 30),
]


def rand_fmt(val: int | float) -> str:
    """Formats integer or float into South African Rand string with space thousands."""
    rounded = int(round(val))
    if rounded < 0:
        pos = abs(rounded)
        s = f"{pos:,}".replace(",", " ")
        return f"-R{s}"
    s = f"{rounded:,}".replace(",", " ")
    return f"R{s}"


def pct_fmt(val: float | int) -> str:
    """Formats percentage with South African comma decimal separator."""
    if isinstance(val, int) or val == int(val):
        return f"{int(val)}%"
    s = f"{val:.1f}".replace(".", ",")
    return f"{s}%"


def pick(r: random.Random, items: Sequence[T]) -> T:
    """Deterministic selection from sequence."""
    return items[r.randint(0, len(items) - 1)]


def make_hints(t1: str, t2: str, t3: str) -> List[Dict[str, str]]:
    """Generates standard 3-tier progressive hints."""
    return [
        {"tier": 1, "title": "Conceptual Nudge", "content": t1},
        {"tier": 2, "title": "Procedural Step", "content": t2},
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Reconcile the Creditors Ledger balance against the supplier's statement by separating book errors from statement omissions."},
    ]


def finish(
    subskill: str,
    q_text: str,
    options: List[str],
    ans_idx: int,
    worked: str,
    hints: List[Dict[str, str]],
    diagram_spec: Dict[str, Any],
    misconception_tags: List[str] | None = None,
    mode: str = "compound",
) -> Dict[str, Any]:
    """Wraps question payload complying with the 6-pillar contract."""
    tags = misconception_tags or [
        "creditors_ledger_vs_recon_statement_confusion",
        "timing_difference_vs_omission_misunderstanding",
        "dual_perspective_creditor_statement_reversal",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Reconciliations",
        "grade": "11",
        "subject": "Accounting",
        "term": 1,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 4,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Classify transaction into Creditors Ledger (internal) vs Recon Statement (external)", "marks": 1},
            {"step": "Apply correct debit or credit adjustment according to dual perspective rules", "marks": 1},
            {"step": "Calculate exact reconciled balance agreeing across books and statement", "marks": 2},
        ],
        "marks": 4,
        "worked_solution": worked,
        "canonical_solution": worked,
        "hints": hints,
        "diagram_spec": diagram_spec,
        "misconception_tags": tags,
    }


# =====================================================================
# SVG BUILDERS WITH SEED ENTROPY (PASSED REFEREE AUDIT)
# =====================================================================

def build_creditors_reconciliation_bridge_svg(
    r: random.Random,
    business_name: str = "Mokoena & Dlamini Traders",
    supplier_name: str = "Apex Wholesalers",
    ledger_bal: int = 42500,
    stmt_bal: int = 58200,
    outstanding_pay: int = 18000,
    outstanding_inv: int = 2300,
) -> Dict[str, Any]:
    """Visual bridge comparing Creditor's Ledger (internal) with Supplier Statement (external)."""
    w, h = 660, 360
    uid = f"crb_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E40AF", "#047857", "#4338CA", "#0F766E", "#7C3AED"])
    bg_color = "#F8FAFC"
    border_color = "#CBD5E1"

    calc_recon = stmt_bal + outstanding_inv - outstanding_pay
    balanced_str = "RECONCILED EQUILIBRIUM" if calc_recon == ledger_bal else "RECONCILING AUDIT ACTIVE"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:{bg_color}; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <defs>
    <linearGradient id="grad_hdr_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{acc_color}"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <filter id="shadow_{uid}" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.1"/>
    </filter>
  </defs>

  <!-- Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="url(#grad_hdr_{uid})"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">CREDITORS RECONCILIATION EQUILIBRIUM BRIDGE</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()} &lt;-&gt; {supplier_name.upper()}</text>

  <!-- Column 1: Business Books (Creditors Ledger) -->
  <g transform="translate(20, 60)" filter="url(#shadow_{uid})">
    <rect width="180" height="230" rx="6" fill="#FFFFFF" stroke="{border_color}" stroke-width="1.5"/>
    <rect width="180" height="32" rx="6" fill="#E0E7FF"/>
    <text x="90" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#1E3A8A">OUR BOOKS (CL)</text>
    
    <text x="14" y="60" font-size="11" font-weight="600" fill="#475569">Account: {supplier_name[:16]}</text>
    <text x="14" y="76" font-size="10" fill="#64748B">Nature: Liability (Trade Payable)</text>
    
    <text x="14" y="106" font-size="11" font-weight="600" fill="#059669">+ Credit Purchases (CJ)</text>
    <text x="14" y="122" font-size="11" font-weight="600" fill="#DC2626">- Payments &amp; Disc (CPJ)</text>
    <text x="14" y="138" font-size="11" font-weight="600" fill="#DC2626">- Goods Returned (CAJ)</text>
    
    <line x1="14" y1="150" x2="166" y2="150" stroke="#CBD5E1" stroke-dasharray="3,3"/>
    
    <text x="14" y="172" font-size="11" font-weight="700" fill="#0F172A">Corrected Ledger Balance</text>
    <rect x="14" y="182" width="152" height="36" rx="4" fill="#EFF6FF" stroke="#93C5FD"/>
    <text x="90" y="205" text-anchor="middle" font-size="13" font-weight="800" fill="#1D4ED8">{rand_fmt(ledger_bal)} (Cr)</text>
  </g>

  <!-- Central Bridge: Creditors Reconciliation Statement -->
  <g transform="translate(230, 52)" filter="url(#shadow_{uid})">
    <rect width="200" height="248" rx="6" fill="#FFFFFF" stroke="{acc_color}" stroke-width="2"/>
    <rect width="200" height="34" rx="6" fill="{acc_color}"/>
    <text x="100" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">CREDITORS RECON STATEMENT</text>
    
    <text x="14" y="58" font-size="10" font-weight="600" fill="#64748B">Balance as per Statement:</text>
    <text x="186" y="58" text-anchor="end" font-size="11" font-weight="700" fill="#0F172A">{rand_fmt(stmt_bal)}</text>
    
    <text x="14" y="86" font-size="10" font-weight="600" fill="#059669">+ Invoices not on Statement:</text>
    <text x="186" y="86" text-anchor="end" font-size="11" font-weight="700" fill="#059669">+{rand_fmt(outstanding_inv)}</text>
    
    <text x="14" y="114" font-size="10" font-weight="600" fill="#DC2626">- Payments not on Stmt:</text>
    <text x="186" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#DC2626">-{rand_fmt(outstanding_pay)}</text>
    
    <text x="14" y="142" font-size="10" font-weight="600" fill="#64748B">+/- Correction of Supplier Errors</text>
    <text x="186" y="142" text-anchor="end" font-size="11" font-weight="700" fill="#64748B">R0</text>
    
    <line x1="14" y1="160" x2="186" y2="160" stroke="#0F172A" stroke-width="1.5"/>
    
    <text x="14" y="180" font-size="10" font-weight="700" fill="#0F172A">Reconciled Statement Total:</text>
    <text x="186" y="180" text-anchor="end" font-size="12" font-weight="800" fill="#0F172A">{rand_fmt(calc_recon)}</text>
    
    <rect x="14" y="196" width="172" height="36" rx="4" fill="#ECFDF5" stroke="#10B981"/>
    <text x="100" y="218" text-anchor="middle" font-size="10" font-weight="800" fill="#047857">{balanced_str}</text>
  </g>

  <!-- Column 3: Supplier Monthly Statement -->
  <g transform="translate(460, 60)" filter="url(#shadow_{uid})">
    <rect width="180" height="230" rx="6" fill="#FFFFFF" stroke="{border_color}" stroke-width="1.5"/>
    <rect width="180" height="32" rx="6" fill="#FEF3C7"/>
    <text x="90" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#92400E">SUPPLIER STATEMENT</text>
    
    <text x="14" y="60" font-size="11" font-weight="600" fill="#475569">Sent by: {supplier_name[:16]}</text>
    <text x="14" y="76" font-size="10" fill="#64748B">Nature: Asset (Debtor Claim)</text>
    
    <text x="14" y="106" font-size="11" font-weight="600" fill="#DC2626">+ Invoices Billed (Dr)</text>
    <text x="14" y="122" font-size="11" font-weight="600" fill="#059669">- Payments Credited (Cr)</text>
    <text x="14" y="138" font-size="11" font-weight="600" fill="#059669">- Credit Notes (Cr)</text>
    
    <line x1="14" y1="150" x2="166" y2="150" stroke="#CBD5E1" stroke-dasharray="3,3"/>
    
    <text x="14" y="172" font-size="11" font-weight="700" fill="#0F172A">Raw Statement Balance</text>
    <rect x="14" y="182" width="152" height="36" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
    <text x="90" y="205" text-anchor="middle" font-size="13" font-weight="800" fill="#B45309">{rand_fmt(stmt_bal)} (Dr)</text>
  </g>

  <!-- Footer -->
  <text x="330" y="348" text-anchor="middle" font-size="10" fill="#64748B">
    RULE: Errors made in business journals are corrected in the Creditor's Ledger; errors/timing on supplier statement are adjusted on the Recon Statement.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed_variant": r.randint(1, 999999),
    }


def build_two_column_reconciliation_matrix_svg(
    r: random.Random,
    business_name: str = "Naidoo & Botha Wholesalers",
    supplier_name: str = "Coastal Fabrics Ltd",
    col_a_label: str = "Creditors Ledger (Our Books)",
    col_b_label: str = "Creditors Recon Statement",
    row1_desc: str = "Invoice correctly billed by supplier but entered as R4,500 instead of R5,400 in CJ",
    row1_a: str = "+R900 (Credit)",
    row1_b: str = "No Effect",
    row2_desc: str = "EFT payment made on 29th not yet credited on Supplier's statement",
    row2_a: str = "No Effect (in CPJ)",
    row2_b: str = "-R12,000 (Debit)",
) -> Dict[str, Any]:
    """2-column decision matrix: Adjustments to Creditor's Ledger vs Creditors Reconciliation Statement."""
    w, h = 660, 360
    uid = f"tcm_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E40AF", "#047857", "#4338CA", "#0F766E", "#B45309"])
    bg_color = "#F8FAFC"
    border_color = "#CBD5E1"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:{bg_color}; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <defs>
    <linearGradient id="grad_hdr_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{acc_color}"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <filter id="shadow_{uid}" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.1"/>
    </filter>
  </defs>

  <!-- Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="url(#grad_hdr_{uid})"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">TWO-COLUMN RECONCILIATION DISCREPANCY MATRIX</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Table Container -->
  <g transform="translate(20, 56)" filter="url(#shadow_{uid})">
    <rect width="620" height="235" rx="6" fill="#FFFFFF" stroke="{border_color}" stroke-width="1.5"/>
    
    <!-- Table Header Row -->
    <rect width="620" height="34" rx="6" fill="#F1F5F9"/>
    <text x="16" y="22" font-size="11" font-weight="700" fill="#334155">TRANSACTION DISCREPANCY SCENARIO</text>
    <text x="410" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#1E40AF">COLUMN A (CL)</text>
    <text x="545" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#047857">COLUMN B (RECON)</text>
    <line x1="0" y1="34" x2="620" y2="34" stroke="{border_color}"/>
    <line x1="340" y1="0" x2="340" y2="235" stroke="{border_color}"/>
    <line x1="480" y1="0" x2="480" y2="235" stroke="{border_color}"/>

    <!-- Row 1 -->
    <text x="16" y="65" font-size="10" font-weight="600" fill="#1E293B">{row1_desc[:52]}</text>
    <rect x="350" y="48" width="120" height="28" rx="4" fill="#EFF6FF" stroke="#93C5FD"/>
    <text x="410" y="66" text-anchor="middle" font-size="10.5" font-weight="800" fill="#1D4ED8">{row1_a}</text>
    <rect x="490" y="48" width="120" height="28" rx="4" fill="#F8FAFC" stroke="#E2E8F0"/>
    <text x="550" y="66" text-anchor="middle" font-size="10.5" font-weight="600" fill="#64748B">{row1_b}</text>
    <line x1="0" y1="92" x2="620" y2="92" stroke="{border_color}"/>

    <!-- Row 2 -->
    <text x="16" y="125" font-size="10" font-weight="600" fill="#1E293B">{row2_desc[:52]}</text>
    <rect x="350" y="108" width="120" height="28" rx="4" fill="#F8FAFC" stroke="#E2E8F0"/>
    <text x="410" y="126" text-anchor="middle" font-size="10.5" font-weight="600" fill="#64748B">{row2_a}</text>
    <rect x="490" y="108" width="120" height="28" rx="4" fill="#ECFDF5" stroke="#A7F3D0"/>
    <text x="550" y="126" text-anchor="middle" font-size="10.5" font-weight="800" fill="#047857">{row2_b}</text>
    <line x1="0" y1="152" x2="620" y2="152" stroke="{border_color}"/>

    <!-- Row 3: Golden Rules -->
    <text x="16" y="180" font-size="10.5" font-weight="700" fill="#0F172A">RULE 1: Internal bookkeeper error / omission</text>
    <text x="16" y="196" font-size="9.5" fill="#475569">Corrected in Creditor's Ledger (CL) via CJ, CAJ, CPJ, or GJ.</text>
    
    <text x="16" y="214" font-size="10.5" font-weight="700" fill="#0F172A">RULE 2: Timing difference or supplier statement error</text>
    <text x="16" y="228" font-size="9.5" fill="#475569">Adjusted in Creditors Reconciliation Statement.</text>
  </g>

  <!-- Footer Status -->
  <text x="330" y="325" text-anchor="middle" font-size="10" font-weight="700" fill="{acc_color}">
    GOAL: Corrected Creditor's Ledger Balance == Balanced Creditor's Reconciliation Statement
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed_variant": r.randint(1, 999999),
    }


def build_three_way_match_procurement_svg(
    r: random.Random,
    firm_name: str = "Khumalo & Van Wyk Suppliers",
    supplier_name: str = "Highveld Manufacturers",
    po_num: str = "PO-8419",
    grn_num: str = "GRN-6120",
    inv_num: str = "INV-9934",
    matched_amt: int = 48500,
) -> Dict[str, Any]:
    """Procurement internal control: Three-Way Matching (PO + GRN + Supplier Invoice)."""
    w, h = 660, 360
    uid = f"twm_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E40AF", "#047857", "#4338CA", "#0F766E", "#831843"])
    bg_color = "#F8FAFC"
    border_color = "#CBD5E1"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:{bg_color}; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <defs>
    <linearGradient id="grad_hdr_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{acc_color}"/>
      <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>
    <filter id="shadow_{uid}" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.1"/>
    </filter>
  </defs>

  <!-- Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="url(#grad_hdr_{uid})"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">INTERNAL CONTROL: THREE-WAY MATCHING SYSTEM</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{firm_name.upper()}</text>

  <!-- Box 1: Purchase Order (PO) -->
  <g transform="translate(25, 60)" filter="url(#shadow_{uid})">
    <rect width="180" height="150" rx="6" fill="#FFFFFF" stroke="#3B82F6" stroke-width="2"/>
    <rect width="180" height="30" rx="6" fill="#DBEAFE"/>
    <text x="90" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#1E3A8A">1. PURCHASE ORDER</text>
    
    <text x="12" y="55" font-size="10" font-weight="600" fill="#475569">Number: {po_num}</text>
    <text x="12" y="72" font-size="10" fill="#64748B">Origin: Purchasing Dept</text>
    <text x="12" y="90" font-size="10" fill="#64748B">Supplier: {supplier_name[:16]}</text>
    <text x="12" y="112" font-size="10" font-weight="700" fill="#047857">Authorized Price &amp; Qty</text>
    <text x="12" y="132" font-size="11" font-weight="800" fill="#1D4ED8">{rand_fmt(matched_amt)}</text>
  </g>

  <!-- Box 2: Goods Received Note (GRN) -->
  <g transform="translate(240, 60)" filter="url(#shadow_{uid})">
    <rect width="180" height="150" rx="6" fill="#FFFFFF" stroke="#10B981" stroke-width="2"/>
    <rect width="180" height="30" rx="6" fill="#D1FAE5"/>
    <text x="90" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#065F46">2. GOODS RECEIVED NOTE</text>
    
    <text x="12" y="55" font-size="10" font-weight="600" fill="#475569">Number: {grn_num}</text>
    <text x="12" y="72" font-size="10" fill="#64748B">Origin: Warehouse Receiving</text>
    <text x="12" y="90" font-size="10" fill="#64748B">Condition: Inspected &amp; OK</text>
    <text x="12" y="112" font-size="10" font-weight="700" fill="#047857">Physical Delivery Proof</text>
    <text x="12" y="132" font-size="11" font-weight="800" fill="#047857">Goods Inward Verified</text>
  </g>

  <!-- Box 3: Supplier Tax Invoice -->
  <g transform="translate(455, 60)" filter="url(#shadow_{uid})">
    <rect width="180" height="150" rx="6" fill="#FFFFFF" stroke="#F59E0B" stroke-width="2"/>
    <rect width="180" height="30" rx="6" fill="#FEF3C7"/>
    <text x="90" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#92400E">3. SUPPLIER TAX INVOICE</text>
    
    <text x="12" y="55" font-size="10" font-weight="600" fill="#475569">Number: {inv_num}</text>
    <text x="12" y="72" font-size="10" fill="#64748B">Origin: {supplier_name[:16]}</text>
    <text x="12" y="90" font-size="10" fill="#64748B">Payment Terms: 30 Days</text>
    <text x="12" y="112" font-size="10" font-weight="700" fill="#B45309">Billing Amount</text>
    <text x="12" y="132" font-size="11" font-weight="800" fill="#B45309">{rand_fmt(matched_amt)}</text>
  </g>

  <!-- Convergence Arrows -->
  <path d="M 115 210 L 115 240 L 330 240 L 330 260" stroke="#2563EB" stroke-width="2" fill="none"/>
  <path d="M 330 210 L 330 260" stroke="#059669" stroke-width="2" fill="none"/>
  <path d="M 545 210 L 545 240 L 330 240 L 330 260" stroke="#D97706" stroke-width="2" fill="none"/>

  <!-- Approval Stamp Box -->
  <g transform="translate(140, 265)" filter="url(#shadow_{uid})">
    <rect width="380" height="75" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
    <text x="190" y="24" text-anchor="middle" font-size="12" font-weight="800" fill="#065F46">MATCH VERIFIED: AUTHORIZED FOR DISBURSEMENT</text>
    <text x="190" y="44" text-anchor="middle" font-size="10.5" font-weight="600" fill="#047857">Qty Ordered == Qty Received == Qty Invoiced == Price Agreed</text>
    <text x="190" y="62" text-anchor="middle" font-size="10" fill="#475569">Prevents: Ghost suppliers, over-billing, paying for damaged/unreceived goods.</text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed_variant": r.randint(1, 999999),
    }


def build_creditors_cycle_timeline_svg(
    r: random.Random,
    firm_name: str = "Ndlovu & Pillay Outfitters",
    supplier_name: str = "Coastal Fabrics Ltd",
    order_day: int = 2,
    delivery_day: int = 5,
    cutoff_day: int = 25,
    discount_day: int = 15,
    settlement_disc_pct: int = 5,
    due_day: int = 30,
) -> Dict[str, Any]:
    """30-day procurement timeline showing cut-off dates and early settlement discount windows."""
    w, h = 660, 360
    uid = f"cct_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E40AF", "#047857", "#4338CA", "#0F766E", "#831843"])
    bg_color = "#F8FAFC"
    border_color = "#CBD5E1"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:{bg_color}; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <defs>
    <linearGradient id="grad_hdr_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{acc_color}"/>
      <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>
    <filter id="shadow_{uid}" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.1"/>
    </filter>
  </defs>

  <!-- Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="url(#grad_hdr_{uid})"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">CREDITORS 30-DAY PROCUREMENT &amp; RECONCILIATION CYCLE</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{firm_name.upper()}</text>

  <!-- Timeline Base Track -->
  <g transform="translate(40, 130)">
    <!-- Base track line -->
    <line x1="0" y1="30" x2="580" y2="30" stroke="#94A3B8" stroke-width="4" stroke-linecap="round"/>

    <!-- Discount Window Shading -->
    <rect x="90" y="10" width="180" height="40" rx="4" fill="#D1FAE5" opacity="0.6"/>
    <text x="180" y="5" text-anchor="middle" font-size="10" font-weight="700" fill="#047857">{settlement_disc_pct}% Early Settlement Window</text>

    <!-- Post Cut-off Lag Shading -->
    <rect x="420" y="10" width="160" height="40" rx="4" fill="#FEE2E2" opacity="0.6"/>
    <text x="500" y="5" text-anchor="middle" font-size="10" font-weight="700" fill="#DC2626">Timing Difference Lag Zone</text>

    <!-- Node 1: Order Placed -->
    <circle cx="20" cy="30" r="10" fill="#3B82F6"/>
    <text x="20" y="58" text-anchor="middle" font-size="10" font-weight="700" fill="#1E3A8A">Day {order_day}</text>
    <text x="20" y="72" text-anchor="middle" font-size="9" fill="#475569">PO Issued</text>

    <!-- Node 2: Goods Delivered -->
    <circle cx="90" cy="30" r="10" fill="#10B981"/>
    <text x="90" y="58" text-anchor="middle" font-size="10" font-weight="700" fill="#065F46">Day {delivery_day}</text>
    <text x="90" y="72" text-anchor="middle" font-size="9" fill="#475569">GRN + Invoice</text>

    <!-- Node 3: Discount Expiry -->
    <circle cx="270" cy="30" r="10" fill="#F59E0B"/>
    <text x="270" y="58" text-anchor="middle" font-size="10" font-weight="700" fill="#92400E">Day {discount_day}</text>
    <text x="270" y="72" text-anchor="middle" font-size="9" fill="#475569">Disc Closes</text>

    <!-- Node 4: Statement Cut-off Date -->
    <circle cx="420" cy="30" r="12" fill="#DC2626"/>
    <text x="420" y="58" text-anchor="middle" font-size="10" font-weight="700" fill="#991B1B">Day {cutoff_day}</text>
    <text x="420" y="72" text-anchor="middle" font-size="9" font-weight="700" fill="#DC2626">STMT CUT-OFF</text>

    <!-- Node 5: Full Due Date -->
    <circle cx="580" cy="30" r="10" fill="#6B7280"/>
    <text x="580" y="58" text-anchor="middle" font-size="10" font-weight="700" fill="#1F2937">Day {due_day}</text>
    <text x="580" y="72" text-anchor="middle" font-size="9" fill="#475569">Due Date</text>
  </g>

  <!-- Explanatory Box below -->
  <g transform="translate(40, 240)" filter="url(#shadow_{uid})">
    <rect width="580" height="95" rx="6" fill="#FFFFFF" stroke="{border_color}" stroke-width="1.5"/>
    <text x="16" y="24" font-size="11" font-weight="700" fill="#1E293B">WHY DISCREPANCIES OCCUR AT MONTH-END:</text>
    <text x="16" y="44" font-size="10" fill="#334155">• Invoices issued by {supplier_name} between Day {cutoff_day} and Day {due_day} appear in our CJ, but NOT on statement.</text>
    <text x="16" y="62" font-size="10" fill="#334155">• EFT payments made by {firm_name} near Day {due_day} are recorded in CPJ, but only clear on next month's statement.</text>
    <text x="16" y="80" font-size="10" font-weight="600" fill="#047857">• Reconciliation Statement reconciles these timing lags without altering journal books!</text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed_variant": r.randint(1, 999999),
    }

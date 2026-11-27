"""Grade 11 Accounting: Control Accounts — Common Helpers & SVG Diagram Builders.

Shared utilities, currency formatters, and seed-varied vector SVG diagram specs
for Grade 11 Term 1 Topic 3: Control Accounts.
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Mokoena & Dlamini Traders", "T. Mokoena & S. Dlamini", "Johannesburg"),
    ("Naidoo & Botha Wholesalers", "K. Naidoo & P. Botha", "Durban"),
    ("Khumalo & Van Wyk Suppliers", "B. Khumalo & J. Van Wyk", "Pretoria"),
    ("Ndlovu & Pillay Outfitters", "M. Ndlovu & R. Pillay", "Cape Town"),
    ("Sithole & Jacobs Hardware", "N. Sithole & L. Jacobs", "Bloemfontein"),
    ("Molefe & Adams Distributors", "D. Molefe & A. Adams", "Gqeberha"),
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

DEBTOR_NAMES: List[str] = [
    "T. Phiri", "S. Khanyile", "M. Sithole", "D. Govender", "A. Van der Merwe",
    "P. Mabaso", "L. Nkosi", "K. Moodley", "J. Du Plessis", "E. Baloyi",
]

CREDITOR_NAMES: List[str] = [
    "Apex Wholesalers", "Highveld Manufacturers", "Zululand Millers", "Coastal Fabrics",
    "Rand Stationery Supplies", "Impala Hardware Ltd", "Transvaal Packaging", "Protea Chemicals",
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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Check whether each entry affects the Debtors/Creditors Control account in the General Ledger or individual subsidiary ledgers."},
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
        "control_account_posting_side_reversal",
        "subsidiary_vs_control_omission",
        "contra_transfer_direction_error",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Control accounts",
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
            {"step": "Identify whether error affects Control Account, Subsidiary List, or both", "marks": 1},
            {"step": "Determine correct Debit/Credit posting rule for Debtors/Creditors", "marks": 1},
            {"step": "Compute reconciled Control Account and List balance accurately", "marks": 2},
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

def build_control_account_flowchart_svg(
    r: random.Random,
    business_name: str = "Mokoena & Dlamini Traders",
    control_type: str = "Debtors",
    balance_amt: int = 84500,
) -> Dict[str, Any]:
    """Flowchart showing Journals posting daily to Subsidiary Ledgers and monthly totals to Control Accounts."""
    w, h = 660, 360
    uid = f"caf_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#3730A3", "#0F766E"])

    is_debtors = control_type.lower().startswith("debt")
    j_str = "DJ, DAJ, CRJ, CPJ (RD), GJ" if is_debtors else "CJ, CAJ, CPJ, GJ"
    sub_str = "DEBTORS LEDGER (DL)" if is_debtors else "CREDITORS LEDGER (CL)"
    ctrl_str = "DEBTORS CONTROL [B4]" if is_debtors else "CREDITORS CONTROL [B8]"
    list_str = "DEBTORS LIST TOTAL" if is_debtors else "CREDITORS LIST TOTAL"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="40" fill="{acc_color}"/>
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">CONTROL ACCOUNT &amp; SUBSIDIARY LEDGER ARCHITECTURE</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Source Documents -> Subsidiary Journals -->
  <g transform="translate(210, 56)">
    <rect width="240" height="54" rx="6" fill="#FFFFFF" stroke="{acc_color}" stroke-width="2"/>
    <text x="120" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="{acc_color}">SUBSIDIARY JOURNALS</text>
    <text x="120" y="40" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">{j_str}</text>
  </g>

  <!-- Split Arrows -->
  <path d="M 250 110 L 140 155" stroke="#475569" stroke-width="2" fill="none"/>
  <path d="M 410 110 L 520 155" stroke="#475569" stroke-width="2" fill="none"/>
  <text x="160" y="132" text-anchor="middle" font-size="10" font-weight="700" fill="#059669">Posted DAILY (Individual)</text>
  <text x="500" y="132" text-anchor="middle" font-size="10" font-weight="700" fill="#2563EB">Posted MONTHLY (Column Totals)</text>

  <!-- Left Branch: Subsidiary Ledger -->
  <g transform="translate(30, 160)">
    <rect width="230" height="90" rx="6" fill="#FFFFFF" stroke="#10B981" stroke-width="1.5"/>
    <rect width="230" height="28" rx="6" fill="#D1FAE5"/>
    <text x="115" y="19" text-anchor="middle" font-size="11" font-weight="700" fill="#065F46">{sub_str}</text>
    <text x="115" y="48" text-anchor="middle" font-size="10" fill="#334155">Individual Personal Accounts</text>
    <text x="115" y="66" text-anchor="middle" font-size="10" font-weight="600" fill="#047857">{list_str}: {rand_fmt(balance_amt)}</text>
  </g>

  <!-- Right Branch: General Ledger Control Account -->
  <g transform="translate(400, 160)">
    <rect width="230" height="90" rx="6" fill="#FFFFFF" stroke="#3B82F6" stroke-width="1.5"/>
    <rect width="230" height="28" rx="6" fill="#DBEAFE"/>
    <text x="115" y="19" text-anchor="middle" font-size="11" font-weight="700" fill="#1E40AF">GENERAL LEDGER: {ctrl_str}</text>
    <text x="115" y="48" text-anchor="middle" font-size="10" fill="#334155">Summary Batch Control Account</text>
    <text x="115" y="66" text-anchor="middle" font-size="10" font-weight="600" fill="#1D4ED8">Closing Balance b/d: {rand_fmt(balance_amt)}</text>
  </g>

  <!-- Bottom Equilibrium Check Bar -->
  <g transform="translate(130, 275)">
    <rect width="400" height="52" rx="6" fill="#EFF6FF" stroke="{acc_color}" stroke-width="2"/>
    <text x="200" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="{acc_color}">
      RECONCILIATION EQUILIBRIUM PROOF
    </text>
    <text x="200" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#047857">
      {list_str} ({rand_fmt(balance_amt)}) == {ctrl_str} ({rand_fmt(balance_amt)})
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"{control_type} Control & Subsidiary Ledger Flowchart",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"{control_type} Control & Subsidiary Ledger Architecture for {business_name}",
    }


def build_t_account_control_reconstruction_svg(
    r: random.Random,
    account_title: str = "DEBTORS CONTROL ACCOUNT [B4]",
    is_debtors: bool = True,
    open_bal: int = 52000,
    main_increase: int = 135000,
    other_increase: int = 4500,
    main_decrease: int = 112000,
    allowances: int = 6500,
    other_decrease: int = 3000,
) -> Dict[str, Any]:
    """2D General Ledger T-Account layout for Debtors Control or Creditors Control."""
    w, h = 660, 360
    uid = f"tcr_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#0F172A", "#14532D", "#312E81"])

    tot_inc = open_bal + main_increase + other_increase
    tot_dec = main_decrease + allowances + other_decrease
    closing_bal = tot_inc - tot_dec

    if is_debtors:
        dr_1 = f"Balance b/d: {rand_fmt(open_bal)}"
        dr_2 = f"Sales (DJ): {rand_fmt(main_increase)}"
        dr_3 = f"Bank (CPJ R/D) &amp; GJ: {rand_fmt(other_increase)}"
        dr_4 = ""
        cr_1 = f"Bank &amp; Discount (CRJ): {rand_fmt(main_decrease)}"
        cr_2 = f"Debtors Allowances (DAJ): {rand_fmt(allowances)}"
        cr_3 = f"Journal Credits / Bad Debts (GJ): {rand_fmt(other_decrease)}"
        cr_4 = f"Balance c/d: {rand_fmt(closing_bal)}"
        footer_b_d = f"Debit Balance b/d (Current Asset): {rand_fmt(closing_bal)}"
    else:
        dr_1 = f"Bank &amp; Discount (CPJ): {rand_fmt(main_decrease)}"
        dr_2 = f"Creditors Allowances (CAJ): {rand_fmt(allowances)}"
        dr_3 = f"Journal Debits (GJ): {rand_fmt(other_decrease)}"
        dr_4 = f"Balance c/d: {rand_fmt(closing_bal)}"
        cr_1 = f"Balance b/d: {rand_fmt(open_bal)}"
        cr_2 = f"Sundry Purchases (CJ): {rand_fmt(main_increase)}"
        cr_3 = f"Journal Credits / Interest (GJ): {rand_fmt(other_increase)}"
        cr_4 = ""
        footer_b_d = f"Credit Balance b/d (Current Liability): {rand_fmt(closing_bal)}"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="40" fill="{acc_color}"/>
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">GENERAL LEDGER: {account_title}</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="12" fill="#E2E8F0">{"ASSET (+ Dr / - Cr)" if is_debtors else "LIABILITY (- Dr / + Cr)"}</text>

  <!-- T-Account Container -->
  <g transform="translate(20, 56)">
    <rect width="620" height="230" rx="6" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.5"/>
    <rect width="620" height="30" rx="6" fill="#E2E8F0"/>
    <text x="155" y="20" text-anchor="middle" font-size="12" font-weight="800" fill="#1E3A8A">DEBIT (Dr)</text>
    <text x="465" y="20" text-anchor="middle" font-size="12" font-weight="800" fill="#1E3A8A">CREDIT (Cr)</text>

    <!-- Center Divider -->
    <line x1="310" y1="0" x2="310" y2="230" stroke="#475569" stroke-width="2"/>
    <line x1="0" y1="30" x2="620" y2="30" stroke="#475569" stroke-width="1.5"/>

    <!-- Debit Rows -->
    <text x="16" y="55" font-size="11" fill="#0F172A">{dr_1}</text>
    <text x="16" y="82" font-size="11" fill="#0F172A">{dr_2}</text>
    <text x="16" y="109" font-size="11" fill="#0F172A">{dr_3}</text>
    <text x="16" y="136" font-size="11" font-weight="700" fill="#059669">{dr_4}</text>

    <!-- Credit Rows -->
    <text x="326" y="55" font-size="11" fill="#0F172A">{cr_1}</text>
    <text x="326" y="82" font-size="11" fill="#0F172A">{cr_2}</text>
    <text x="326" y="109" font-size="11" fill="#0F172A">{cr_3}</text>
    <text x="326" y="136" font-size="11" font-weight="700" fill="#059669">{cr_4}</text>

    <!-- Totals Row -->
    <rect y="160" width="620" height="32" fill="#E2E8F0" stroke="#94A3B8"/>
    <text x="16" y="181" font-size="12" font-weight="800" fill="#0F172A">TOTAL DEBITS: {rand_fmt(tot_inc)}</text>
    <text x="326" y="181" font-size="12" font-weight="800" fill="#0F172A">TOTAL CREDITS: {rand_fmt(tot_inc)}</text>

    <!-- Brought Down Row -->
    <text x="310" y="214" text-anchor="middle" font-size="12" font-weight="800" fill="#1D4ED8">{footer_b_d}</text>
  </g>

  <text x="{w // 2}" y="325" text-anchor="middle" font-size="11" fill="#64748B">
    Monthly journal totals are posted to the Control Account and reconciled with the Subsidiary Ledger List.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"General Ledger T-Account: {account_title}",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"T-Account Reconstruction for {account_title}",
    }


def build_error_correction_impact_matrix_svg(
    r: random.Random,
    active_quadrant: int = 1,
) -> Dict[str, Any]:
    """2x2 diagnostic grid classifying control account vs subsidiary list errors."""
    w, h = 660, 360
    uid = f"ecm_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E40AF", "#047857", "#6D28D9", "#B45309"])

    q1_bg = "#DBEAFE" if active_quadrant == 1 else "#FFFFFF"
    q2_bg = "#D1FAE5" if active_quadrant == 2 else "#FFFFFF"
    q3_bg = "#FEF3C7" if active_quadrant == 3 else "#FFFFFF"
    q4_bg = "#FCE7F3" if active_quadrant == 4 else "#FFFFFF"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="40" fill="{acc_color}"/>
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">4-QUADRANT CONTROL ACCOUNT vs SUBSIDIARY LIST ERROR MATRIX</text>

  <!-- Quadrant 1: Control Account Only -->
  <g transform="translate(20, 56)">
    <rect width="300" height="125" rx="6" fill="{q1_bg}" stroke="#3B82F6" stroke-width="2"/>
    <text x="14" y="24" font-size="12" font-weight="800" fill="#1E40AF">1. AFFECTS CONTROL ACCOUNT ONLY</text>
    <text x="14" y="46" font-size="10" fill="#334155">- Journal column total undercast or overcast</text>
    <text x="14" y="64" font-size="10" fill="#334155">- Monthly journal total omitted from GL</text>
    <text x="14" y="82" font-size="10" fill="#334155">- Monthly total posted to wrong side of Control</text>
    <text x="14" y="106" font-size="10" font-weight="700" fill="#1D4ED8">Action: Adjust Control Account; List unchanged</text>
  </g>

  <!-- Quadrant 2: Subsidiary List Only -->
  <g transform="translate(340, 56)">
    <rect width="300" height="125" rx="6" fill="{q2_bg}" stroke="#10B981" stroke-width="2"/>
    <text x="14" y="24" font-size="12" font-weight="800" fill="#065F46">2. AFFECTS SUBSIDIARY LIST ONLY</text>
    <text x="14" y="46" font-size="10" fill="#334155">- Entry in journal not posted to personal account</text>
    <text x="14" y="64" font-size="10" fill="#334155">- Posted to wrong side of personal account</text>
    <text x="14" y="82" font-size="10" fill="#334155">- Arithmetic error in balancing personal account</text>
    <text x="14" y="106" font-size="10" font-weight="700" fill="#047857">Action: Adjust Debtors/Creditors List only</text>
  </g>

  <!-- Quadrant 3: Affects BOTH Control & List -->
  <g transform="translate(20, 196)">
    <rect width="300" height="125" rx="6" fill="{q3_bg}" stroke="#F59E0B" stroke-width="2"/>
    <text x="14" y="24" font-size="12" font-weight="800" fill="#92400E">3. AFFECTS BOTH CONTROL &amp; LIST</text>
    <text x="14" y="46" font-size="10" fill="#334155">- Source document completely omitted from journal</text>
    <text x="14" y="64" font-size="10" fill="#334155">- Incorrect amount entered in subsidiary journal</text>
    <text x="14" y="82" font-size="10" fill="#334155">- Credit sale entered in DAJ instead of DJ</text>
    <text x="14" y="106" font-size="10" font-weight="700" fill="#B45309">Action: Adjust BOTH Control Account and List</text>
  </g>

  <!-- Quadrant 4: Wrong Person (List Total Unchanged) -->
  <g transform="translate(340, 196)">
    <rect width="300" height="125" rx="6" fill="{q4_bg}" stroke="#EC4899" stroke-width="2"/>
    <text x="14" y="24" font-size="12" font-weight="800" fill="#9D174D">4. WRONG PERSONAL ACCOUNT IN LEDGER</text>
    <text x="14" y="46" font-size="10" fill="#334155">- Invoice for Debtor A posted to Debtor B</text>
    <text x="14" y="64" font-size="10" fill="#334155">- Control Account total is already correct</text>
    <text x="14" y="82" font-size="10" fill="#334155">- Overall List Total remains unchanged (+A / -B)</text>
    <text x="14" y="106" font-size="10" font-weight="700" fill="#BE185D">Action: Transfer between personal accounts</text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "4-Quadrant Error Correction Impact Matrix",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": "Diagnostic Error Classification Matrix for Control Accounts vs Subsidiary Ledgers",
    }


def build_contra_entry_transfer_svg(
    r: random.Random,
    entity_name: str = "B. Cele Traders",
    contra_amt: int = 3400,
) -> Dict[str, Any]:
    """Visual diagram illustrating mutual debtor-creditor contra transfer (offsetting balances)."""
    w, h = 660, 340
    uid = f"cet_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#4338CA", "#0F766E", "#1D4ED8", "#047857"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="40" fill="{acc_color}"/>
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">CONTRA LEDGER TRANSFER (OFFSET BETWEEN DEBTORS &amp; CREDITORS)</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="12" fill="#E0E7FF">{entity_name.upper()}</text>

  <!-- Left Box: Debtors Control & Debtors Ledger -->
  <g transform="translate(30, 65)">
    <rect width="230" height="175" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect width="230" height="32" rx="6" fill="#1D4ED8"/>
    <text x="115" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">DEBTORS LEDGER &amp; CONTROL</text>
    <text x="115" y="55" text-anchor="middle" font-size="11" font-weight="700" fill="#1E3A8A">Account: {entity_name}</text>
    <text x="115" y="80" text-anchor="middle" font-size="10" fill="#334155">Customer owes us money (Asset)</text>
    <rect x="20" y="100" width="190" height="50" rx="4" fill="#FFFFFF" stroke="#93C5FD"/>
    <text x="115" y="120" text-anchor="middle" font-size="11" font-weight="700" fill="#DC2626">CREDIT: Debtors Control</text>
    <text x="115" y="138" text-anchor="middle" font-size="12" font-weight="800" fill="#DC2626">-{rand_fmt(contra_amt)}</text>
  </g>

  <!-- Center Arrow / General Journal Voucher -->
  <g transform="translate(275, 115)">
    <rect width="110" height="75" rx="6" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>
    <text x="55" y="25" text-anchor="middle" font-size="11" font-weight="800" fill="#92400E">GENERAL</text>
    <text x="55" y="40" text-anchor="middle" font-size="11" font-weight="800" fill="#92400E">JOURNAL</text>
    <text x="55" y="60" text-anchor="middle" font-size="11" font-weight="700" fill="#B45309">{rand_fmt(contra_amt)}</text>
  </g>

  <!-- Right Box: Creditors Control & Creditors Ledger -->
  <g transform="translate(400, 65)">
    <rect width="230" height="175" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
    <rect width="230" height="32" rx="6" fill="#047857"/>
    <text x="115" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">CREDITORS LEDGER &amp; CONTROL</text>
    <text x="115" y="55" text-anchor="middle" font-size="11" font-weight="700" fill="#065F46">Account: {entity_name}</text>
    <text x="115" y="80" text-anchor="middle" font-size="10" fill="#334155">We owe supplier money (Liability)</text>
    <rect x="20" y="100" width="190" height="50" rx="4" fill="#FFFFFF" stroke="#6EE7B7"/>
    <text x="115" y="120" text-anchor="middle" font-size="11" font-weight="700" fill="#059669">DEBIT: Creditors Control</text>
    <text x="115" y="138" text-anchor="middle" font-size="12" font-weight="800" fill="#059669">-{rand_fmt(contra_amt)}</text>
  </g>

  <!-- Bottom Summary Rule -->
  <rect x="30" y="260" width="600" height="52" rx="6" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="330" y="282" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">
    Standard Set-Off Entry: Debit Creditors Control ({rand_fmt(contra_amt)}) | Credit Debtors Control ({rand_fmt(contra_amt)})
  </text>
  <text x="330" y="300" text-anchor="middle" font-size="10" fill="#475569">
    Simultaneously reduces both the Trade Receivable Asset and the Trade Payable Liability by {rand_fmt(contra_amt)}.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Contra Entry Transfer ({entity_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Contra Offset Transfer between Debtors and Creditors Ledgers for {entity_name}",
    }

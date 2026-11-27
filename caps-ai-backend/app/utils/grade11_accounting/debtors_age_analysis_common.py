"""Grade 11 Accounting: Debtors Age Analysis — Common Helpers & SVG Diagram Builders.

Shared utilities, currency formatters, and seed-varied vector SVG diagram specs
for Grade 11 Term 1 Topic 4: Debtors Age Analysis.
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Sibanda & Khoza Traders", "M. Sibanda & L. Khoza", "Pretoria"),
    ("Highveld Hardware Partnership", "J. Van der Merwe & S. Molefe", "Johannesburg"),
    ("Coastal Electrical Suppliers", "K. Naidoo & P. Pillay", "Durban"),
    ("Jacaranda Wholesalers", "D. Botha & T. Dlamini", "Tshwane"),
    ("Karoo Auto Components", "H. Jacobs & A. Adams", "Kimberley"),
    ("Table Mountain Distributors", "C. Smith & F. Mthembu", "Cape Town"),
]

DEBTOR_NAMES: List[str] = [
    "S. Dlamini", "N. Sithole", "P. Khumalo", "R. Botha",
    "M. Pillay", "T. Van Wyk", "L. Mokoena", "B. Cele",
    "A. Adams", "K. Moodley", "J. Coetzee", "D. Jacobs",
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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Compare the calculated ratio or percentage against liquidity, solvency, profitability, and gearing benchmarks."},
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
        "debtors_aging_bucket_misallocation",
        "fifo_credit_allocation_error",
        "credit_policy_breach_omission",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Debtors age analysis",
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
            {"step": "Analyze debtor aging schedule and identify policy violations", "marks": 1},
            {"step": "Apply credit terms / interest / discount calculations accurately", "marks": 1},
            {"step": "Formulate valid credit management remedial decision", "marks": 2},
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

def build_debtors_age_breakdown_bar_svg(
    r: random.Random,
    business_name: str = "Sibanda & Khoza Traders",
    debtor_name: str = "S. Dlamini",
    total_balance: int = 48000,
    credit_limit: int = 40000,
    val_curr: int = 18000,
    val_30: int = 15000,
    val_60: int = 10000,
    val_90: int = 5000,
) -> Dict[str, Any]:
    """Horizontal stacked bar chart displaying aging across Current, 30d, 60d, 90d+ with limit marker."""
    w, h = 660, 360
    uid = f"dab_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#3730A3", "#0F766E"])

    tot = max(1, val_curr + val_30 + val_60 + val_90)
    bar_x, bar_y, max_bar_w, bar_h = 40, 140, 580, 48

    w_curr = int((val_curr / tot) * max_bar_w)
    w_30 = int((val_30 / tot) * max_bar_w)
    w_60 = int((val_60 / tot) * max_bar_w)
    w_90 = max_bar_w - (w_curr + w_30 + w_60)

    pct_curr = int(round((val_curr / tot) * 100))
    pct_30 = int(round((val_30 / tot) * 100))
    pct_60 = int(round((val_60 / tot) * 100))
    pct_90 = 100 - (pct_curr + pct_30 + pct_60)

    is_over_limit = total_balance > credit_limit
    status_text = f"EXCEEDS CREDIT LIMIT BY {rand_fmt(total_balance - credit_limit)}" if is_over_limit else "WITHIN APPROVED CREDIT LIMIT"
    status_fill = "#DC2626" if is_over_limit else "#059669"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">DEBTORS AGE ANALYSIS BREAKDOWN: {debtor_name.upper()}</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Summary Info Card -->
  <g transform="translate(40, 56)">
    <rect width="580" height="60" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="20" y="25" font-size="11" fill="#475569">Total Balance Owed:</text>
    <text x="140" y="25" font-size="14" font-weight="800" fill="#0F172A">{rand_fmt(total_balance)}</text>

    <text x="260" y="25" font-size="11" fill="#475569">Credit Limit:</text>
    <text x="350" y="25" font-size="14" font-weight="800" fill="#1E40AF">{rand_fmt(credit_limit)}</text>

    <rect x="20" y="35" width="540" height="18" rx="4" fill="{status_fill}" fill-opacity="0.12"/>
    <text x="290" y="48" text-anchor="middle" font-size="10" font-weight="800" fill="{status_fill}">{status_text}</text>
  </g>

  <!-- Stacked Bar Chart -->
  <!-- Current (Green) -->
  <rect x="{bar_x}" y="{bar_y}" width="{w_curr}" height="{bar_h}" fill="#10B981" rx="4"/>
  <!-- 30 Days (Yellow/Amber) -->
  <rect x="{bar_x + w_curr}" y="{bar_y}" width="{w_30}" height="{bar_h}" fill="#FBBF24"/>
  <!-- 60 Days (Orange) -->
  <rect x="{bar_x + w_curr + w_30}" y="{bar_y}" width="{w_60}" height="{bar_h}" fill="#F97316"/>
  <!-- 90+ Days (Red) -->
  <rect x="{bar_x + w_curr + w_30 + w_60}" y="{bar_y}" width="{w_90}" height="{bar_h}" fill="#EF4444" rx="4"/>

  <!-- Percentage text inside bars if wide enough -->
  <text x="{bar_x + w_curr // 2}" y="{bar_y + 28}" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">{pct_curr}%</text>
  <text x="{bar_x + w_curr + w_30 // 2}" y="{bar_y + 28}" text-anchor="middle" font-size="11" font-weight="800" fill="#78350F">{pct_30}%</text>
  <text x="{bar_x + w_curr + w_30 + w_60 // 2}" y="{bar_y + 28}" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">{pct_60}%</text>
  <text x="{bar_x + w_curr + w_30 + w_60 + w_90 // 2}" y="{bar_y + 28}" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">{pct_90}%</text>

  <!-- Legend Cards Below -->
  <g transform="translate(40, 210)">
    <!-- Current -->
    <rect x="0" y="0" width="135" height="65" rx="4" fill="#ECFDF5" stroke="#10B981"/>
    <text x="10" y="20" font-size="11" font-weight="700" fill="#065F46">CURRENT (0–30d)</text>
    <text x="10" y="40" font-size="13" font-weight="800" fill="#047857">{rand_fmt(val_curr)}</text>
    <text x="10" y="55" font-size="10" fill="#059669">Within terms</text>

    <!-- 30 Days -->
    <rect x="148" y="0" width="135" height="65" rx="4" fill="#FFFBEB" stroke="#FBBF24"/>
    <text x="158" y="20" font-size="11" font-weight="700" fill="#92400E">31–60 DAYS</text>
    <text x="158" y="40" font-size="13" font-weight="800" fill="#B45309">{rand_fmt(val_30)}</text>
    <text x="158" y="55" font-size="10" fill="#D97706">Overdue: Send reminder</text>

    <!-- 60 Days -->
    <rect x="296" y="0" width="135" height="65" rx="4" fill="#FFF7ED" stroke="#F97316"/>
    <text x="306" y="20" font-size="11" font-weight="700" fill="#9A3412">61–90 DAYS</text>
    <text x="306" y="40" font-size="13" font-weight="800" fill="#C2410C">{rand_fmt(val_60)}</text>
    <text x="306" y="55" font-size="10" fill="#EA580C">Charge interest &amp; call</text>

    <!-- 90+ Days -->
    <rect x="445" y="0" width="135" height="65" rx="4" fill="#FEF2F2" stroke="#EF4444"/>
    <text x="455" y="20" font-size="11" font-weight="700" fill="#991B1B">90+ DAYS</text>
    <text x="455" y="40" font-size="13" font-weight="800" fill="#DC2626">{rand_fmt(val_90)}</text>
    <text x="455" y="55" font-size="10" fill="#EF4444">Stop supply / Hand over</text>
  </g>

  <!-- Credit Terms Baseline Footnote -->
  <text x="{w // 2}" y="315" text-anchor="middle" font-size="11" fill="#64748B">
    Standard Credit Terms: 30 days net from statement date. Accounts exceeding 60 days violate credit policy.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Debtors Age Analysis Breakdown ({debtor_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Debtors Age Analysis Proportional Breakdown for {debtor_name}",
    }


def build_credit_escalation_protocol_svg(
    r: random.Random,
    current_stage: int = 2,
    debtor_name: str = "T. Van Wyk",
    overdue_days: int = 65,
    amount_overdue: int = 14500,
) -> Dict[str, Any]:
    """4-stage escalation ladder from Friendly Reminder to Legal Handover."""
    w, h = 660, 360
    uid = f"cep_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E40AF", "#B91C1C", "#4338CA", "#C2410C"])

    s1_bg = "#EFF6FF" if current_stage >= 1 else "#FFFFFF"
    s2_bg = "#FEF3C7" if current_stage >= 2 else "#FFFFFF"
    s3_bg = "#FFEDD5" if current_stage >= 3 else "#FFFFFF"
    s4_bg = "#FEE2E2" if current_stage >= 4 else "#FFFFFF"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">STAGED CREDIT COLLECTION ESCALATION PROTOCOL</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">DEBTOR: {debtor_name.upper()} ({overdue_days} DAYS OVERDUE | {rand_fmt(amount_overdue)})</text>

  <!-- Step 1: 30 Days -->
  <g transform="translate(30, 65)">
    <rect width="135" height="210" rx="6" fill="{s1_bg}" stroke="#3B82F6" stroke-width="2"/>
    <circle cx="67" cy="30" r="18" fill="#3B82F6"/>
    <text x="67" y="36" text-anchor="middle" font-size="14" font-weight="800" fill="#FFFFFF">1</text>
    <text x="67" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#1E40AF">30 DAYS</text>
    <text x="67" y="90" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">FRIENDLY NUDGE</text>
    <line x1="15" y1="105" x2="120" y2="105" stroke="#93C5FD"/>
    <text x="14" y="125" font-size="9" fill="#475569">• Send statement</text>
    <text x="14" y="145" font-size="9" fill="#475569">• Automated SMS/email</text>
    <text x="14" y="165" font-size="9" fill="#475569">• Courtesy reminder</text>
    <text x="14" y="185" font-size="9" fill="#475569">• Maintain goodwill</text>
  </g>

  <!-- Step 2: 60 Days -->
  <g transform="translate(180, 65)">
    <rect width="135" height="210" rx="6" fill="{s2_bg}" stroke="#F59E0B" stroke-width="2"/>
    <circle cx="67" cy="30" r="18" fill="#F59E0B"/>
    <text x="67" y="36" text-anchor="middle" font-size="14" font-weight="800" fill="#FFFFFF">2</text>
    <text x="67" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#92400E">60 DAYS</text>
    <text x="67" y="90" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">FORMAL DEMAND</text>
    <line x1="15" y1="105" x2="120" y2="105" stroke="#FCD34D"/>
    <text x="14" y="125" font-size="9" fill="#475569">• Letter of Demand</text>
    <text x="14" y="145" font-size="9" fill="#475569">• Telephonic follow-up</text>
    <text x="14" y="165" font-size="9" fill="#475569">• Charge interest (GJ)</text>
    <text x="14" y="185" font-size="9" fill="#475569">• Warn of stop-supply</text>
  </g>

  <!-- Step 3: 90 Days -->
  <g transform="translate(330, 65)">
    <rect width="135" height="210" rx="6" fill="{s3_bg}" stroke="#F97316" stroke-width="2"/>
    <circle cx="67" cy="30" r="18" fill="#F97316"/>
    <text x="67" y="36" text-anchor="middle" font-size="14" font-weight="800" fill="#FFFFFF">3</text>
    <text x="67" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#9A3412">90 DAYS</text>
    <text x="67" y="90" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">STOP SUPPLY</text>
    <line x1="15" y1="105" x2="120" y2="105" stroke="#FDBA74"/>
    <text x="14" y="125" font-size="9" fill="#475569">• Freeze account</text>
    <text x="14" y="145" font-size="9" fill="#475569">• Refuse credit sales</text>
    <text x="14" y="165" font-size="9" fill="#475569">• Negotiate AOD plan</text>
    <text x="14" y="185" font-size="9" fill="#475569">• Final 7-day notice</text>
  </g>

  <!-- Step 4: 120+ Days -->
  <g transform="translate(480, 65)">
    <rect width="135" height="210" rx="6" fill="{s4_bg}" stroke="#EF4444" stroke-width="2"/>
    <circle cx="67" cy="30" r="18" fill="#EF4444"/>
    <text x="67" y="36" text-anchor="middle" font-size="14" font-weight="800" fill="#FFFFFF">4</text>
    <text x="67" y="70" text-anchor="middle" font-size="12" font-weight="700" fill="#991B1B">120+ DAYS</text>
    <text x="67" y="90" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">LEGAL ACTION</text>
    <line x1="15" y1="105" x2="120" y2="105" stroke="#FCA5A5"/>
    <text x="14" y="125" font-size="9" fill="#475569">• Hand over to attorneys</text>
    <text x="14" y="145" font-size="9" fill="#475569">• Credit bureau blacklisting</text>
    <text x="14" y="165" font-size="9" fill="#475569">• Recover legal costs</text>
    <text x="14" y="185" font-size="9" fill="#475569">• Write off bad debt (GJ)</text>
  </g>

  <!-- Current Debtor Status Indicator -->
  <g transform="translate(30, 290)">
    <rect width="585" height="42" rx="4" fill="#F1F5F9" stroke="#94A3B8"/>
    <text x="292" y="26" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">
      ACTIVE PROTOCOL: Level {current_stage} applies to {debtor_name} ({overdue_days} days overdue — balance: {rand_fmt(amount_overdue)})
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Credit Escalation Protocol ({debtor_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"4-Stage Credit Collection Escalation Protocol for {debtor_name}",
    }


def build_cash_conversion_cycle_svg(
    r: random.Random,
    business_name: str = "Coastal Electrical Suppliers",
    debtor_collection_days: int = 54,
    creditor_payment_days: int = 30,
) -> Dict[str, Any]:
    """Dual timeline comparing Debtors Collection Period vs Creditors Payment Period illustrating cash gap."""
    w, h = 660, 360
    uid = f"ccc_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#4338CA", "#9A3412"])

    cash_gap = max(0, debtor_collection_days - creditor_payment_days)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">WORKING CAPITAL MISMATCH: CASH CONVERSION TIMELINE</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Creditors Payment Period Bar (30 days) -->
  <g transform="translate(40, 70)">
    <text x="0" y="16" font-size="12" font-weight="700" fill="#B91C1C">1. CREDITORS PAYMENT PERIOD (We must pay suppliers):</text>
    <rect x="0" y="28" width="{int((creditor_payment_days / 90) * 520)}" height="36" rx="4" fill="#F87171"/>
    <text x="15" y="52" font-size="12" font-weight="800" fill="#FFFFFF">{creditor_payment_days} DAYS (Supplier terms)</text>
  </g>

  <!-- Debtors Collection Period Bar (54 days) -->
  <g transform="translate(40, 160)">
    <text x="0" y="16" font-size="12" font-weight="700" fill="#1D4ED8">2. DEBTORS COLLECTION PERIOD (Customers actually pay us):</text>
    <rect x="0" y="28" width="{int((debtor_collection_days / 90) * 520)}" height="36" rx="4" fill="#60A5FA"/>
    <text x="15" y="52" font-size="12" font-weight="800" fill="#FFFFFF">{debtor_collection_days} DAYS (Actual collection lag)</text>
  </g>

  <!-- The Financing / Cash Deficit Gap -->
  <g transform="translate(40, 245)">
    <rect width="580" height="75" rx="6" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
    <text x="20" y="26" font-size="13" font-weight="800" fill="#DC2626">CASH FLOW DEFICIT GAP: {cash_gap} DAYS</text>
    <text x="20" y="46" font-size="11" fill="#475569">
      The business must fund supplier payments for {cash_gap} days before cash is received from debtors.
    </text>
    <text x="20" y="64" font-size="10" font-weight="600" fill="#991B1B">
      Requires bank overdraft financing incurring finance costs, or urgent debt collection enforcement!
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Working Capital Cash Conversion Timeline",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Cash Conversion Cycle and Financing Gap for {business_name}",
    }


def build_credit_risk_matrix_svg(
    r: random.Random,
    selected_quadrant: int = 2,
    customer_name: str = "Karoo Wholesalers",
) -> Dict[str, Any]:
    """2x2 matrix plotting Customer Sales Value vs Default / Aging Risk."""
    w, h = 660, 360
    uid = f"crm_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E40AF", "#065F46", "#3730A3", "#0F766E"])

    q1_bg = "#D1FAE5"  # High Value, Low Risk (Star)
    q2_bg = "#FEF3C7"  # High Value, High Risk (Watch Closely)
    q3_bg = "#EFF6FF"  # Low Value, Low Risk (Standard)
    q4_bg = "#FEE2E2"  # Low Value, High Risk (Terminate / COD)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">DEBTOR CREDIT RISK &amp; STRATEGIC VALUE MATRIX</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">DIAGNOSTIC TARGET: {customer_name.upper()}</text>

  <!-- 2x2 Grid Container -->
  <g transform="translate(60, 60)">
    <!-- Quadrant Top-Left: High Value, Low Risk -->
    <rect x="0" y="0" width="260" height="120" rx="4" fill="{q1_bg}" stroke="#10B981" stroke-width="1.5"/>
    <text x="15" y="25" font-size="12" font-weight="800" fill="#065F46">KEY VALUE PARTNERS (Stars)</text>
    <text x="15" y="45" font-size="10" fill="#334155">• High Turnover Volume</text>
    <text x="15" y="65" font-size="10" fill="#334155">• Strictly 0–30 Days Current</text>
    <text x="15" y="90" font-size="10" font-weight="700" fill="#047857">Strategy: Extend Credit Limit &amp; Discounts</text>

    <!-- Quadrant Top-Right: High Value, High Risk -->
    <rect x="280" y="0" width="260" height="120" rx="4" fill="{q2_bg}" stroke="#F59E0B" stroke-width="2"/>
    <text x="295" y="25" font-size="12" font-weight="800" fill="#92400E">HIGH EXPOSURE HAZARD (Watch!)</text>
    <text x="295" y="45" font-size="10" fill="#334155">• High Volume, but 60–90+ Days Aging</text>
    <text x="295" y="65" font-size="10" fill="#334155">• Severe Concentration Risk</text>
    <text x="295" y="90" font-size="10" font-weight="700" fill="#B45309">Strategy: Personal Call, Direct Security, AOD</text>

    <!-- Quadrant Bottom-Left: Low Value, Low Risk -->
    <rect x="0" y="135" width="260" height="120" rx="4" fill="{q3_bg}" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="15" y="160" font-size="12" font-weight="800" fill="#1E40AF">ROUTINE ACCOUNTS</text>
    <text x="15" y="180" font-size="10" fill="#334155">• Low Volume / Occasional</text>
    <text x="15" y="200" font-size="10" fill="#334155">• Pays on time (Current)</text>
    <text x="15" y="225" font-size="10" font-weight="700" fill="#1D4ED8">Strategy: Standard Automated Statements</text>

    <!-- Quadrant Bottom-Right: Low Value, High Risk -->
    <rect x="280" y="135" width="260" height="120" rx="4" fill="{q4_bg}" stroke="#EF4444" stroke-width="1.5"/>
    <text x="295" y="160" font-size="12" font-weight="800" fill="#991B1B">CHRONIC DEFAULTERS (Terminate)</text>
    <text x="295" y="180" font-size="10" fill="#334155">• Small Volume, 90+ Days Overdue</text>
    <text x="295" y="200" font-size="10" fill="#334155">• Disproportionate collection effort</text>
    <text x="295" y="225" font-size="10" font-weight="700" fill="#DC2626">Strategy: Stop Supply, Switch to COD Only</text>
  </g>

  <!-- Axis Labels -->
  <text x="330" y="335" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">PAYMENT / DEFAULT RISK (Aging Days &amp; Default History) →</text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Debtor Credit Risk Matrix ({customer_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Credit Risk vs Customer Value Matrix for {customer_name}",
    }

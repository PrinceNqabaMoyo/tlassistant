"""Grade 10 Accounting: Budgeting Common Utilities & SVG Builders.

Provides:
- Authentic South African currency and percentage formatting
- 4 publication-grade vector SVG visual diagrams for Master Budget hierarchy, Cash Budget flows,
  Debtors' Collection schedules, and Budget vs Actual variance analysis
- Standardized question assembly complying with the 6-Pillar Generator Contract.
"""

from __future__ import annotations

import html
import random
from typing import Any, Dict, List, Optional, Tuple, TypeVar

T = TypeVar("T")


def pick(r: random.Random, items: List[T]) -> T:
    """Deterministically pick one item from a list using the provided RNG."""
    return items[r.randint(0, len(items) - 1)]


def rand_fmt(val: float | int) -> str:
    """Format an amount in South African Rands with spaces as thousands separator."""
    rounded = int(round(val))
    if rounded < 0:
        return f"-R{abs(rounded):,}".replace(",", " ")
    return f"R{rounded:,}".replace(",", " ")


def pct_fmt(val: float | int) -> str:
    """Format a percentage with South African comma decimal separator if fractional."""
    if isinstance(val, int) or val == int(val):
        return f"{int(val)}%"
    return f"{str(round(val, 2)).replace('.', ',')}%"


BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Sibusiso Fresh Mart", "Sibusiso Dlamini", "Fresh fruit, vegetables & grocery retailer"),
    ("Vhembe Stationery Shop", "Rendani Mudau", "School & commercial stationery retailer"),
    ("Sunrise Bakery & Cafe", "Nthabiseng Pillay", "Artisan bakery & coffee takeaway"),
    ("Karoo Cycle & Sport Repair", "Johan Botha", "Bicycles, spares & outdoor equipment"),
    ("Zululand Hardware Supplies", "Bheki Khumalo", "Timber, building materials & tools"),
    ("Highveld Fashion Boutique", "Lerato Molefe", "Ladies clothing & apparel retailer"),
    ("Namaqua Auto Spares", "Pieter van Zyl", "Motor vehicle parts & lubricants"),
    ("Golden Mile Books & Gifts", "Farouk Cassim", "Books, greeting cards & gifts"),
    ("Maluti Trek Outfitters", "Thabo Mokoena", "Hiking equipment & camping accessories"),
    ("Atlantic Seafood Emporium", "David de Villiers", "Fresh seafood & wholesale frozen goods"),
]

MONTHS_SEQUENCE: List[str] = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
]


def make_hints(t1: str, t2: str, t3: str) -> List[Dict[str, str]]:
    """Deterministic 3-tier hints complying with the CAPS contract."""
    return [
        {"tier": 1, "title": "Conceptual Framework", "content": t1},
        {"tier": 2, "title": "Procedural Guidance", "content": t2},
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Distinguish cash inflows/outflows in the Cash Budget from non-cash items like depreciation and bad debts."},
    ]


def finish(
    subskill: str,
    question_text: str,
    options: List[str],
    answer_idx: int,
    worked_solution: str,
    hints: List[Dict[str, str]],
    diagram_spec: Dict[str, Any],
    marks: int = 4,
    misconception_tags: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Assembles a standard 6-pillar compliant MCQ question dict."""
    correct_option = options[answer_idx]
    canonical_steps = [
        f"Step {i+1}: {step.strip()}"
        for i, step in enumerate(worked_solution.split("\n"))
        if step.strip() and not step.strip().startswith("#")
    ]
    if not canonical_steps:
        canonical_steps = [f"Direct solution: {correct_option}"]

    return {
        "subskill": subskill,
        "mode": "compound",
        "question_type": "multiple_choice",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct_option,
        "answer_index": answer_idx,
        "marks": marks,
        "term": 4,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 4,
        "hints": hints,
        "diagram_spec": diagram_spec,
        "worked_solution": worked_solution,
        "canonical_solution": {
            "steps": canonical_steps,
            "final_answer": correct_option,
        },
        "misconception_tags": misconception_tags or ["budgeting", "cash_budget"],
    }


# ============================================================================
# 4 PUBLICATION-GRADE VECTOR SVG BUILDERS (VECTOR_2D_OR_GRAPH)
# ============================================================================

def build_master_budget_hierarchy_svg(
    r: random.Random,
    highlight_branch: str = "all",
) -> Dict[str, Any]:
    """Visual hierarchy tree showing the Master Budget splitting into Operating and Financial budgets."""
    w, h = 640, 360
    uid = f"mb_hier_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    svg = f"""<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="font-family:'Segoe UI',system-ui,sans-serif;background:#F8FAFC;border:1px solid #CBD5E1;border-radius:8px;">
  <!-- seed_entropy:{uid} -->
  <defs>
    <filter id="shadow" x="-5%" y="-5%" width="115%" height="115%">
      <feDropShadow dx="1" dy="2" stdDeviation="2" flood-color="#000000" flood-opacity="0.08"/>
    </filter>
  </defs>

  <!-- Header Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="#0F172A" />
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">THE MASTER BUDGET ARCHITECTURE</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#94A3B8">CAPS Accounting Grade 10</text>

  <!-- Level 1: Master Budget Root -->
  <g filter="url(#shadow)">
    <rect x="{w/2 - 110}" y="56" width="220" height="42" rx="8" fill="#1E293B" stroke="#0F172A" stroke-width="2" />
    <text x="{w/2}" y="76" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">MASTER BUDGET</text>
    <text x="{w/2}" y="90" text-anchor="middle" font-size="10" font-weight="600" fill="#38BDF8">Comprehensive Consolidated Plan</text>
  </g>

  <!-- Branches Downward -->
  <line x1="{w/2}" y1="98" x2="{w/2}" y2="120" stroke="#64748B" stroke-width="2" />
  <line x1="160" y1="120" x2="480" y2="120" stroke="#64748B" stroke-width="2" />
  <line x1="160" y1="120" x2="160" y2="140" stroke="#64748B" stroke-width="2" />
  <line x1="480" y1="120" x2="480" y2="140" stroke="#64748B" stroke-width="2" />

  <!-- Level 2: Operating Budget (Left) -->
  <g filter="url(#shadow)">
    <rect x="50" y="140" width="220" height="40" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2" />
    <text x="160" y="158" text-anchor="middle" font-size="12" font-weight="700" fill="#1E3A8A">OPERATING BUDGETS</text>
    <text x="160" y="172" text-anchor="middle" font-size="10" fill="#2563EB">Focus on Operational Profitability</text>
  </g>

  <!-- Level 2: Financial Budget (Right) -->
  <g filter="url(#shadow)">
    <rect x="370" y="140" width="220" height="40" rx="6" fill="#ECFDF5" stroke="#059669" stroke-width="2" />
    <text x="480" y="158" text-anchor="middle" font-size="12" font-weight="700" fill="#065F46">FINANCIAL BUDGETS</text>
    <text x="480" y="172" text-anchor="middle" font-size="10" fill="#059669">Focus on Solvency &amp; Liquidity</text>
  </g>

  <!-- Sub-nodes under Operating Budgets -->
  <line x1="160" y1="180" x2="160" y2="200" stroke="#2563EB" stroke-width="1.5" />
  <line x1="70" y1="200" x2="250" y2="200" stroke="#2563EB" stroke-width="1.5" />

  <!-- Sales Budget -->
  <rect x="40" y="210" width="110" height="34" rx="4" fill="#FFFFFF" stroke="#3B82F6" />
  <text x="95" y="226" text-anchor="middle" font-size="10" font-weight="700" fill="#1E293B">Sales Budget</text>
  <text x="95" y="238" text-anchor="middle" font-size="9" fill="#64748B">Volume &amp; Turnover</text>
  <line x1="95" y1="200" x2="95" y2="210" stroke="#2563EB" stroke-width="1.5" />

  <!-- Purchases Budget -->
  <rect x="165" y="210" width="110" height="34" rx="4" fill="#FFFFFF" stroke="#3B82F6" />
  <text x="220" y="226" text-anchor="middle" font-size="10" font-weight="700" fill="#1E293B">Purchases Budget</text>
  <text x="220" y="238" text-anchor="middle" font-size="9" fill="#64748B">Cost of Sales Stock</text>
  <line x1="220" y1="200" x2="220" y2="210" stroke="#2563EB" stroke-width="1.5" />

  <!-- Operating Expenses Budget -->
  <rect x="100" y="260" width="120" height="34" rx="4" fill="#FFFFFF" stroke="#3B82F6" />
  <text x="160" y="276" text-anchor="middle" font-size="10" font-weight="700" fill="#1E293B">Expenses Budget</text>
  <text x="160" y="288" text-anchor="middle" font-size="9" fill="#64748B">Salaries, Rent, Rates</text>

  <!-- Budgeted Income Statement Output -->
  <rect x="60" y="310" width="200" height="32" rx="5" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.8" />
  <text x="160" y="330" text-anchor="middle" font-size="11" font-weight="800" fill="#1E3A8A">Budgeted Income Statement</text>

  <!-- Sub-nodes under Financial Budgets -->
  <line x1="480" y1="180" x2="480" y2="200" stroke="#059669" stroke-width="1.5" />
  <line x1="390" y1="200" x2="570" y2="200" stroke="#059669" stroke-width="1.5" />

  <!-- Capital Budget -->
  <rect x="360" y="210" width="110" height="34" rx="4" fill="#FFFFFF" stroke="#10B981" />
  <text x="415" y="226" text-anchor="middle" font-size="10" font-weight="700" fill="#1E293B">Capital Budget</text>
  <text x="415" y="238" text-anchor="middle" font-size="9" fill="#64748B">Fixed Asset Outlay</text>
  <line x1="415" y1="200" x2="415" y2="210" stroke="#059669" stroke-width="1.5" />

  <!-- Financing Budget -->
  <rect x="485" y="210" width="115" height="34" rx="4" fill="#FFFFFF" stroke="#10B981" />
  <text x="542" y="226" text-anchor="middle" font-size="10" font-weight="700" fill="#1E293B">Financing Budget</text>
  <text x="542" y="238" text-anchor="middle" font-size="9" fill="#64748B">Loans &amp; Overdraft</text>
  <line x1="542" y1="200" x2="542" y2="210" stroke="#059669" stroke-width="1.5" />

  <!-- Cash Budget (Core Highlight) -->
  <rect x="420" y="260" width="120" height="34" rx="4" fill="#FEF3C7" stroke="#D97706" stroke-width="1.8" />
  <text x="480" y="276" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">CASH BUDGET</text>
  <text x="480" y="288" text-anchor="middle" font-size="9" fill="#92400E">Receipts vs Payments</text>

  <!-- Budgeted Balance Sheet Output -->
  <rect x="380" y="310" width="200" height="32" rx="5" fill="#D1FAE5" stroke="#047857" stroke-width="1.8" />
  <text x="480" y="330" text-anchor="middle" font-size="11" font-weight="800" fill="#065F46">Budgeted Balance Sheet</text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Master Budget Hierarchy",
        "seed_entropy": r.randint(1000, 9999),
        "uid": uid,
    }


def build_cash_budget_flow_svg(
    r: random.Random,
    month_name: str = "October",
    receipts_amt: int = 150000,
    payments_amt: int = 120000,
    opening_bank: int = 25000,
) -> Dict[str, Any]:
    """3-section cash budget architecture: Receipts, Payments, Net Cash Flow, and Bank balances."""
    w, h = 640, 360
    uid = f"cb_flow_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])
    net_surplus = receipts_amt - payments_amt
    closing_bank = opening_bank + net_surplus

    svg = f"""<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="font-family:'Segoe UI',system-ui,sans-serif;background:#F8FAFC;border:1px solid #CBD5E1;border-radius:8px;">
  <!-- seed_entropy:{uid} -->
  <!-- Header Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="#0F172A" />
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">CASH BUDGET ARCHITECTURE: {month_name.upper()}</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#94A3B8">3-Part Financial Framework</text>

  <!-- Section 1: Cash Receipts (Inflow) -->
  <g transform="translate(30, 60)">
    <rect x="0" y="0" width="175" height="180" rx="8" fill="#FFFFFF" stroke="#10B981" stroke-width="2" />
    <rect x="0" y="0" width="175" height="34" rx="8" fill="#10B981" />
    <text x="87" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">1. CASH RECEIPTS</text>

    <!-- Itemised Pills -->
    <rect x="12" y="46" width="150" height="22" rx="4" fill="#F0FDF4" />
    <text x="18" y="61" font-size="10" fill="#166534">Cash Sales</text>

    <rect x="12" y="74" width="150" height="22" rx="4" fill="#F0FDF4" />
    <text x="18" y="89" font-size="10" fill="#166534">Receipts from Debtors</text>

    <rect x="12" y="102" width="150" height="22" rx="4" fill="#F0FDF4" />
    <text x="18" y="117" font-size="10" fill="#166534">Rent Income / Interest</text>

    <!-- Total Inflows Banner -->
    <rect x="10" y="136" width="155" height="32" rx="6" fill="#DCFCE7" stroke="#10B981" />
    <text x="87" y="156" text-anchor="middle" font-size="12" font-weight="800" fill="#15803D">Total: {rand_fmt(receipts_amt)}</text>
  </g>

  <!-- Minus Sign -->
  <text x="220" y="155" text-anchor="middle" font-size="28" font-weight="900" fill="#64748B">-</text>

  <!-- Section 2: Cash Payments (Outflow) -->
  <g transform="translate(235, 60)">
    <rect x="0" y="0" width="175" height="180" rx="8" fill="#FFFFFF" stroke="#EF4444" stroke-width="2" />
    <rect x="0" y="0" width="175" height="34" rx="8" fill="#EF4444" />
    <text x="87" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">2. CASH PAYMENTS</text>

    <!-- Itemised Pills -->
    <rect x="12" y="46" width="150" height="22" rx="4" fill="#FEF2F2" />
    <text x="18" y="61" font-size="10" fill="#991B1B">Payments to Creditors</text>

    <rect x="12" y="74" width="150" height="22" rx="4" fill="#FEF2F2" />
    <text x="18" y="89" font-size="10" fill="#991B1B">Salaries, Rent, Rates</text>

    <rect x="12" y="102" width="150" height="22" rx="4" fill="#FEF2F2" />
    <text x="18" y="117" font-size="10" fill="#991B1B">Cash Purchases / Loan</text>

    <!-- Total Outflows Banner -->
    <rect x="10" y="136" width="155" height="32" rx="6" fill="#FEE2E2" stroke="#EF4444" />
    <text x="87" y="156" text-anchor="middle" font-size="12" font-weight="800" fill="#B91C1C">Total: {rand_fmt(payments_amt)}</text>
  </g>

  <!-- Equals Sign -->
  <text x="425" y="155" text-anchor="middle" font-size="28" font-weight="900" fill="#64748B">=</text>

  <!-- Section 3: Net Cash Surplus / Deficit & Bank -->
  <g transform="translate(440, 60)">
    <rect x="0" y="0" width="170" height="180" rx="8" fill="#FFFFFF" stroke="#3B82F6" stroke-width="2" />
    <rect x="0" y="0" width="170" height="34" rx="8" fill="#3B82F6" />
    <text x="85" y="22" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">3. CASH POSITION</text>

    <text x="15" y="55" font-size="10" font-weight="600" fill="#64748B">Net Cash Flow:</text>
    <rect x="10" y="62" width="150" height="26" rx="4" fill="#EFF6FF" stroke="#93C5FD" />
    <text x="85" y="80" text-anchor="middle" font-size="12" font-weight="800" fill="{('#1D4ED8' if net_surplus >= 0 else '#DC2626')}">{rand_fmt(net_surplus)}</text>

    <text x="15" y="104" font-size="10" font-weight="600" fill="#64748B">Opening Bank:</text>
    <text x="155" y="104" text-anchor="end" font-size="10" font-weight="700" fill="#0F172A">{rand_fmt(opening_bank)}</text>

    <!-- Closing Bank Banner -->
    <rect x="10" y="125" width="150" height="42" rx="6" fill="#1E293B" />
    <text x="85" y="143" text-anchor="middle" font-size="10" font-weight="600" fill="#94A3B8">Closing Bank Balance</text>
    <text x="85" y="160" text-anchor="middle" font-size="13" font-weight="800" fill="{('#34D399' if closing_bank >= 0 else '#F87171')}">{rand_fmt(closing_bank)}</text>
  </g>

  <!-- Non-Cash Exclusion Warning Footer -->
  <rect x="25" y="265" width="{w - 50}" height="75" rx="6" fill="#FFFBEB" stroke="#FCD34D" />
  <text x="40" y="286" font-size="11" font-weight="800" fill="#92400E">CRITICAL CASH BUDGET FILTER (NON-CASH EXPENSES EXCLUDED):</text>
  <text x="40" y="306" font-size="10" fill="#78350F">- Depreciation, Bad debts written off, Discounts allowed/received, and Stock deficits are STRICTLY EXCLUDED.</text>
  <text x="40" y="324" font-size="10" fill="#78350F">- Only actual physical or electronic cash movements (Receipts and Payments) appear in the Cash Budget.</text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Cash Budget Structure",
        "month": month_name,
        "receipts": receipts_amt,
        "payments": payments_amt,
        "surplus": net_surplus,
        "opening_bank": opening_bank,
        "closing_bank": closing_bank,
        "seed_entropy": r.randint(1000, 9999),
        "uid": uid,
    }


def build_debtors_collection_schedule_svg(
    r: random.Random,
    month_name: str = "October",
    credit_sales: int = 100000,
    pct_m0: int = 30,
    pct_m1: int = 50,
    pct_m2: int = 18,
    pct_bad: int = 2,
    discount_pct: int = 5,
) -> Dict[str, Any]:
    """Visual waterfall timeline illustrating debtors collection percentages and settlement discounts."""
    w, h = 640, 360
    uid = f"dcs_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    # Calculations
    m0_gross = credit_sales * (pct_m0 / 100)
    discount_val = m0_gross * (discount_pct / 100)
    m0_net = m0_gross - discount_val
    m1_val = credit_sales * (pct_m1 / 100)
    m2_val = credit_sales * (pct_m2 / 100)
    bad_val = credit_sales * (pct_bad / 100)

    svg = f"""<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="font-family:'Segoe UI',system-ui,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;">
  <!-- seed_entropy:{uid} -->
  <!-- Header Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="#0F172A" />
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">DEBTORS' COLLECTION SCHEDULE: {month_name.upper()} SALES</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#94A3B8">Credit Sales: {rand_fmt(credit_sales)}</text>

  <!-- Timeline Track -->
  <rect x="40" y="65" width="560" height="24" rx="4" fill="#E2E8F0" />

  <!-- Bar 1: Month 0 (Current Month) -->
  <rect x="40" y="65" width="{560 * (pct_m0/100)}" height="24" rx="4" fill="#3B82F6" />
  <text x="{40 + (560 * (pct_m0/100))/2}" y="81" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">{pct_m0}% Month 0</text>

  <!-- Bar 2: Month 1 (30 Days) -->
  <rect x="{40 + 560 * (pct_m0/100)}" y="65" width="{560 * (pct_m1/100)}" height="24" fill="#10B981" />
  <text x="{40 + 560 * (pct_m0/100) + (560 * (pct_m1/100))/2}" y="81" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">{pct_m1}% Month 1 (30 days)</text>

  <!-- Bar 3: Month 2 (60 Days) -->
  <rect x="{40 + 560 * ((pct_m0 + pct_m1)/100)}" y="65" width="{560 * (pct_m2/100)}" height="24" fill="#F59E0B" />
  <text x="{40 + 560 * ((pct_m0 + pct_m1)/100) + (560 * (pct_m2/100))/2}" y="81" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">{pct_m2}% Month 2</text>

  <!-- Bar 4: Bad Debts -->
  <rect x="{40 + 560 * ((pct_m0 + pct_m1 + pct_m2)/100)}" y="65" width="{560 * (pct_bad/100)}" height="24" rx="4" fill="#EF4444" />
  <text x="{580}" y="81" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">{pct_bad}%</text>

  <!-- Card Breakdown Grid -->
  <!-- Card 1: Month 0 Collections -->
  <g transform="translate(40, 110)">
    <rect x="0" y="0" width="130" height="150" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5" />
    <text x="65" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#1E40AF">Month of Sale</text>
    <text x="65" y="42" text-anchor="middle" font-size="10" fill="#64748B">{pct_m0}% of {rand_fmt(credit_sales)}</text>
    <text x="65" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">{rand_fmt(m0_gross)}</text>
    <line x1="10" y1="72" x2="120" y2="72" stroke="#CBD5E1" />
    <text x="65" y="88" text-anchor="middle" font-size="9" fill="#DC2626">Less {discount_pct}% Discount:</text>
    <text x="65" y="104" text-anchor="middle" font-size="10" font-weight="700" fill="#DC2626">-{rand_fmt(discount_val)}</text>
    <rect x="10" y="115" width="110" height="26" rx="4" fill="#3B82F6" />
    <text x="65" y="132" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">{rand_fmt(m0_net)}</text>
  </g>

  <!-- Card 2: Month 1 Collections -->
  <g transform="translate(185, 110)">
    <rect x="0" y="0" width="130" height="150" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1.5" />
    <text x="65" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#166534">Month 1 (30 Days)</text>
    <text x="65" y="42" text-anchor="middle" font-size="10" fill="#64748B">{pct_m1}% of {rand_fmt(credit_sales)}</text>
    <text x="65" y="70" text-anchor="middle" font-size="14" font-weight="800" fill="#15803D">{rand_fmt(m1_val)}</text>
    <text x="65" y="95" text-anchor="middle" font-size="9" fill="#475569">No settlement discount</text>
    <rect x="10" y="115" width="110" height="26" rx="4" fill="#10B981" />
    <text x="65" y="132" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">{rand_fmt(m1_val)}</text>
  </g>

  <!-- Card 3: Month 2 Collections -->
  <g transform="translate(330, 110)">
    <rect x="0" y="0" width="130" height="150" rx="6" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5" />
    <text x="65" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#92400E">Month 2 (60 Days)</text>
    <text x="65" y="42" text-anchor="middle" font-size="10" fill="#64748B">{pct_m2}% of {rand_fmt(credit_sales)}</text>
    <text x="65" y="70" text-anchor="middle" font-size="14" font-weight="800" fill="#B45309">{rand_fmt(m2_val)}</text>
    <text x="65" y="95" text-anchor="middle" font-size="9" fill="#475569">Overdue follow-up</text>
    <rect x="10" y="115" width="110" height="26" rx="4" fill="#F59E0B" />
    <text x="65" y="132" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">{rand_fmt(m2_val)}</text>
  </g>

  <!-- Card 4: Bad Debts Written Off -->
  <g transform="translate(475, 110)">
    <rect x="0" y="0" width="125" height="150" rx="6" fill="#FEF2F2" stroke="#EF4444" stroke-width="1.5" />
    <text x="62" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#991B1B">Bad Debts</text>
    <text x="62" y="42" text-anchor="middle" font-size="10" fill="#64748B">{pct_bad}% of {rand_fmt(credit_sales)}</text>
    <text x="62" y="70" text-anchor="middle" font-size="14" font-weight="800" fill="#B91C1C">{rand_fmt(bad_val)}</text>
    <text x="62" y="95" text-anchor="middle" font-size="9" fill="#991B1B">EXCLUDED from Cash</text>
    <rect x="10" y="115" width="105" height="26" rx="4" fill="#EF4444" />
    <text x="62" y="132" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">Non-Cash Loss</text>
  </g>

  <!-- Summary Footer -->
  <rect x="40" y="280" width="560" height="60" rx="6" fill="#0F172A" />
  <text x="60" y="304" font-size="11" font-weight="700" fill="#38BDF8">TOTAL CASH COLLECTED ACROSS ALL MONTHS: {rand_fmt(m0_net + m1_val + m2_val)}</text>
  <text x="60" y="324" font-size="10" fill="#94A3B8">Cash received = Gross Credit Sales less Settlement Discount ({rand_fmt(discount_val)}) less Bad Debts ({rand_fmt(bad_val)})</text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Debtors Collection Schedule",
        "sales": credit_sales,
        "m0_collected": m0_net,
        "m1_collected": m1_val,
        "m2_collected": m2_val,
        "bad_debts": bad_val,
        "seed_entropy": r.randint(1000, 9999),
        "uid": uid,
    }


def build_budget_variance_waterfall_svg(
    r: random.Random,
    item_name: str = "Sales Revenue",
    budgeted_val: int = 200000,
    actual_val: int = 180000,
    is_revenue: bool = True,
) -> Dict[str, Any]:
    """Side-by-side grouped bar chart comparing Budgeted vs Actual figures with variance indicator."""
    w, h = 640, 360
    uid = f"var_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    diff = actual_val - budgeted_val
    if is_revenue:
        is_fav = diff >= 0
    else:
        is_fav = diff <= 0

    var_status = "FAVOURABLE (F)" if is_fav else "UNFAVOURABLE (U)"
    status_color = "#059669" if is_fav else "#DC2626"

    max_val = max(budgeted_val, actual_val) * 1.2
    pw, ph = 380, 200
    ox, oy = 100, 280

    b_height = (budgeted_val / max_val) * ph
    a_height = (actual_val / max_val) * ph

    svg = f"""<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="font-family:'Segoe UI',system-ui,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;">
  <!-- seed_entropy:{uid} -->
  <!-- Header Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="#0F172A" />
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">BUDGET VS ACTUAL VARIANCE ANALYSIS: {item_name.upper()}</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#94A3B8">Control &amp; Variance Reporting</text>

  <!-- Axes -->
  <line x1="{ox}" y1="{oy}" x2="{ox + pw + 20}" y2="{oy}" stroke="#334155" stroke-width="2" />
  <line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy - ph - 20}" stroke="#334155" stroke-width="2" />

  <!-- Budget Bar (Blue) -->
  <rect x="{ox + 60}" y="{oy - b_height}" width="70" height="{b_height}" rx="4" fill="#3B82F6" stroke="#2563EB" stroke-width="1.5" />
  <text x="{ox + 95}" y="{oy - b_height - 10}" text-anchor="middle" font-size="11" font-weight="800" fill="#1E3A8A">{rand_fmt(budgeted_val)}</text>
  <text x="{ox + 95}" y="{oy + 22}" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">BUDGET</text>

  <!-- Actual Bar (Green if Fav, Red if Unfav) -->
  <rect x="{ox + 180}" y="{oy - a_height}" width="70" height="{a_height}" rx="4" fill="{status_color}" stroke="{status_color}" stroke-width="1.5" />
  <text x="{ox + 215}" y="{oy - a_height - 10}" text-anchor="middle" font-size="11" font-weight="800" fill="{status_color}">{rand_fmt(actual_val)}</text>
  <text x="{ox + 215}" y="{oy + 22}" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">ACTUAL</text>

  <!-- Variance Indicator Card -->
  <g transform="translate(390, 80)">
    <rect x="0" y="0" width="220" height="190" rx="8" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5" />
    <text x="110" y="26" text-anchor="middle" font-size="11" font-weight="700" fill="#64748B">VARIANCE AUDIT</text>

    <text x="20" y="55" font-size="11" fill="#475569">Variance Amount:</text>
    <rect x="15" y="65" width="190" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" />
    <text x="110" y="88" text-anchor="middle" font-size="15" font-weight="900" fill="{status_color}">{rand_fmt(abs(diff))}</text>

    <text x="20" y="122" font-size="11" fill="#475569">Variance Classification:</text>
    <rect x="15" y="132" width="190" height="34" rx="6" fill="{('#DCFCE7' if is_fav else '#FEE2E2')}" stroke="{status_color}" />
    <text x="110" y="154" text-anchor="middle" font-size="12" font-weight="800" fill="{status_color}">{var_status}</text>
  </g>

  <!-- Bottom Explanatory Strip -->
  <rect x="25" y="315" width="{w - 50}" height="32" rx="4" fill="#0F172A" />
  <text x="{w/2}" y="336" text-anchor="middle" font-size="11" font-weight="700" fill="#38BDF8">
    Variance Rule: {'Revenues exceeding budget are Favourable (F); shortfalls are Unfavourable (U).' if is_revenue else 'Expenses lower than budget are Favourable (F); overruns are Unfavourable (U).'}
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Budget Variance Analysis",
        "budgeted": budgeted_val,
        "actual": actual_val,
        "variance": diff,
        "status": var_status,
        "seed_entropy": r.randint(1000, 9999),
        "uid": uid,
    }

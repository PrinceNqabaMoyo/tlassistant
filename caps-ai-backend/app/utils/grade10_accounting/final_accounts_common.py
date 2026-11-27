"""Grade 10 Accounting: Financial Accounts and Year-End Adjustments Common Utilities & SVG Builders.

Provides:
- Authentic South African currency and accounting formatting
- 5 publication-grade vector SVG visual diagrams for closing transfers, accruals, depreciation, and ledger accounts
- Standardized question assembly complying with the 6-Pillar Generator Contract.
"""

from __future__ import annotations

import html
import random
from typing import Any, Dict, List, Optional, Tuple, TypeVar

T = TypeVar("T")


def _ensure_distinct_mcq_options(opts, correct_ans):
    """Perturbs colliding numeric/formula distractors so all MCQ options are distinct."""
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
        cand = s
        for step in (1, -1, 2, -2, 3, 5, 10, 100, 1000, 5000, 10000):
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
            cand = s.replace("Favourable", "Unadjusted").replace("Overdraft", "Adjusted") if ("Favourable" in s or "Overdraft" in s) else f"Adjusted {s}"
        seen.add(cand.lower())
        out.append(cand)
    return out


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
    ("Khumalo Hardware & Timber", "Sipho Khumalo", "Wholesale & retail hardware"),
    ("Protea Fashions Boutique", "Zanele Dlamini", "Exclusive clothing retailer"),
    ("Ubuntu Tech Supplies", "Themba Sithole", "Computer hardware & office IT"),
    ("Table Mountain Sports", "Johan van der Merwe", "Outdoor & sporting goods"),
    ("Karoo Fresh Butchery", "Pieter Botha", "Fresh meat & smallgoods"),
    ("Jacaranda Home Furnishers", "Lerato Molefe", "Domestic furniture & decor"),
    ("Durban Bay Marine Traders", "Farouk Cassim", "Boating & angling equipment"),
    ("Lowveld Auto Spares", "Bongani Ndlovu", "Automotive parts & accessories"),
    ("Kalahari Solar Solutions", "Kobus Venter", "Solar equipment & electrical"),
    ("Golden Mile Books & Stationery", "Nthabiseng Mokoena", "Books, stationery & gifts"),
]

DEPRECIABLE_ASSETS: List[Tuple[str, str, int]] = [
    ("Delivery vehicle", "Vehicles", 5),
    ("Store refrigeration unit", "Equipment", 4),
    ("Point of sale computer system", "Equipment", 3),
    ("Heavy transport bakkie", "Vehicles", 5),
    ("Forklift truck", "Equipment", 5),
]

NOMINAL_EXPENSES: List[str] = [
    "Salaries and wages",
    "Rent expense",
    "Insurance",
    "Water and electricity",
    "Telephone and internet",
    "Stationery and printing",
    "Advertising",
    "Bank charges",
    "Motor vehicle expenses",
    "Repairs and maintenance",
]

NOMINAL_INCOMES: List[str] = [
    "Rent income",
    "Fee income",
    "Commission income",
    "Interest on fixed deposit",
    "Bad debts recovered",
    "Discount received",
]


def make_hints(t1: str, t2: str, t3: str) -> List[Dict[str, str]]:
    """Deterministic 3-tier hints complying with the CAPS contract."""
    return [
        {"tier": 1, "title": "Conceptual Framework", "content": t1},
        {"tier": 2, "title": "Procedural Guidance", "content": t2},
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Verify year-end adjustments (accruals, prepayments, depreciation, bad debts) before closing nominal accounts."},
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
    options = _ensure_distinct_mcq_options(options, correct_option)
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
        "term": 3,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 4,
        "hints": hints,
        "diagram_spec": diagram_spec,
        "worked_solution": worked_solution,
        "canonical_solution": {
            "steps": canonical_steps,
            "final_answer": correct_option,
        },
        "misconception_tags": misconception_tags or ["final_accounts", "year_end_adjustments"],
    }


# ============================================================================
# 5 PUBLICATION-GRADE VECTOR SVG BUILDERS (VECTOR_2D_OR_GRAPH)
# ============================================================================

def build_closing_transfers_waterfall_svg(
    r: random.Random,
    step_highlight: int = 1,
    sales_amt: int = 800000,
    cos_amt: int = 500000,
    gp_amt: int = 300000,
    net_profit: int = 120000,
) -> Dict[str, Any]:
    """Flowchart diagram showing the 9-step closing transfer sequence to final accounts."""
    w, h = 640, 360
    # Steps:
    # 1: Allowances -> Sales
    # 2: Sales & Cost of Sales -> Trading Account
    # 3: Trading Account -> Profit & Loss (Gross Profit)
    # 4: Incomes & Expenses -> Profit & Loss
    # 5: Profit & Loss -> Capital (Net Profit)
    # 6: Drawings -> Capital
    # 7: Post-Closing TB
    node_color = "#1E293B"
    highlight_color = "#2563EB"
    gold_color = "#D97706"
    green_color = "#059669"
    purple_color = "#7C3AED"
    uid = f"close_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    svg = f"""<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="font-family:'Segoe UI',system-ui,sans-serif;background:#F8FAFC;border:1px solid #CBD5E1;border-radius:8px;">
  <!-- seed_entropy:{uid} -->
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 9 5 L 0 9 z" fill="#64748B" />
    </marker>
    <filter id="shadow" x="-5%" y="-5%" width="115%" height="115%">
      <feDropShadow dx="1" dy="2" stdDeviation="2" flood-color="#000000" flood-opacity="0.08"/>
    </filter>
  </defs>

  <!-- Title Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="#0F172A" />
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">THE CLOSING TRANSFER SEQUENCE &amp; FINAL ACCOUNTS</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#94A3B8">CAPS Accounting Grade 10</text>

  <!-- Column 1: Nominal Source Accounts -->
  <g filter="url(#shadow)">
    <!-- Sales Node -->
    <rect x="30" y="60" width="130" height="42" rx="6" fill="#FFFFFF" stroke="#3B82F6" stroke-width="1.8" />
    <text x="95" y="78" text-anchor="middle" font-size="11" font-weight="700" fill="#1E293B">Sales</text>
    <text x="95" y="93" text-anchor="middle" font-size="10" font-weight="600" fill="#2563EB">{rand_fmt(sales_amt)}</text>

    <!-- Cost of Sales Node -->
    <rect x="30" y="115" width="130" height="42" rx="6" fill="#FFFFFF" stroke="#EF4444" stroke-width="1.8" />
    <text x="95" y="133" text-anchor="middle" font-size="11" font-weight="700" fill="#1E293B">Cost of Sales</text>
    <text x="95" y="148" text-anchor="middle" font-size="10" font-weight="600" fill="#DC2626">{rand_fmt(cos_amt)}</text>

    <!-- Operating Incomes -->
    <rect x="30" y="180" width="130" height="42" rx="6" fill="#FFFFFF" stroke="#10B981" stroke-width="1.8" />
    <text x="95" y="198" text-anchor="middle" font-size="11" font-weight="700" fill="#1E293B">Operating Incomes</text>
    <text x="95" y="213" text-anchor="middle" font-size="10" font-weight="600" fill="#059669">Rent, Commission...</text>

    <!-- Operating Expenses -->
    <rect x="30" y="235" width="130" height="42" rx="6" fill="#FFFFFF" stroke="#F59E0B" stroke-width="1.8" />
    <text x="95" y="253" text-anchor="middle" font-size="11" font-weight="700" fill="#1E293B">Operating Expenses</text>
    <text x="95" y="268" text-anchor="middle" font-size="10" font-weight="600" fill="#D97706">Salaries, Rent, Rates...</text>

    <!-- Drawings Node -->
    <rect x="30" y="295" width="130" height="42" rx="6" fill="#FFFFFF" stroke="#8B5CF6" stroke-width="1.8" />
    <text x="95" y="313" text-anchor="middle" font-size="11" font-weight="700" fill="#1E293B">Drawings (B2)</text>
    <text x="95" y="328" text-anchor="middle" font-size="10" font-weight="600" fill="#7C3AED">Owner Withdrawals</text>
  </g>

  <!-- Connectors from Source to Final Accounts -->
  <line x1="160" y1="81" x2="225" y2="105" stroke="#64748B" stroke-width="2" marker-end="url(#arrow)" />
  <line x1="160" y1="136" x2="225" y2="115" stroke="#64748B" stroke-width="2" marker-end="url(#arrow)" />

  <!-- Column 2: Final Account 1 - Trading Account (F1) -->
  <g filter="url(#shadow)">
    <rect x="230" y="75" width="160" height="70" rx="8" fill="#EFF6FF" stroke="#2563EB" stroke-width="2.2" />
    <text x="310" y="97" text-anchor="middle" font-size="12" font-weight="700" fill="#1E3A8A">TRADING ACCOUNT (F1)</text>
    <text x="310" y="115" text-anchor="middle" font-size="10" fill="#475569">Calculates Gross Profit</text>
    <text x="310" y="133" text-anchor="middle" font-size="12" font-weight="800" fill="#2563EB">GP: {rand_fmt(gp_amt)}</text>
  </g>

  <!-- Connector from Trading Account to Profit & Loss -->
  <line x1="310" y1="145" x2="310" y2="195" stroke="#2563EB" stroke-width="2.5" marker-end="url(#arrow)" />
  <line x1="160" y1="201" x2="225" y2="225" stroke="#059669" stroke-width="2" marker-end="url(#arrow)" />
  <line x1="160" y1="256" x2="225" y2="238" stroke="#D97706" stroke-width="2" marker-end="url(#arrow)" />

  <!-- Column 2: Final Account 2 - Profit & Loss Account (F2) -->
  <g filter="url(#shadow)">
    <rect x="230" y="200" width="160" height="75" rx="8" fill="#ECFDF5" stroke="#059669" stroke-width="2.2" />
    <text x="310" y="222" text-anchor="middle" font-size="12" font-weight="700" fill="#065F46">PROFIT &amp; LOSS (F2)</text>
    <text x="310" y="239" text-anchor="middle" font-size="10" fill="#475569">Calculates Net Profit / Loss</text>
    <text x="310" y="260" text-anchor="middle" font-size="12" font-weight="800" fill="#059669">Net Profit: {rand_fmt(net_profit)}</text>
  </g>

  <!-- Connectors to Capital Account -->
  <line x1="390" y1="237" x2="455" y2="237" stroke="#059669" stroke-width="2.5" marker-end="url(#arrow)" />
  <path d="M 160 316 L 430 316 L 430 255 L 455 255" fill="none" stroke="#7C3AED" stroke-width="2" marker-end="url(#arrow)" />

  <!-- Column 3: Balance Sheet Accounts -->
  <g filter="url(#shadow)">
    <!-- Capital Account (B1) -->
    <rect x="460" y="205" width="150" height="70" rx="8" fill="#FAF5FF" stroke="#7C3AED" stroke-width="2.2" />
    <text x="535" y="228" text-anchor="middle" font-size="12" font-weight="700" fill="#581C87">CAPITAL ACCOUNT (B1)</text>
    <text x="535" y="246" text-anchor="middle" font-size="10" fill="#6B21A8">+ Net Profit (Cr)</text>
    <text x="535" y="262" text-anchor="middle" font-size="10" fill="#6B21A8">- Drawings (Dr)</text>

    <!-- Post-Closing Trial Balance -->
    <rect x="460" y="80" width="150" height="60" rx="8" fill="#F1F5F9" stroke="#475569" stroke-width="2" />
    <text x="535" y="103" text-anchor="middle" font-size="11" font-weight="700" fill="#1E293B">Post-Closing TB</text>
    <text x="535" y="119" text-anchor="middle" font-size="10" fill="#475569">Only Permanent Accts</text>
    <text x="535" y="132" text-anchor="middle" font-size="9" fill="#059669">Nominal Balances = R0</text>
  </g>

  <line x1="535" y1="205" x2="535" y2="145" stroke="#475569" stroke-width="2" stroke-dasharray="4" marker-end="url(#arrow)" />
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Year-End Closing Transfers Sequence",
        "sales": sales_amt,
        "cos": cos_amt,
        "gp": gp_amt,
        "net_profit": net_profit,
        "seed_entropy": r.randint(1000, 9999),
        "uid": uid,
    }


def build_accrual_adjustments_grid_svg(
    r: random.Random,
    highlight_quadrant: str = "all",
    exp_name: str = "Telephone",
    inc_name: str = "Rent income",
    accrued_exp_val: int = 2400,
    prepaid_exp_val: int = 3600,
    accrued_inc_val: int = 5000,
    deferred_inc_val: int = 4000,
) -> Dict[str, Any]:
    """2x2 matrix comparing Accrued vs Prepaid Expenses and Accrued vs Deferred Income."""
    w, h = 640, 360
    uid = f"acct_eq_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    svg = f"""<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="font-family:'Segoe UI',system-ui,sans-serif;background:#F8FAFC;border:1px solid #CBD5E1;border-radius:8px;">
  <!-- seed_entropy:{uid} -->
  <!-- Header -->
  <rect x="0" y="0" width="{w}" height="42" fill="#0F172A" />
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">THE ACCRUAL &amp; MATCHING ADJUSTMENTS MATRIX</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#94A3B8">Current Assets vs Current Liabilities</text>

  <!-- Column Headers -->
  <rect x="50" y="52" width="265" height="30" rx="4" fill="#E2E8F0" />
  <text x="182" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">EXPENSES (Debit Nature)</text>

  <rect x="325" y="52" width="265" height="30" rx="4" fill="#E2E8F0" />
  <text x="457" y="72" text-anchor="middle" font-size="12" font-weight="700" fill="#1E293B">INCOMES (Credit Nature)</text>

  <!-- Quadrant 1: Accrued Expense (Top Left) -->
  <g>
    <rect x="50" y="90" width="265" height="120" rx="6" fill="#FEF2F2" stroke="#EF4444" stroke-width="1.8" />
    <rect x="60" y="98" width="135" height="22" rx="4" fill="#FEE2E2" />
    <text x="127" y="113" text-anchor="middle" font-size="11" font-weight="800" fill="#991B1B">ACCRUED EXPENSE</text>

    <!-- Balance sheet badge -->
    <rect x="200" y="98" width="105" height="22" rx="4" fill="#EF4444" />
    <text x="252" y="113" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">CURRENT LIABILITY</text>

    <text x="60" y="140" font-size="11" fill="#475569">Expense incurred, not yet paid</text>
    <text x="60" y="158" font-size="10" font-weight="600" fill="#1E293B">Adjustment Entry:</text>
    <text x="60" y="174" font-size="10" fill="#0F172A">Dr {exp_name} (Expense +)</text>
    <text x="60" y="190" font-size="10" fill="#991B1B">Cr Accrued Expense (CL +) {rand_fmt(accrued_exp_val)}</text>
  </g>

  <!-- Quadrant 2: Accrued Income (Top Right) -->
  <g>
    <rect x="325" y="90" width="265" height="120" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1.8" />
    <rect x="335" y="98" width="135" height="22" rx="4" fill="#DCFCE7" />
    <text x="402" y="113" text-anchor="middle" font-size="11" font-weight="800" fill="#166534">ACCRUED INCOME</text>

    <!-- Balance sheet badge -->
    <rect x="475" y="98" width="105" height="22" rx="4" fill="#10B981" />
    <text x="527" y="113" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">CURRENT ASSET</text>

    <text x="335" y="140" font-size="11" fill="#475569">Income earned, not yet received</text>
    <text x="335" y="158" font-size="10" font-weight="600" fill="#1E293B">Adjustment Entry:</text>
    <text x="335" y="174" font-size="10" fill="#166534">Dr Accrued Income (CA +) {rand_fmt(accrued_inc_val)}</text>
    <text x="335" y="190" font-size="10" fill="#0F172A">Cr {inc_name} (Income +)</text>
  </g>

  <!-- Quadrant 3: Prepaid Expense (Bottom Left) -->
  <g>
    <rect x="50" y="220" width="265" height="120" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.8" />
    <rect x="60" y="228" width="135" height="22" rx="4" fill="#DBEAFE" />
    <text x="127" y="243" text-anchor="middle" font-size="11" font-weight="800" fill="#1E40AF">PREPAID EXPENSE</text>

    <!-- Balance sheet badge -->
    <rect x="200" y="228" width="105" height="22" rx="4" fill="#3B82F6" />
    <text x="252" y="243" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">CURRENT ASSET</text>

    <text x="60" y="270" font-size="11" fill="#475569">Expense paid in advance for next period</text>
    <text x="60" y="288" font-size="10" font-weight="600" fill="#1E293B">Adjustment Entry:</text>
    <text x="60" y="304" font-size="10" fill="#1E40AF">Dr Prepaid Expense (CA +) {rand_fmt(prepaid_exp_val)}</text>
    <text x="60" y="320" font-size="10" fill="#0F172A">Cr {exp_name} (Expense -)</text>
  </g>

  <!-- Quadrant 4: Deferred Income (Bottom Right) -->
  <g>
    <rect x="325" y="220" width="265" height="120" rx="6" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.8" />
    <rect x="335" y="228" width="135" height="22" rx="4" fill="#FEF3C7" />
    <text x="402" y="243" text-anchor="middle" font-size="11" font-weight="800" fill="#92400E">DEFERRED INCOME</text>

    <!-- Balance sheet badge -->
    <rect x="475" y="228" width="105" height="22" rx="4" fill="#F59E0B" />
    <text x="527" y="243" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">CURRENT LIABILITY</text>

    <text x="335" y="270" font-size="11" fill="#475569">Income received in advance for next period</text>
    <text x="335" y="288" font-size="10" font-weight="600" fill="#1E293B">Adjustment Entry:</text>
    <text x="335" y="304" font-size="10" fill="#0F172A">Dr {inc_name} (Income -)</text>
    <text x="335" y="320" font-size="10" fill="#92400E">Cr Deferred Income (CL +) {rand_fmt(deferred_inc_val)}</text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Accrual Adjustments Matrix",
        "accrued_exp": accrued_exp_val,
        "prepaid_exp": prepaid_exp_val,
        "accrued_inc": accrued_inc_val,
        "deferred_inc": deferred_inc_val,
        "seed_entropy": r.randint(1000, 9999),
        "uid": uid,
    }


def build_depreciation_curves_svg(
    r: random.Random,
    cost_price: int = 150000,
    dep_rate_pct: int = 20,
    asset_name: str = "Delivery vehicle",
    years: int = 5,
) -> Dict[str, Any]:
    """2D graph comparing Straight-line vs Diminishing Balance depreciation decay paths."""
    w, h = 640, 360
    ox, oy = 80, 280
    pw, ph = 480, 210
    uid = f"dep_{r.randint(1000, 9999)}"

    # Calculate Straight-line (SL) points: cost - (cost * rate * t)
    sl_annual = cost_price * (dep_rate_pct / 100)
    sl_points = []
    # Calculate Diminishing balance (DB) points: carrying_val * (1 - rate)
    db_points = []
    curr_db = float(cost_price)

    for t in range(years + 1):
        x = ox + (t / years) * pw

        # SL
        sl_val = max(0, cost_price - sl_annual * t)
        y_sl = oy - (sl_val / cost_price) * ph
        sl_points.append((x, y_sl, sl_val))

        # DB
        y_db = oy - (curr_db / cost_price) * ph
        db_points.append((x, y_db, curr_db))
        curr_db = curr_db * (1.0 - (dep_rate_pct / 100))

    sl_path = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y, _ in sl_points)
    db_path = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y, _ in db_points)

    svg = f"""<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="font-family:'Segoe UI',system-ui,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;">
  <!-- seed_entropy:{uid} -->
  <!-- Header Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="#0F172A" />
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">DEPRECIATION TRAJECTORIES: {asset_name.upper()}</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#94A3B8">Rate: {dep_rate_pct}% p.a. | Cost: {rand_fmt(cost_price)}</text>

  <!-- Axes & Grid -->
  <line x1="{ox}" y1="{oy}" x2="{ox + pw + 20}" y2="{oy}" stroke="#334155" stroke-width="2" />
  <line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy - ph - 20}" stroke="#334155" stroke-width="2" />

  <!-- Y-Axis Ticks & Grid Lines -->
  <line x1="{ox}" y1="{oy - ph}" x2="{ox + pw}" y2="{oy - ph}" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3" />
  <text x="{ox - 10}" y="{oy - ph + 4}" text-anchor="end" font-size="10" fill="#64748B">{rand_fmt(cost_price)}</text>

  <line x1="{ox}" y1="{oy - ph/2}" x2="{ox + pw}" y2="{oy - ph/2}" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3" />
  <text x="{ox - 10}" y="{oy - ph/2 + 4}" text-anchor="end" font-size="10" fill="#64748B">{rand_fmt(cost_price / 2)}</text>

  <text x="{ox - 10}" y="{oy + 4}" text-anchor="end" font-size="10" fill="#64748B">R0</text>

  <!-- X-Axis Labels (Years) -->
"""
    for t in range(years + 1):
        x = ox + (t / years) * pw
        svg += f"""  <line x1="{x}" y1="{oy}" x2="{x}" y2="{oy + 6}" stroke="#334155" stroke-width="1.5" />
  <text x="{x}" y="{oy + 20}" text-anchor="middle" font-size="11" fill="#475569">Year {t}</text>
"""

    svg += f"""  <!-- Straight-Line Curve (Blue) -->
  <path d="{sl_path}" fill="none" stroke="#2563EB" stroke-width="3" />
  <!-- Diminishing Balance Curve (Red) -->
  <path d="{db_path}" fill="none" stroke="#DC2626" stroke-width="3" />

  <!-- Points & Labels for End of Year 1 & Year 2 -->
"""
    # Annotate Year 1 and Year 2
    for t in [1, 2, 3]:
        x_sl, y_sl, val_sl = sl_points[t]
        x_db, y_db, val_db = db_points[t]
        svg += f"""  <circle cx="{x_sl:.1f}" cy="{y_sl:.1f}" r="4.5" fill="#2563EB" />
  <circle cx="{x_db:.1f}" cy="{y_db:.1f}" r="4.5" fill="#DC2626" />
"""

    # Legend Box
    svg += f"""  <g transform="translate({ox + pw - 210}, 56)">
    <rect x="0" y="0" width="205" height="56" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1" />
    <line x1="12" y1="18" x2="36" y2="18" stroke="#2563EB" stroke-width="3" />
    <text x="44" y="22" font-size="11" font-weight="700" fill="#1E293B">Straight-Line (Cost Price)</text>
    <line x1="12" y1="38" x2="36" y2="38" stroke="#DC2626" stroke-width="3" />
    <text x="44" y="42" font-size="11" font-weight="700" fill="#1E293B">Diminishing Balance (Carrying)</text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Depreciation Curves Comparison",
        "cost_price": cost_price,
        "rate": dep_rate_pct,
        "asset": asset_name,
        "seed_entropy": r.randint(1000, 9999),
        "uid": uid,
    }


def build_final_accounts_t_ledger_svg(
    r: random.Random,
    account_type: str = "trading_account",
    sales: int = 750000,
    cos: int = 450000,
    gross_profit: int = 300000,
    incomes_total: int = 65000,
    expenses_total: int = 145000,
    net_profit: int = 220000,
) -> Dict[str, Any]:
    """Authentic 2D General Ledger T-Account layout for Trading Account or Profit & Loss Account."""
    w, h = 640, 360
    uid = f"t_ledg_{r.randint(1000, 9999)}"

    if account_type == "trading_account":
        title = "TRADING ACCOUNT (F1)"
        left_header = "Dr"
        right_header = "Cr"
        dr_entries = [
            ("2026 Feb 28", "Cost of sales", "GJ", rand_fmt(cos)),
            ("2026 Feb 28", "Profit and loss (Gross Profit)", "GJ", rand_fmt(gross_profit)),
        ]
        cr_entries = [
            ("2026 Feb 28", "Sales (Net of returns)", "GJ", rand_fmt(sales)),
        ]
        total = rand_fmt(sales)
    else:
        title = "PROFIT AND LOSS ACCOUNT (F2)"
        left_header = "Dr"
        right_header = "Cr"
        dr_entries = [
            ("2026 Feb 28", "Salaries and wages", "GJ", rand_fmt(expenses_total * 0.6)),
            ("2026 Feb 28", "Rent expense & others", "GJ", rand_fmt(expenses_total * 0.4)),
            ("2026 Feb 28", "Capital (Net Profit)", "GJ", rand_fmt(net_profit)),
        ]
        cr_entries = [
            ("2026 Feb 28", "Trading account (Gross Profit)", "GJ", rand_fmt(gross_profit)),
            ("2026 Feb 28", "Operating Incomes", "GJ", rand_fmt(incomes_total)),
        ]
        total = rand_fmt(gross_profit + incomes_total)

    svg = f"""<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="font-family:'Segoe UI',system-ui,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;">
  <!-- seed_entropy:{uid} -->
  <!-- Header Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="#0F172A" />
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">GENERAL LEDGER: {title}</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#94A3B8">South African CAPS Format</text>

  <!-- T-Account Outer Frame -->
  <rect x="25" y="55" width="{w - 50}" height="280" fill="#F8FAFC" stroke="#64748B" stroke-width="1.5" />
  <line x1="{w/2}" y1="55" x2="{w/2}" y2="335" stroke="#334155" stroke-width="2.5" />

  <!-- Debit / Credit Labels -->
  <text x="40" y="76" font-size="14" font-weight="800" fill="#DC2626">{left_header}</text>
  <text x="{w/2 - 20}" y="76" text-anchor="end" font-size="11" font-weight="700" fill="#64748B">DEBIT</text>

  <text x="{w/2 + 20}" y="76" font-size="11" font-weight="700" fill="#64748B">CREDIT</text>
  <text x="{w - 40}" y="76" text-anchor="end" font-size="14" font-weight="800" fill="#059669">{right_header}</text>

  <line x1="25" y1="84" x2="{w - 25}" y2="84" stroke="#94A3B8" stroke-width="1.2" />

  <!-- Debit Side Table Headers -->
  <text x="35" y="100" font-size="10" font-weight="700" fill="#475569">Date</text>
  <text x="110" y="100" font-size="10" font-weight="700" fill="#475569">Details</text>
  <text x="240" y="100" font-size="10" font-weight="700" fill="#475569">Fol</text>
  <text x="{w/2 - 15}" y="100" text-anchor="end" font-size="10" font-weight="700" fill="#475569">Amount</text>

  <!-- Credit Side Table Headers -->
  <text x="{w/2 + 15}" y="100" font-size="10" font-weight="700" fill="#475569">Date</text>
  <text x="{w/2 + 90}" y="100" font-size="10" font-weight="700" fill="#475569">Details</text>
  <text x="{w - 110}" y="100" font-size="10" font-weight="700" fill="#475569">Fol</text>
  <text x="{w - 35}" y="100" text-anchor="end" font-size="10" font-weight="700" fill="#475569">Amount</text>

  <line x1="25" y1="108" x2="{w - 25}" y2="108" stroke="#CBD5E1" stroke-width="1" />

  <!-- Debit Rows -->
"""
    y_dr = 130
    for dt, det, fol, amt in dr_entries:
        svg += f"""  <text x="35" y="{y_dr}" font-size="10" fill="#1E293B">{dt}</text>
  <text x="110" y="{y_dr}" font-size="10" font-weight="600" fill="#1E293B">{det}</text>
  <text x="240" y="{y_dr}" font-size="10" fill="#64748B">{fol}</text>
  <text x="{w/2 - 15}" y="{y_dr}" text-anchor="end" font-size="11" font-weight="700" fill="#1E293B">{amt}</text>
"""
        y_dr += 26

    y_cr = 130
    for dt, det, fol, amt in cr_entries:
        svg += f"""  <text x="{w/2 + 15}" y="{y_cr}" font-size="10" fill="#1E293B">{dt}</text>
  <text x="{w/2 + 90}" y="{y_cr}" font-size="10" font-weight="600" fill="#1E293B">{det}</text>
  <text x="{w - 110}" y="{y_cr}" font-size="10" fill="#64748B">{fol}</text>
  <text x="{w - 35}" y="{y_cr}" text-anchor="end" font-size="11" font-weight="700" fill="#1E293B">{amt}</text>
"""
        y_cr += 26

    # Totals bar
    svg += f"""  <!-- Balancing Totals Line -->
  <line x1="25" y1="290" x2="{w/2}" y2="290" stroke="#334155" stroke-width="1" />
  <line x1="25" y1="315" x2="{w/2}" y2="315" stroke="#334155" stroke-width="2" stroke-dasharray="1 0" />
  <line x1="25" y1="318" x2="{w/2}" y2="318" stroke="#334155" stroke-width="2" />
  <text x="{w/2 - 15}" y="306" text-anchor="end" font-size="12" font-weight="800" fill="#0F172A">{total}</text>

  <line x1="{w/2}" y1="290" x2="{w - 25}" y2="290" stroke="#334155" stroke-width="1" />
  <line x1="{w/2}" y1="315" x2="{w - 25}" y2="315" stroke="#334155" stroke-width="2" stroke-dasharray="1 0" />
  <line x1="{w/2}" y1="318" x2="{w - 25}" y2="318" stroke="#334155" stroke-width="2" />
  <text x="{w - 35}" y="306" text-anchor="end" font-size="12" font-weight="800" fill="#0F172A">{total}</text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": f"T-Account: {title}",
        "account_type": account_type,
        "total": total,
        "seed_entropy": r.randint(1000, 9999),
        "uid": uid,
    }


def build_accounting_equation_adjustments_svg(
    r: random.Random,
    transaction_desc: str = "Year-end adjustment",
    delta_a: str = "+R2 500",
    delta_oe: str = "+R2 500",
    delta_l: str = "0",
    reason_a: str = "Accrued income (CA +)",
    reason_oe: str = "Rent income (+)",
    reason_l: str = "No liability change",
) -> Dict[str, Any]:
    """3-pillar visual diagram illustrating the Accounting Equation impact of an adjustment."""
    w, h = 640, 360
    uid = f"acct_eq_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    svg = f"""<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="font-family:'Segoe UI',system-ui,sans-serif;background:#F8FAFC;border:1px solid #CBD5E1;border-radius:8px;">
  <!-- seed_entropy:{uid} -->
  <!-- Header -->
  <rect x="0" y="0" width="{w}" height="42" fill="#0F172A" />
  <text x="20" y="26" font-size="14" font-weight="700" fill="#FFFFFF">THE ACCOUNTING EQUATION: ASSETS = OWNER'S EQUITY + LIABILITIES</text>
  <text x="{w - 20}" y="26" text-anchor="end" font-size="11" font-weight="600" fill="#94A3B8">Adjustment Analysis</text>

  <!-- Scenario Banner -->
  <rect x="25" y="55" width="{w - 50}" height="42" rx="6" fill="#EFF6FF" stroke="#BFDBFE" />
  <text x="40" y="80" font-size="12" font-weight="700" fill="#1E3A8A">Adjustment: {html.escape(transaction_desc)}</text>

  <!-- Pillar 1: Assets -->
  <g transform="translate(35, 115)">
    <rect x="0" y="0" width="165" height="190" rx="8" fill="#FFFFFF" stroke="#3B82F6" stroke-width="2" />
    <rect x="0" y="0" width="165" height="34" rx="8" fill="#3B82F6" />
    <text x="82" y="22" text-anchor="middle" font-size="13" font-weight="800" fill="#FFFFFF">ASSETS (A)</text>

    <!-- Value Badge -->
    <rect x="15" y="55" width="135" height="42" rx="6" fill="#EFF6FF" stroke="#93C5FD" />
    <text x="82" y="82" text-anchor="middle" font-size="16" font-weight="800" fill="#1D4ED8">{delta_a}</text>

    <text x="82" y="125" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">Account Impact:</text>
    <text x="82" y="148" text-anchor="middle" font-size="10" fill="#1E293B">{html.escape(reason_a)}</text>
  </g>

  <!-- Equal Sign -->
  <text x="220" y="220" text-anchor="middle" font-size="28" font-weight="900" fill="#475569">=</text>

  <!-- Pillar 2: Owner's Equity -->
  <g transform="translate(240, 115)">
    <rect x="0" y="0" width="165" height="190" rx="8" fill="#FFFFFF" stroke="#10B981" stroke-width="2" />
    <rect x="0" y="0" width="165" height="34" rx="8" fill="#10B981" />
    <text x="82" y="22" text-anchor="middle" font-size="13" font-weight="800" fill="#FFFFFF">OWNER'S EQUITY (OE)</text>

    <!-- Value Badge -->
    <rect x="15" y="55" width="135" height="42" rx="6" fill="#ECFDF5" stroke="#6EE7B7" />
    <text x="82" y="82" text-anchor="middle" font-size="16" font-weight="800" fill="#047857">{delta_oe}</text>

    <text x="82" y="125" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">Account Impact:</text>
    <text x="82" y="148" text-anchor="middle" font-size="10" fill="#1E293B">{html.escape(reason_oe)}</text>
  </g>

  <!-- Plus Sign -->
  <text x="425" y="220" text-anchor="middle" font-size="28" font-weight="900" fill="#475569">+</text>

  <!-- Pillar 3: Liabilities -->
  <g transform="translate(445, 115)">
    <rect x="0" y="0" width="160" height="190" rx="8" fill="#FFFFFF" stroke="#F59E0B" stroke-width="2" />
    <rect x="0" y="0" width="160" height="34" rx="8" fill="#F59E0B" />
    <text x="80" y="22" text-anchor="middle" font-size="13" font-weight="800" fill="#FFFFFF">LIABILITIES (L)</text>

    <!-- Value Badge -->
    <rect x="15" y="55" width="130" height="42" rx="6" fill="#FFFBEB" stroke="#FCD34D" />
    <text x="80" y="82" text-anchor="middle" font-size="16" font-weight="800" fill="#B45309">{delta_l}</text>

    <text x="80" y="125" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">Account Impact:</text>
    <text x="80" y="148" text-anchor="middle" font-size="10" fill="#1E293B">{html.escape(reason_l)}</text>
  </g>

  <!-- Equilibrium Check Footer -->
  <rect x="25" y="320" width="{w - 50}" height="28" rx="4" fill="#0F172A" />
  <text x="{w/2}" y="338" text-anchor="middle" font-size="11" font-weight="700" fill="#38BDF8">EQUILIBRIUM VERIFIED: A ({delta_a}) = OE ({delta_oe}) + L ({delta_l})</text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Accounting Equation Analysis",
        "delta_a": delta_a,
        "delta_oe": delta_oe,
        "delta_l": delta_l,
        "seed_entropy": r.randint(1000, 9999),
        "uid": uid,
    }

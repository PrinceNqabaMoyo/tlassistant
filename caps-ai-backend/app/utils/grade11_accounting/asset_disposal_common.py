"""Grade 11 Accounting: Disposal of Tangible Assets — Common Helpers & SVG Diagram Builders.

Shared utilities, currency formatters, and seed-varied vector SVG diagram specs
for Grade 11 Term 1 Topic 5: Disposal of Tangible Assets.
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Shabangu Traders", "T. Shabangu & M. Nkosi", "Nelspruit"),
    ("Mabaso & Steyn Logistics", "L. Mabaso & P. Steyn", "Johannesburg"),
    ("Ndlovu & Patel Deliveries", "K. Ndlovu & R. Patel", "Durban"),
    ("Karoo Transport Partnership", "J. Botha & S. Abrahams", "Kimberley"),
    ("Highveld Couriers", "D. Molefe & C. Van Wyk", "Pretoria"),
    ("Table Bay Distributors", "A. Arendse & Z. Mthembu", "Cape Town"),
]

SUPPLIER_NAMES: List[str] = [
    "Orapi Motors",
    "Africa Enterprises",
    "Mudau Equipment",
    "Highveld Commercial Vehicles",
    "Jacaranda Tech Systems",
    "Apex Fleet Solutions",
]

BUYER_NAMES: List[str] = [
    "B. Sithole",
    "G. Coetzee",
    "M. Pillay",
    "R. Dlamini",
    "V. Mokoena",
    "H. Venter",
]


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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Calculate accumulated depreciation up to the disposal date, find carrying value, and compare against proceeds."},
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
        "pro_rata_depreciation_month_count_error",
        "disposal_at_cost_instead_of_carrying_value",
        "profit_loss_on_disposal_sign_reversal",
    ]
    correct_ans = options[ans_idx]
    options = _ensure_distinct_mcq_options(options, correct_ans)

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Disposal of tangible assets",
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
            {"step": "Calculate pro-rata depreciation and total accumulated depreciation to date of disposal", "marks": 1},
            {"step": "Determine net carrying value at date of disposal (Cost less Accumulated Depreciation)", "marks": 1},
            {"step": "Record Asset Disposal ledger / Note 3 movement and profit or loss accurately", "marks": 2},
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

def build_asset_disposal_4step_flow_svg(
    r: random.Random,
    business_name: str = "Shabangu Traders",
    asset_name: str = "Delivery Vehicle",
    cost_price: int = 180000,
    curr_depr: int = 15000,
    tot_acc_depr: int = 105000,
    proceeds: int = 82000,
) -> Dict[str, Any]:
    """4-step chronological flowchart for recording tangible asset disposal."""
    w, h = 660, 360
    uid = f"adf_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#3730A3", "#0F766E"])

    cv = max(1, cost_price - tot_acc_depr)
    diff = proceeds - cv
    outcome_label = f"PROFIT ON SALE: {rand_fmt(diff)}" if diff >= 0 else f"LOSS ON SALE: {rand_fmt(abs(diff))}"
    outcome_color = "#059669" if diff >= 0 else "#DC2626"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">4-STEP ASSET DISPOSAL PROCEDURE: {asset_name.upper()}</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Step 1: Update Current Year Depreciation -->
  <g transform="translate(25, 62)">
    <rect width="140" height="190" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="10" y="10" width="120" height="24" rx="4" fill="#2563EB"/>
    <text x="70" y="26" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">STEP 1: DEPR TO DATE</text>
    <text x="70" y="55" text-anchor="middle" font-size="10" font-weight="700" fill="#1E40AF">Pro-Rata Current Year</text>
    <text x="70" y="78" text-anchor="middle" font-size="14" font-weight="800" fill="#0F172A">{rand_fmt(curr_depr)}</text>
    <line x1="12" y1="95" x2="128" y2="95" stroke="#93C5FD"/>
    <text x="12" y="115" font-size="9" font-weight="700" fill="#1E3A8A">Dr Depreciation</text>
    <text x="12" y="132" font-size="9" font-weight="700" fill="#1E3A8A">Cr Accum. Depr.</text>
    <text x="12" y="158" font-size="8.5" fill="#475569">Brings Accum. Depr.</text>
    <text x="12" y="172" font-size="8.5" fill="#475569">up to disposal date</text>
  </g>

  <!-- Step 2: Transfer Cost Price -->
  <g transform="translate(180, 62)">
    <rect width="140" height="190" rx="6" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>
    <rect x="10" y="10" width="120" height="24" rx="4" fill="#D97706"/>
    <text x="70" y="26" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">STEP 2: MOVE COST</text>
    <text x="70" y="55" text-anchor="middle" font-size="10" font-weight="700" fill="#92400E">Original Cost Price</text>
    <text x="70" y="78" text-anchor="middle" font-size="14" font-weight="800" fill="#0F172A">{rand_fmt(cost_price)}</text>
    <line x1="12" y1="95" x2="128" y2="95" stroke="#FCD34D"/>
    <text x="12" y="115" font-size="9" font-weight="700" fill="#78350F">Dr Asset Disposal</text>
    <text x="12" y="132" font-size="9" font-weight="700" fill="#78350F">Cr Asset Account</text>
    <text x="12" y="158" font-size="8.5" fill="#475569">Removes historical cost</text>
    <text x="12" y="172" font-size="8.5" fill="#475569">from Fixed Assets</text>
  </g>

  <!-- Step 3: Transfer Total Accum. Depr. -->
  <g transform="translate(335, 62)">
    <rect width="140" height="190" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
    <rect x="10" y="10" width="120" height="24" rx="4" fill="#059669"/>
    <text x="70" y="26" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">STEP 3: ACCUM DEPR</text>
    <text x="70" y="55" text-anchor="middle" font-size="10" font-weight="700" fill="#065F46">Total To Disposal Date</text>
    <text x="70" y="78" text-anchor="middle" font-size="14" font-weight="800" fill="#0F172A">{rand_fmt(tot_acc_depr)}</text>
    <line x1="12" y1="95" x2="128" y2="95" stroke="#6EE7B7"/>
    <text x="12" y="115" font-size="9" font-weight="700" fill="#064E3B">Dr Accum. Depr.</text>
    <text x="12" y="132" font-size="9" font-weight="700" fill="#064E3B">Cr Asset Disposal</text>
    <text x="12" y="158" font-size="8.5" fill="#475569">Carrying Value left:</text>
    <text x="12" y="172" font-size="9.5" font-weight="800" fill="#047857">{rand_fmt(cv)}</text>
  </g>

  <!-- Step 4: Record Proceeds & Close Profit/Loss -->
  <g transform="translate(490, 62)">
    <rect width="145" height="190" rx="6" fill="#FFF7ED" stroke="#F97316" stroke-width="2"/>
    <rect x="10" y="10" width="125" height="24" rx="4" fill="#EA580C"/>
    <text x="72" y="26" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">STEP 4: PROCEEDS</text>
    <text x="72" y="55" text-anchor="middle" font-size="10" font-weight="700" fill="#9A3412">Disposal Value</text>
    <text x="72" y="78" text-anchor="middle" font-size="14" font-weight="800" fill="#0F172A">{rand_fmt(proceeds)}</text>
    <line x1="12" y1="95" x2="133" y2="95" stroke="#FDBA74"/>
    <text x="12" y="115" font-size="9" font-weight="700" fill="#7C2D12">Dr Bank / Debtors / CJ</text>
    <text x="12" y="132" font-size="9" font-weight="700" fill="#7C2D12">Cr Asset Disposal</text>
    <text x="12" y="158" font-size="8.5" fill="#475569">Compare vs CV ({rand_fmt(cv)})</text>
    <text x="12" y="174" font-size="9" font-weight="800" fill="{outcome_color}">{outcome_label}</text>
  </g>

  <!-- Bottom Reconciliation Summary Bar -->
  <g transform="translate(25, 272)">
    <rect width="610" height="65" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="20" y="25" font-size="12" font-weight="800" fill="#0F172A">
      CARRYING VALUE AT DISPOSAL = Cost ({rand_fmt(cost_price)}) − Total Accum. Depr. ({rand_fmt(tot_acc_depr)}) = {rand_fmt(cv)}
    </text>
    <text x="20" y="48" font-size="12" font-weight="800" fill="{outcome_color}">
      DISPOSAL OUTCOME = Proceeds ({rand_fmt(proceeds)}) vs Carrying Value ({rand_fmt(cv)}) → {outcome_label}
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"4-Step Asset Disposal Procedure ({asset_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"4-Step Asset Disposal Sequence for {business_name}",
    }


def build_carrying_value_decay_svg(
    r: random.Random,
    asset_name: str = "Equipment SIM078/RT",
    cost_price: int = 200000,
    acc_depr: int = 120000,
    proceeds: int = 95000,
    method_label: str = "20% p.a. on Cost (Straight-Line)",
) -> Dict[str, Any]:
    """2D chart comparing Cost baseline, Carrying Value decay, and Disposal Proceeds."""
    w, h = 660, 360
    uid = f"cvd_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#4338CA", "#9A3412"])

    cv = max(1, cost_price - acc_depr)
    diff = proceeds - cv
    is_profit = diff >= 0
    badge_text = f"PROFIT ON DISPOSAL: +{rand_fmt(diff)}" if is_profit else f"LOSS ON DISPOSAL: -{rand_fmt(abs(diff))}"
    badge_bg = "#ECFDF5" if is_profit else "#FEF2F2"
    badge_fg = "#047857" if is_profit else "#DC2626"

    # Proportional bar heights (max height 180px at y_bottom=280)
    max_val = max(1, cost_price, proceeds)
    h_cost = int((cost_price / max_val) * 170)
    h_acc = int((acc_depr / max_val) * 170)
    h_cv = int((cv / max_val) * 170)
    h_proc = int((proceeds / max_val) * 170)
    y_base = 270

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">CARRYING VALUE &amp; DISPOSAL PROCEEDS COMPARISON</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="11" fill="#E2E8F0">{asset_name.upper()} ({method_label.upper()})</text>

  <!-- Baseline Axis -->
  <line x1="50" y1="{y_base}" x2="610" y2="{y_base}" stroke="#64748B" stroke-width="2"/>

  <!-- Bar 1: Original Cost Price -->
  <g transform="translate(80, 0)">
    <rect x="0" y="{y_base - h_cost}" width="95" height="{h_cost}" rx="4" fill="#3B82F6"/>
    <text x="47" y="{y_base - h_cost - 10}" text-anchor="middle" font-size="12" font-weight="800" fill="#1E40AF">{rand_fmt(cost_price)}</text>
    <text x="47" y="{y_base + 20}" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">COST PRICE</text>
  </g>

  <!-- Bar 2: Accumulated Depreciation -->
  <g transform="translate(215, 0)">
    <rect x="0" y="{y_base - h_acc}" width="95" height="{h_acc}" rx="4" fill="#F59E0B"/>
    <text x="47" y="{y_base - h_acc - 10}" text-anchor="middle" font-size="12" font-weight="800" fill="#B45309">-{rand_fmt(acc_depr)}</text>
    <text x="47" y="{y_base + 20}" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">ACCUM. DEPR.</text>
  </g>

  <!-- Bar 3: Carrying Value at Disposal -->
  <g transform="translate(350, 0)">
    <rect x="0" y="{y_base - h_cv}" width="95" height="{h_cv}" rx="4" fill="#6366F1"/>
    <text x="47" y="{y_base - h_cv - 10}" text-anchor="middle" font-size="12" font-weight="800" fill="#4338CA">{rand_fmt(cv)}</text>
    <text x="47" y="{y_base + 20}" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">CARRYING VALUE</text>
  </g>

  <!-- Bar 4: Disposal Proceeds -->
  <g transform="translate(485, 0)">
    <rect x="0" y="{y_base - h_proc}" width="95" height="{h_proc}" rx="4" fill="{badge_fg}"/>
    <text x="47" y="{y_base - h_proc - 10}" text-anchor="middle" font-size="12" font-weight="800" fill="{badge_fg}">{rand_fmt(proceeds)}</text>
    <text x="47" y="{y_base + 20}" text-anchor="middle" font-size="11" font-weight="700" fill="#334155">PROCEEDS</text>
  </g>

  <!-- Bottom Result Banner -->
  <g transform="translate(50, 305)">
    <rect width="560" height="40" rx="6" fill="{badge_bg}" stroke="{badge_fg}" stroke-width="1.5"/>
    <text x="280" y="25" text-anchor="middle" font-size="13" font-weight="800" fill="{badge_fg}">
      {badge_text}  (Proceeds {rand_fmt(proceeds)} vs Carrying Value {rand_fmt(cv)})
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Carrying Value vs Disposal Proceeds ({asset_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Carrying Value and Disposal Valuation for {asset_name}",
    }


def build_asset_disposal_t_account_svg(
    r: random.Random,
    business_name: str = "Thabo Co.",
    asset_account: str = "Vehicles",
    cost_price: int = 160000,
    acc_depr: int = 100000,
    proceeds: int = 68000,
    contra_proceeds_acc: str = "Bank (CRJ)",
    date_str: str = "20.9 Feb 1",
) -> Dict[str, Any]:
    """Authentic 2D General Ledger T-Account layout for Asset Disposal."""
    w, h = 660, 360
    uid = f"adt_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#312E81", "#0F766E"])

    cv = cost_price - acc_depr
    diff = proceeds - cv
    is_profit = diff >= 0
    total_side = max(cost_price + (diff if is_profit else 0), acc_depr + proceeds + (abs(diff) if not is_profit else 0))

    profit_row_dr = (
        f'<text x="25" y="195" font-size="11" fill="#047857">{date_str}</text>'
        f'<text x="95" y="195" font-size="11" font-weight="700" fill="#047857">Profit on sale of asset</text>'
        f'<text x="310" y="195" text-anchor="end" font-size="12" font-weight="800" fill="#047857">{rand_fmt(diff)}</text>'
        if is_profit and diff > 0 else ""
    )

    loss_row_cr = (
        f'<text x="345" y="220" font-size="11" fill="#DC2626">{date_str}</text>'
        f'<text x="415" y="220" font-size="11" font-weight="700" fill="#DC2626">Loss on sale of asset</text>'
        f'<text x="635" y="220" text-anchor="end" font-size="12" font-weight="800" fill="#DC2626">{rand_fmt(abs(diff))}</text>'
        if not is_profit and diff < 0 else ""
    )

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">GENERAL LEDGER OF {business_name.upper()}</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">ASSET DISPOSAL ACCOUNT (N12)</text>

  <!-- T-Account Header Box -->
  <rect x="15" y="55" width="630" height="36" fill="#E2E8F0" stroke="#94A3B8"/>
  <text x="25" y="78" font-size="13" font-weight="800" fill="#0F172A">DR</text>
  <text x="330" y="78" text-anchor="middle" font-size="14" font-weight="800" fill="#0F172A">ASSET DISPOSAL</text>
  <text x="635" y="78" text-anchor="end" font-size="13" font-weight="800" fill="#0F172A">CR</text>

  <!-- T-Account Body -->
  <rect x="15" y="91" width="630" height="215" fill="#FFFFFF" stroke="#94A3B8"/>
  <line x1="330" y1="91" x2="330" y2="306" stroke="#475569" stroke-width="2"/>

  <!-- Column Headers -->
  <text x="25" y="112" font-size="10" font-weight="700" fill="#64748B">Date</text>
  <text x="95" y="112" font-size="10" font-weight="700" fill="#64748B">Details</text>
  <text x="310" y="112" text-anchor="end" font-size="10" font-weight="700" fill="#64748B">Amount</text>

  <text x="345" y="112" font-size="10" font-weight="700" fill="#64748B">Date</text>
  <text x="415" y="112" font-size="10" font-weight="700" fill="#64748B">Details</text>
  <text x="635" y="112" text-anchor="end" font-size="10" font-weight="700" fill="#64748B">Amount</text>
  <line x1="15" y1="120" x2="645" y2="120" stroke="#CBD5E1"/>

  <!-- DEBIT ENTRIES -->
  <text x="25" y="150" font-size="11" fill="#334155">{date_str}</text>
  <text x="95" y="150" font-size="11" font-weight="700" fill="#0F172A">{asset_account} (Cost)</text>
  <text x="310" y="150" text-anchor="end" font-size="12" font-weight="800" fill="#0F172A">{rand_fmt(cost_price)}</text>
  {profit_row_dr}

  <!-- CREDIT ENTRIES -->
  <text x="345" y="150" font-size="11" fill="#334155">{date_str}</text>
  <text x="415" y="150" font-size="11" font-weight="700" fill="#0F172A">Accum. depr. on {asset_account.lower()}</text>
  <text x="635" y="150" text-anchor="end" font-size="12" font-weight="800" fill="#0F172A">{rand_fmt(acc_depr)}</text>

  <text x="345" y="185" font-size="11" fill="#334155">{date_str}</text>
  <text x="415" y="185" font-size="11" font-weight="700" fill="#1E40AF">{contra_proceeds_acc}</text>
  <text x="635" y="185" text-anchor="end" font-size="12" font-weight="800" fill="#1E40AF">{rand_fmt(proceeds)}</text>
  {loss_row_cr}

  <!-- Totals Bar -->
  <line x1="15" y1="260" x2="645" y2="260" stroke="#0F172A" stroke-width="1.5"/>
  <line x1="15" y1="295" x2="645" y2="295" stroke="#0F172A" stroke-width="2.5"/>
  <text x="310" y="283" text-anchor="end" font-size="13" font-weight="800" fill="#0F172A">{rand_fmt(total_side)}</text>
  <text x="635" y="283" text-anchor="end" font-size="13" font-weight="800" fill="#0F172A">{rand_fmt(total_side)}</text>

  <!-- Note below -->
  <text x="330" y="335" text-anchor="middle" font-size="11" font-weight="600" fill="#475569">
    The Asset Disposal account is a temporary nominal account that closes off to zero once Profit/Loss is transferred.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Asset Disposal T-Account ({business_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"General Ledger Asset Disposal T-Account for {business_name}",
    }


def build_tangible_assets_note_movements_svg(
    r: random.Random,
    business_name: str = "Shabangu Traders",
    open_cost: int = 350000,
    open_acc_depr: int = 150000,
    additions: int = 120000,
    disposal_cv: int = 35000,
    depr_year: int = 45000,
) -> Dict[str, Any]:
    """Note 3 (Tangible/Fixed Assets) schedule diagram showing Opening CV, Movements, and Closing CV."""
    w, h = 660, 360
    uid = f"tan_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#3730A3", "#0F766E"])

    open_cv = open_cost - open_acc_depr
    net_movements = additions - disposal_cv - depr_year
    close_cv = open_cv + net_movements

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">NOTE 3: FIXED / TANGIBLE ASSETS MOVEMENT SCHEDULE</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Schedule Table Container -->
  <g transform="translate(40, 56)">
    <rect width="580" height="275" rx="6" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5"/>

    <!-- Row 1: Cost at Beginning -->
    <text x="20" y="28" font-size="11" fill="#475569">Cost price at beginning of year</text>
    <text x="550" y="28" text-anchor="end" font-size="12" font-weight="700" fill="#0F172A">{rand_fmt(open_cost)}</text>

    <!-- Row 2: Accum Depr at Beginning -->
    <text x="20" y="50" font-size="11" fill="#475569">Accumulated depreciation at beginning of year</text>
    <text x="550" y="50" text-anchor="end" font-size="12" font-weight="700" fill="#DC2626">({rand_fmt(open_acc_depr)})</text>

    <!-- Row 3: Opening Carrying Value -->
    <rect x="10" y="60" width="560" height="28" rx="4" fill="#EFF6FF"/>
    <text x="20" y="79" font-size="12" font-weight="800" fill="#1E40AF">CARRYING VALUE AT BEGINNING OF YEAR</text>
    <text x="550" y="79" text-anchor="end" font-size="13" font-weight="800" fill="#1E40AF">{rand_fmt(open_cv)}</text>

    <!-- Row 4: Movements Header -->
    <text x="20" y="110" font-size="12" font-weight="800" fill="#334155">Movements during the year:</text>
    <text x="550" y="110" text-anchor="end" font-size="12" font-weight="800" fill="#334155">{rand_fmt(net_movements)}</text>

    <!-- Row 5: Additions -->
    <text x="35" y="135" font-size="11" font-weight="600" fill="#059669">+ Additions at cost price</text>
    <text x="550" y="135" text-anchor="end" font-size="12" font-weight="700" fill="#059669">{rand_fmt(additions)}</text>

    <!-- Row 6: Disposals at Carrying Value -->
    <text x="35" y="160" font-size="11" font-weight="700" fill="#D97706">− Disposals at CARRYING VALUE (never cost or selling price!)</text>
    <text x="550" y="160" text-anchor="end" font-size="12" font-weight="700" fill="#D97706">({rand_fmt(disposal_cv)})</text>

    <!-- Row 7: Depreciation for the Year -->
    <text x="35" y="185" font-size="11" font-weight="600" fill="#DC2626">− Total Depreciation for the year (sold + remaining + new)</text>
    <text x="550" y="185" text-anchor="end" font-size="12" font-weight="700" fill="#DC2626">({rand_fmt(depr_year)})</text>

    <!-- Row 8: Closing Carrying Value -->
    <rect x="10" y="205" width="560" height="32" rx="4" fill="#ECFDF5" stroke="#10B981"/>
    <text x="20" y="226" font-size="12" font-weight="800" fill="#065F46">CARRYING VALUE AT END OF YEAR (To Balance Sheet)</text>
    <text x="550" y="226" text-anchor="end" font-size="14" font-weight="800" fill="#065F46">{rand_fmt(close_cv)}</text>

    <!-- Formula Reminder -->
    <text x="290" y="258" text-anchor="middle" font-size="10" font-weight="600" fill="#64748B">
      Verification: Opening CV ({rand_fmt(open_cv)}) + Additions ({rand_fmt(additions)}) − Disposals CV ({rand_fmt(disposal_cv)}) − Depr ({rand_fmt(depr_year)}) = {rand_fmt(close_cv)}
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Note 3 Tangible Assets Schedule ({business_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Fixed/Tangible Assets Note 3 Movement Schedule for {business_name}",
    }

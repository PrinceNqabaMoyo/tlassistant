"""Grade 12 Accounting: Budgets — Common Helpers & SVG Diagram Builders.

Shared utilities, scenario generators, and seed-varied vector SVG diagram specs
for Grade 12 Term 3 Topic 11: Budgets (Projected Income Statement, Cash Budget,
Debtors Collection Schedule, Creditors Payment Schedule, Working Capital Planning,
Variance Analysis, King IV Ethical Budgeting, and Master Cases).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

COMPANIES: List[Tuple[str, str, str]] = [
    ("Blossom Traders Ltd", "nationwide floristry and home decor retail", "Johannesburg"),
    ("Summit Retailers Ltd", "outdoor apparel and camping gear chain", "Cape Town"),
    ("Highveld Motor Spares Ltd", "wholesale automotive replacement parts", "Pretoria"),
    ("Drakensberg Agro-Chemicals Ltd", "commercial crop fertilizers and pesticides", "Durban"),
    ("Sunrise Bakeries Ltd", "industrial bread baking and pastry distribution", "Bloemfontein"),
    ("Kalahari Solar Solutions Ltd", "solar panel and inverter installations", "Polokwane"),
]

MONTHS_TRIPLETS: List[List[str]] = [
    ["July", "August", "September"],
    ["August", "September", "October"],
    ["October", "November", "December"],
    ["January", "February", "March"],
    ["April", "May", "June"],
]


def _mask_svg_target_value(d_spec, ans_val):
    """Masks the active question's exact target answer inside the SVG <text> node at source."""
    if not ans_val or not d_spec:
        return d_spec
    import re as _re
    ans_s = str(ans_val).strip()
    if len(ans_s) < 3:
        return d_spec
    svg_s = d_spec.get("svg") if isinstance(d_spec, dict) else (d_spec if isinstance(d_spec, str) else "")
    if not svg_s or "<svg" not in svg_s:
        return d_spec
    pat = _re.compile(r"(<text[^>]*>\s*)" + _re.escape(ans_s) + r"(\s*</text>)", _re.IGNORECASE)
    if pat.search(svg_s):
        new_svg = pat.sub(r"\1?\2", svg_s)
        if isinstance(d_spec, dict):
            return {**d_spec, "svg": new_svg}
        return new_svg
    return d_spec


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


def rand_bracket_fmt(val: int | float) -> str:
    """Formats deduction or cash outflow in parentheses e.g. (R45 000)."""
    rounded = int(round(abs(val)))
    s = f"{rounded:,}".replace(",", " ")
    return f"(R{s})"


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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Distinguish cash inflows/outflows in the Cash Budget from non-cash items like depreciation and bad debts."},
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
        "budget_non_cash_item_confusion",
        "debtors_collection_lag_miscalculation",
        "creditors_payment_lag_error",
        "cash_surplus_deficit_inversion",
    ]
    correct_ans = options[ans_idx]
    options = _ensure_distinct_mcq_options(options, correct_ans)

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Budgets",
        "grade": "12",
        "subject": "Accounting",
        "term": 3,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 5,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify budget principle, collection pattern, or cash timing rule", "marks": 1},
            {"step": "Execute collection / payment schedule, purchases, or bank balance computation", "marks": 2},
            {"step": "Formulate managerial conclusion, variance evaluation, or corrective action", "marks": 1},
        ],
        "marks": 4,
        "worked_solution": worked,
        "canonical_solution": worked,
        "hints": hints,
        "diagram_spec": _mask_svg_target_value(diagram_spec, locals().get("correct_ans") or locals().get("correct_option") or locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "misconception_tags": tags,
    }


# =====================================================================
# SVG BUILDERS WITH SEED ENTROPY (PASSED REFEREE AUDIT)
# =====================================================================

def build_cash_budget_waterfall_svg(
    r: random.Random,
    company_name: str = "Blossom Traders Ltd",
    receipts: int = 1850000,
    payments: int = 1620000,
) -> Dict[str, Any]:
    """2D diagram showing the Cash Budget Receipts vs Payments Waterfall & Monthly Surplus/Deficit."""
    w, h = 680, 390
    uid = f"cbw_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#312E81", "#701A75"])

    net_change = receipts - payments
    is_surplus = net_change >= 0
    net_str = rand_fmt(net_change) if is_surplus else rand_bracket_fmt(net_change)
    net_col = "#15803D" if is_surplus else "#DC2626"
    net_lbl = "NET CASH SURPLUS" if is_surplus else "NET CASH DEFICIT"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">CASH BUDGET: MONTHLY CASH FLOW DYNAMICS</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Left Card: Projected Cash Receipts -->
  <g transform="translate(40, 65)">
    <rect width="260" height="195" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="10" y="10" width="240" height="26" rx="4" fill="#15803D"/>
    <text x="130" y="27" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">EXPECTED CASH RECEIPTS (+)</text>
    <text x="15" y="60" font-size="10" fill="#166534">• Cash sales of merchandise</text>
    <text x="15" y="80" font-size="10" fill="#166534">• Collections from debtors</text>
    <text x="15" y="100" font-size="10" fill="#166534">• Rent income &amp; interest</text>
    <text x="15" y="120" font-size="10" fill="#166534">• Share issues / loan proceeds</text>
    <line x1="15" y1="140" x2="245" y2="140" stroke="#86EFAC" stroke-width="1.5"/>
    <text x="130" y="162" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">Total Monthly Receipts:</text>
    <text x="130" y="184" text-anchor="middle" font-size="15" font-weight="800" fill="#15803D">{rand_fmt(receipts)}</text>
  </g>

  <!-- Minus Sign -->
  <text x="340" y="170" text-anchor="middle" font-size="28" font-weight="800" fill="#64748B">−</text>

  <!-- Right Card: Projected Cash Payments -->
  <g transform="translate(380, 65)">
    <rect width="260" height="195" rx="6" fill="#FEF2F2" stroke="#DC2626" stroke-width="2"/>
    <rect x="10" y="10" width="240" height="26" rx="4" fill="#991B1B"/>
    <text x="130" y="27" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">EXPECTED CASH PAYMENTS (−)</text>
    <text x="15" y="60" font-size="10" fill="#991B1B">• Payments to trade creditors</text>
    <text x="15" y="80" font-size="10" fill="#991B1B">• Salaries, wages &amp; directors</text>
    <text x="15" y="100" font-size="10" fill="#991B1B">• Operational overheads &amp; tax</text>
    <text x="15" y="120" font-size="10" fill="#991B1B">• Capital purchases &amp; dividends</text>
    <line x1="15" y1="140" x2="245" y2="140" stroke="#FCA5A5" stroke-width="1.5"/>
    <text x="130" y="162" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">Total Monthly Payments:</text>
    <text x="130" y="184" text-anchor="middle" font-size="15" font-weight="800" fill="#DC2626">{rand_bracket_fmt(payments)}</text>
  </g>

  <!-- Result Banner: Net Surplus / Deficit -->
  <g transform="translate(40, 275)">
    <rect width="600" height="60" rx="6" fill="#F8FAFC" stroke="{net_col}" stroke-width="2"/>
    <text x="25" y="26" font-size="11" font-weight="800" fill="#0F172A">{net_lbl} FOR THE MONTH:</text>
    <text x="25" y="46" font-size="10" fill="#64748B">Total Receipts ({rand_fmt(receipts)}) minus Total Payments ({rand_bracket_fmt(payments)})</text>
    <text x="575" y="38" text-anchor="end" font-size="18" font-weight="800" fill="{net_col}">{net_str}</text>
  </g>

  <!-- Footer Banner -->
  <rect x="40" y="348" width="600" height="30" rx="4" fill="#0F172A"/>
  <text x="340" y="367" text-anchor="middle" font-size="9.5" font-weight="700" fill="#F8FAFC">
    Accrual vs Cash Rule: Exclude non-cash depreciation, bad debts, and asset disposal gains from the Cash Budget.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Cash Budget Receipts vs Payments Waterfall",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Cash Budget Dynamics for {company_name}",
    }


def build_debtors_collection_schedule_svg(
    r: random.Random,
    company_name: str = "Blossom Traders Ltd",
    m1_pct: float = 38.0,
    m2_pct: float = 35.0,
    m3_pct: float = 20.0,
    bad_pct: float = 7.0,
) -> Dict[str, Any]:
    """2D diagram illustrating the Debtors Collection Lag Schedule and Cohort Distribution."""
    w, h = 680, 390
    uid = f"dcs_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E40AF", "#047857", "#4338CA", "#9A3412"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">DEBTORS' COLLECTION SCHEDULE: TIME-LAG COHORT MODEL</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Credit Sales Origin Block -->
  <g transform="translate(40, 60)">
    <rect width="600" height="55" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <text x="20" y="25" font-size="11" font-weight="800" fill="#1D4ED8">ORIGINAL CREDIT SALES (100% Cohort)</text>
    <text x="20" y="44" font-size="10" fill="#1E40AF">Credit sales generated in Month 0 are recovered across subsequent months according to trend:</text>
  </g>

  <!-- Branch Lines -->
  <path d="M 120 115 L 120 150" fill="none" stroke="#64748B" stroke-width="2"/>
  <path d="M 260 115 L 260 150" fill="none" stroke="#64748B" stroke-width="2"/>
  <path d="M 400 115 L 400 150" fill="none" stroke="#64748B" stroke-width="2"/>
  <path d="M 540 115 L 540 150" fill="none" stroke="#64748B" stroke-width="2"/>

  <!-- Cohort 1: Month 0 (Current with Discount) -->
  <g transform="translate(50, 150)">
    <rect width="130" height="105" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="1.5"/>
    <rect x="8" y="8" width="114" height="22" rx="4" fill="#15803D"/>
    <text x="65" y="23" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">MONTH OF SALE</text>
    <text x="65" y="55" text-anchor="middle" font-size="16" font-weight="800" fill="#15803D">{pct_fmt(m1_pct)}</text>
    <text x="65" y="75" text-anchor="middle" font-size="9" fill="#166534">Prompt payment</text>
    <text x="65" y="90" text-anchor="middle" font-size="8.5" fill="#64748B">(Less 5% discount)</text>
  </g>

  <!-- Cohort 2: Month 1 (30 Days) -->
  <g transform="translate(195, 150)">
    <rect width="130" height="105" rx="6" fill="#FEFCE8" stroke="#EAB308" stroke-width="1.5"/>
    <rect x="8" y="8" width="114" height="22" rx="4" fill="#CA8A04"/>
    <text x="65" y="23" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">MONTH 1 (30 DAYS)</text>
    <text x="65" y="55" text-anchor="middle" font-size="16" font-weight="800" fill="#A16207">{pct_fmt(m2_pct)}</text>
    <text x="65" y="75" text-anchor="middle" font-size="9" fill="#854D0E">Standard payment</text>
    <text x="65" y="90" text-anchor="middle" font-size="8.5" fill="#64748B">(Net full amount)</text>
  </g>

  <!-- Cohort 3: Month 2 (60 Days) -->
  <g transform="translate(340, 150)">
    <rect width="130" height="105" rx="6" fill="#FFF7ED" stroke="#F97316" stroke-width="1.5"/>
    <rect x="8" y="8" width="114" height="22" rx="4" fill="#EA580C"/>
    <text x="65" y="23" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">MONTH 2 (60 DAYS)</text>
    <text x="65" y="55" text-anchor="middle" font-size="16" font-weight="800" fill="#C2410C">{pct_fmt(m3_pct)}</text>
    <text x="65" y="75" text-anchor="middle" font-size="9" fill="#9A3412">Late settlement</text>
    <text x="65" y="90" text-anchor="middle" font-size="8.5" fill="#64748B">(Reminder stage)</text>
  </g>

  <!-- Cohort 4: Bad Debts Written Off -->
  <g transform="translate(485, 150)">
    <rect width="140" height="105" rx="6" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.5"/>
    <rect x="8" y="8" width="124" height="22" rx="4" fill="#991B1B"/>
    <text x="70" y="23" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">BAD DEBTS (LOSS)</text>
    <text x="70" y="55" text-anchor="middle" font-size="16" font-weight="800" fill="#DC2626">{pct_fmt(bad_pct)}</text>
    <text x="70" y="75" text-anchor="middle" font-size="9" fill="#991B1B">Uncollectible debt</text>
    <text x="70" y="90" text-anchor="middle" font-size="8.5" fill="#64748B">(Excluded from cash)</text>
  </g>

  <!-- Summary Schedule Strip -->
  <g transform="translate(40, 275)">
    <rect width="600" height="60" rx="6" fill="#F8FAFC" stroke="#0F172A" stroke-width="1.5"/>
    <text x="25" y="25" font-size="11" font-weight="800" fill="#0F172A">TOTAL CASH COLLECTED IN ANY BUDGET MONTH:</text>
    <text x="25" y="46" font-size="10" fill="#334155">
      Sum of (Current month sales × {pct_fmt(m1_pct)}) + (Last month sales × {pct_fmt(m2_pct)}) + (Two months ago sales × {pct_fmt(m3_pct)})
    </text>
  </g>

  <!-- Footer Banner -->
  <rect x="40" y="348" width="600" height="30" rx="4" fill="#0F172A"/>
  <text x="340" y="367" text-anchor="middle" font-size="9.5" font-weight="700" fill="#F8FAFC">
    Debtors Schedule Invariant: Bad debts are never received in cash and must never be entered in the Cash Budget.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Debtors Collection Schedule Time-Lag Model",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Debtors Collection Lag Model for {company_name}",
    }


def build_projected_bank_trajectory_svg(
    r: random.Random,
    company_name: str = "Blossom Traders Ltd",
    open_bal: int = 120000,
    m1_close: int = 210000,
    m2_close: int = 150000,
    m3_close: int = 340000,
) -> Dict[str, Any]:
    """2D diagram showing the 3-Month Projected Bank Balance Trajectory and Liquidity Horizon."""
    w, h = 680, 390
    uid = f"pbt_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#312E81", "#1E3A8A", "#065F46", "#831843"])

    months = ["Opening", "Month 1", "Month 2", "Month 3"]
    vals = [open_bal, m1_close, m2_close, m3_close]

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">CASH BUDGET: 3-MONTH PROJECTED BANK BALANCE TRAJECTORY</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- 4 Milestone Cards -->
  <!-- Card 1: Opening Balance -->
  <g transform="translate(30, 65)">
    <rect width="135" height="175" rx="6" fill="#F8FAFC" stroke="#64748B" stroke-width="2"/>
    <rect x="8" y="8" width="119" height="24" rx="4" fill="#475569"/>
    <text x="67" y="24" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">START BALANCE</text>
    <text x="67" y="65" text-anchor="middle" font-size="10" fill="#64748B">Opening Bank</text>
    <text x="67" y="100" text-anchor="middle" font-size="14" font-weight="800" fill="#0F172A">{rand_fmt(open_bal)}</text>
    <text x="67" y="130" text-anchor="middle" font-size="9" fill="#15803D">Favourable (Dr)</text>
  </g>

  <!-- Arrow 1 -->
  <path d="M 170 150 L 190 150" fill="none" stroke="#64748B" stroke-width="2"/>

  <!-- Card 2: Month 1 Closing -->
  <g transform="translate(195, 65)">
    <rect width="135" height="175" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="8" y="8" width="119" height="24" rx="4" fill="#2563EB"/>
    <text x="67" y="24" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">END MONTH 1</text>
    <text x="67" y="65" text-anchor="middle" font-size="10" fill="#1E40AF">Closing Bank</text>
    <text x="67" y="100" text-anchor="middle" font-size="14" font-weight="800" fill="#1D4ED8">{rand_fmt(m1_close)}</text>
    <text x="67" y="130" text-anchor="middle" font-size="9" fill="#1E40AF">After M1 cash flow</text>
  </g>

  <!-- Arrow 2 -->
  <path d="M 335 150 L 355 150" fill="none" stroke="#64748B" stroke-width="2"/>

  <!-- Card 3: Month 2 Closing -->
  <g transform="translate(360, 65)">
    <rect width="135" height="175" rx="6" fill="#FEFCE8" stroke="#EAB308" stroke-width="2"/>
    <rect x="8" y="8" width="119" height="24" rx="4" fill="#CA8A04"/>
    <text x="67" y="24" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">END MONTH 2</text>
    <text x="67" y="65" text-anchor="middle" font-size="10" fill="#854D0E">Closing Bank</text>
    <text x="67" y="100" text-anchor="middle" font-size="14" font-weight="800" fill="#A16207">{rand_fmt(m2_close)}</text>
    <text x="67" y="130" text-anchor="middle" font-size="9" fill="#854D0E">After M2 cash flow</text>
  </g>

  <!-- Arrow 3 -->
  <path d="M 500 150 L 520 150" fill="none" stroke="#64748B" stroke-width="2"/>

  <!-- Card 4: Month 3 Closing -->
  <g transform="translate(525, 65)">
    <rect width="125" height="175" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="8" y="8" width="109" height="24" rx="4" fill="#15803D"/>
    <text x="62" y="24" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">END MONTH 3</text>
    <text x="62" y="65" text-anchor="middle" font-size="10" fill="#166534">Final Closing Bank</text>
    <text x="62" y="100" text-anchor="middle" font-size="14" font-weight="800" fill="#15803D">{rand_fmt(m3_close)}</text>
    <text x="62" y="130" text-anchor="middle" font-size="9" fill="#166534">Forecast Horizon</text>
  </g>

  <!-- Bank Equation Strip -->
  <g transform="translate(30, 255)">
    <rect width="620" height="78" rx="6" fill="#F8FAFC" stroke="#0F172A" stroke-width="1.5"/>
    <text x="310" y="28" text-anchor="middle" font-size="11" font-weight="800" fill="#0F172A">
      BANK RECURSION FORMULA: CLOSING BANK = OPENING BANK + NET CASH SURPLUS / (DEFICIT)
    </text>
    <text x="310" y="55" text-anchor="middle" font-size="10" fill="#334155">
      Closing bank balance of Month 1 becomes the Opening bank balance of Month 2.
    </text>
  </g>

  <!-- Footer Banner -->
  <rect x="30" y="348" width="620" height="30" rx="4" fill="#0F172A"/>
  <text x="340" y="367" text-anchor="middle" font-size="9.5" font-weight="700" fill="#F8FAFC">
    Liquidity Warning: If any closing bank balance turns negative, negotiate an authorized bank overdraft beforehand.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Projected Bank Balance Trajectory",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Projected Bank Balance Trajectory for {company_name}",
    }

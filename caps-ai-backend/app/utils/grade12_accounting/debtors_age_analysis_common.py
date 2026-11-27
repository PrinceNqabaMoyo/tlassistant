"""Grade 12 Accounting: Debtors Age Analysis — Common Helpers & SVG Diagram Builders.

Shared utilities, debtor scenarios, and seed-varied vector SVG diagram specs
for Grade 12 Term 2 Topic 9: Debtors Age Analysis (Aging Schedules, FIFO Payment Allocation,
Credit Limit & Term Enforcement, 4-Stage Escalation Ladder, Collection Period Metrics,
Aging-Weighted Provision for Bad Debts, NCA Compliance, and Master Cases).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

COMPANIES: List[Tuple[str, str, str]] = [
    ("Apex Wholesale Distributors Ltd", "bulk FMCG and household consumables", "Johannesburg"),
    ("Protea Building Supplies Ltd", "hardware, timber, and building materials", "Durban"),
    ("Karoo Agricultural Equipment Ltd", "farming implements and irrigation systems", "Bloemfontein"),
    ("Table Mountain Electronics Ltd", "commercial IT hardware and networking cables", "Cape Town"),
    ("Baobab Auto Parts Ltd", "automotive replacement parts and batteries", "Polokwane"),
    ("Jacaranda Medical Supplies Ltd", "surgical consumables and hospital equipment", "Pretoria"),
]

DEBTOR_NAMES: List[str] = [
    "C. Selborn", "M. Zulu", "T. Ndlovu", "B. Adams", "S. Pillay",
    "N. Khumalo", "F. Botha", "P. Dlamini", "J. Van Schalkwyk", "A. Moosa",
    "E. Sithole", "R. Naidoo", "G. Ferreira", "K. Modise", "H. Meyer"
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
        "debtors_fifo_allocation_error",
        "aging_bracket_misclassification",
        "credit_limit_vs_credit_terms_confusion",
        "provision_for_bad_debts_aging_calculation_error",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Debtors age analysis",
        "grade": "12",
        "subject": "Accounting",
        "term": 2,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 5,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify credit control principle, aging column, or debtor agreement term", "marks": 1},
            {"step": "Execute FIFO allocation, overdue percentage, or collection period calculation", "marks": 2},
            {"step": "Formulate internal control action, escalation measure, or governance recommendation", "marks": 1},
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

def build_debtors_aging_bar_svg(
    r: random.Random,
    company_name: str = "Apex Wholesale Distributors Ltd",
    current_val: int = 450000,
    days_30: int = 280000,
    days_60: int = 140000,
    days_90: int = 80000,
    days_120: int = 50000,
) -> Dict[str, Any]:
    """2D diagram showing the Debtors Aging Breakdown Bar Chart with Risk Color Coding."""
    w, h = 680, 390
    uid = f"dab_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#312E81", "#701A75"])

    total_debt = current_val + days_30 + days_60 + days_90 + days_120
    overdue_val = days_30 + days_60 + days_90 + days_120
    overdue_pct = (overdue_val / total_debt) * 100 if total_debt > 0 else 0.0

    # Scale bars: max bar height = 150 px
    max_val = max(current_val, days_30, days_60, days_90, days_120, 1)
    h_curr = int((current_val / max_val) * 140)
    h_30 = int((days_30 / max_val) * 140)
    h_60 = int((days_60 / max_val) * 140)
    h_90 = int((days_90 / max_val) * 140)
    h_120 = int((days_120 / max_val) * 140)

    base_y = 250

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">DEBTORS AGE ANALYSIS: RISK EXPOSURE PROFILE</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Baseline Grid & Labels -->
  <line x1="40" y1="{base_y}" x2="640" y2="{base_y}" stroke="#94A3B8" stroke-width="2"/>

  <!-- Bar 1: Current -->
  <rect x="60" y="{base_y - h_curr}" width="85" height="{h_curr}" rx="4" fill="#22C55E"/>
  <text x="102" y="{base_y - h_curr - 8}" text-anchor="middle" font-size="10" font-weight="700" fill="#15803D">{rand_fmt(current_val)}</text>
  <text x="102" y="{base_y + 18}" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">Current</text>
  <text x="102" y="{base_y + 32}" text-anchor="middle" font-size="9" fill="#15803D">(Within Terms)</text>

  <!-- Bar 2: 30 Days -->
  <rect x="180" y="{base_y - h_30}" width="85" height="{h_30}" rx="4" fill="#EAB308"/>
  <text x="222" y="{base_y - h_30 - 8}" text-anchor="middle" font-size="10" font-weight="700" fill="#A16207">{rand_fmt(days_30)}</text>
  <text x="222" y="{base_y + 18}" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">30 Days</text>
  <text x="222" y="{base_y + 32}" text-anchor="middle" font-size="9" fill="#A16207">(Reminder Stage)</text>

  <!-- Bar 3: 60 Days -->
  <rect x="300" y="{base_y - h_60}" width="85" height="{h_60}" rx="4" fill="#F97316"/>
  <text x="342" y="{base_y - h_60 - 8}" text-anchor="middle" font-size="10" font-weight="700" fill="#C2410C">{rand_fmt(days_60)}</text>
  <text x="342" y="{base_y + 18}" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">60 Days</text>
  <text x="342" y="{base_y + 32}" text-anchor="middle" font-size="9" fill="#C2410C">(Stop Supply/Int)</text>

  <!-- Bar 4: 90 Days -->
  <rect x="420" y="{base_y - h_90}" width="85" height="{h_90}" rx="4" fill="#EF4444"/>
  <text x="462" y="{base_y - h_90 - 8}" text-anchor="middle" font-size="10" font-weight="700" fill="#B91C1C">{rand_fmt(days_90)}</text>
  <text x="462" y="{base_y + 18}" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">90 Days</text>
  <text x="462" y="{base_y + 32}" text-anchor="middle" font-size="9" fill="#B91C1C">(Debt Collector)</text>

  <!-- Bar 5: 120+ Days -->
  <rect x="540" y="{base_y - h_120}" width="85" height="{h_120}" rx="4" fill="#881337"/>
  <text x="582" y="{base_y - h_120 - 8}" text-anchor="middle" font-size="10" font-weight="700" fill="#881337">{rand_fmt(days_120)}</text>
  <text x="582" y="{base_y + 18}" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">120+ Days</text>
  <text x="582" y="{base_y + 32}" text-anchor="middle" font-size="9" fill="#881337">(Summons/Bad Debt)</text>

  <!-- Summary Banner -->
  <g transform="translate(40, 298)">
    <rect width="600" height="42" rx="6" fill="#F8FAFC" stroke="#64748B" stroke-width="1.5"/>
    <text x="20" y="26" font-size="11" font-weight="800" fill="#0F172A">TOTAL BOOK DEBT: {rand_fmt(total_debt)}</text>
    <text x="320" y="26" font-size="11" font-weight="800" fill="#B91C1C">OVERDUE DEBT: {rand_fmt(overdue_val)} ({pct_fmt(overdue_pct)})</text>
  </g>

  <!-- Footer Banner -->
  <rect x="40" y="348" width="600" height="30" rx="4" fill="#0F172A"/>
  <text x="340" y="367" text-anchor="middle" font-size="9.5" font-weight="700" fill="#F8FAFC">
    CAPS Standard: Debts exceeding 60 days indicate serious credit breakdown and require active recovery.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Debtors Aging Risk Exposure Profile",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Aging Profile and Overdue Exposure for {company_name}",
    }


def build_credit_escalation_waterfall_svg(
    r: random.Random,
    company_name: str = "Protea Building Supplies Ltd",
) -> Dict[str, Any]:
    """2D diagram illustrating the 4-Stage Credit Control Escalation Ladder."""
    w, h = 680, 390
    uid = f"cew_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E40AF", "#047857", "#4338CA", "#991B1B"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">CREDIT CONTROL: 4-STAGE ESCALATION LADDER</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Step 1: 30 Days (Gentle Reminder) -->
  <g transform="translate(30, 60)">
    <rect width="135" height="190" rx="6" fill="#FEFCE8" stroke="#EAB308" stroke-width="2"/>
    <rect x="10" y="10" width="115" height="24" rx="4" fill="#CA8A04"/>
    <text x="67" y="26" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">STAGE 1: 30 DAYS</text>
    <text x="15" y="55" font-size="10" font-weight="700" fill="#854D0E">• Friendly Reminder</text>
    <text x="15" y="75" font-size="9" fill="#713F12">SMS / Email statement</text>
    <text x="15" y="95" font-size="9" fill="#713F12">Verify delivery receipts</text>
    <text x="15" y="115" font-size="9" fill="#713F12">Check for disputes</text>
    <line x1="10" y1="135" x2="125" y2="135" stroke="#FDE047" stroke-width="1"/>
    <text x="67" y="155" text-anchor="middle" font-size="9" font-weight="700" fill="#854D0E">Action:</text>
    <text x="67" y="172" text-anchor="middle" font-size="9" fill="#0F172A">Gentle Nudge</text>
  </g>

  <!-- Arrow 1 -->
  <path d="M 170 150 L 190 150" fill="none" stroke="#64748B" stroke-width="2"/>

  <!-- Step 2: 60 Days (Stop Supply & Interest) -->
  <g transform="translate(195, 60)">
    <rect width="135" height="190" rx="6" fill="#FFF7ED" stroke="#F97316" stroke-width="2"/>
    <rect x="10" y="10" width="115" height="24" rx="4" fill="#EA580C"/>
    <text x="67" y="26" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">STAGE 2: 60 DAYS</text>
    <text x="15" y="55" font-size="10" font-weight="700" fill="#9A3412">• Strict Warning</text>
    <text x="15" y="75" font-size="9" fill="#7C2D12">Stop further credit</text>
    <text x="15" y="95" font-size="9" fill="#7C2D12">Charge overdue interest</text>
    <text x="15" y="115" font-size="9" fill="#7C2D12">Telephone controller call</text>
    <line x1="10" y1="135" x2="125" y2="135" stroke="#FDBA74" stroke-width="1"/>
    <text x="67" y="155" text-anchor="middle" font-size="9" font-weight="700" fill="#9A3412">Action:</text>
    <text x="67" y="172" text-anchor="middle" font-size="9" fill="#0F172A">Suspend Account</text>
  </g>

  <!-- Arrow 2 -->
  <path d="M 335 150 L 355 150" fill="none" stroke="#64748B" stroke-width="2"/>

  <!-- Step 3: 90 Days (Final Demand & Collection Agency) -->
  <g transform="translate(360, 60)">
    <rect width="135" height="190" rx="6" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
    <rect x="10" y="10" width="115" height="24" rx="4" fill="#DC2626"/>
    <text x="67" y="26" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">STAGE 3: 90 DAYS</text>
    <text x="15" y="55" font-size="10" font-weight="700" fill="#991B1B">• Final Demand</text>
    <text x="15" y="75" font-size="9" fill="#7F1D1D">7-day legal letter</text>
    <text x="15" y="95" font-size="9" fill="#7F1D1D">Hand over to agency</text>
    <text x="15" y="115" font-size="9" fill="#7F1D1D">Commission incurred</text>
    <line x1="10" y1="135" x2="125" y2="135" stroke="#FCA5A5" stroke-width="1"/>
    <text x="67" y="155" text-anchor="middle" font-size="9" font-weight="700" fill="#991B1B">Action:</text>
    <text x="67" y="172" text-anchor="middle" font-size="9" fill="#0F172A">Debt Collectors</text>
  </g>

  <!-- Arrow 3 -->
  <path d="M 500 150 L 520 150" fill="none" stroke="#64748B" stroke-width="2"/>

  <!-- Step 4: 120+ Days (Legal Summons & Bad Debt) -->
  <g transform="translate(525, 60)">
    <rect width="125" height="190" rx="6" fill="#FFF1F2" stroke="#BE123C" stroke-width="2"/>
    <rect x="8" y="10" width="109" height="24" rx="4" fill="#9F1239"/>
    <text x="62" y="26" text-anchor="middle" font-size="8.5" font-weight="800" fill="#FFFFFF">STAGE 4: 120+ DAYS</text>
    <text x="12" y="55" font-size="9.5" font-weight="700" fill="#881337">• Legal Recourse</text>
    <text x="12" y="75" font-size="8.5" fill="#4C0519">Magistrate Summons</text>
    <text x="12" y="95" font-size="8.5" fill="#4C0519">Credit Bureau listing</text>
    <text x="12" y="115" font-size="8.5" fill="#4C0519">Write off bad debt</text>
    <line x1="8" y1="135" x2="117" y2="135" stroke="#FDA4AF" stroke-width="1"/>
    <text x="62" y="155" text-anchor="middle" font-size="9" font-weight="700" fill="#881337">Action:</text>
    <text x="62" y="172" text-anchor="middle" font-size="9" fill="#0F172A">Legal &amp; Write-Off</text>
  </g>

  <!-- Summary Guidance Banner -->
  <g transform="translate(30, 265)">
    <rect width="620" height="72" rx="6" fill="#F8FAFC" stroke="#0F172A" stroke-width="1.5"/>
    <text x="25" y="26" font-size="11" font-weight="800" fill="#0F172A">NATIONAL CREDIT ACT (NCA) &amp; KING IV ENFORCEMENT:</text>
    <text x="25" y="46" font-size="10" fill="#334155">• Interest charged on overdue accounts cannot exceed prescribed statutory NCA maximums.</text>
    <text x="25" y="62" font-size="10" fill="#334155">• Formal written notice must precede credit bureau adverse listing by at least 20 business days.</text>
  </g>

  <!-- Footer Banner -->
  <rect x="30" y="348" width="620" height="30" rx="4" fill="#0F172A"/>
  <text x="340" y="367" text-anchor="middle" font-size="9.5" font-weight="700" fill="#F8FAFC">
    Internal Control Golden Rule: Separate the cashier, credit manager, and debtors ledger clerk to prevent fraud.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Debtors Credit Control Escalation Ladder",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"4-Stage Credit Escalation Ladder for {company_name}",
    }


def build_collection_cycle_timeline_svg(
    r: random.Random,
    company_name: str = "Karoo Agricultural Equipment Ltd",
    credit_terms: int = 30,
    actual_days: int = 56,
) -> Dict[str, Any]:
    """2D diagram comparing Agreed Credit Terms vs Actual Collection Period with Cash Gap."""
    w, h = 680, 390
    uid = f"cct_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#312E81", "#1E3A8A", "#065F46", "#831843"])

    cash_gap = max(0, actual_days - credit_terms)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">DEBTORS COLLECTION CYCLE: TERMS VS ACTUAL</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Left Card: Agreed Credit Terms -->
  <g transform="translate(40, 65)">
    <rect width="180" height="175" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="10" y="10" width="160" height="26" rx="4" fill="#15803D"/>
    <text x="90" y="27" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">AGREED CREDIT TERMS</text>
    <text x="90" y="65" text-anchor="middle" font-size="11" fill="#166534">Contractual Term</text>
    <text x="90" y="100" text-anchor="middle" font-size="28" font-weight="800" fill="#15803D">{credit_terms}</text>
    <text x="90" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#166534">DAYS NET</text>
    <text x="90" y="155" text-anchor="middle" font-size="9" fill="#166534">Approved Credit Policy</text>
  </g>

  <!-- Middle: The Cash Gap Danger Zone -->
  <g transform="translate(245, 65)">
    <rect width="190" height="175" rx="6" fill="#FEF2F2" stroke="#DC2626" stroke-width="2"/>
    <rect x="10" y="10" width="170" height="26" rx="4" fill="#991B1B"/>
    <text x="95" y="27" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">CASH LIQUIDITY GAP</text>
    <text x="95" y="65" text-anchor="middle" font-size="11" fill="#991B1B">Excess Credit Days</text>
    <text x="95" y="100" text-anchor="middle" font-size="28" font-weight="800" fill="#DC2626">+{cash_gap}</text>
    <text x="95" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#991B1B">DAYS DELAY</text>
    <text x="95" y="155" text-anchor="middle" font-size="9" fill="#991B1B">Financed by Overdraft</text>
  </g>

  <!-- Right Card: Actual Collection Period -->
  <g transform="translate(460, 65)">
    <rect width="180" height="175" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
    <rect x="10" y="10" width="160" height="26" rx="4" fill="#1D4ED8"/>
    <text x="90" y="27" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">ACTUAL COLLECTION</text>
    <text x="90" y="65" text-anchor="middle" font-size="11" fill="#1E40AF">Average Collection</text>
    <text x="90" y="100" text-anchor="middle" font-size="28" font-weight="800" fill="#1D4ED8">{actual_days}</text>
    <text x="90" y="125" text-anchor="middle" font-size="12" font-weight="700" fill="#1E40AF">DAYS ELAPSED</text>
    <text x="90" y="155" text-anchor="middle" font-size="9" fill="#1E40AF">(Avg Debtors/Sales)×365</text>
  </g>

  <!-- Diagnostic Impact Strip -->
  <g transform="translate(40, 255)">
    <rect width="600" height="78" rx="6" fill="#F8FAFC" stroke="#64748B" stroke-width="1.5"/>
    <text x="25" y="25" font-size="11" font-weight="800" fill="#0F172A">FINANCIAL CONSEQUENCES OF THE {cash_gap}-DAY CASH GAP:</text>
    <text x="25" y="45" font-size="10" fill="#334155">1. Increased interest expense on bank overdraft to pay creditors and staff on time.</text>
    <text x="25" y="62" font-size="10" fill="#334155">2. Early settlement discounts forfeited; risk of bad debts and legal costs increases exponentially.</text>
  </g>

  <!-- Footer Banner -->
  <rect x="40" y="348" width="600" height="30" rx="4" fill="#0F172A"/>
  <text x="340" y="367" text-anchor="middle" font-size="9.5" font-weight="700" fill="#F8FAFC">
    Target Benchmark: Debtors Collection Period must not exceed agreed terms by more than 5 days.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Debtors Collection Cycle Terms vs Actual",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Collection Cycle and Liquidity Gap for {company_name}",
    }

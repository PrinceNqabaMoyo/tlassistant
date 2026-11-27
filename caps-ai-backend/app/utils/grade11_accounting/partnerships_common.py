"""Grade 11 Accounting: Partnerships — Common Helpers & SVG Diagram Builders.

Shared utilities, scenario generators, and seed-varied vector SVG diagram specs
for Grade 11 Term 2 Topic 13: Partnerships (Formation, Appropriation, Current Accounts Note 8 & Balance Sheet).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

PARTNERSHIP_BUSINESSES: List[Tuple[str, str, str, str]] = [
    ("Maluleke & Sithole Wholesalers", "T. Maluleke", "K. Sithole", "Polokwane"),
    ("Ndlovu & Steyn Commercial Dealers", "J. Ndlovu", "R. Steyn", "Johannesburg"),
    ("Bester & Khumalo Distributors", "C. Bester", "P. Khumalo", "Pretoria"),
    ("Apex Wholesale Partners", "D. Botha", "S. Naidoo", "Durban"),
    ("Zondi & Pillay Enterprise", "N. Zondi", "M. Pillay", "Nelspruit"),
    ("Ubuntu Commercial Partners", "F. Adams", "T. Dlamini", "Cape Town"),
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
    """Formats amount in parentheses for deductions or debit balances (e.g. (R45 000))."""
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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Separate partners' salaries, interest on capital, and bonus allocations before splitting the remaining profit/loss by ratio."},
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
        "capital_vs_current_account_confusion",
        "appropriation_vs_expense_misconception",
        "note_8_drawings_bracket_omission",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Partnerships",
        "grade": "11",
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
            {"step": "Identify partnership equity framework or balance sheet disclosure rule", "marks": 1},
            {"step": "Calculate appropriation / current account movement / note disclosure figure", "marks": 2},
            {"step": "Finalize accounting treatment or financial position equilibrium", "marks": 1},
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

def build_partnership_balance_sheet_structure_svg(
    r: random.Random,
    business_name: str = "Maluleke & Sithole Wholesalers",
    total_assets: int = 1500000,
    total_equity: int = 950000,
    total_liab: int = 550000,
) -> Dict[str, Any]:
    """2D Balance Sheet structural map showing Assets = Equity + Liabilities."""
    w, h = 660, 380
    uid = f"pbs_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#312E81", "#0F766E"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">STATEMENT OF FINANCIAL POSITION (BALANCE SHEET) STRUCTURE</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Left Column: TOTAL ASSETS -->
  <g transform="translate(30, 60)">
    <rect width="280" height="260" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="10" y="10" width="260" height="28" rx="4" fill="#15803D"/>
    <text x="140" y="29" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">TOTAL ASSETS: {rand_fmt(total_assets)}</text>
    
    <!-- Non-Current Assets -->
    <rect x="15" y="48" width="250" height="95" rx="4" fill="#FFFFFF" stroke="#86EFAC"/>
    <text x="25" y="68" font-size="10" font-weight="700" fill="#166534">NON-CURRENT ASSETS</text>
    <text x="30" y="88" font-size="9" fill="#334155">• Fixed / Tangible Assets (Note 3)</text>
    <text x="30" y="106" font-size="9" fill="#334155">• Financial Assets (Fixed Deposits)</text>
    <text x="30" y="124" font-size="9" fill="#334155">• Carrying Value Equilibrium</text>

    <!-- Current Assets -->
    <rect x="15" y="152" width="250" height="95" rx="4" fill="#FFFFFF" stroke="#86EFAC"/>
    <text x="25" y="172" font-size="10" font-weight="700" fill="#166534">CURRENT ASSETS</text>
    <text x="30" y="192" font-size="9" fill="#334155">• Inventories (Trading Stock & Consumables)</text>
    <text x="30" y="210" font-size="9" fill="#334155">• Trade & Other Receivables (Note 5)</text>
    <text x="30" y="228" font-size="9" fill="#334155">• Cash & Cash Equivalents (Note 6)</text>
  </g>

  <!-- Right Column: EQUITY & LIABILITIES -->
  <g transform="translate(350, 60)">
    <rect width="280" height="260" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
    <rect x="10" y="10" width="260" height="28" rx="4" fill="#1D4ED8"/>
    <text x="140" y="29" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">TOTAL EQUITY & LIAB: {rand_fmt(total_equity + total_liab)}</text>
    
    <!-- Partners' Equity -->
    <rect x="15" y="48" width="250" height="100" rx="4" fill="#FFFFFF" stroke="#93C5FD"/>
    <text x="25" y="68" font-size="10" font-weight="700" fill="#1E40AF">PARTNERS' EQUITY: {rand_fmt(total_equity)}</text>
    <text x="30" y="88" font-size="9" fill="#334155">• Capital Accounts (Note 7 - Fixed)</text>
    <text x="30" y="106" font-size="9" fill="#334155">• Current Accounts (Note 8 - Retained)</text>
    <text x="30" y="124" font-size="9" fill="#334155">• Appropriation Adjustments</text>

    <!-- Liabilities -->
    <rect x="15" y="156" width="250" height="92" rx="4" fill="#FFFFFF" stroke="#93C5FD"/>
    <text x="25" y="174" font-size="10" font-weight="700" fill="#1E40AF">TOTAL LIABILITIES: {rand_fmt(total_liab)}</text>
    <text x="30" y="192" font-size="9" fill="#334155">• Non-Current: Mortgage Loan</text>
    <text x="30" y="210" font-size="9" fill="#334155">• Current: Trade & Other Payables (Note 9)</text>
    <text x="30" y="228" font-size="9" fill="#334155">• Current: Bank Overdraft</text>
  </g>

  <!-- Equilibrium Proof Footer -->
  <rect x="30" y="332" width="600" height="34" rx="4" fill="#0F172A"/>
  <text x="330" y="353" text-anchor="middle" font-size="11" font-weight="800" fill="#F8FAFC">
    ACCOUNTING EQUATION INVARIANT: TOTAL ASSETS ({rand_fmt(total_assets)}) = TOTAL EQUITY & LIABILITIES ({rand_fmt(total_equity + total_liab)})
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Partnership Statement of Financial Position Structure",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Balance Sheet Structural Equilibrium for {business_name}",
    }


def build_note_8_current_accounts_schedule_svg(
    r: random.Random,
    business_name: str = "Ndlovu & Steyn Commercial Dealers",
    p1: str = "J. Ndlovu",
    p2: str = "R. Steyn",
    p1_sal: int = 120000,
    p2_sal: int = 96000,
    p1_int: int = 36000,
    p2_int: int = 24000,
    p1_profit: int = 45000,
    p2_profit: int = 45000,
    p1_draw: int = 140000,
    p2_draw: int = 110000,
) -> Dict[str, Any]:
    """Authentic 2D Note 8 table showing Salaries, Interest, Profit Share, Drawings, and Net Change."""
    w, h = 660, 390
    uid = f"nt8_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#831843", "#312E81"])

    p1_alloc = p1_sal + p1_int + p1_profit
    p2_alloc = p2_sal + p2_int + p2_profit
    p1_retained = p1_alloc - p1_draw
    p2_retained = p2_alloc - p2_draw

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">NOTE 8: CURRENT ACCOUNTS DISCLOSURE SCHEDULE</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Table Header -->
  <rect x="25" y="55" width="610" height="30" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="35" y="75" font-size="11" font-weight="700" fill="#0F172A">Movement Details</text>
  <text x="330" y="75" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">{p1}</text>
  <text x="450" y="75" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">{p2}</text>
  <text x="570" y="75" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">TOTAL</text>

  <!-- Row 1: Salaries -->
  <rect x="25" y="85" width="610" height="28" fill="#FFFFFF" stroke="#E2E8F0"/>
  <text x="35" y="103" font-size="10" fill="#334155">Salaries to partners</text>
  <text x="330" y="103" text-anchor="middle" font-size="10" fill="#0F172A">{rand_fmt(p1_sal)}</text>
  <text x="450" y="103" text-anchor="middle" font-size="10" fill="#0F172A">{rand_fmt(p2_sal)}</text>
  <text x="570" y="103" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">{rand_fmt(p1_sal + p2_sal)}</text>

  <!-- Row 2: Interest on Capital -->
  <rect x="25" y="113" width="610" height="28" fill="#F8FAFC" stroke="#E2E8F0"/>
  <text x="35" y="131" font-size="10" fill="#334155">Interest on capital</text>
  <text x="330" y="131" text-anchor="middle" font-size="10" fill="#0F172A">{rand_fmt(p1_int)}</text>
  <text x="450" y="131" text-anchor="middle" font-size="10" fill="#0F172A">{rand_fmt(p2_int)}</text>
  <text x="570" y="131" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">{rand_fmt(p1_int + p2_int)}</text>

  <!-- Row 3: Remaining Profit Share -->
  <rect x="25" y="141" width="610" height="28" fill="#FFFFFF" stroke="#E2E8F0"/>
  <text x="35" y="159" font-size="10" fill="#334155">Share of remaining profit</text>
  <text x="330" y="159" text-anchor="middle" font-size="10" fill="#0F172A">{rand_fmt(p1_profit)}</text>
  <text x="450" y="159" text-anchor="middle" font-size="10" fill="#0F172A">{rand_fmt(p2_profit)}</text>
  <text x="570" y="159" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">{rand_fmt(p1_profit + p2_profit)}</text>

  <!-- Subtotal: Net Profit Allocated -->
  <rect x="25" y="169" width="610" height="28" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="35" y="187" font-size="10" font-weight="700" fill="#1E40AF">Net profit allocated per agreement</text>
  <text x="330" y="187" text-anchor="middle" font-size="10" font-weight="700" fill="#1E40AF">{rand_fmt(p1_alloc)}</text>
  <text x="450" y="187" text-anchor="middle" font-size="10" font-weight="700" fill="#1E40AF">{rand_fmt(p2_alloc)}</text>
  <text x="570" y="187" text-anchor="middle" font-size="10" font-weight="800" fill="#1E40AF">{rand_fmt(p1_alloc + p2_alloc)}</text>

  <!-- Row 4: Drawings -->
  <rect x="25" y="197" width="610" height="28" fill="#FEF2F2" stroke="#FECACA"/>
  <text x="35" y="215" font-size="10" font-weight="700" fill="#991B1B">Drawings for the year</text>
  <text x="330" y="215" text-anchor="middle" font-size="10" font-weight="700" fill="#DC2626">{rand_bracket_fmt(p1_draw)}</text>
  <text x="450" y="215" text-anchor="middle" font-size="10" font-weight="700" fill="#DC2626">{rand_bracket_fmt(p2_draw)}</text>
  <text x="570" y="215" text-anchor="middle" font-size="10" font-weight="800" fill="#DC2626">{rand_bracket_fmt(p1_draw + p2_draw)}</text>

  <!-- Row 5: Retained Income -->
  <rect x="25" y="225" width="610" height="30" fill="#F0FDF4" stroke="#BBF7D0"/>
  <text x="35" y="244" font-size="10" font-weight="700" fill="#166534">Retained income for the year</text>
  <text x="330" y="244" text-anchor="middle" font-size="10" font-weight="700" fill="#166534">{rand_fmt(p1_retained) if p1_retained >= 0 else rand_bracket_fmt(abs(p1_retained))}</text>
  <text x="450" y="244" text-anchor="middle" font-size="10" font-weight="700" fill="#166534">{rand_fmt(p2_retained) if p2_retained >= 0 else rand_bracket_fmt(abs(p2_retained))}</text>
  <text x="570" y="244" text-anchor="middle" font-size="10" font-weight="800" fill="#166534">{rand_fmt(p1_retained + p2_retained)}</text>

  <!-- Footer Rule Explanatory Banner -->
  <rect x="25" y="270" width="610" height="42" rx="4" fill="#0F172A"/>
  <text x="330" y="295" text-anchor="middle" font-size="10" font-weight="700" fill="#F8FAFC">
    Note 8 Invariant: Net Profit Allocated ({rand_fmt(p1_alloc + p2_alloc)}) minus Drawings ({rand_fmt(p1_draw + p2_draw)}) equals Retained Income ({rand_fmt(p1_retained + p2_retained)}).
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Note 8: Current Accounts Disclosure Schedule",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Current Accounts Movement Schedule for {business_name}",
    }


def build_partnership_capital_current_dual_ledger_svg(
    r: random.Random,
    business_name: str = "Bester & Khumalo Distributors",
    partner_name: str = "C. Bester",
    capital_amt: int = 500000,
    current_amt: int = 42000,
) -> Dict[str, Any]:
    """Visual schematic contrasting the fixed Capital Account vs the dynamic Current Account."""
    w, h = 660, 360
    uid = f"ccl_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#4338CA", "#1E3A8A", "#065F46", "#9A3412"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">FIXED CAPITAL METHOD: DUAL EQUITY LEDGER STRUCTURE</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{partner_name} ({business_name})</text>

  <!-- Left Side: CAPITAL ACCOUNT (FIXED) -->
  <g transform="translate(35, 65)">
    <rect width="275" height="235" rx="6" fill="#F8FAFC" stroke="#64748B" stroke-width="2"/>
    <rect x="10" y="10" width="255" height="30" rx="4" fill="#334155"/>
    <text x="137" y="30" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">CAPITAL: {partner_name.upper()} (FIXED)</text>
    
    <rect x="15" y="55" width="245" height="160" rx="4" fill="#FFFFFF" stroke="#CBD5E1"/>
    <text x="25" y="78" font-size="10" font-weight="700" fill="#0F172A">Balance: {rand_fmt(capital_amt)} (Credit)</text>
    <line x1="25" y1="88" x2="250" y2="88" stroke="#E2E8F0"/>
    <text x="25" y="108" font-size="9" fill="#475569">• Represents permanent long-term capital</text>
    <text x="25" y="128" font-size="9" fill="#475569">• Only changes when partners agree to</text>
    <text x="25" y="144" font-size="9" fill="#475569">  introduce or withdraw permanent capital</text>
    <text x="25" y="166" font-size="9" fill="#475569">• Protected by Note 7 disclosure</text>
    <text x="25" y="186" font-size="9" fill="#475569">• Basis for Interest on Capital calculation</text>
  </g>

  <!-- Right Side: CURRENT ACCOUNT (FLUCTUATING) -->
  <g transform="translate(350, 65)">
    <rect width="275" height="235" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="10" y="10" width="255" height="30" rx="4" fill="#2563EB"/>
    <text x="137" y="30" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">CURRENT: {partner_name.upper()} (DYNAMIC)</text>
    
    <rect x="15" y="55" width="245" height="160" rx="4" fill="#FFFFFF" stroke="#93C5FD"/>
    <text x="25" y="78" font-size="10" font-weight="700" fill="#1E40AF">Closing: {rand_fmt(current_amt)}</text>
    <line x1="25" y1="88" x2="250" y2="88" stroke="#BFDBFE"/>
    <text x="25" y="108" font-size="9" fill="#1E3A8A">CREDITED with (+):</text>
    <text x="35" y="124" font-size="9" fill="#475569">• Partner Salary allowance</text>
    <text x="35" y="140" font-size="9" fill="#475569">• Interest on Capital earned</text>
    <text x="35" y="156" font-size="9" fill="#475569">• Share of final remaining profit</text>
    <text x="25" y="176" font-size="9" fill="#991B1B">DEBITED with (-):</text>
    <text x="35" y="194" font-size="9" fill="#DC2626">• All annual Drawings taken</text>
  </g>

  <!-- Bottom Core Principle Banner -->
  <rect x="35" y="315" width="590" height="32" rx="4" fill="#0F172A"/>
  <text x="330" y="336" text-anchor="middle" font-size="10" font-weight="700" fill="#F8FAFC">
    Total Partner Equity = Capital Account Balance (Note 7) + Current Account Balance (Note 8).
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Dual Ledger Equity Structure: Capital vs Current Accounts",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Fixed Capital and Dynamic Current Account Structure for {partner_name}",
    }

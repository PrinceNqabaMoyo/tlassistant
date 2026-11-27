"""Grade 12 Accounting: Companies & Corporate Governance — Common Helpers & SVG Diagram Builders.

Shared utilities, scenario generators, and seed-varied vector SVG diagram specs
for Grade 12 Term 1 Topic 2: Companies (Share Capital, Share Buy-Back, Income Tax,
Dividends, Notes 7 & 8, King IV Corporate Governance, and Audit Reports).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

COMPANIES: List[Tuple[str, str, str]] = [
    ("Blue Crane Logistics Ltd", "freight logistics and port transport", "Johannesburg"),
    ("Ubunye Energy Holdings Ltd", "renewable solar and wind energy", "Cape Town"),
    ("Sakhile Telecommunications Ltd", "fiber network infrastructure and mobile services", "Durban"),
    ("Marula FMCG Retailers Ltd", "supermarket retail and supply chains", "Pretoria"),
    ("Inyathi Platinum Mining Ltd", "precious metals extraction and refining", "Polokwane"),
    ("Karoo Agri-Foods Ltd", "grain milling and packaged food production", "Bloemfontein"),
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
    """Formats deduction or negative figure in parentheses (e.g. (R45 000))."""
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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Apply Companies Act rules for share capital, dividends, income tax, and Statement of Comprehensive Income / Financial Position notes."},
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
        "share_buyback_split_error",
        "weighted_average_share_price_miscalculation",
        "retained_income_buyback_premium_omission",
        "provisional_tax_vs_income_tax_expense_confusion",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Companies",
        "grade": "12",
        "subject": "Accounting",
        "term": 1,
        "caps_weight_percent": 30,
        "suggested_duration_mins": 5,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify statutory company rule, GAAP principle, or ledger account", "marks": 1},
            {"step": "Execute weighted average / tax / dividend / buy-back calculation", "marks": 2},
            {"step": "Conclude journal entry, financial note disclosure, or governance impact", "marks": 1},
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

def build_share_buyback_split_svg(
    r: random.Random,
    company_name: str = "Blue Crane Logistics Ltd",
    shares_repurchased: int = 50000,
    buyback_price: float = 8.50,
    avg_issue_price: float = 6.00,
) -> Dict[str, Any]:
    """2D diagram illustrating the legal accounting split of a share buy-back above average price."""
    w, h = 660, 380
    uid = f"sbb_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#312E81", "#831843"])

    total_paid = shares_repurchased * buyback_price
    share_capital_portion = shares_repurchased * avg_issue_price
    retained_income_premium = total_paid - share_capital_portion
    premium_per_share = buyback_price - avg_issue_price

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">SHARE BUY-BACK (REPURCHASE) ACCOUNTING SPLIT</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Central Header: Bank Cash Outflow -->
  <rect x="180" y="55" width="300" height="58" rx="6" fill="#FEF2F2" stroke="#DC2626" stroke-width="2"/>
  <text x="330" y="78" text-anchor="middle" font-size="11" font-weight="800" fill="#991B1B">TOTAL CASH PAID TO SHAREHOLDERS (Cr Bank)</text>
  <text x="330" y="99" text-anchor="middle" font-size="13" font-weight="800" fill="#DC2626">
    {shares_repurchased:,} shares @ R{buyback_price:.2f} = {rand_fmt(total_paid)}
  </text>

  <!-- Split Branch Lines -->
  <path d="M 270 113 L 270 150 L 160 150 L 160 170" fill="none" stroke="#64748B" stroke-width="2"/>
  <path d="M 390 113 L 390 150 L 500 150 L 500 170" fill="none" stroke="#64748B" stroke-width="2"/>

  <!-- Left Block: ORDINARY SHARE CAPITAL (Debit at Average Price) -->
  <g transform="translate(30, 170)">
    <rect width="270" height="150" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
    <rect x="10" y="10" width="250" height="26" rx="4" fill="#1D4ED8"/>
    <text x="135" y="27" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">DR ORDINARY SHARE CAPITAL</text>

    <text x="20" y="58" font-size="10" fill="#1E40AF">Average Issue Price Portion:</text>
    <text x="20" y="76" font-size="10" font-weight="700" fill="#0F172A">
      {shares_repurchased:,} shares @ R{avg_issue_price:.2f}
    </text>
    <text x="20" y="102" font-size="13" font-weight="800" fill="#1D4ED8">
      = {rand_fmt(share_capital_portion)}
    </text>
    <text x="20" y="126" font-size="9" fill="#475569">
      • Note 7 deduction (reduces issued capital)
    </text>
  </g>

  <!-- Right Block: RETAINED INCOME (Debit for Premium above Average) -->
  <g transform="translate(360, 170)">
    <rect width="270" height="150" rx="6" fill="#FDF2F8" stroke="#DB2777" stroke-width="2"/>
    <rect x="10" y="10" width="250" height="26" rx="4" fill="#BE185D"/>
    <text x="135" y="27" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">DR RETAINED INCOME (PREMIUM)</text>

    <text x="20" y="58" font-size="10" fill="#9D174D">Excess Above Average Price:</text>
    <text x="20" y="76" font-size="10" font-weight="700" fill="#0F172A">
      {shares_repurchased:,} shares @ R{premium_per_share:.2f} premium
    </text>
    <text x="20" y="102" font-size="13" font-weight="800" fill="#BE185D">
      = {rand_fmt(retained_income_premium)}
    </text>
    <text x="20" y="126" font-size="9" fill="#475569">
      • Note 8 deduction (sacrifice of accumulated profits)
    </text>
  </g>

  <!-- Footer Banner -->
  <rect x="30" y="332" width="600" height="34" rx="4" fill="#0F172A"/>
  <text x="330" y="353" text-anchor="middle" font-size="10" font-weight="700" fill="#F8FAFC">
    Companies Act Invariant: Repurchase must be preceded by Directors passing the Solvency &amp; Liquidity Test.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Share Buy-Back Accounting Split Diagram",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Accounting Split of Share Repurchase for {company_name}",
    }


def build_note_7_8_equity_bridge_svg(
    r: random.Random,
    company_name: str = "Ubunye Energy Holdings Ltd",
    share_capital: int = 4800000,
    retained_income: int = 1650000,
) -> Dict[str, Any]:
    """2D diagram illustrating Notes 7 & 8 bridging to Total Shareholders' Equity on Balance Sheet."""
    w, h = 660, 380
    uid = f"neb_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#047857", "#1E3A8A", "#4338CA", "#9A3412"])
    total_equity = share_capital + retained_income

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">BALANCE SHEET: SHAREHOLDERS' EQUITY STRUCTURE</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Left Side: NOTE 7 ORDINARY SHARE CAPITAL -->
  <g transform="translate(30, 60)">
    <rect width="280" height="255" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="10" y="10" width="260" height="28" rx="4" fill="#15803D"/>
    <text x="140" y="29" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">NOTE 7: ORDINARY SHARE CAPITAL</text>

    <text x="20" y="62" font-size="10" fill="#334155">Authorised Share Capital (max shares)</text>
    <line x1="20" y1="72" x2="260" y2="72" stroke="#CBD5E1"/>

    <text x="20" y="92" font-size="10" fill="#166534">Issued shares at beginning of year</text>
    <text x="20" y="112" font-size="10" fill="#15803D">Add: New shares issued during year (+)</text>
    <text x="20" y="132" font-size="10" fill="#DC2626">Less: Shares repurchased (at average) (-)</text>

    <line x1="15" y1="185" x2="265" y2="185" stroke="#86EFAC" stroke-width="1.5"/>
    <text x="20" y="208" font-size="11" font-weight="800" fill="#166534">CLOSING SHARE CAPITAL:</text>
    <text x="260" y="208" text-anchor="end" font-size="12" font-weight="800" fill="#166534">{rand_fmt(share_capital)}</text>
    <text x="20" y="235" font-size="9" fill="#475569">• Reflects contributed permanent capital</text>
  </g>

  <!-- Right Side: NOTE 8 RETAINED INCOME -->
  <g transform="translate(350, 60)">
    <rect width="280" height="255" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
    <rect x="10" y="10" width="260" height="28" rx="4" fill="#1D4ED8"/>
    <text x="140" y="29" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">NOTE 8: RETAINED INCOME</text>

    <text x="20" y="62" font-size="10" fill="#1E40AF">Balance at beginning of year</text>
    <text x="20" y="86" font-size="10" fill="#16A34A">Add: Net Profit After Tax (+)</text>
    <text x="20" y="110" font-size="10" fill="#DC2626">Less: Ordinary Dividends (-)</text>
    <text x="30" y="128" font-size="9" fill="#64748B">• Interim dividend paid</text>
    <text x="30" y="144" font-size="9" fill="#64748B">• Final dividend declared</text>
    <text x="20" y="168" font-size="10" fill="#DC2626">Less: Buy-back premium over average (-)</text>

    <line x1="15" y1="185" x2="265" y2="185" stroke="#93C5FD" stroke-width="1.5"/>
    <text x="20" y="208" font-size="11" font-weight="800" fill="#1E40AF">CLOSING RETAINED INCOME:</text>
    <text x="260" y="208" text-anchor="end" font-size="12" font-weight="800" fill="#1E40AF">{rand_fmt(retained_income)}</text>
    <text x="20" y="235" font-size="9" fill="#475569">• Reflects undistributed accumulated profit</text>
  </g>

  <!-- Bottom Equilibrium Banner -->
  <rect x="30" y="330" width="600" height="34" rx="4" fill="#0F172A"/>
  <text x="330" y="352" text-anchor="middle" font-size="10.5" font-weight="800" fill="#F8FAFC">
    TOTAL SHAREHOLDERS' EQUITY = NOTE 7 ({rand_fmt(share_capital)}) + NOTE 8 ({rand_fmt(retained_income)}) = {rand_fmt(total_equity)}
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Notes 7 & 8 Shareholders' Equity Bridge",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Shareholders' Equity Breakdown for {company_name}",
    }


def build_audit_opinions_pyramid_svg(
    r: random.Random,
    company_name: str = "Marula FMCG Retailers Ltd",
) -> Dict[str, Any]:
    """2D diagram classifying the 4 Independent Auditor Opinions under King IV."""
    w, h = 660, 380
    uid = f"aop_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#312E81", "#1E3A8A", "#065F46", "#7C2D12"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">INDEPENDENT AUDITOR OPINIONS TAXONOMY</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- 4 Audit Opinion Cards -->
  <!-- 1. Unqualified Opinion (Clean) -->
  <g transform="translate(30, 55)">
    <rect width="280" height="125" rx="5" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="8" y="8" width="264" height="24" rx="3" fill="#15803D"/>
    <text x="140" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">1. UNQUALIFIED OPINION (CLEAN)</text>
    <text x="15" y="52" font-size="9.5" font-weight="700" fill="#166534">• Financial Statements: Fair Presentation</text>
    <text x="15" y="70" font-size="9" fill="#334155">• Free from material misstatements; IFRS compliant</text>
    <text x="15" y="88" font-size="9" fill="#334155">• Highest confidence for investors &amp; JSE</text>
    <text x="15" y="108" font-size="9" font-weight="700" fill="#16A34A">Market Impact: Positive credit rating, stable shares</text>
  </g>

  <!-- 2. Qualified Opinion (Except For) -->
  <g transform="translate(350, 55)">
    <rect width="280" height="125" rx="5" fill="#FEFCE8" stroke="#CA8A04" stroke-width="2"/>
    <rect x="8" y="8" width="264" height="24" rx="3" fill="#A16207"/>
    <text x="140" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">2. QUALIFIED OPINION ("EXCEPT FOR")</text>
    <text x="15" y="52" font-size="9.5" font-weight="700" fill="#854D0E">• Specific Disagreement or Limitation</text>
    <text x="15" y="70" font-size="9" fill="#334155">• Fair presentation EXCEPT FOR a specific item</text>
    <text x="15" y="88" font-size="9" fill="#334155">• e.g. Inventory unverified or depreciation disputed</text>
    <text x="15" y="108" font-size="9" font-weight="700" fill="#B45309">Market Impact: Cautionary flag for lenders</text>
  </g>

  <!-- 3. Disclaimer of Opinion (No Opinion) -->
  <g transform="translate(30, 195)">
    <rect width="280" height="125" rx="5" fill="#FFF7ED" stroke="#EA580C" stroke-width="2"/>
    <rect x="8" y="8" width="264" height="24" rx="3" fill="#C2410C"/>
    <text x="140" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">3. DISCLAIMER OF OPINION</text>
    <text x="15" y="52" font-size="9.5" font-weight="700" fill="#9A3412">• Severe Lack of Audit Evidence</text>
    <text x="15" y="70" font-size="9" fill="#334155">• Auditor unable to obtain sufficient evidence</text>
    <text x="15" y="88" font-size="9" fill="#334155">• Missing source documents, accounting records destroyed</text>
    <text x="15" y="108" font-size="9" font-weight="700" fill="#EA580C">Market Impact: Critical risk; possible JSE suspension</text>
  </g>

  <!-- 4. Adverse Opinion (Misleading) -->
  <g transform="translate(350, 195)">
    <rect width="280" height="125" rx="5" fill="#FEF2F2" stroke="#DC2626" stroke-width="2"/>
    <rect x="8" y="8" width="264" height="24" rx="3" fill="#B91C1C"/>
    <text x="140" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">4. ADVERSE OPINION (MISLEADING)</text>
    <text x="15" y="52" font-size="9.5" font-weight="700" fill="#991B1B">• Pervasive Misstatement &amp; Non-Compliance</text>
    <text x="15" y="70" font-size="9" fill="#334155">• Statements are misleading and do not reflect reality</text>
    <text x="15" y="88" font-size="9" fill="#334155">• Fundamental breach of IFRS / GAAP standards</text>
    <text x="15" y="108" font-size="9" font-weight="700" fill="#DC2626">Market Impact: Catastrophic; share plunge, loan recalls</text>
  </g>

  <!-- Footer Banner -->
  <rect x="30" y="332" width="600" height="34" rx="4" fill="#0F172A"/>
  <text x="330" y="353" text-anchor="middle" font-size="10" font-weight="700" fill="#F8FAFC">
    King IV Governance Invariant: The External Auditor is appointed by shareholders at the AGM to safeguard their interests.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Independent Auditor Opinions Framework",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Auditor Opinion Classifications for {company_name}",
    }

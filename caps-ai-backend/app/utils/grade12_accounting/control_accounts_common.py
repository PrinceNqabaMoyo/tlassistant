"""Grade 12 Accounting Term 2 Topic 8: Control accounts.
Common utilities, formatting helpers, and dynamic seed-varied vector 2D SVG builders.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks (figures are drawn, not narrated as text)
- South African South African National Curriculum Standards standards
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional, Tuple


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


def rand_fmt(val: float | int) -> str:
    """Formats numeric amounts as South African Rand (e.g. R1 250 000 or R25 400)."""
    sign = "-" if val < 0 else ""
    abs_val = abs(val)
    if isinstance(abs_val, int) or abs_val.is_integer():
        formatted = f"{int(abs_val):,}".replace(",", " ")
        return f"{sign}R{formatted}"
    formatted = f"{abs_val:,.2f}".replace(",", " ").replace(".", ",")
    return f"{sign}R{formatted}"


def num_fmt(val: float | int) -> str:
    """Formats raw numbers with space grouping (e.g. 50 000)."""
    sign = "-" if val < 0 else ""
    abs_val = abs(val)
    if isinstance(abs_val, int) or abs_val.is_integer():
        return f"{sign}{int(abs_val):,}".replace(",", " ")
    return f"{sign}{abs_val:,.2f}".replace(",", " ").replace(".", ",")


# ---------------------------------------------------------------------------
# Vector 2D SVG Spec Builders
# ---------------------------------------------------------------------------

def build_control_account_flow_svg(
    control_title: str,
    opening_bal: int,
    debits: int,
    credits: int,
    closing_bal: int,
    seed: int,
) -> str:
    """Emits an SVG General Ledger T-Account flow diagram showing postings to Control Account."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA", "#0D9488"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    is_debtors = "debtor" in control_title.lower()
    left_label = "DEBIT (+)" if is_debtors else "DEBIT (-)"
    right_label = "CREDIT (-)" if is_debtors else "CREDIT (+)"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradCtrl1" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradCtrl1)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">General Ledger Control Account: {control_title[:40]}</text>

  <!-- T-Account Structure -->
  <!-- Top T Bar -->
  <line x1="40" y1="90" x2="560" y2="90" stroke="#334155" stroke-width="2"/>
  <!-- Central Vertical Divider -->
  <line x1="300" y1="90" x2="300" y2="250" stroke="#334155" stroke-width="2"/>

  <!-- Column Headers -->
  <text x="170" y="80" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#1E40AF">{left_label}</text>
  <text x="430" y="80" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#047857">{right_label}</text>

  <!-- Left Side Postings -->
  <text x="50" y="115" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Balance b/d: {rand_fmt(opening_bal)}</text>
  <text x="50" y="140" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Total Debits: {rand_fmt(debits)}</text>
  <text x="50" y="165" font-family="system-ui, sans-serif" font-size="10" fill="#64748B">(Invoices, Interest, RD)</text>

  <!-- Right Side Postings -->
  <text x="315" y="115" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Total Credits: {rand_fmt(credits)}</text>
  <text x="315" y="140" font-family="system-ui, sans-serif" font-size="10" fill="#64748B">(Receipts, Allowances, Discounts)</text>
  <text x="315" y="175" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#0F172A">Balance c/d: {rand_fmt(closing_bal)}</text>

  <!-- Balancing Lines -->
  <line x1="40" y1="210" x2="560" y2="210" stroke="#64748B" stroke-width="1.2"/>
  <line x1="40" y1="235" x2="560" y2="235" stroke="#334155" stroke-width="1.8"/>
  <line x1="40" y1="240" x2="560" y2="240" stroke="#334155" stroke-width="1.8"/>

  <!-- Closing Balance Bring Down -->
  <text x="50" y="270" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E40AF">Balance b/d: {rand_fmt(closing_bal)}</text>
  <text x="315" y="270" font-family="system-ui, sans-serif" font-size="11" fill="#64748B" font-style="italic">Reconciled to Subsidiary Ledger List</text>

  <!-- Summary Banner -->
  <rect x="40" y="285" width="520" height="26" rx="4" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1"/>
  <text x="300" y="302" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#1D4ED8">Internal Control Verified: General Ledger Control Balance = {rand_fmt(closing_bal)}</text>
</svg>"""


def build_reconciliation_scales_svg(
    control_name: str,
    control_bal: int,
    list_bal: int,
    seed: int,
) -> str:
    """Emits an SVG balance scale diagram showing Control Account balancing with Subsidiary List."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#0284C7", "#059669", "#7C3AED", "#0D9488"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    balanced = (control_bal == list_bal)
    status_text = "BALANCED RECONCILIATION: CONTROL ACCOUNT = SUBSIDIARY LIST" if balanced else "RECONCILING DISCREPANCY"
    status_col = "#047857" if balanced else "#DC2626"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradCtrl2" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradCtrl2)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Control Account Reconciliation: {control_name}</text>

  <!-- Left: General Ledger Control Account -->
  <rect x="40" y="65" width="230" height="180" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.8"/>
  <rect x="40" y="65" width="230" height="30" rx="6" fill="#2563EB"/>
  <text x="155" y="85" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF">GENERAL LEDGER CONTROL</text>
  <text x="155" y="125" text-anchor="middle" font-family="system-ui, sans-serif" font-size="17" font-weight="bold" fill="#1E3A8A">{rand_fmt(control_bal)}</text>
  <line x1="55" y1="145" x2="255" y2="145" stroke="#BFDBFE" stroke-width="1"/>
  <text x="55" y="170" font-family="system-ui, sans-serif" font-size="11" fill="#1E40AF">• Summary Control Account</text>
  <text x="55" y="195" font-family="system-ui, sans-serif" font-size="11" fill="#1E40AF">• Monthly journal totals posted</text>
  <text x="55" y="220" font-family="system-ui, sans-serif" font-size="10" fill="#64748B" font-style="italic">General Ledger balance</text>

  <!-- Equal Symbol -->
  <circle cx="300" cy="155" r="16" fill="#FFFFFF" stroke="#64748B" stroke-width="2"/>
  <text x="300" y="161" text-anchor="middle" font-family="system-ui, sans-serif" font-size="18" font-weight="bold" fill="#0F172A">=</text>

  <!-- Right: Subsidiary Ledger List -->
  <rect x="330" y="65" width="230" height="180" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1.8"/>
  <rect x="330" y="65" width="230" height="30" rx="6" fill="#059669"/>
  <text x="445" y="85" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF">SUBSIDIARY LEDGER LIST</text>
  <text x="445" y="125" text-anchor="middle" font-family="system-ui, sans-serif" font-size="17" font-weight="bold" fill="#065F46">{rand_fmt(list_bal)}</text>
  <line x1="345" y1="145" x2="545" y2="145" stroke="#BBF7D0" stroke-width="1"/>
  <text x="345" y="170" font-family="system-ui, sans-serif" font-size="11" fill="#065F46">• Sum of individual customer accounts</text>
  <text x="345" y="195" font-family="system-ui, sans-serif" font-size="11" fill="#065F46">• Daily personal ledger postings</text>
  <text x="345" y="220" font-family="system-ui, sans-serif" font-size="10" fill="#64748B" font-style="italic">Schedule total</text>

  <!-- Verification banner -->
  <rect x="40" y="265" width="520" height="34" rx="6" fill="#FFFFFF" stroke="{status_col}" stroke-width="1.5"/>
  <text x="300" y="287" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="{status_col}">✓ {status_text}</text>
</svg>"""


# ---------------------------------------------------------------------------
# Standard Question Factory Function
# ---------------------------------------------------------------------------

def make_control_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "scales",
    scales_vals: Optional[Tuple[str, int, int]] = None,
    flow_vals: Optional[Tuple[str, int, int, int, int]] = None,
    misconception_tags: Optional[List[str]] = None,
    marks: int = 5,
    difficulty: str = "medium",
    mode: str = "compound",
) -> Dict[str, Any]:
    """Factory creating fully-compliant 6-pillar question payload with dynamic vector SVG diagram."""
    rng = random.Random(seed)
    shuffled_options = list(distractors[:3])
    shuffled_options.append(correct)
    rng.shuffle(shuffled_options)
    correct_idx = shuffled_options.index(correct)

    # Build vector diagram based on requested type
    if diagram_type == "flow" and flow_vals is not None:
        svg_content = build_control_account_flow_svg(flow_vals[0], flow_vals[1], flow_vals[2], flow_vals[3], flow_vals[4], seed)
    elif scales_vals is not None:
        svg_content = build_reconciliation_scales_svg(scales_vals[0], scales_vals[1], scales_vals[2], seed)
    else:
        svg_content = build_reconciliation_scales_svg("Debtors Control Reconciliation", 150_000, 150_000, seed)

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Control accounts",
        "grade": "12",
        "subject": "Accounting",
        "term": 2,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "difficulty": difficulty,
        "mode": mode,
        "question_title": title,
        "question_text": prompt,
        "options": shuffled_options,
        "correct_answer": correct,
        "answer_index": correct_idx,
        "marking_schema": [
            {"step": f"Selection of correct answer: {correct}", "marks": marks}
        ],
        "marks": marks,
        "worked_solution": (
            f"**Step-by-Step Control Accounts Solution:**\n\n"
            f"{steps_text}\n\n"
            f"**Conclusion:**\nThe correct choice is **{correct}**."
        ),
        "canonical_solution": correct,
        "hints": hints,
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "diagram_type": f"control_accounts_{diagram_type}",
            "seed_variant": f"seed_{seed}",
            "svg": _mask_svg_target_value(svg_content, locals().get("correct") or locals().get("ans") or locals().get("answer")),
            "svg_content": svg_content,
        },
        "misconception_tags": misconception_tags or ["control_accounts_reconciliation_error"],
    }

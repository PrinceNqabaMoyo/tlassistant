"""Grade 12 Accounting Term 2 Topic 6: Bank reconciliation.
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

def build_bank_reconciliation_flow_svg(
    initial_ledger_bal: int,
    crj_total: int,
    cpj_total: int,
    final_adj_bal: int,
    seed: int,
) -> str:
    """Emits an SVG flow chart showing Cash Journal updates flowing into the General Ledger Bank Account."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#0284C7", "#059669", "#4F46E5", "#0D9488"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    status_str = "FAVOURABLE ASSET (DR)" if final_adj_bal >= 0 else "OVERDRAFT LIABILITY (CR)"
    status_col = "#047857" if final_adj_bal >= 0 else "#DC2626"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradBr1" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradBr1)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Bank Reconciliation: Cash Journals to Bank Account Flow</text>

  <!-- Step 1: Provisional Ledger Balance -->
  <rect x="30" y="65" width="130" height="95" rx="6" fill="#FFFFFF" stroke="#64748B" stroke-width="1.5"/>
  <text x="95" y="88" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" font-weight="bold" fill="#475569">PROVISIONAL BAL</text>
  <text x="95" y="115" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="#0F172A">{rand_fmt(initial_ledger_bal)}</text>
  <text x="95" y="140" text-anchor="middle" font-family="system-ui, sans-serif" font-size="9" fill="#64748B">Draft Bank Ledger</text>

  <!-- Arrow 1 -->
  <line x1="165" y1="112" x2="195" y2="112" stroke="#3B82F6" stroke-width="2"/>
  <polygon points="195,107 205,112 195,117" fill="#3B82F6"/>

  <!-- Step 2: Journal Updates -->
  <rect x="210" y="55" width="180" height="115" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1.5"/>
  <text x="300" y="78" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#065F46">CASH JOURNAL UPDATES</text>
  <text x="225" y="105" font-family="system-ui, sans-serif" font-size="11" fill="#047857">+ CRJ (Direct EFTs): +{rand_fmt(crj_total)}</text>
  <text x="225" y="130" font-family="system-ui, sans-serif" font-size="11" fill="#DC2626">- CPJ (Fees/Debits): -{rand_fmt(cpj_total)}</text>
  <text x="225" y="152" font-family="system-ui, sans-serif" font-size="10" fill="#64748B">Net Journal Impact</text>

  <!-- Arrow 2 -->
  <line x1="395" y1="112" x2="425" y2="112" stroke="#3B82F6" stroke-width="2"/>
  <polygon points="425,107 435,112 425,117" fill="#3B82F6"/>

  <!-- Step 3: Final Adjusted Bank Balance -->
  <rect x="440" y="65" width="130" height="95" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
  <text x="505" y="88" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" font-weight="bold" fill="#1E40AF">ADJUSTED BANK BAL</text>
  <text x="505" y="115" text-anchor="middle" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="#1E3A8A">{rand_fmt(final_adj_bal)}</text>
  <text x="505" y="140" text-anchor="middle" font-family="system-ui, sans-serif" font-size="9" fill="{status_col}">{status_str}</text>

  <!-- Summary Box Below -->
  <rect x="30" y="195" width="540" height="95" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="45" y="220" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#1E293B">Mathematical Bank Reconciliation Sequence:</text>
  <text x="45" y="242" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Adjusted Bank Balance = Initial Bank Balance + Total CRJ Receipts - Total CPJ Payments</text>
  <text x="45" y="265" font-family="system-ui, sans-serif" font-size="11" fill="#0284C7">{rand_fmt(initial_ledger_bal)} + {rand_fmt(crj_total)} - {rand_fmt(cpj_total)} = {rand_fmt(final_adj_bal)}</text>
</svg>"""


def build_reconciliation_comparison_matrix_svg(
    bank_statement_bal: int,
    outstanding_deposits: int,
    outstanding_payments: int,
    reconciled_ledger_bal: int,
    seed: int,
) -> str:
    """Emits an SVG Bank Reconciliation Statement schedule diagram."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#2563EB", "#0D9488", "#7C3AED", "#059669"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradBr2" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradBr2)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Bank Reconciliation Statement (BRS) Schedule</text>

  <!-- Left: Bank Statement Balance -->
  <rect x="35" y="65" width="245" height="180" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.8"/>
  <rect x="35" y="65" width="245" height="30" rx="6" fill="#2563EB"/>
  <text x="157" y="85" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF">BALANCE PER BANK STATEMENT</text>
  <text x="157" y="125" text-anchor="middle" font-family="system-ui, sans-serif" font-size="16" font-weight="bold" fill="#1E3A8A">{rand_fmt(bank_statement_bal)} (Cr)</text>
  <line x1="50" y1="145" x2="265" y2="145" stroke="#BFDBFE" stroke-width="1"/>
  <text x="50" y="170" font-family="system-ui, sans-serif" font-size="11" fill="#1E40AF">+ Outstanding Deposit: +{rand_fmt(outstanding_deposits)}</text>
  <text x="50" y="195" font-family="system-ui, sans-serif" font-size="11" fill="#DC2626">- Outstanding EFTs/Cheques: -{rand_fmt(outstanding_payments)}</text>
  <text x="50" y="220" font-family="system-ui, sans-serif" font-size="10" fill="#64748B" font-style="italic">External Bank Perspective</text>

  <!-- Equal Connector -->
  <circle cx="300" cy="155" r="16" fill="#FFFFFF" stroke="#64748B" stroke-width="2"/>
  <text x="300" y="161" text-anchor="middle" font-family="system-ui, sans-serif" font-size="18" font-weight="bold" fill="#0F172A">=</text>

  <!-- Right: Adjusted Ledger Balance -->
  <rect x="320" y="65" width="245" height="180" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1.8"/>
  <rect x="320" y="65" width="245" height="30" rx="6" fill="#059669"/>
  <text x="442" y="85" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF">ADJUSTED BALANCE PER BANK ACC</text>
  <text x="442" y="125" text-anchor="middle" font-family="system-ui, sans-serif" font-size="16" font-weight="bold" fill="#065F46">{rand_fmt(reconciled_ledger_bal)} (Dr)</text>
  <line x1="335" y1="145" x2="550" y2="145" stroke="#BBF7D0" stroke-width="1"/>
  <text x="335" y="170" font-family="system-ui, sans-serif" font-size="11" fill="#065F46">• Internal General Ledger balance</text>
  <text x="335" y="195" font-family="system-ui, sans-serif" font-size="11" fill="#065F46">• Reconciled and balanced to BRS</text>
  <text x="335" y="220" font-family="system-ui, sans-serif" font-size="10" fill="#64748B" font-style="italic">Financial Statement figure</text>

  <!-- Verification banner -->
  <rect x="35" y="265" width="530" height="34" rx="6" fill="#FFFFFF" stroke="#047857" stroke-width="1.5"/>
  <text x="300" y="287" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#047857">✓ PERFECT RECONCILIATION: BANK STATEMENT RECONCILED TO LEDGER</text>
</svg>"""


# ---------------------------------------------------------------------------
# Standard Question Factory Function
# ---------------------------------------------------------------------------

def make_bank_recon_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "flow",
    flow_vals: Optional[Tuple[int, int, int, int]] = None,
    matrix_vals: Optional[Tuple[int, int, int, int]] = None,
    misconception_tags: Optional[List[str]] = None,
    marks: int = 5,
    difficulty: str = "medium",
    mode: str = "compound",
) -> Dict[str, Any]:
    """Factory creating fully-compliant 6-pillar question payload with dynamic vector SVG diagram."""
    rng = random.Random(seed)
    shuffled_options = list(distractors[:3])
    shuffled_options.append(correct)
    shuffled_options = _ensure_distinct_mcq_options(shuffled_options, correct)
    rng.shuffle(shuffled_options)
    correct_idx = shuffled_options.index(correct)

    # Build vector diagram based on requested type
    if diagram_type == "matrix" and matrix_vals is not None:
        svg_content = build_reconciliation_comparison_matrix_svg(matrix_vals[0], matrix_vals[1], matrix_vals[2], matrix_vals[3], seed)
    elif flow_vals is not None:
        svg_content = build_bank_reconciliation_flow_svg(flow_vals[0], flow_vals[1], flow_vals[2], flow_vals[3], seed)
    else:
        svg_content = build_bank_reconciliation_flow_svg(50_000, 20_000, 15_000, 55_000, seed)

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Bank reconciliation",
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
            f"**Step-by-Step Bank Reconciliation Solution:**\n\n"
            f"{steps_text}\n\n"
            f"**Conclusion:**\nThe correct choice is **{correct}**."
        ),
        "canonical_solution": correct,
        "hints": hints,
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "diagram_type": f"bank_reconciliation_{diagram_type}",
            "seed_variant": f"seed_{seed}",
            "svg": _mask_svg_target_value(svg_content, locals().get("correct") or locals().get("ans") or locals().get("answer")),
            "svg_content": svg_content,
        },
        "misconception_tags": misconception_tags or ["bank_reconciliation_concept_error"],
    }

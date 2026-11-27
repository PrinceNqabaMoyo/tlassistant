"""Grade 12 Accounting Term 1 Topic 3: Companies: Financial Statements and Notes.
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


def pct_fmt(val: float | int) -> str:
    """Formats percentage values (e.g. 28% or 33,3%)."""
    if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
        return f"{int(val)}%"
    return f"{val:.1f}%".replace(".", ",")


# ---------------------------------------------------------------------------
# Vector 2D SVG Spec Builders (Strictly Dynamic Seed-Varied Diagrams)
# ---------------------------------------------------------------------------

def build_income_statement_waterfall_svg(
    sales: int,
    gross_profit: int,
    operating_profit: int,
    net_profit: int,
    seed: int,
) -> str:
    """Emits an SVG waterfall visualization of the Statement of Comprehensive Income."""
    rng = random.Random(seed)
    # Visual dimensions
    w, h = 600, 320
    accent = rng.choice(["#1E3A8A", "#065F46", "#312E81", "#0F766E"])
    bar_pos = "#059669"
    bar_neg = "#DC2626"
    bg = "#F8FAFC"
    border = "#CBD5E1"

    # Compute bar heights proportional to sales
    max_val = max(sales, 1)
    bar_w = 70
    spacing = 110
    start_x = 70

    items = [
        ("Turnover (Sales)", sales, start_x, bar_pos, sales),
        ("Gross Profit", gross_profit, start_x + spacing, "#2563EB", gross_profit),
        ("Operating Profit", operating_profit, start_x + spacing * 2, "#4F46E5", operating_profit),
        ("Net Profit After Tax", net_profit, start_x + spacing * 3, accent, net_profit),
    ]

    svg_bars = []
    for label, val, bx, col, display_val in items:
        bh = max(int((val / max_val) * 160), 20)
        by = 240 - bh
        svg_bars.append(
            f'<rect x="{bx}" y="{by}" width="{bar_w}" height="{bh}" rx="4" fill="{col}" opacity="0.9" stroke="#1E293B" stroke-width="1.5"/>\n'
            f'<text x="{bx + bar_w // 2}" y="{by - 8}" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#0F172A">{rand_fmt(display_val)}</text>\n'
            f'<text x="{bx + bar_w // 2}" y="260" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">{label[:15]}</text>\n'
            f'<text x="{bx + bar_w // 2}" y="274" text-anchor="middle" font-family="system-ui, sans-serif" font-size="9" fill="#64748B">{label[15:]}</text>'
        )

    bars_markup = "\n".join(svg_bars)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGrad1" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.7"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGrad1)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Statement of Comprehensive Income (Income Statement) Flow</text>
  <line x1="40" y1="240" x2="560" y2="240" stroke="#94A3B8" stroke-width="1.5"/>
  {bars_markup}
  <text x="300" y="306" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" fill="#64748B" font-style="italic">South African CAPS Grade 12 Accounting • Corporate Financial Statement Flow</text>
</svg>"""


def build_balance_sheet_tree_svg(
    total_assets: int,
    total_equity: int,
    total_liabilities: int,
    seed: int,
) -> str:
    """Emits an SVG equilibrium scales diagram showing Total Assets = Equity + Liabilities."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#0284C7", "#0D9488", "#4338CA", "#059669"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    balanced = (total_assets == total_equity + total_liabilities)
    balance_status = "EQUILIBRIUM BALANCED: A = E + L" if balanced else "DISCREPANCY DETECTED"
    status_col = "#047857" if balanced else "#DC2626"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGrad2" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGrad2)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Statement of Financial Position (Balance Sheet) Structure</text>

  <!-- Left Pillar: Total Assets -->
  <rect x="40" y="65" width="230" height="185" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.8"/>
  <rect x="40" y="65" width="230" height="32" rx="6" fill="#2563EB"/>
  <text x="155" y="86" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">TOTAL ASSETS</text>
  <text x="155" y="130" text-anchor="middle" font-family="system-ui, sans-serif" font-size="17" font-weight="bold" fill="#1E3A8A">{rand_fmt(total_assets)}</text>
  <line x1="55" y1="150" x2="255" y2="150" stroke="#BFDBFE" stroke-width="1"/>
  <text x="60" y="175" font-family="system-ui, sans-serif" font-size="11" fill="#1E40AF">• Non-Current Assets (Notes 3 &amp; 4)</text>
  <text x="60" y="198" font-family="system-ui, sans-serif" font-size="11" fill="#1E40AF">• Current Assets (Notes 5 &amp; 6 + Cash)</text>
  <text x="60" y="222" font-family="system-ui, sans-serif" font-size="10" fill="#64748B" font-style="italic">Economic resources controlled</text>

  <!-- Equal Sign Box -->
  <circle cx="300" cy="157" r="18" fill="#FFFFFF" stroke="#64748B" stroke-width="2"/>
  <text x="300" y="163" text-anchor="middle" font-family="system-ui, sans-serif" font-size="20" font-weight="bold" fill="#0F172A">=</text>

  <!-- Right Pillar: Equity & Liabilities -->
  <rect x="330" y="65" width="230" height="185" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1.8"/>
  <rect x="330" y="65" width="230" height="32" rx="6" fill="#059669"/>
  <text x="445" y="86" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">EQUITY &amp; LIABILITIES</text>
  <text x="445" y="130" text-anchor="middle" font-family="system-ui, sans-serif" font-size="17" font-weight="bold" fill="#065F46">{rand_fmt(total_equity + total_liabilities)}</text>
  <line x1="345" y1="150" x2="545" y2="150" stroke="#BBF7D0" stroke-width="1"/>
  <text x="350" y="172" font-family="system-ui, sans-serif" font-size="11" fill="#065F46">• Equity: Notes 7 &amp; 8 ({rand_fmt(total_equity)})</text>
  <text x="350" y="195" font-family="system-ui, sans-serif" font-size="11" fill="#065F46">• Non-Current Liabilities (Loan)</text>
  <text x="350" y="218" font-family="system-ui, sans-serif" font-size="11" fill="#065F46">• Current Liabilities: Note 9 ({rand_fmt(total_liabilities)})</text>

  <!-- Bottom Equilibrium Status Banner -->
  <rect x="40" y="265" width="520" height="34" rx="6" fill="#FFFFFF" stroke="{status_col}" stroke-width="1.5"/>
  <text x="300" y="287" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="{status_col}">✓ {balance_status}</text>
</svg>"""


def build_fixed_assets_schedule_svg(
    carrying_val_beg: int,
    additions: int,
    disposals: int,
    depreciation: int,
    carrying_val_end: int,
    seed: int,
) -> str:
    """Emits an SVG Note 3 Fixed/Tangible Assets movement schedule diagram."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#3B82F6", "#0D9488", "#6366F1", "#0284C7"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGrad3" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGrad3)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Note 3: Tangible / Fixed Assets Movement Schedule</text>

  <!-- Flow Steps -->
  <!-- Step 1: Beginning -->
  <rect x="30" y="70" width="130" height="90" rx="6" fill="#FFFFFF" stroke="#64748B" stroke-width="1.5"/>
  <text x="95" y="92" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" font-weight="bold" fill="#475569">OPENING C.V.</text>
  <text x="95" y="118" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#0F172A">{rand_fmt(carrying_val_beg)}</text>
  <text x="95" y="142" text-anchor="middle" font-family="system-ui, sans-serif" font-size="9" fill="#64748B">Cost less Acc. Dep.</text>

  <!-- Arrow 1 -->
  <line x1="165" y1="115" x2="195" y2="115" stroke="#3B82F6" stroke-width="2"/>
  <polygon points="195,110 205,115 195,120" fill="#3B82F6"/>

  <!-- Step 2: Additions & Disposals -->
  <rect x="210" y="60" width="180" height="110" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1.5"/>
  <text x="300" y="80" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" font-weight="bold" fill="#065F46">MOVEMENTS IN YEAR</text>
  <text x="220" y="105" font-family="system-ui, sans-serif" font-size="11" fill="#047857">+ Additions at cost: {rand_fmt(additions)}</text>
  <text x="220" y="128" font-family="system-ui, sans-serif" font-size="11" fill="#DC2626">- Disposals at C.V.: ({rand_fmt(disposals)})</text>
  <text x="220" y="151" font-family="system-ui, sans-serif" font-size="11" fill="#DC2626">- Depreciation: ({rand_fmt(depreciation)})</text>

  <!-- Arrow 2 -->
  <line x1="395" y1="115" x2="425" y2="115" stroke="#3B82F6" stroke-width="2"/>
  <polygon points="425,110 435,115 425,120" fill="#3B82F6"/>

  <!-- Step 3: Ending -->
  <rect x="440" y="70" width="130" height="90" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
  <text x="505" y="92" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" font-weight="bold" fill="#1E40AF">CLOSING C.V.</text>
  <text x="505" y="118" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E3A8A">{rand_fmt(carrying_val_end)}</text>
  <text x="505" y="142" text-anchor="middle" font-family="system-ui, sans-serif" font-size="9" fill="#3B82F6">Balance Sheet Figure</text>

  <!-- Summary Equation -->
  <rect x="30" y="195" width="540" height="95" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="45" y="220" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#1E293B">Mathematical Accounting Progression:</text>
  <text x="45" y="242" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Carrying Value (End) = Carrying Value (Beg) + Additions at Cost - Disposals at Carrying Value - Depreciation</text>
  <text x="45" y="265" font-family="system-ui, sans-serif" font-size="11" fill="#0284C7">{rand_fmt(carrying_val_beg)} + {rand_fmt(additions)} - {rand_fmt(disposals)} - {rand_fmt(depreciation)} = {rand_fmt(carrying_val_end)}</text>
</svg>"""


# ---------------------------------------------------------------------------
# Standard Question Factory Function
# ---------------------------------------------------------------------------

def make_financial_statements_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "waterfall",
    waterfall_vals: Optional[Tuple[int, int, int, int]] = None,
    balance_vals: Optional[Tuple[int, int, int]] = None,
    fixed_vals: Optional[Tuple[int, int, int, int, int]] = None,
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
    if diagram_type == "balance" and balance_vals is not None:
        svg_content = build_balance_sheet_tree_svg(balance_vals[0], balance_vals[1], balance_vals[2], seed)
    elif diagram_type == "fixed" and fixed_vals is not None:
        svg_content = build_fixed_assets_schedule_svg(fixed_vals[0], fixed_vals[1], fixed_vals[2], fixed_vals[3], fixed_vals[4], seed)
    else:
        # Default waterfall
        w_vals = waterfall_vals or (1_500_000, 600_000, 350_000, 240_000)
        svg_content = build_income_statement_waterfall_svg(w_vals[0], w_vals[1], w_vals[2], w_vals[3], seed)

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Companies: Financial Statements and Notes",
        "grade": "12",
        "subject": "Accounting",
        "term": 1,
        "caps_weight_percent": 25,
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
            f"**Step-by-Step Accounting Solution:**\n\n"
            f"{steps_text}\n\n"
            f"**Conclusion:**\nThe correct choice is **{correct}**."
        ),
        "canonical_solution": correct,
        "hints": hints,
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "diagram_type": f"company_financial_statement_{diagram_type}",
            "seed_variant": f"seed_{seed}",
            "svg": _mask_svg_target_value(svg_content, locals().get("correct") or locals().get("ans") or locals().get("answer")),
            "svg_content": svg_content,
        },
        "misconception_tags": misconception_tags or ["company_financial_statements_concept_error"],
    }

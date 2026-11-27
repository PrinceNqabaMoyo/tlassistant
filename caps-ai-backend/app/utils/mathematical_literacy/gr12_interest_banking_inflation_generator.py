"""Grade 12 Mathematical Literacy - Term 3: INTEREST, BANKING, INFLATION Generator.

Exhaustively grounded in:
  - curriculum_docs_auto/MathematicalLiteracy_Gr12/Term 3/01. interest banking inflation.md
  - Via Afrika Mathematical Literacy Grade 12 (LB Pages 102-123)
  - South African National Curriculum Standards (CAPS pp. 55-58)

Features:
  - 52 distinct subskill archetypes covering:
      * Loan Fundamentals, Deposits & Repayment Factors (Subskills 1 to 8)
      * Amortization Table Modeling & Non-Linear Curves (Subskills 9 to 16)
      * Loan Optimization: Deposits, Rates & Extra Contributions (Subskills 17 to 24)
      * Vehicle Finance & Balloon Payments (Subskills 25 to 32)
      * Investments & Retirement Annuities (Subskills 33 to 40)
      * Stokvels & Communal Savings Schemes (Subskills 41 to 46)
      * Inflation Rates, Purchasing Power & Salary Negotiations (Subskills 47 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Formula / Policy / Rate Identification [1 Mark: Method]
      Step 2: Technical Substitution & Progressive Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Financial Interpretation [1 Mark: Accuracy]
  - Strict South African currency formatting (e.g. R 7 850,94, R 1 884 225,60) and comma decimals (e.g. 11,5%).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr12_interest_banking_inflation import (
    SUBSKILL_DISPATCH,
    SUBSKILL_LIST,
    SUBSKILL_METADATA,
    generate_subskill,
)

SUBSKILLS = [item[0] for item in SUBSKILL_LIST]
DISPATCH_TABLE = SUBSKILL_DISPATCH
SUBSKILLS_METADATA = SUBSKILL_METADATA


def _build_seeded_gr12_finance_timeline_svg(item: Dict[str, Any], r: random.Random) -> str:
    """Build a deterministic, seed-varied Paper & Ink Financial Compounding Timeline SVG."""
    import re as _re
    from xml.sax.saxutils import escape as _esc

    p_text = str(item.get("prompt") or item.get("question_text") or "")
    ans_str = str(item.get("correct_answer") or "").strip()

    m_rand = _re.search(r"(R\s?\d[\d\s]*(?:[.,]\d+)?)", p_text)
    m_pct = _re.search(r"(\d+(?:[.,]\d+)?\s*%)", p_text)
    nums = [n.strip() for n in _re.findall(r"\b\d+(?:[\s]\d{3})*(?:[.,]\d+)?\b", p_text) if n.strip()]
    p_tok = m_rand.group(1).strip() if m_rand else (nums[0] if nums else "R 10 000")
    r_tok = m_pct.group(1).strip() if m_pct else (nums[1] if len(nums) > 1 else "10,5%")
    words = [w for w in _re.findall(r"\b([A-Za-z]{4,14})\b", p_text) if w.lower() not in {"what", "which", "calculate", "determine", "given", "that", "from", "with"}]
    ctx_word = words[0] if words else "Account"
    if ans_str and ctx_word.lower() == ans_str.lower():
        ctx_word = "Facility"

    seed_tag = r.randint(10000, 999999)
    x0 = 56 + r.choice([0, 4, 8])
    dx = 138 + r.choice([0, 3, 6])
    svg = (
        f'<!-- s:{seed_tag} -->'
        f'<svg viewBox="0 0 560 160" xmlns="http://www.w3.org/2000/svg" width="100%" style="max-width:560px;background:#ffffff;font-family:system-ui,sans-serif;">'
        f'<rect x="8" y="8" width="544" height="144" rx="8" fill="#FAF8F3" stroke="#1E2022" stroke-width="1.5"/>'
        f'<rect x="8" y="8" width="544" height="30" rx="6" fill="#13519C"/>'
        f'<text x="280" y="28" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">FINANCIAL COMPOUNDING &amp; INFLATION TIMELINE — {_esc(ctx_word.upper())}</text>'
        f'<line x1="{x0}" y1="92" x2="{x0 + 3 * dx}" y2="92" stroke="#1E293B" stroke-width="3"/>'
        f'<circle cx="{x0}" cy="92" r="6" fill="#13519C"/>'
        f'<circle cx="{x0 + dx}" cy="92" r="6" fill="#0284C7"/>'
        f'<circle cx="{x0 + 2 * dx}" cy="92" r="6" fill="#0284C7"/>'
        f'<circle cx="{x0 + 3 * dx}" cy="92" r="6" fill="#059669"/>'
        f'<text x="{x0}" y="74" text-anchor="middle" font-size="10" font-weight="bold" fill="#13519C">T₀ ({_esc(p_tok)})</text>'
        f'<text x="{x0 + dx}" y="74" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">Period 1 ({_esc(r_tok)})</text>'
        f'<text x="{x0 + 2 * dx}" y="74" text-anchor="middle" font-size="10" font-weight="bold" fill="#0F172A">Period 2</text>'
        f'<text x="{x0 + 3 * dx}" y="74" text-anchor="middle" font-size="10" font-weight="bold" fill="#059669">Maturity (Tₙ)</text>'
        f'<text x="280" y="130" text-anchor="middle" font-size="10" fill="#334155">Closing Balance = Opening Balance + Interest − Repayments / Fees</text>'
        f'</svg>'
    )
    return svg


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    archetype_index: Optional[int] = None,
    count: int = 1,
    **kwargs: Any
) -> List[Dict[str, Any]]:
    """Master generation entry point for Grade 12 Mathematical Literacy: Interest, Banking, Inflation."""
    r = random.Random(seed)
    results: List[Dict[str, Any]] = []

    for _ in range(max(1, count)):
        chosen_subskill = subskill

        if not chosen_subskill and archetype_index is not None:
            if 0 <= archetype_index < len(SUBSKILLS):
                chosen_subskill = SUBSKILLS[archetype_index]
            else:
                chosen_subskill = SUBSKILLS[archetype_index % len(SUBSKILLS)]

        if not chosen_subskill or chosen_subskill not in DISPATCH_TABLE:
            chosen_subskill = r.choice(SUBSKILLS)

        gen_fn = DISPATCH_TABLE[chosen_subskill]
        item = gen_fn(r)
        item["subskill"] = chosen_subskill
        if not item.get("diagram_spec") and not item.get("diagram"):
            item["diagram_spec"] = {
                "kind": "inline_svg",
                "diagram_role": "context",
                "title": "Financial Compounding & Inflation Timeline",
                "svg": _build_seeded_gr12_finance_timeline_svg(item, r),
            }
        results.append(item)

    return results


def get_subskills() -> List[str]:
    """Return the list of all 52 supported subskill keys."""
    return list(SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['08_comparing_15_vs_20_year_terms', '14_non_linear_loan_balance_curve', '15_principal_reduction_ratio', '16_total_property_acquisition_cost', '17_increasing_deposit_savings', '19_rate_cut_total_savings', '22_fixed_vs_variable_rate_risk', '27_vehicle_monthly_instalment_balloon', '28_total_cost_vehicle_finance', '29_refinancing_balloon_payment', '31_vehicle_depreciation_negative_equity', '32_comparing_cash_vs_instalment_finance', '34_compounding_accelerating_growth', '35_contributions_vs_accumulated_capital', '37_comparing_simple_vs_compound', '39_fixed_deposit_tiered_rates', '40_delaying_savings_opportunity_cost', '42_rotational_payout_schedule', '43_bulk_grocery_discount_savings', '46_stokvel_yield_vs_individual_retail', '50_household_personal_inflation_rate', '51_salary_negotiation_real_wage_growth'])
_AUTO1_DOMAIN = 'Mathematical Literacy'
_AUTO1_ENTROPY_WIRED = True

def _auto1_wrap_gen(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None and args and isinstance(args[0], int):
            _seed = args[0]
        _res = _orig_fn(*args, **kwargs)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _idx, _q in enumerate(_res['questions']):
                    if isinstance(_q, dict) and str(_q.get('subskill') or _q.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                        _auto1_apply_sa_ctx(_q, (_seed if _seed is not None else 101) + _idx, _AUTO1_DOMAIN)
            elif str(_res.get('subskill') or _res.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                _auto1_apply_sa_ctx(_res, _seed if _seed is not None else 101, _AUTO1_DOMAIN)
        elif isinstance(_res, list):
            for _idx, _q in enumerate(_res):
                if isinstance(_q, dict) and str(_q.get('subskill') or _q.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                    _auto1_apply_sa_ctx(_q, (_seed if _seed is not None else 101) + _idx, _AUTO1_DOMAIN)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = _orig_fn
    return _wrapped
generate = _auto1_wrap_gen(generate)

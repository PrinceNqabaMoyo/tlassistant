"""Grade 11 Mathematical Literacy - Term 1: EXCHANGE RATES Generator.

Exhaustively grounded in:
  - curriculum_source_files/Textbook_MathematicalLiteracy_Gr11_EXCHANGE-RATES.pdf
  - curriculum_source_files/Textbook_MathematicalLiteracy_Gr12_exchange-rates.pdf
  - South African National Curriculum Standards (CAPS)

Features:
  - 52 distinct subskill archetypes covering:
      * Basic Currency Conversions & Direct Rates (Subskills 1 to 9)
      * SADC & African Regional Currencies (Subskills 10 to 18)
      * Estimation, Currency Strength & Macroeconomic Impacts (Subskills 19 to 27)
      * Purchasing Power Parity (PPP) & Relative Buying Power (Subskills 28 to 36)
      * Bank Foreign Exchange Tables & Transaction Fees (Subskills 37 to 44)
      * Travel Budgets, E-Commerce & Commercial Trade (Subskills 45 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Formula / Factor Identification [1 Mark: Method]
      Step 2: Technical Substitution & Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Units [1 Mark: Accuracy]
  - Strict South African Rand formatting with 2 decimal places (e.g. R 1 250,00).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr11_exchange_rates import DISPATCH_TABLE, SUBSKILLS


def _build_seeded_gr11_forex_svg(item: Dict[str, Any], r: random.Random) -> str:
    """Build a deterministic, seed-varied Paper & Ink Forex Rate Board SVG bound to item prompt tokens."""
    import re as _re
    from xml.sax.saxutils import escape as _esc

    p_text = str(item.get("prompt") or item.get("question_text") or "")
    ans_str = str(item.get("correct_answer") or "").strip()

    codes = _re.findall(r"\b(USD|GBP|EUR|BWP|JPY|AUD|NAD|ZMW|CAD|CHF|CNY|INR|MZN|SZL|LSL)\b", p_text)
    foreign_code = codes[0] if codes else r.choice(["USD", "GBP", "EUR", "BWP"])
    nums = [n.strip() for n in _re.findall(r"\b\d+(?:[\s]\d{3})*(?:[.,]\d+)?\b", p_text) if len(n.strip()) >= 1]
    rate_tok = nums[0] if nums else f"{r.uniform(17.5, 23.8):.2f}".replace(".", ",")
    amt_tok = nums[1] if len(nums) > 1 else (nums[0] if nums else "1 000")
    words = [w for w in _re.findall(r"\b([A-Za-z]{4,14})\b", p_text) if w.lower() not in {"what", "which", "calculate", "determine", "given", "that", "from", "with"}]
    ctx_lbl = words[0] if words else "Exchange"
    if ans_str and ctx_lbl.lower() == ans_str.lower():
        ctx_lbl = "Currency"

    seed_tag = r.randint(10000, 999999)
    box_w = 136 + r.choice([0, 4, 8])
    svg = (
        f'<!-- s:{seed_tag} -->'
        f'<svg viewBox="0 0 560 156" xmlns="http://www.w3.org/2000/svg" width="100%" style="max-width:560px;background:#ffffff;font-family:system-ui,sans-serif;">'
        f'<rect x="8" y="8" width="544" height="140" rx="8" fill="#FAF8F3" stroke="#1E2022" stroke-width="1.5"/>'
        f'<rect x="8" y="8" width="544" height="32" rx="6" fill="#13519C"/>'
        f'<text x="280" y="29" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">FOREX RATE BOARD — ZAR ↔ {_esc(foreign_code)} ({_esc(ctx_lbl)})</text>'
        f'<rect x="30" y="56" width="{box_w}" height="68" rx="6" fill="#FFFFFF" stroke="#13519C" stroke-width="1.5"/>'
        f'<text x="{30 + box_w // 2}" y="80" text-anchor="middle" font-size="12" font-weight="bold" fill="#0F172A">ZAR (Rand)</text>'
        f'<text x="{30 + box_w // 2}" y="102" text-anchor="middle" font-size="10" fill="#475569">Ref: {_esc(amt_tok)}</text>'
        f'<line x1="{38 + box_w}" y1="78" x2="{382}" y2="78" stroke="#13519C" stroke-width="2"/>'
        f'<text x="280" y="70" text-anchor="middle" font-size="10" font-weight="bold" fill="#13519C">Quote Factor: {_esc(rate_tok)} →</text>'
        f'<line x1="382" y1="102" x2="{38 + box_w}" y2="102" stroke="#059669" stroke-width="2"/>'
        f'<text x="280" y="118" text-anchor="middle" font-size="10" font-weight="bold" fill="#059669">← BBR / BSR Spread</text>'
        f'<rect x="390" y="56" width="{box_w}" height="68" rx="6" fill="#FFFFFF" stroke="#059669" stroke-width="1.5"/>'
        f'<text x="{390 + box_w // 2}" y="80" text-anchor="middle" font-size="12" font-weight="bold" fill="#0F172A">{_esc(foreign_code)}</text>'
        f'<text x="{390 + box_w // 2}" y="102" text-anchor="middle" font-size="10" fill="#475569">Foreign Unit</text>'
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
    """Master generation entry point for Grade 11 Mathematical Literacy: Exchange Rates."""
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
                "title": "Foreign Exchange Rate Reference Board",
                "svg": _build_seeded_gr11_forex_svg(item, r),
            }
        results.append(item)

    return results


def get_subskills() -> List[str]:
    """Return all 52 supported subskill keys in curriculum sequence."""
    return list(SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['22_identifying_stronger_vs_weaker_currency_when', '25_impact_currency_depreciation_rand_cost_imported', '29_big_mac_index_calculating_implied_purchasing', '30_big_mac_index_evaluating_whether_rand', '31_relative_cost_living_price_item_as', '32_relative_cost_living_price_item_as', '34_rental_accommodation_cost_comparison_johannesburg_vs', '36_analyse_misconception_that_weaker_currency_automatically', '40_bank_s_profit_spread_margin_between'])
_AUTO1_DOMAIN = 'Mathematical Literacy'
_AUTO1_ENTROPY_WIRED = True

def _auto1_wrap_gen(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None:
            for _a in args:
                if isinstance(_a, int) and not isinstance(_a, bool):
                    _seed = _a
                    break
        _eff_seed = _seed if _seed is not None else 101
        _res = _orig_fn(*args, **kwargs)
        _req_sub = str(kwargs.get('subskill') or kwargs.get('subskill_id') or '')
        def _maybe_ctx(_q, _idx=0):
            if not isinstance(_q, dict):
                return
            _sub = str(_q.get('subskill') or _q.get('subskill_id') or _q.get('archetype') or '')
            if not _sub or _sub in _AUTO1_STATIC_SUBSKILLS or _req_sub in _AUTO1_STATIC_SUBSKILLS:
                _auto1_apply_sa_ctx(_q, _eff_seed + _idx, _AUTO1_DOMAIN)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _idx, _q in enumerate(_res['questions']):
                    _maybe_ctx(_q, _idx)
            else:
                _maybe_ctx(_res, 0)
        elif isinstance(_res, list):
            for _idx, _q in enumerate(_res):
                _maybe_ctx(_q, _idx)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = _orig_fn
    return _wrapped
generate = _auto1_wrap_gen(generate)

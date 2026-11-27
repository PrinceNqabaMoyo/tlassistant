"""Grade 12 Mathematical Literacy - Term 1: EXCHANGE RATES Generator.

Exhaustively grounded in:
  - curriculum_docs_auto/MathematicalLiteracy_Gr12/Term 1/01. exchange rates.md
  - Via Afrika Mathematical Literacy Grade 12 (LB Pages 240-249)
  - South African National Curriculum Standards (CAPS p. 60)

Features:
  - 52 distinct subskill archetypes covering:
      * Foreign Exchange Tables & Rate Conventions (Subskills 1 to 8)
      * Bank Selling Rate (BSR) Foreign Currency Purchases (Subskills 9 to 16)
      * Bank Buying Rate (BBR) Conversions (Subskills 17 to 24)
      * Bank Transaction Fees & Commission Structures (Subskills 25 to 32)
      * Fixed ZAR Budget, Banknote Denominations & Change (Subskills 33 to 40)
      * Cross-Rates & Multi-Currency International Travel (Subskills 41 to 46)
      * Purchasing Power Parity (PPP), Inflation & Economic Impacts (Subskills 47 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Formula / Rate Identification [1 Mark: Method]
      Step 2: Technical Substitution & Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Units [1 Mark: Accuracy]
  - Strict South African Rand formatting with 2 decimal places (e.g. R 2 682,30).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr12_exchange_rates import BUILDERS, DISPATCH_TABLE, LEGACY_TO_CANONICAL, SUBSKILLS


def _build_seeded_gr12_forex_svg(item: Dict[str, Any], r: random.Random) -> str:
    """Build a deterministic, seed-varied Paper & Ink Retail Forex BSR/BBR & Cross-Rate SVG."""
    import re as _re
    from xml.sax.saxutils import escape as _esc

    p_text = str(item.get("prompt") or item.get("question_text") or "")
    ans_str = str(item.get("correct_answer") or "").strip()

    codes = _re.findall(r"\b(USD|GBP|EUR|BWP|JPY|AUD|NAD|ZMW|CAD|CHF|CNY)\b", p_text)
    c_code = codes[0] if codes else r.choice(["USD", "GBP", "EUR", "BWP"])
    nums = [n.strip() for n in _re.findall(r"\b\d+(?:[\s]\d{3})*(?:[.,]\d+)?\b", p_text) if n.strip()]
    q_rate = nums[0] if nums else f"{r.uniform(18.1, 24.4):.2f}".replace(".", ",")
    q_amt = nums[1] if len(nums) > 1 else (nums[0] if nums else "2 500")
    words = [w for w in _re.findall(r"\b([A-Za-z]{4,14})\b", p_text) if w.lower() not in {"what", "which", "calculate", "determine", "given", "that", "from", "with"}]
    ctx_word = words[0] if words else "Exchange"
    if ans_str and ctx_word.lower() == ans_str.lower():
        ctx_word = "Forex"

    seed_tag = r.randint(10000, 999999)
    bw = 136 + r.choice([0, 4, 8])
    svg = (
        f'<!-- s:{seed_tag} -->'
        f'<svg viewBox="0 0 560 156" xmlns="http://www.w3.org/2000/svg" width="100%" style="max-width:560px;background:#ffffff;font-family:system-ui,sans-serif;">'
        f'<rect x="8" y="8" width="544" height="140" rx="8" fill="#FAF8F3" stroke="#1E2022" stroke-width="1.5"/>'
        f'<rect x="8" y="8" width="544" height="32" rx="6" fill="#13519C"/>'
        f'<text x="280" y="29" text-anchor="middle" font-size="12" font-weight="bold" fill="#FFFFFF">RETAIL FOREX BSR &amp; BBR BOARD — ZAR ↔ {_esc(c_code)} ({_esc(ctx_word)})</text>'
        f'<rect x="30" y="56" width="{bw}" height="68" rx="6" fill="#FFFFFF" stroke="#13519C" stroke-width="1.5"/>'
        f'<text x="{30 + bw // 2}" y="80" text-anchor="middle" font-size="12" font-weight="bold" fill="#0F172A">ZAR (Rand)</text>'
        f'<text x="{30 + bw // 2}" y="102" text-anchor="middle" font-size="10" fill="#475569">Ref: {_esc(q_amt)}</text>'
        f'<line x1="{38 + bw}" y1="78" x2="382" y2="78" stroke="#13519C" stroke-width="2"/>'
        f'<text x="280" y="70" text-anchor="middle" font-size="10" font-weight="bold" fill="#13519C">Buy Foreign (BSR: {_esc(q_rate)}) →</text>'
        f'<line x1="382" y1="102" x2="{38 + bw}" y2="102" stroke="#059669" stroke-width="2"/>'
        f'<text x="280" y="118" text-anchor="middle" font-size="10" font-weight="bold" fill="#059669">← Sell Foreign (BBR + Commission)</text>'
        f'<rect x="390" y="56" width="{bw}" height="68" rx="6" fill="#FFFFFF" stroke="#059669" stroke-width="1.5"/>'
        f'<text x="{390 + bw // 2}" y="80" text-anchor="middle" font-size="12" font-weight="bold" fill="#0F172A">{_esc(c_code)}</text>'
        f'<text x="{390 + bw // 2}" y="102" text-anchor="middle" font-size="10" fill="#475569">Foreign Currency</text>'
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
    """Master generation entry point for Grade 12 Mathematical Literacy: Exchange Rates."""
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

        canonical_sub = LEGACY_TO_CANONICAL.get(chosen_subskill, chosen_subskill)
        gen_fn = DISPATCH_TABLE[chosen_subskill]
        item = gen_fn(r)
        item["subskill"] = canonical_sub
        if not item.get("diagram_spec") and not item.get("diagram"):
            item["diagram_spec"] = {
                "kind": "inline_svg",
                "diagram_role": "context",
                "title": "Foreign Exchange BSR & BBR Reference Schematic",
                "svg": _build_seeded_gr12_forex_svg(item, r),
            }
        results.append(item)

    return results


def get_subskills() -> List[str]:
    """Return all 52 supported subskill keys in curriculum sequence."""
    return list(SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set([
    '38_regressive_impact_of_minimum_fees_small_vs_large',
    '39_compare_airport_bureau_spread_vs_bank_fee',
    '45_compare_sa_cash_forex_vs_overseas_atm_withdrawal',
    '48_big_mac_index_rand_undervalued_or_overvalued',
    '49_percentage_undervaluation_or_overvaluation_of_rand',
    '51_impact_of_rand_depreciation_on_sa_importers',
])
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

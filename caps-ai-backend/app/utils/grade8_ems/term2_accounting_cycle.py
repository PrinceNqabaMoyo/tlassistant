"""Grade 8 EMS — The Accounting Cycle (Deterministic 50-Archetype Generator).
Grounded strictly in: curriculum_docs_auto/EMS_Gr8/Term 2/01. the accounting cycle.md

Zero-LLM, 100% deterministic via rng: random.Random, authentic South African context.
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade8_ems.accounting_cycle_archetypes_01_25 import (
    ARCHETYPES_01_25,
    CAPS_WEIGHT_PERCENT,
    LO,
    TERM,
    TOPIC_KEY,
    TOPIC_NAME,
)
from app.utils.grade8_ems.accounting_cycle_archetypes_26_50 import ARCHETYPES_26_50

TOPIC_ID = "grade8_ems"
SUBTOPIC_ID = "term2_accounting_cycle"
CURRICULUM_REFERENCE = "Term 2 > The Accounting Cycle"

ARCHETYPE_BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {
    **ARCHETYPES_01_25,
    **ARCHETYPES_26_50,
}

ORDERED_SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)

_LEGACY_ALIASES: Dict[str, List[str]] = {
    "accounting_cycle_definition": ["01_accounting_cycle_definition_period"],
    "source_doc_types": ["03_stage_2_source_documents_origin"],
    "subsidiary_journals": ["04_stage_3_subsidiary_journals_crj_cpj", "10_crj_purpose_and_entries", "11_cpj_purpose_and_entries"],
    "general_ledger_purpose": ["05_stage_4_general_ledger_posting", "16_ledger_t_account_anatomy"],
    "trial_balance_purpose": ["06_stage_5_trial_balance_check", "38_trial_balance_limitation_errors"],
    "accounting_cycle_order": ["08_cycle_sequence_next_step", "09_cycle_sequence_ordering_table"],
    "subsidiary_journals_purpose": ["13_why_journals_precede_ledger", "14_importance_of_subsidiary_journals"],
    "income_statement_vs_balance_sheet": ["39_income_statement_vs_balance_sheet_purpose", "17_balance_sheet_vs_nominal_sections"],
    "accounting_cycle_steps_essay": ["47_sole_trader_end_of_month_checklist", "50_comprehensive_cycle_capstone"],
    "concepts": ORDERED_SUBSKILLS[:25],
    "discussion": ["13_why_journals_precede_ledger", "14_importance_of_subsidiary_journals", "44_nominal_accounts_closing_purpose"],
}

DISPATCH_TABLE: Dict[str, Callable[[random.Random], Dict[str, Any]]] = dict(ARCHETYPE_BUILDERS)
for idx, key in enumerate(ORDERED_SUBSKILLS, start=1):
    DISPATCH_TABLE[str(idx)] = ARCHETYPE_BUILDERS[key]
    DISPATCH_TABLE[f"{idx:02d}"] = ARCHETYPE_BUILDERS[key]


def _rng(seed: Optional[int] = None) -> random.Random:
    return random.Random(seed) if seed is not None else random.Random()


def get_subskills() -> List[str]:
    return list(ORDERED_SUBSKILLS)


def _select_builder(subskill: Optional[str], rng: random.Random) -> Callable[[random.Random], Dict[str, Any]]:
    raw = str(subskill or "mixed").strip()
    low = raw.lower()
    if low in ("", "mixed", "all", "random", "compound"):
        return rng.choice(list(ARCHETYPE_BUILDERS.values()))
    if low.startswith("elementary_"):
        trimmed = low[len("elementary_"):]
        if trimmed in DISPATCH_TABLE:
            return DISPATCH_TABLE[trimmed]
    if raw in DISPATCH_TABLE:
        return DISPATCH_TABLE[raw]
    if low in DISPATCH_TABLE:
        return DISPATCH_TABLE[low]
    if low in _LEGACY_ALIASES:
        return ARCHETYPE_BUILDERS[rng.choice(_LEGACY_ALIASES[low])]
    for k, fn in ARCHETYPE_BUILDERS.items():
        if low in k.lower():
            return fn
    return rng.choice(list(ARCHETYPE_BUILDERS.values()))


def _build_seeded_cycle_stimulus_svg(q: Dict[str, Any], rng: random.Random) -> str:
    """Build a deterministic, seed-varied Paper & Ink 6-stage Accounting Cycle SVG bound to prompt tokens."""
    import re as _re
    from xml.sax.saxutils import escape as _esc

    p_text = str(q.get("prompt") or q.get("question_text") or "")
    ans_str = str(q.get("correct_answer") or q.get("expected_answer") or "").strip()

    # Extract Rand amount or numeric token and key entity words from prompt (safe from answer leaks)
    m_rand = _re.search(r"(R\s?\d[\d\s]*(?:,\d{2})?)", p_text)
    amt_tok = m_rand.group(1).strip() if m_rand else f"Ref #{rng.randint(101, 998)}"
    words = [
        w for w in _re.findall(r"\b([A-Za-z]{4,15})\b", p_text)
        if w.lower() not in {"which", "what", "state", "define", "explain", "accounting", "cycle", "step", "stage", "following", "accurately"}
    ]
    ctx_word = words[0] if words else "Business"
    if ans_str and ctx_word.lower() == ans_str.lower():
        ctx_word = "Enterprise"

    p_low = p_text.lower()
    if "source" in p_low or "receipt" in p_low or "invoice" in p_low:
        focus_idx = 1
    elif "journal" in p_low or "crj" in p_low or "cpj" in p_low:
        focus_idx = 2
    elif "ledger" in p_low or "debit" in p_low or "credit" in p_low:
        focus_idx = 3
    elif "trial" in p_low:
        focus_idx = 4
    elif "statement" in p_low or "balance sheet" in p_low:
        focus_idx = 5
    else:
        focus_idx = rng.randint(0, 5)

    seed_tag = rng.randint(10000, 999999)
    pad_x = 16 + rng.choice([0, 2, 4])
    stages = [
        "1. Transaction",
        "2. Source Docs",
        "3. Journals",
        "4. Gen. Ledger",
        "5. Trial Balance",
        "6. Statements",
    ]
    hdr = f"{ctx_word} — Accounting Cycle ({amt_tok})"
    coords = [
        (pad_x, 54), (pad_x + 180, 54), (pad_x + 360, 54),
        (pad_x + 360, 114), (pad_x + 180, 114), (pad_x, 114),
    ]
    parts = [
        f'<!-- s:{seed_tag} -->',
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 176" width="100%" style="max-width:560px;background:#ffffff;font-family:system-ui,sans-serif;">',
        '<rect x="4" y="4" width="552" height="168" rx="8" fill="#FAF8F3" stroke="#1E293B" stroke-width="1.5"/>',
        '<rect x="4" y="4" width="552" height="34" rx="8" fill="#13519C"/>',
        f'<text x="20" y="26" font-size="12" font-weight="bold" fill="#FFFFFF">{_esc(hdr)}</text>',
    ]
    for idx, st in enumerate(stages):
        x, y = coords[idx]
        is_hl = idx == focus_idx
        fill = "#DBEAFE" if is_hl else "#FFFFFF"
        stroke = "#1D4ED8" if is_hl else "#64748B"
        txt_col = "#1E3A8A" if is_hl else "#1E293B"
        parts.append(f'<rect x="{x}" y="{y}" width="162" height="40" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        parts.append(f'<text x="{x + 81}" y="{y + 24}" font-size="11" font-weight="bold" text-anchor="middle" fill="{txt_col}">{_esc(st)}</text>')
    parts.extend([
        f'<line x1="{pad_x + 164}" y1="74" x2="{pad_x + 178}" y2="74" stroke="#334155" stroke-width="2"/>',
        f'<line x1="{pad_x + 344}" y1="74" x2="{pad_x + 358}" y2="74" stroke="#334155" stroke-width="2"/>',
        f'<line x1="{pad_x + 441}" y1="96" x2="{pad_x + 441}" y2="112" stroke="#334155" stroke-width="2"/>',
        f'<line x1="{pad_x + 358}" y1="134" x2="{pad_x + 344}" y2="134" stroke="#334155" stroke-width="2"/>',
        f'<line x1="{pad_x + 178}" y1="134" x2="{pad_x + 164}" y2="134" stroke="#334155" stroke-width="2"/>',
        '</svg>',
    ])
    return "".join(parts)


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    count: int = 1,
    mode: str = "scaffold",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    rng = _rng(seed)
    total = max(1, int(count or 1))
    results: List[Dict[str, Any]] = []
    for _ in range(total):
        fn = _select_builder(subskill, rng)
        q = fn(rng)
        q["difficulty"] = difficulty
        q["mode"] = mode
        if not q.get("diagram_spec") and not q.get("diagram"):
            q["diagram_spec"] = {
                "kind": "inline_svg",
                "diagram_role": "context",
                "title": "The South African Accounting Cycle",
                "svg": _build_seeded_cycle_stimulus_svg(q, rng),
            }
        results.append(q)
    return results


def generate_question(
    subskill: str = "mixed",
    difficulty: str = "medium",
    seed: Optional[int] = None,
    mode: str = "scaffold",
    **kwargs: Any,
) -> Dict[str, Any]:
    return generate(subskill=subskill, difficulty=difficulty, count=1, mode=mode, seed=seed, **kwargs)[0]

# --- AUTO-2 Critical Topic Pedagogy (MCQ Shuffle + [M]/[A] Memo + SimuLearn Steps) ---
from app.utils._sa_context_entropy import shuffle_mcq_options as _auto2_shuffle_mcq, enrich_stepped_memo_and_simulearn as _auto2_enrich_memo

def _auto2_wrap_pedagogy(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None:
            for _a in args:
                if isinstance(_a, int) and not isinstance(_a, bool):
                    _seed = _a
                    break
        _eff_seed = _seed if _seed is not None else 101
        _res = _orig_fn(*args, **kwargs)
        def _apply(_q, _idx=0):
            if isinstance(_q, dict):
                _auto2_shuffle_mcq(_q, _eff_seed + _idx)
                _auto2_enrich_memo(_q)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _i, _q in enumerate(_res['questions']):
                    _apply(_q, _i)
            else:
                _apply(_res, 0)
        elif isinstance(_res, list):
            for _i, _q in enumerate(_res):
                _apply(_q, _i)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = getattr(_orig_fn, '_wrapped_func', _orig_fn)
    return _wrapped
generate = _auto2_wrap_pedagogy(generate)
generate_question = _auto2_wrap_pedagogy(generate_question)

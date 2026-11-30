"""
Deterministic South African curriculum context & scenario variation helper
for generator modules under `caps-ai-backend/app/utils/`.

100% deterministic (random.Random), zero-LLM, zero meta-curriculum terminology.
Ensures distinct seeds yield distinct South African curriculum contexts for
conceptual and scenario-based archetypes.
"""
from __future__ import annotations

import hashlib
import random
from typing import Any, Dict, List, Optional

_SA_COMMERCE_CONTEXTS: List[str] = [
    "Ubuntu Commercial Traders in Johannesburg",
    "Karoo Fresh Foods in Cape Town",
    "eThekwini Solar Works in Durban",
    "Highveld Timber Traders in Pretoria",
    "Algoa Marine Supplies in Gqeberha",
    "Mangaung Agri-Supplies in Bloemfontein",
    "Lowveld Citrus Traders in Mbombela",
    "Limpopo Craft Textiles in Polokwane",
]

_SA_SCIENCE_CONTEXTS: List[str] = [
    "Stellenbosch Biology & Science Practical Lab",
    "Johannesburg High School Science Investigation",
    "Durban Coastal Research Station Observation",
    "Pretoria Analytical Laboratory Study",
    "Cape Town Botanical & Field Survey",
    "Bloemfontein Central Science Practical",
    "Gqeberha Marine & Earth Sciences Unit",
    "Polokwane Senior Science Workshop",
]

_SA_MATH_CONTEXTS: List[str] = [
    "Gauteng Practical Problem Set",
    "Western Cape Applied Mathematics Task",
    "KwaZulu-Natal Analytical Exercise",
    "Eastern Cape Problem-Solving Workshop",
    "Free State Quantitative Practice",
    "Limpopo Mathematical Reasoning Task",
    "Mpumalanga Applied Calculation Drill",
    "North West Structured Practice Item",
]

_STEM_VERBS: List[str] = [
    "Context",
    "Applied Scenario",
    "Case Brief",
    "Practical Context",
    "Field Context",
    "Assessment Context",
]


def shuffle_mcq_options(q: Dict[str, Any], seed: Optional[int]) -> Dict[str, Any]:
    """Deterministically shuffle MCQ options and update correct_index unless positional options exist."""
    if not isinstance(q, dict) or seed is None:
        return q
    opts = q.get("options")
    if not isinstance(opts, list) or len(opts) < 2:
        return q
    # Skip if any option references positional choices like "Both A and B" or "All of the above"
    positional_markers = ("all of the above", "none of the above", "both a and", "both b and", "a and b", "b and c")
    if any(any(m in str(o).lower() for m in positional_markers) for o in opts):
        return q

    c_idx = q.get("correct_index")
    if c_idx is None:
        # Try matching correct_answer to options
        ans = str(q.get("correct_answer") or q.get("answer") or "").strip()
        for i, o in enumerate(opts):
            if str(o).strip() == ans:
                c_idx = i
                break
    try:
        c_idx_int = int(c_idx)
    except (TypeError, ValueError):
        return q
    if not (0 <= c_idx_int < len(opts)):
        return q

    sub = str(q.get("subskill") or q.get("archetype") or "")
    h = int(hashlib.md5(f"mcq:{sub}:{seed}".encode("utf-8")).hexdigest()[:8], 16)
    rng = random.Random(h)
    indices = list(range(len(opts)))
    rng.shuffle(indices)

    new_opts = [opts[i] for i in indices]
    new_c_idx = indices.index(c_idx_int)
    q["options"] = new_opts
    q["correct_index"] = new_c_idx

    opts_ltx = q.get("options_latex")
    if isinstance(opts_ltx, list) and len(opts_ltx) == len(opts):
        q["options_latex"] = [opts_ltx[i] for i in indices]
    return q


def enrich_stepped_memo_and_simulearn(q: Dict[str, Any]) -> Dict[str, Any]:
    """Ensure multi-mark questions expose [M]/[A] stepped memos and structured canonical_solution steps."""
    if not isinstance(q, dict):
        return q
    worked = str(q.get("worked_solution") or q.get("explanation") or "").strip()
    ans = str(q.get("correct_answer") or q.get("answer") or q.get("sample_answer") or "").strip()
    schema = q.get("marking_schema")
    mps = schema.get("marking_points") if isinstance(schema, dict) else None

    if worked and "Step 1" not in worked and len(worked.splitlines()) <= 2:
        if isinstance(mps, list) and len(mps) >= 2:
            step_lines = []
            for idx, mp in enumerate(mps):
                desc = str(mp.get("desc") or mp.get("point") or f"Apply step {idx + 1}") if isinstance(mp, dict) else str(mp)
                m_val = int(mp.get("marks") or 1) if isinstance(mp, dict) else 1
                m_type = "A" if idx == len(mps) - 1 else "M"
                step_lines.append(f"**Step {idx + 1} [{m_val}{m_type}]:** {desc}")
            step_lines.append(f"**Verified Explanation:** {worked}")
            q["worked_solution"] = "\n".join(step_lines)
        elif ans:
            q["worked_solution"] = (
                f"**Step 1 [Method]:** {worked}\n"
                f"**Step 2 [Accuracy]:** Verified conclusion — {ans}"
            )

    # Upgrade structured canonical_solution.steps if absent or plain string
    cs = q.get("canonical_solution")
    if not isinstance(cs, dict) or not cs.get("steps"):
        final_worked = str(q.get("worked_solution") or worked or "").strip()
        lines = [ln.strip() for ln in final_worked.splitlines() if ln.strip()]
        if len(lines) >= 2:
            steps = [
                {
                    "step": idx + 1,
                    "justification": ln.replace("**", ""),
                    "to_latex": ln.replace("**", "")[:120],
                }
                for idx, ln in enumerate(lines[:5])
            ]
            q["canonical_solution"] = {"steps": steps}
    return q


def apply_sa_seed_context(
    q: Dict[str, Any],
    seed: Optional[int],
    domain: str = "math",
) -> Dict[str, Any]:
    """Attach a deterministic South African scenario context when seed is supplied."""
    if not isinstance(q, dict) or seed is None:
        return q
    sub = str(q.get("subskill") or q.get("archetype") or "")
    sub_offset = int(hashlib.md5(sub.encode("utf-8")).hexdigest()[:6], 16)
    d = domain.lower()
    if any(k in d for k in ("business", "accounting", "ems", "economic")):
        pool = _SA_COMMERCE_CONTEXTS
    elif any(k in d for k in ("life", "natural", "physical", "science")):
        pool = _SA_SCIENCE_CONTEXTS
    else:
        pool = _SA_MATH_CONTEXTS

    seed_int = int(seed)
    ctx = pool[(sub_offset + seed_int) % len(pool)]
    label = _STEM_VERBS[(sub_offset + seed_int) % len(_STEM_VERBS)]
    prefix = f"[{label} — {ctx}]\n\n"

    for key in ("prompt", "question_text", "question"):
        val = q.get(key)
        if isinstance(val, str) and val.strip() and not val.startswith(f"[{label} — "):
            q[key] = prefix + val

    shuffle_mcq_options(q, seed_int)
    enrich_stepped_memo_and_simulearn(q)
    return q

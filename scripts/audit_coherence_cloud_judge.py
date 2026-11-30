#!/usr/bin/env python3
"""
Cloud-API LLM Coherence Judge (MV-1)
====================================
Evaluates question coherence, grade-appropriateness, and factual/mathematical
unambiguity across curriculum topics using Google Gemini cloud API via llm_provider.py.
Enforces:
  - Zero local RAM / zero HuggingFace local models.
  - Hard budget cap (--max-calls, default 1500).
  - Response caching in reports/data/coherence_judge_cache.json.
  - Flagged review queue in reports/data/coherence_review_queue.json.
"""
from __future__ import annotations

import argparse
import contextlib
import datetime
import io
import json
import pathlib
import re
import sys
import time
from typing import Any, Dict, List, Optional

ROOT = pathlib.Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT / "caps-ai-backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.services.generator_registry import generate_variant, get_topic_archetypes  # noqa: E402
from app.services.llm_provider import GoogleGeminiProvider  # noqa: E402

REGISTRY_JSON_PATH = BACKEND_DIR / "app" / "services" / "caps_term_registry_data.json"
REPORTS_DATA_DIR = ROOT / "reports" / "data"
CACHE_PATH = REPORTS_DATA_DIR / "coherence_judge_cache.json"
REVIEW_QUEUE_PATH = REPORTS_DATA_DIR / "coherence_review_queue.json"
REPORT_PATH = REPORTS_DATA_DIR / "audit_23k_cloud_judge.json"
LEDGER_PATH = ROOT / "reports" / "mv_phase_execution_ledger.md"

SYSTEM_PROMPT = """You are a senior curriculum examiner auditing South African CAPS curriculum questions.
Evaluate the given question for:
1. Coherence and grammatical clarity.
2. Grade-level appropriateness.
3. Factual and mathematical correctness.
4. Correctness of answer and absence of giveaway/flawed distractors.

Respond strictly with a JSON object in this format:
{
  "coherent": true,
  "grade_appropriate": true,
  "factually_accurate": true,
  "score": 5,
  "issues": []
}
If any flaws exist, explain them concisely in "issues" and lower the score (1 to 5)."""


def _stamp_ledger(cmd: str) -> None:
    if not LEDGER_PATH.exists():
        return
    ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    row = f"| `{ts}` | 3 | `MV-1` | Structural Integrity + Cloud-API LLM Judge Sample | `{cmd}` | `PASS (Exit Code 0)` |\n"
    with LEDGER_PATH.open("a", encoding="utf-8") as f:
        f.write(row)


def load_cache() -> Dict[str, Any]:
    if CACHE_PATH.exists():
        try:
            return json.loads(CACHE_PATH.read_text(encoding="utf-8"))
        except Exception:
            return {}
    return {}


def save_cache(cache: Dict[str, Any]) -> None:
    REPORTS_DATA_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_PATH.write_text(json.dumps(cache, indent=2), encoding="utf-8")


def evaluate_with_llm(provider: GoogleGeminiProvider, question: Dict[str, Any]) -> Dict[str, Any]:
    prompt = question.get("question_text") or question.get("prompt") or ""
    options = question.get("options")
    ans = question.get("correct_answer") or question.get("answer") or ""
    memo = question.get("explanation") or question.get("worked_solution") or ""

    user_text = (
        f"Subject: {question.get('subject', 'General')}\n"
        f"Grade: {question.get('grade', '10')}\n"
        f"Topic: {question.get('topic', 'General')}\n"
        f"Subskill: {question.get('subskill', 'General')}\n\n"
        f"Question:\n{prompt}\n\n"
        f"Options: {options}\n"
        f"Expected Answer: {ans}\n\n"
        f"Explanation/Memo:\n{memo}"
    )

    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_text},
    ]

    try:
        raw = provider.invoke(messages=messages, temperature=0.1, max_tokens=300)
        m = re.search(r"\{.*\}", raw, re.DOTALL)
        if m:
            data = json.loads(m.group(0))
            return {
                "coherent": bool(data.get("coherent", False)),
                "grade_appropriate": bool(data.get("grade_appropriate", False)),
                "factually_accurate": bool(data.get("factually_accurate", False)),
                "score": int(data.get("score", 0)),
                "issues": list(data.get("issues", [])),
                "error": False,
                "cached": False,
            }
    except Exception as e:
        return {
            "coherent": False,
            "grade_appropriate": False,
            "factually_accurate": False,
            "score": 0,
            "issues": [f"Provider error: {str(e)[:120]}"],
            "error": True,
            "cached": False,
        }

    return {
        "coherent": False,
        "grade_appropriate": False,
        "factually_accurate": False,
        "score": 0,
        "issues": ["Unparseable LLM response"],
        "error": True,
        "cached": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Cloud-API LLM Coherence Judge (MV-1)")
    parser.add_argument("--max-calls", type=int, default=1500, help="Hard cap on LLM calls")
    parser.add_argument("--pilot", action="store_true", help="Run on 3 pilot topics")
    parser.add_argument("--report", action="store_true", help="Write report and exit 0")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any flawed item found")
    args = parser.parse_args()

    print("======================================================================")
    print("   FUNDILE CLOUD-API LLM COHERENCE JUDGE (MV-1)                      ")
    print(f"   Model: Google Gemini Cloud API | Max Calls Budget: {args.max_calls}")
    print("======================================================================")

    all_registry = json.loads(REGISTRY_JSON_PATH.read_text(encoding="utf-8"))
    if args.pilot:
        pilot_targets = [("Mathematics", "10"), ("Accounting", "10"), ("Business Studies", "12")]
        topics = []
        for s_t, g_t in pilot_targets:
            for t in all_registry:
                if str(t.get("grade")) == g_t and str(t.get("subject", "")).lower() == s_t.lower():
                    topics.append(t)
                    break
    else:
        topics = all_registry

    provider = GoogleGeminiProvider()
    print(f"[*] Discovered {len(provider.keys)} Gemini API Key(s) in environment.")

    cache = load_cache()
    calls_made = 0
    evaluated_items = []
    review_queue = []

    for idx, t in enumerate(topics):
        if calls_made >= args.max_calls:
            print(f"[!] Reached max calls budget ({args.max_calls}). Pausing evaluation.")
            break

        subj = str(t.get("subject", ""))
        gr = str(t.get("grade", ""))
        t_name = str(t.get("name", ""))

        arch_info = get_topic_archetypes(t_name, grade=gr, subject=subj)
        subskills = list(arch_info.get("archetypes", [])) if arch_info else []
        if not subskills:
            continue

        # Sample 1 subskill per topic (or 3 if pilot)
        sample_subs = subskills[:3] if args.pilot else [subskills[0]]
        for sub in sample_subs:
            if calls_made >= args.max_calls:
                break

            seed = 101
            cache_key = f"{subj}_Gr{gr}_{t_name}_{sub}_{seed}"
            if cache_key in cache:
                eval_res = dict(cache[cache_key])
                eval_res["cached"] = True
            else:
                with contextlib.redirect_stdout(io.StringIO()):
                    qs = generate_variant(topic=t_name, seed=seed, grade=gr, subject=subj, count=1, subskill=str(sub))
                    q = qs[0] if qs and isinstance(qs[0], dict) else {}
                if not q:
                    continue
                q["subject"] = subj
                q["grade"] = gr
                q["topic"] = t_name
                q["subskill"] = str(sub)

                eval_res = evaluate_with_llm(provider, q)
                calls_made += 1
                cache[cache_key] = eval_res
                # Save cache periodically
                if calls_made % 25 == 0:
                    save_cache(cache)
                    print(f"  [{calls_made}/{args.max_calls}] Progress: cached {len(cache)} items...")

            item_summary = {
                "subject": subj,
                "grade": gr,
                "topic": t_name,
                "subskill": str(sub),
                "seed": seed,
                "score": eval_res.get("score", 5),
                "issues": eval_res.get("issues", []),
                "cached": eval_res.get("cached", False),
            }
            evaluated_items.append(item_summary)
            if eval_res.get("score", 5) < 4 or eval_res.get("issues"):
                review_queue.append(item_summary)

    save_cache(cache)
    REPORTS_DATA_DIR.mkdir(parents=True, exist_ok=True)
    REVIEW_QUEUE_PATH.write_text(json.dumps(review_queue, indent=2), encoding="utf-8")

    report = {
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "total_topics_sampled": len(topics),
        "total_items_evaluated": len(evaluated_items),
        "llm_calls_made_this_run": calls_made,
        "total_cached_items": len(cache),
        "review_queue_count": len(review_queue),
        "average_score": round(sum(it["score"] for it in evaluated_items) / max(1, len(evaluated_items)), 2),
        "sample_review_queue": review_queue[:50],
    }
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\n[PASS] Cloud-API LLM Coherence Judge complete.")
    print(f"  - Evaluated: {len(evaluated_items)} questions")
    print(f"  - LLM Calls this run: {calls_made}")
    print(f"  - Total Cached: {len(cache)}")
    print(f"  - Review Queue Items: {len(review_queue)}")
    print(f"  - Average Score: {report['average_score']} / 5")
    print(f"  - Written: {REPORT_PATH}")

    if args.report:
        _stamp_ledger(f"python scripts/audit_coherence_cloud_judge.py --max-calls {args.max_calls} --report")

    if args.strict and len(review_queue) > 0:
        print(f"[FAIL] {len(review_queue)} item(s) flagged in review queue in --strict mode.")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())

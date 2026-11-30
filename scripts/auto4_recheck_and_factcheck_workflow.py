"""
Ultra-light single-agent (MAX_CONCURRENT_AGENTS = 1, checkpointed every 10 topics)
AUTO-2 Stage B Re-Scoring & AUTO-4 Independent Qualitative Fact-Check Workflow.
Reads:  reports/data/auto2_recheck_packets.json (109 remediated topics)
Writes: reports/data/auto2_auto4_recheck_report.json (checkpointed every 10 topics)
"""
import json
from pathlib import Path

ROOT = Path.cwd()
IN_PATH = ROOT / "reports" / "data" / "auto2_recheck_packets.json"
OUT_PATH = ROOT / "reports" / "data" / "auto2_auto4_recheck_report.json"

TOPICS_PER_AGENT = 10

SCHEMA = {
    "type": "object",
    "properties": {
        "reviews": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "subject": {"type": "string"},
                    "grade": {"type": "string"},
                    "topic": {"type": "string"},
                    "prior_score": {"type": "number"},
                    "new_overall_score": {"type": "number"},
                    "factual_status": {"type": "string", "enum": ["VERIFIED", "FACTUAL_ERROR"]},
                    "factual_note": {"type": "string"},
                    "improvement_summary": {"type": "string"},
                },
                "required": [
                    "subject", "grade", "topic", "prior_score",
                    "new_overall_score", "factual_status", "factual_note", "improvement_summary"
                ],
            },
        }
    },
    "required": ["reviews"],
}


def _save(existing: dict, total_target: int) -> dict:
    res_list = list(existing.values())
    factual_errors = [r for r in res_list if r.get("factual_status") == "FACTUAL_ERROR"]
    still_critical = [r for r in res_list if float(r.get("new_overall_score", 0)) <= 2.5]
    avg_new = round(sum(float(r.get("new_overall_score", 0)) for r in res_list) / max(1, len(res_list)), 2)
    avg_old = round(sum(float(r.get("prior_score", 0)) for r in res_list) / max(1, len(res_list)), 2)
    payload = {
        "topics_checked": len(res_list),
        "total_target": total_target,
        "avg_prior_score": avg_old,
        "avg_new_score": avg_new,
        "still_critical_count": len(still_critical),
        "factual_error_count": len(factual_errors),
        "results": res_list,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return payload


async def main():
    phase("Load 109 Post-Remediation Packets")
    data = json.loads(IN_PATH.read_text(encoding="utf-8"))
    all_packets = data.get("packets") or []

    existing = {}
    if OUT_PATH.exists():
        try:
            prev = json.loads(OUT_PATH.read_text(encoding="utf-8"))
            for r in prev.get("results", []):
                k = f"{r.get('subject')}|{r.get('grade')}|{r.get('topic')}"
                existing[k] = r
        except Exception:
            existing = {}

    pending = [
        p for p in all_packets
        if f"{p['subject']}|{p['grade']}|{p['topic']}" not in existing
    ]
    log(f"Total={len(all_packets)} | Resumed={len(existing)} | Remaining={len(pending)} | Mode=Sequential(1 agent at a time)")

    chunks = [pending[i:i + TOPICS_PER_AGENT] for i in range(0, len(pending), TOPICS_PER_AGENT)]

    for idx, chunk in enumerate(chunks, start=1):
        phase(f"Batch {idx}/{len(chunks)} (1 agent, {len(chunk)} topics)")
        prompt = (
            "You are a South African National Curriculum (Grades 7-12) Pedagogical Referee & Subject-Matter Fact-Checker.\n"
            "For EACH topic in the JSON list below, evaluate the freshly generated post-remediation samples on:\n"
            "1. Updated overall pedagogical score (1.0 to 5.0) considering: SA context fidelity, option shuffling/distractors, "
            "non-spoiling progressive hints, [M]/[A] stepped memo clarity, and diagram/SimuLearn readiness.\n"
            "2. Independent factual accuracy of the marked correct_answer and worked_solution (`VERIFIED` or `FACTUAL_ERROR`). "
            "Flag `FACTUAL_ERROR` ONLY if an answer is genuinely scientifically, mathematically, or legally incorrect.\n"
            "Preserve the EXACT subject, grade, topic, and prior_score from each input packet.\n\n"
            f"TOPICS BATCH:\n{json.dumps(chunk, ensure_ascii=False)}"
        )
        res_obj = await agent(
            prompt=prompt,
            schema=SCHEMA,
            role=f"Recheck+FactCheck {idx}/{len(chunks)}",
            type_name="self",
            model="flash",
        )
        for rev in (res_obj.get("reviews", []) if isinstance(res_obj, dict) else []):
            k = f"{rev.get('subject')}|{rev.get('grade')}|{rev.get('topic')}"
            existing[k] = rev
        snap = _save(existing, len(all_packets))
        log(f"Checkpointed {snap['topics_checked']}/{snap['total_target']} | avg_new={snap['avg_new_score']} | factual_errors={snap['factual_error_count']}")

    final = _save(existing, len(all_packets))
    print(json.dumps({
        "topics_checked": final["topics_checked"],
        "avg_prior_score": final["avg_prior_score"],
        "avg_new_score": final["avg_new_score"],
        "still_critical_count": final["still_critical_count"],
        "factual_error_count": final["factual_error_count"],
    }, indent=2))


await main()

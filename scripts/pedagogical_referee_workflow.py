"""
Stage B: Low-RAM (2 concurrent agents max), Resumable, Checkpointed Pedagogical Referee Workflow.
Reads `reports/data/pedagogical_stage_b_packets.json`, skips all `(subject, grade, topic)` entries
already saved in `reports/data/pedagogical_stage_b_scores.json`, and runs at most 2 parallel
`flash` referee agents at a time (each scoring 5 topics per call), checkpointing to disk after
every wave of 2 agents (10 topics).
"""
import json
from pathlib import Path

ROOT = Path(WORKSPACES[0])
PACKETS_PATH = ROOT / "reports" / "data" / "pedagogical_stage_b_packets.json"
OUT_PATH = ROOT / "reports" / "data" / "pedagogical_stage_b_scores.json"

MAX_CONCURRENT_AGENTS = 2
TOPICS_PER_AGENT = 5

ITEM_SCHEMA = {
    "type": "object",
    "properties": {
        "subject": {"type": "string"},
        "grade": {"type": "string"},
        "topic": {"type": "string"},
        "curriculum_sa_fidelity": {"type": "integer", "minimum": 1, "maximum": 5},
        "distractor_answer_rigour": {"type": "integer", "minimum": 1, "maximum": 5},
        "hint_diagnostic_progression": {"type": "integer", "minimum": 1, "maximum": 5},
        "memo_mark_allocation": {"type": "integer", "minimum": 1, "maximum": 5},
        "diagram_pedagogical_utility": {"type": "integer", "minimum": 1, "maximum": 5},
        "overall_score": {"type": "number"},
        "top_issue": {"type": "string"},
        "recommended_fix": {"type": "string"},
    },
    "required": [
        "subject",
        "grade",
        "topic",
        "curriculum_sa_fidelity",
        "distractor_answer_rigour",
        "hint_diagnostic_progression",
        "memo_mark_allocation",
        "diagram_pedagogical_utility",
        "overall_score",
        "top_issue",
        "recommended_fix",
    ],
}

BATCH_SCHEMA = {
    "type": "object",
    "properties": {
        "results": {
            "type": "array",
            "items": ITEM_SCHEMA,
        }
    },
    "required": ["results"],
}


def _save_checkpoint(subject_label: str, scores_by_key: dict) -> list:
    sorted_scores = sorted(scores_by_key.values(), key=lambda r: r.get("overall_score", 0))
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "subject_filter": subject_label,
        "topics_scored": len(sorted_scores),
        "scores": sorted_scores,
    }
    OUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    return sorted_scores


async def main():
    fresh = bool(args.get("fresh", False))

    phase("Load Packets & Resume Checkpoint")
    data = json.loads(PACKETS_PATH.read_text(encoding="utf-8"))
    packets = data.get("packets", [])
    subject_label = data.get("subject", "ALL")

    scores_by_key = {}
    if not fresh and OUT_PATH.exists():
        try:
            prev = json.loads(OUT_PATH.read_text(encoding="utf-8"))
            for row in prev.get("scores", []):
                g = str(row.get("grade", ""))
                if g.isdigit():
                    key = (str(row.get("subject", "")), g, str(row.get("topic", "")))
                    scores_by_key[key] = row
        except Exception:
            scores_by_key = {}

    pending = [
        pkt for pkt in packets
        if (str(pkt["subject"]), str(pkt["grade"]), str(pkt["topic"])) not in scores_by_key
    ]
    log(
        f"Total={len(packets)} | Resumed={len(scores_by_key)} | Remaining={len(pending)} "
        f"| MaxConcurrent={MAX_CONCURRENT_AGENTS} | TopicsPerAgent={TOPICS_PER_AGENT}"
    )

    def make_chunk_referee(chunk: list):
        titles = ", ".join(f"G{p['grade']} {p['topic'][:18]}" for p in chunk)
        prompt = (
            "You are a strict South African National Curriculum (Grades 7-12) pedagogical referee.\n"
            "Score EACH topic packet in the JSON list below on a 1-5 integer scale across 5 dimensions:\n"
            "1. curriculum_sa_fidelity (comma decimals {,}, Rand R, authentic SA context, zero policy jargon)\n"
            "2. distractor_answer_rigour (plausible misconception distractors, unambiguous answer)\n"
            "3. hint_diagnostic_progression (T1 nudge -> T2 concept -> T3 method without spoilers or generic fluff)\n"
            "4. memo_mark_allocation (marks justified by discrete steps in worked_solution)\n"
            "5. diagram_pedagogical_utility (visual aids reasoning; 5 if N/A or well-aligned, 1-2 if missing when needed)\n"
            "Preserve the EXACT subject, grade (numeric string like '10'), and topic from each input packet.\n"
            f"Return one entry in `results` for every one of the {len(chunk)} packets.\n\n"
            f"Topic Packets:\n{json.dumps(chunk, ensure_ascii=False)}"
        )
        return agent(
            prompt=prompt,
            schema=BATCH_SCHEMA,
            role=f"Referee ({len(chunk)}): {titles[:36]}",
            type_name="self",
            model="flash",
        )

    chunks = [pending[i:i + TOPICS_PER_AGENT] for i in range(0, len(pending), TOPICS_PER_AGENT)]
    waves = [chunks[i:i + MAX_CONCURRENT_AGENTS] for i in range(0, len(chunks), MAX_CONCURRENT_AGENTS)]

    for w_idx, wave in enumerate(waves, start=1):
        phase(f"Wave {w_idx}/{len(waves)} (2 agents max)")
        wave_res = await parallel(wave, make_chunk_referee)
        for chunk, res_obj in zip(wave, wave_res):
            by_topic = {
                (str(p["subject"]), str(p["grade"]), str(p["topic"])): p
                for p in chunk
            }
            for row in res_obj.get("results", []):
                key = (str(row.get("subject", "")), str(row.get("grade", "")), str(row.get("topic", "")))
                if key not in by_topic:
                    # Fallback match by topic name within chunk
                    for k, p in by_topic.items():
                        if k[2].lower() == str(row.get("topic", "")).lower():
                            key = k
                            break
                if key in by_topic:
                    enriched = dict(row)
                    enriched["subject"], enriched["grade"], enriched["topic"] = key
                    scores_by_key[key] = enriched
        _save_checkpoint(subject_label, scores_by_key)
        log(f"Checkpointed {len(scores_by_key)}/{len(packets)} topics -> {OUT_PATH}")

    final_sorted = _save_checkpoint(subject_label, scores_by_key)
    print(json.dumps({
        "topics_scored": len(final_sorted),
        "total_packets": len(packets),
        "lowest_5": final_sorted[:5],
    }, indent=2))


await main()

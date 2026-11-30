#!/usr/bin/env python3
"""Builds compact topic sample packets for Stage B (run_workflow) using workspace Python."""
from __future__ import annotations

import argparse
import contextlib
import io
import json
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT_DIR / "caps-ai-backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.services.generator_registry import generate_variant, get_topic_archetypes  # type: ignore

REGISTRY_PATH = BACKEND_DIR / "app" / "services" / "caps_term_registry_data.json"
STAGE_A_PATH = ROOT_DIR / "reports" / "data" / "pedagogical_stage_a_report.json"
OUT_PATH = ROOT_DIR / "reports" / "data" / "pedagogical_stage_b_packets.json"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--subject", default=None)
    parser.add_argument("--max-topics", type=int, default=0)
    args = parser.parse_args()

    reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    topics = list(reg.get("topics", [])) if isinstance(reg, dict) else list(reg)
    if args.subject:
        topics = [t for t in topics if str(t.get("subject", "")).lower() == args.subject.lower()]
    if args.max_topics > 0:
        topics = topics[: args.max_topics]

    stage_a_flags = {}
    if STAGE_A_PATH.exists():
        sa = json.loads(STAGE_A_PATH.read_text(encoding="utf-8"))
        for item in sa.get("flagged_items", []):
            key = (str(item["subject"]), str(item["grade"]), str(item["topic"]), str(item["subskill"]))
            stage_a_flags[key] = item.get("flags", [])

    packets = []
    for t in topics:
        subj = str(t.get("subject", ""))
        gr = str(t.get("grade", ""))
        t_name = str(t.get("name", ""))
        arch_info = get_topic_archetypes(t_name, grade=gr, subject=subj)
        subskills = list(arch_info.get("archetypes", [])) if arch_info else []

        flagged_subs = [s for s in subskills if (subj, gr, t_name, str(s)) in stage_a_flags]
        unflagged_subs = [s for s in subskills if (subj, gr, t_name, str(s)) not in stage_a_flags]
        chosen = (flagged_subs[:2] + unflagged_subs[:2])[:4]
        if len(chosen) < 4 and subskills:
            chosen = subskills[:4]

        samples = []
        for sub in chosen:
            with contextlib.redirect_stdout(io.StringIO()):
                qs = generate_variant(topic=t_name, seed=101, grade=gr, subject=subj, count=1, subskill=str(sub))
                q = qs[0] if qs and isinstance(qs[0], dict) else {}
            if not q:
                continue
            samples.append({
                "subskill": str(sub),
                "stage_a_flags": stage_a_flags.get((subj, gr, t_name, str(sub)), []),
                "prompt": str(q.get("prompt") or q.get("question_text") or "")[:350],
                "options": q.get("options", [])[:4] if isinstance(q.get("options"), list) else None,
                "answer": str(q.get("correct_answer") or q.get("answer_latex") or "")[:160],
                "marks": q.get("marks"),
                "hints": q.get("hints"),
                "worked_solution": str(q.get("worked_solution") or q.get("explanation") or "")[:300],
                "has_diagram": bool(q.get("diagram_spec")),
            })

        packets.append({
            "subject": subj,
            "grade": gr,
            "topic": t_name,
            "total_archetypes": len(subskills),
            "samples": samples,
        })

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps({"subject": args.subject or "ALL", "packets": packets}, indent=2), encoding="utf-8")
    print(f"Wrote {len(packets)} Stage B packets -> {OUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

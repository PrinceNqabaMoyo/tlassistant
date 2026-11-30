"""
Builds fresh post-remediation packets for the 109 Critical Stage B topics
(for AUTO-2 re-scoring + AUTO-4 qualitative curriculum fact-checking).
"""
from __future__ import annotations

import contextlib
import io
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "caps-ai-backend"))
from app.services.generator_registry import generate_variant, get_topic_archetypes

STAGE_B_IN = ROOT / "reports" / "data" / "pedagogical_stage_b_scores.json"
OUT_PATH = ROOT / "reports" / "data" / "auto2_recheck_packets.json"


def main() -> None:
    sb = json.loads(STAGE_B_IN.read_text(encoding="utf-8"))
    crit = [t for t in (sb.get("scores") or []) if float(t.get("overall_score", 5)) <= 2.5]

    packets = []
    for t in crit:
        subj = str(t["subject"])
        gr = str(t["grade"])
        t_name = str(t["topic"])
        arch_info = get_topic_archetypes(t_name, grade=gr, subject=subj)
        subs = list(arch_info.get("archetypes", [])) if isinstance(arch_info, dict) else []
        picks = [subs[0], subs[len(subs) // 3], subs[(2 * len(subs)) // 3]] if len(subs) >= 3 else subs[:3]

        samples = []
        for idx, sub in enumerate(picks):
            sd = 201 + idx * 11
            with contextlib.redirect_stdout(io.StringIO()):
                qs = generate_variant(topic=t_name, seed=sd, grade=gr, subject=subj, count=1, subskill=str(sub))
            q = qs[0] if qs else {}
            if not q:
                continue
            samples.append({
                "subskill": sub,
                "seed": sd,
                "prompt": str(q.get("prompt") or q.get("question_text") or "")[:420],
                "options": q.get("options") if isinstance(q.get("options"), list) else None,
                "correct_index": q.get("correct_index"),
                "correct_answer": str(q.get("correct_answer") or q.get("sample_answer") or "")[:180],
                "hints": q.get("hints"),
                "worked_solution": str(q.get("worked_solution") or q.get("explanation") or "")[:360],
                "has_diagram": bool(q.get("diagram_spec") or q.get("diagram")),
                "has_canonical_steps": isinstance(q.get("canonical_solution"), dict) and bool(q.get("canonical_solution", {}).get("steps")),
            })
        packets.append({
            "subject": subj,
            "grade": gr,
            "topic": t_name,
            "prior_score": t.get("overall_score"),
            "samples": samples,
        })

    OUT_PATH.write_text(json.dumps({"topics_count": len(packets), "packets": packets}, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"[AUTO-2/4 PACKETS] Wrote {len(packets)} fresh post-remediation topic packets -> {OUT_PATH}")


if __name__ == "__main__":
    main()

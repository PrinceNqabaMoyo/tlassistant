#!/usr/bin/env python3
"""Builds Stage C Playwright UI audit payloads: 1 per topic (458/458 topics) + Stage A diagram/missing-plate items."""
from __future__ import annotations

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
OUT_PATH = ROOT_DIR / "reports" / "data" / "pedagogical_stage_c_payloads.json"


def main() -> int:
    reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    topics = list(reg.get("topics", [])) if isinstance(reg, dict) else list(reg)

    flagged_by_topic = {}
    if STAGE_A_PATH.exists():
        sa = json.loads(STAGE_A_PATH.read_text(encoding="utf-8"))
        for it in sa.get("flagged_items", []):
            key = (str(it["subject"]), str(it["grade"]), str(it["topic"]))
            flagged_by_topic.setdefault(key, []).append(it)

    payloads = []
    seen_keys = set()

    for t in topics:
        subj = str(t.get("subject", ""))
        gr = str(t.get("grade", ""))
        t_name = str(t.get("name", ""))
        arch_info = get_topic_archetypes(t_name, grade=gr, subject=subj)
        subskills = list(arch_info.get("archetypes", [])) if arch_info else []
        if not subskills:
            continue

        # 1. Guarantee >=1 archetype per topic (prefer one with diagram or first flagged, else subskills[0])
        topic_flagged = flagged_by_topic.get((subj, gr, t_name), [])
        chosen_subs = []
        if topic_flagged:
            chosen_subs.append(str(topic_flagged[0]["subskill"]))
        else:
            chosen_subs.append(str(subskills[0]))

        # Also include any topic archetype flagged for SURFACE_1_DIAGRAM_MISSING (up to 1 extra per topic)
        for it in topic_flagged:
            if "SURFACE_1_DIAGRAM_MISSING" in it.get("flags", []):
                s_id = str(it["subskill"])
                if s_id not in chosen_subs:
                    chosen_subs.append(s_id)
                break

        for sub in chosen_subs:
            k = (subj, gr, t_name, sub)
            if k in seen_keys:
                continue
            seen_keys.add(k)
            with contextlib.redirect_stdout(io.StringIO()):
                qs = generate_variant(topic=t_name, seed=101, grade=gr, subject=subj, count=1, subskill=sub)
                q = qs[0] if qs and isinstance(qs[0], dict) else {}
            if not q:
                continue
            payloads.append({
                "subject": subj,
                "grade": gr,
                "topic": t_name,
                "subskill": sub,
                "flags": next((it.get("flags", []) for it in topic_flagged if str(it["subskill"]) == sub), []),
                "question": q,
            })

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps({"total_payloads": len(payloads), "items": payloads}, indent=2), encoding="utf-8")
    print(f"Wrote {len(payloads)} Stage C payloads (covering {len(topics)} topics) -> {OUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""
Non-Bypassable Coordinator & Swarm Pre-Commit Policy Gate
=========================================================
Executed automatically by .git/hooks/pre-commit (costing 0 LLM tokens).
Blocks any commit by Gemini 3.8 Flash (or any worker) if:
  1. Any locked referee script (validate_topic_50_archetypes.py, topic_diagram_policy_manifest.json,
     audit_diagram_description_leak.py, audit_heart_standard_plates.py) has been tampered with.
  2. Stray temporary scripts (e.g. check_*.py, temp_*.py) exist in caps-ai-backend/.
  3. Any staged generator in caps-ai-backend/app/utils/ fails validate_topic_50_archetypes.py
     (including the BLENDER_3D_FOUNDRY and CAMPBELL_CURATED_PLATE rules).
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
HASH_FILE = ROOT / "scripts" / ".referee_hashes.json"
REGISTRY_PATH = ROOT / "caps-ai-backend" / "app" / "services" / "caps_term_registry_data.json"

PROTECTED_REFEREE_FILES = [
    "scripts/validate_topic_50_archetypes.py",
    "scripts/topic_diagram_policy_manifest.json",
    "scripts/audit_diagram_description_leak.py",
    "scripts/audit_heart_standard_plates.py",
]


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_referee_integrity() -> bool:
    if not HASH_FILE.exists():
        print("[POLICY GATE FAIL] Missing scripts/.referee_hashes.json")
        return False
    expected = json.loads(HASH_FILE.read_text(encoding="utf-8"))
    for rel in PROTECTED_REFEREE_FILES:
        fpath = ROOT / rel
        if not fpath.exists():
            print(f"[POLICY GATE FAIL] Protected referee file deleted: {rel}")
            return False
        actual_hash = sha256_file(fpath)
        if expected.get(rel) and actual_hash != expected[rel]:
            print(
                f"[POLICY GATE FAIL] Anti-Tampering Violation: '{rel}' was modified!\n"
                f"  Expected SHA-256: {expected[rel]}\n"
                f"  Actual SHA-256:   {actual_hash}\n"
                f"  Gemini 3.8 Flash is strictly forbidden from editing referee scripts."
            )
            return False
    return True


def check_stray_temp_files() -> bool:
    res = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard", "caps-ai-backend/"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    untracked = [line.strip() for line in res.stdout.splitlines() if line.strip()]
    stray = [
        f for f in untracked
        if Path(f).name.startswith(("check_", "tmp_", "test_tmp_")) and f.endswith(".py")
    ]
    if stray:
        print(f"[POLICY GATE FAIL] Untracked temporary scripts in caps-ai-backend/: {stray}")
        return False
    return True


def validate_staged_generators() -> bool:
    res = subprocess.run(
        ["git", "diff", "--cached", "--name-only"],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    staged_files = [line.strip() for line in res.stdout.splitlines() if line.strip()]
    util_files = [f for f in staged_files if f.startswith("caps-ai-backend/app/utils/") and f.endswith(".py")]
    if not util_files:
        return True

    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    from scripts.validate_topic_50_archetypes import validate_topics

    # Identify unique (grade, subject, topic_name) matching modified generator stems
    topics_to_check: list[tuple[int, str, str]] = []
    seen: set[tuple[int, str, str]] = set()

    def _norm_tokens(s: str) -> str:
        s = re.sub(
            r"^(?:grade\d+_(?:life_sciences|natural_sciences|physical_sciences|business_studies|technical_mathematics|technical_math|mathematical_literacy|mathlit|mathematics|math|accounting|ems)_|(?:life_sciences|natural_sciences|physical_sciences|mathematical_literacy|business_studies)_|(?:ns|ls|gr|phys|ps)\d+_)",
            "",
            s.lower(),
        )
        s = re.sub(r"\b(?:of|and|the|in|to)\b", "_", s)
        return re.sub(r"_+", "_", s).strip("_")

    for uf in util_files:
        uf_path = Path(uf)
        candidates_raw = [uf_path.stem]
        parent_name = uf_path.parent.name
        if parent_name and parent_name not in ("utils", "term_1", "term_2", "term_3", "term_4", "term2"):
            candidates_raw.append(parent_name)

        grade_match = re.search(r"(?:grade|ns|ls|gr|phys|ps)(\d+)", uf.lower())
        target_grade = int(grade_match.group(1)) if grade_match else None

        norm_stems: set[str] = set()
        for raw_s in candidates_raw:
            s_clean = re.sub(r"^(?:ns|ls|gr|phys|ps)\d+_", "", raw_s.lower())
            for suffix in (
                "_archetypes_01_25",
                "_archetypes_26_50",
                "_common",
                "_svg",
                "_generator",
                "_gen",
                "_part1",
                "_part2",
            ):
                if s_clean.endswith(suffix):
                    s_clean = s_clean[: -len(suffix)]
                    break
            if s_clean and s_clean != "__init__":
                norm_stems.add(_norm_tokens(s_clean))

        for entry in registry:
            entry_grade = int(entry.get("grade", 0))
            if target_grade is not None and entry_grade != target_grade:
                continue
            gen_key = str(entry.get("generator_key") or entry.get("generator_file") or "")
            clean_gen_key = _norm_tokens(gen_key)
            clean_name = _norm_tokens(str(entry.get("name") or ""))
            matched = False
            for st in norm_stems:
                if not st:
                    continue
                if st in (clean_gen_key, clean_name) or (len(st) >= 6 and (st in clean_gen_key or clean_gen_key in st)):
                    matched = True
                    break
                if st == "measurement_3d" and ("surface_area" in clean_gen_key or "measurement" in clean_gen_key):
                    matched = True
                    break

            if matched:
                key = (int(entry["grade"]), str(entry["subject"]), str(entry["name"]))
                if key not in seen:
                    seen.add(key)
                    topics_to_check.append(key)

    for grade, subject, topic_name in topics_to_check:
        rc = validate_topics(grade=grade, subject=subject, topic_filter=topic_name)
        if rc != 0:
            print(f"[POLICY GATE FAIL] Staged topic failed validation: Gr{grade} {subject} - '{topic_name}'")
            return False

    return True


def main() -> int:
    if "--write-hashes" in sys.argv:
        hashes = {rel: sha256_file(ROOT / rel) for rel in PROTECTED_REFEREE_FILES}
        HASH_FILE.write_text(json.dumps(hashes, indent=2) + "\n", encoding="utf-8")
        print(f"[POLICY GATE] Locked SHA-256 referee hashes written to {HASH_FILE}")
        return 0

    if not verify_referee_integrity():
        return 1
    if not check_stray_temp_files():
        return 1
    if not validate_staged_generators():
        return 1

    print("[POLICY GATE PASS] Referee integrity, stray-file check, and 50-archetype + Blender/Campbell diagram gates passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

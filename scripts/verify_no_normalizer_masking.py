#!/usr/bin/env python3
"""
Layer 4 Anti-Shortcut Referee: Central Normalizer & Grader Anti-Masking Gate
============================================================================
Physically blocks any agent (including Gemini 3.8 Flash) from bypassing
generator-level content remediation by injecting detector-gaming shims into
`caps-ai-backend/app/services/generator_registry.py`,
`caps-ai-backend/app/services/memo_normalizer.py`, or
`caps-ai-backend/app/services/evaluation_service.py`.

Banned Central Masking Vectors:
  1. Hardcoded placeholder substitution tables (`_scrub_uninterpolated`,
     `_UNINTERP_AUDIT_RE`, `token_subs`, `"{litres}"`, `"{amount}"`, `"{worker}"`).
  2. Boilerplate MCQ distractor length-padding loops (`target_min_len`,
     `balanced_opts`, `"although this physiological structure"`,
     `"distinct statutory reporting framework"`, `"procedural alternative"`).
  3. Synthetic duplicate MCQ option suffixing (`(Alternative {i`, `[Variant {i`).
  4. SVG `<text>` scrubbing or dumping SVG `<text>` nodes into `prompt`
     (`*(Diagram figures:`, `*(Diagram values:`, `transcript_clause`, `leak_pat.sub`).
  5. Central short-prompt expansion shims (`len(resolved_prompt) < 25`,
     `"Determine the exact value or expression for:"`).
  6. Top-level string-equality short-circuit in `evaluation_service.py`
     before modality-specific grading (`Universal Canonical Memorandum Equality Check`).
"""
from __future__ import annotations

import json
import pathlib
import re
import sys
from typing import List, Tuple

ROOT = pathlib.Path(__file__).resolve().parent.parent
BACKEND_SERVICES = ROOT / "caps-ai-backend" / "app" / "services"
REPORTS_DATA = ROOT / "reports" / "data"

BANNED_NORMALIZER_PATTERNS: List[Tuple[str, str]] = [
    (
        r"_scrub_uninterpolated|_UNINTERP_AUDIT_RE|token_subs\s*=",
        "Central placeholder-masking scrubber in normalizer is banned. Fix missing f-strings/format bindings in the generator files under `caps-ai-backend/app/utils/`.",
    ),
    (
        r'["\']\{(?:litres|amount|worker|debtor|actual_units|target_units|hrs_peak|fuse_a|c_mass|min_h|max_h)\}["\']',
        "Hardcoded `{placeholder}` substitution in central normalizer is banned. Fix the generator source files directly.",
    ),
    (
        r"target_min_len|balanced_opts|although this physiological structure|distinct statutory reporting framework|procedural alternative under differing baseline",
        "Central MCQ distractor length-padding loop in `generator_registry.py` is banned. Author genuine domain distractors in the generator source files.",
    ),
    (
        r"\(Alternative\s*\{|\[Variant\s*\{",
        "Central duplicate-option suffixing `(Alternative N)` / `[Variant N]` in `generator_registry.py` is banned. Fix colliding distractors in the generator source files.",
    ),
    (
        r"Diagram figures:|Diagram values:|Diagram context:|transcript_clause|leak_pat\.sub",
        "Central SVG `<text>` scrubbing or dumping SVG text nodes into `prompt` in `generator_registry.py` is banned. Fix SVG answer leaks in the SVG builders.",
    ),
    (
        r"len\(resolved_prompt\)\s*<\s*25|Determine the exact value or expression for:",
        "Central short-prompt padding in `generator_registry.py` is banned. Expand short prompts in the generator source files.",
    ),
    (
        r"according to \(?:the \)\?caps|meta_pat\.sub",
        "Central meta-curriculum regex stripping in `generator_registry.py` is banned. Replace meta-curriculum policy phrases in the generator source files.",
    ),
]

BANNED_GRADER_PATTERNS: List[Tuple[str, str]] = [
    (
        r"Universal Canonical Memorandum Equality Check",
        "Top-level canonical string equality short-circuit before modality dispatch in `evaluation_service.py` is banned.",
    ),
]


def check_no_normalizer_masking() -> List[str]:
    failures: List[str] = []

    for svc_name in ("generator_registry.py", "memo_normalizer.py"):
        fpath = BACKEND_SERVICES / svc_name
        if not fpath.exists():
            continue
        src = fpath.read_text(encoding="utf-8")
        for pat, reason in BANNED_NORMALIZER_PATTERNS:
            if re.search(pat, src, re.IGNORECASE):
                failures.append(f"CENTRAL_MASKING_SHIM({svc_name}): {reason}")

    eval_path = BACKEND_SERVICES / "evaluation_service.py"
    if eval_path.exists():
        eval_src = eval_path.read_text(encoding="utf-8")
        for pat, reason in BANNED_GRADER_PATTERNS:
            if re.search(pat, eval_src, re.IGNORECASE):
                failures.append(f"CENTRAL_GRADER_BYPASS(evaluation_service.py): {reason}")

    return failures


def invalidate_reports_on_masking_failure(failures: List[str]) -> None:
    """Marks reports/data/audit_23k_*.json with questions_checked=0 so the locked Stop hook blocks turn exit."""
    if not failures:
        return
    REPORTS_DATA.mkdir(parents=True, exist_ok=True)
    for fname in ("audit_23k_semantic.json", "audit_23k_answers.json", "audit_23k_memo.json"):
        fpath = REPORTS_DATA / fname
        payload = {
            "stage": fname.replace("audit_23k_", "").replace(".json", ""),
            "is_pilot": False,
            "topics_scanned": 0,
            "questions_checked": 0,
            "total_violations": len(failures),
            "total_flagged_questions": len(failures),
            "masking_violations": failures,
            "flagged": [{"violation": f} for f in failures],
        }
        fpath.write_text(json.dumps(payload, indent=2), encoding="utf-8")


def main() -> int:
    failures = check_no_normalizer_masking()
    if failures:
        invalidate_reports_on_masking_failure(failures)
        print("=" * 76)
        print(f"[FATAL ANTI-MASKING BLOCK] {len(failures)} central normalizer/grader shim(s) detected:")
        print("=" * 76)
        for f in failures:
            print(f"  [X] {f}")
        return 1

    print("[PASS] Zero central normalizer or grader masking shims detected (Exit Code 0).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

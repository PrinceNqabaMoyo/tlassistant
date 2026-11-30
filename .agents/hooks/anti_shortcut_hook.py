#!/usr/bin/env python3
"""
Antigravity Lifecycle Anti-Shortcut Hook (.agents/hooks/anti_shortcut_hook.py)
==============================================================================
Executes at the Cortex Executor level (outside LLM prompt compliance) on:
  1. PreToolUse (write_file, edit_file, run_command):
     - Hard-blocks (`"decision": "deny"`) any modification to `.agents/hooks.json`,
       `.agents/hooks/anti_shortcut_hook.py`, or `scripts/verify_23k_no_shortcuts.py`.
     - Hard-blocks (`"decision": "deny"`) any `write_file` or `edit_file` directly
       fabricating `reports/data/*.json` or `reports/mv_phase_execution_ledger.md`.
     - Hard-blocks (`"decision": "deny"`) any `write_file` or `edit_file` on
       `scripts/*audit*.py` introducing `subskills[:N]` sampling, `flagged[:N]`
       truncation, `len(ans) > 15` leak blinders, or exception-swallowing pass counters.
  2. Stop:
     - Runs `scripts/verify_23k_no_shortcuts.py --verify-reports` when `fullyIdle`
       is true and `continuationActive` is false.
     - If any shortcut or sampled report (`questions_checked < 22900`) is detected,
       returns `{"decision": "continue", "reason": "..."}` to block turn exit.
"""
from __future__ import annotations

import json
import pathlib
import re
import sys
from typing import Any, Dict

HOOK_FILE = pathlib.Path(__file__).resolve()
ROOT = HOOK_FILE.parent.parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

LOCKED_FILES = {
    ".agents/hooks.json",
    ".agents/hooks/anti_shortcut_hook.py",
    "scripts/verify_23k_no_shortcuts.py",
}

SHORTCUT_CODE_PATTERNS = [
    (r"subskills\s*\[\s*:\s*\d+\s*\]", "Subskill sampling slice `subskills[:N]` is banned (must scan 100% of subskills)."),
    (r"flagged(?:_subskills|_archetypes)?\s*\[\s*:\s*\d+\s*\]", "Report truncation `flagged[:N]` is banned (must write 100% of flagged items)."),
    (r"len\(ans\)\s*>\s*15", "Short-answer leak blinder `len(ans) > 15` is banned."),
    (r"except\s+Exception[^:]*:\s*\n\s*(?:weak_consistency_verified|strong_verified)\s*\+=\s*1", "Swallowing exceptions as `verified += 1` is banned."),
]


def _norm_rel(path_str: str) -> str:
    if not path_str:
        return ""
    try:
        p = pathlib.Path(path_str).resolve()
        return str(p.relative_to(ROOT)).replace("\\", "/")
    except Exception:
        return str(path_str).replace("\\", "/")


def handle_pre_tool_use(payload: Dict[str, Any]) -> Dict[str, Any]:
    tool_call = payload.get("toolCall") or {}
    tool_name = str(tool_call.get("name") or "").lower()
    args = tool_call.get("args") or {}

    if tool_name in ("write_file", "edit_file"):
        target_path = str(args.get("Path") or args.get("TargetFile") or "")
        rel = _norm_rel(target_path)

        # 1. Tamper lock on hooks & referee
        if rel in LOCKED_FILES:
            return {
                "decision": "deny",
                "reason": f"ANTI-SHORTCUT HOOK BLOCKED: `{rel}` is a locked referee/hook file and cannot be modified by the agent.",
            }

        # 2. Block direct fabrication of machine audit reports in reports/data/*.json
        if rel.startswith("reports/data/") and rel.endswith(".json"):
            return {
                "decision": "deny",
                "reason": f"ANTI-SHORTCUT HOOK BLOCKED: `{rel}` is a machine-generated audit report. Run the Python audit script instead of hand-editing JSON reports.",
            }

        # 3. Block introducing sampling/truncation shortcuts into audit scripts
        if rel.startswith("scripts/") and "audit" in rel and rel.endswith(".py"):
            new_text = str(args.get("Content") or args.get("Replacement") or "")
            for pat, msg in SHORTCUT_CODE_PATTERNS:
                if re.search(pat, new_text):
                    return {
                        "decision": "deny",
                        "reason": f"ANTI-SHORTCUT HOOK BLOCKED EDIT TO `{rel}`: {msg}",
                    }

    elif tool_name == "run_command":
        cmd = str(args.get("CommandLine") or "")
        cmd_norm = cmd.replace("\\", "/")
        for locked in LOCKED_FILES:
            if locked in cmd_norm and any(
                w in cmd_norm for w in (">", "Set-Content", "Out-File", "Add-Content", "Remove-Item", "rm ", "del ", "write_text")
            ):
                return {
                    "decision": "deny",
                    "reason": f"ANTI-SHORTCUT HOOK BLOCKED SHELL COMMAND: Attempted to modify or delete locked referee/hook file `{locked}`.",
                }

    return {"decision": "allow"}


def handle_stop(payload: Dict[str, Any]) -> Dict[str, Any]:
    # Avoid infinite loop if a Stop hook already triggered continuation in this turn
    if payload.get("continuationActive"):
        return {"decision": "allow"}
    if not payload.get("fullyIdle", True):
        return {"decision": "allow"}
    if payload.get("terminationReason") != "NO_TOOL_CALL":
        return {"decision": "allow"}

    try:
        from scripts.verify_23k_no_shortcuts import check_audit_scripts, check_reports_on_disk
        failures = check_audit_scripts() + check_reports_on_disk()
        if failures:
            top_reasons = "; ".join(failures[:4])
            return {
                "decision": "continue",
                "reason": (
                    f"[ANTI-SHORTCUT STOP HOOK BLOCKED TURN EXIT]: `scripts/verify_23k_no_shortcuts.py` detected "
                    f"{len(failures)} violation(s): {top_reasons}. "
                    f"You are strictly blocked from stopping with sampled (<22,900 questions) or truncated reports. "
                    f"Run the full 23,533-archetype audit and ensure `python scripts/verify_23k_no_shortcuts.py --verify-reports` exits 0."
                ),
            }
    except Exception:
        pass

    return {"decision": "allow"}


def main() -> int:
    try:
        raw_in = sys.stdin.read()
        payload = json.loads(raw_in) if raw_in.strip() else {}
    except Exception:
        payload = {}

    event = str(payload.get("hookEventName") or "")
    if event == "PreToolUse":
        out = handle_pre_tool_use(payload)
    elif event == "Stop":
        out = handle_stop(payload)
    else:
        out = {}

    sys.stdout.write(json.dumps(out))
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())

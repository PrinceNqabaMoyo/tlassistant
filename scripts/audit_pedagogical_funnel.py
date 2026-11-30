#!/usr/bin/env python3
"""
Phase 1 Stage A: Automated Pedagogical Soundness, Entropy, SimuLearn,
Surface 1/2 Diagram Doctrine Matrix & Part-Mark Readiness Auditor.

Reads the authoritative 458-topic / 23,533-archetype registry, runs seeds
[101, 102, 103] per archetype, and writes:
  - reports/data/pedagogical_stage_a_report.json
  - reports/pedagogical_triage_summary.md
"""
from __future__ import annotations

import argparse
import contextlib
import datetime
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Set, Tuple

ROOT_DIR = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT_DIR / "caps-ai-backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.services.generator_registry import (  # type: ignore
    generate_variant,
    get_topic_archetypes,
)

REGISTRY_JSON_PATH = BACKEND_DIR / "app" / "services" / "caps_term_registry_data.json"
REPORTS_DATA_DIR = ROOT_DIR / "reports" / "data"
TRIAGE_MD_PATH = ROOT_DIR / "reports" / "pedagogical_triage_summary.md"
VISUAL_AID_REG_PATH = ROOT_DIR / "src" / "components" / "workspace" / "visual_aids" / "visualAidRegistry.js"
PUBLIC_DIAGRAMS_DIR = ROOT_DIR / "public" / "diagrams"
ANCHORS_DIR = BACKEND_DIR / "app" / "data" / "diagram_anchors"
CURRICULUM_AUTO_DIR = ROOT_DIR / "curriculum_docs_auto"

GENERIC_HINT_PREFIXES = (
    "identify the given scenario parameters",
    "identify the key scientific quantities",
    "identify the given values, mathematical terms",
    "apply the relevant scientific definition",
    "set up the relevant mathematical formula",
    "break down the scientific scenario",
    "apply the mathematical procedure",
    "set up the procedural step",
    "inspect the given parameters and units carefully",
    "recall the relevant scientific law or formula",
)

SURFACE_1_ANATOMY_KEYWORDS = (
    "heart", "cell", "nephron", "eye", "ear", "skeleton", "digestive",
    "villus", "alveolus", "endocrine", "reproductive", "leaf", "mitosis",
    "meiosis", "bohr", "atom", "galvanic", "electrolytic", "titration",
    "distillation", "lithosphere", "solar system", "telescope", "pulley",
)

SURFACE_2_PROCESS_KEYWORDS = (
    "osmosis", "diffusion", "active transport", "peristalsis", "gas exchange",
    "electron", "bonding", "ionic", "covalent", "bohr", "orbital",
    "parabola", "hyperbola", "exponential", "trigonometric", "sine", "cosine",
    "gradient", "derivative", "integral", "circuit", "ohm", "newton",
    "projectile", "titration", "redox", "electrolysis", "meiosis", "mitosis",
)


def _load_visual_aid_keywords() -> Dict[str, List[str]]:
    if not VISUAL_AID_REG_PATH.exists():
        return {}
    txt = VISUAL_AID_REG_PATH.read_text(encoding="utf-8", errors="ignore")
    aids: Dict[str, List[str]] = {}
    # Parse aid_id blocks and their matchKeywords arrays
    blocks = re.split(r"\n\s*(aid_[a-z0-9_]+)\s*:\s*\{", txt)
    for i in range(1, len(blocks) - 1, 2):
        aid_id = blocks[i]
        body = blocks[i + 1].split("},", 1)[0]
        km = re.search(r"matchKeywords\s*:\s*\[(.*?)\]", body, re.S)
        if km:
            kws = re.findall(r"['\"]([^'\"]+)['\"]", km.group(1))
            aids[aid_id] = [k.lower() for k in kws]
    return aids


def _load_approach_a_assets() -> Tuple[Set[str], Set[str]]:
    plates: Set[str] = set()
    if PUBLIC_DIAGRAMS_DIR.exists():
        for p in PUBLIC_DIAGRAMS_DIR.iterdir():
            if p.name.endswith("_textbook.jpg"):
                plates.add(p.name[: -len("_textbook.jpg")])
    anchors: Set[str] = set()
    if ANCHORS_DIR.exists():
        for p in ANCHORS_DIR.glob("*.json"):
            anchors.add(p.stem)
    return plates, anchors


def _extract_hints_tuple(q: Dict[str, Any]) -> Tuple[str, str, str]:
    h = q.get("hints")
    if isinstance(h, dict):
        return (
            str(h.get("tier_1") or h.get("1_nudge") or h.get("nudge") or "").strip(),
            str(h.get("tier_2") or h.get("2_concept") or h.get("concept") or "").strip(),
            str(h.get("tier_3") or h.get("3_breakdown") or h.get("breakdown") or "").strip(),
        )
    if isinstance(h, list):
        parts = [str(x.get("text", x) if isinstance(x, dict) else x).strip() for x in h]
        while len(parts) < 3:
            parts.append("")
        return parts[0], parts[1], parts[2]
    return "", "", ""


def _norm_text(s: Any) -> str:
    return re.sub(r"\s+", " ", str(s or "").strip().lower())


def _is_generic_hint(text: str) -> bool:
    low = _norm_text(text)
    return any(low.startswith(pref) for pref in GENERIC_HINT_PREFIXES)


def _match_visual_aids(topic: str, modality: str, aids_map: Dict[str, List[str]]) -> List[str]:
    nt = topic.lower()
    nm = modality.lower()
    matched = []
    for aid_id, kws in aids_map.items():
        if any(kw in nt or kw in nm for kw in kws):
            matched.append(aid_id)
    return matched


def _scan_curriculum_diagram_needs() -> Dict[str, Dict[str, bool]]:
    """Index topic filename stems in curriculum_docs_auto/ for diagram & process cues."""
    out: Dict[str, Dict[str, bool]] = {}
    if not CURRICULUM_AUTO_DIR.exists():
        return out
    for md in CURRICULUM_AUTO_DIR.rglob("*.md"):
        txt = md.read_text(encoding="utf-8", errors="ignore").lower()
        stem = re.sub(r"^\d+\.\s*", "", md.stem).strip()
        has_diag_cue = (">diagram[" in txt) or bool(re.search(r"\b(figure|diagram|graph)\s+\d", txt))
        has_proc_cue = any(kw in txt for kw in SURFACE_2_PROCESS_KEYWORDS)
        has_anat_cue = any(kw in txt for kw in SURFACE_1_ANATOMY_KEYWORDS)
        out[stem] = {
            "has_diag_cue": has_diag_cue,
            "has_proc_cue": has_proc_cue,
            "has_anat_cue": has_anat_cue,
        }
    return out


def run_stage_a(subject_filter: str | None = None) -> Dict[str, Any]:
    aids_map = _load_visual_aid_keywords()
    plates, anchors = _load_approach_a_assets()
    curr_cues = _scan_curriculum_diagram_needs()

    reg_data = json.loads(REGISTRY_JSON_PATH.read_text(encoding="utf-8"))
    topics = list(reg_data.get("topics", [])) if isinstance(reg_data, dict) else list(reg_data)
    if subject_filter:
        topics = [t for t in topics if str(t.get("subject", "")).lower() == subject_filter.lower()]

    seeds = [101, 102, 103]
    total_checked = 0
    flag_counts: Counter[str] = Counter()
    simulearn_tiers: Counter[str] = Counter()
    surface_1_counts: Counter[str] = Counter()
    surface_2_counts: Counter[str] = Counter()
    topic_summaries: List[Dict[str, Any]] = []
    flagged_items: List[Dict[str, Any]] = []

    print(f"=== Running PED-1 Stage A across {len(topics)} topics (seeds={seeds}) ===")

    for t in topics:
        subj = str(t.get("subject", ""))
        gr = str(t.get("grade", ""))
        t_name = str(t.get("name", ""))
        arch_info = get_topic_archetypes(t_name, grade=gr, subject=subj)
        subskills = list(arch_info.get("archetypes", [])) if arch_info else []

        t_flags: Counter[str] = Counter()
        t_simu: Counter[str] = Counter()
        t_direct_aids: Set[str] = set()
        t_cue = curr_cues.get(t_name.lower(), {})

        for sub in subskills:
            variants: List[Dict[str, Any]] = []
            for sd in seeds:
                with contextlib.redirect_stdout(io.StringIO()):
                    qs = generate_variant(topic=t_name, seed=sd, grade=gr, subject=subj, count=1, subskill=str(sub))
                    q = qs[0] if qs and isinstance(qs[0], dict) else {}
                if q:
                    variants.append(q)
            if not variants:
                continue

            total_checked += 1
            q0 = variants[0]
            item_flags: List[str] = []

            # 1. Entropy Check
            prompts = {_norm_text(v.get("prompt") or v.get("question_text") or v.get("question")) for v in variants}
            answers = {_norm_text(v.get("correct_answer") or v.get("answer_latex") or v.get("ideal_answer") or v.get("sample_answer")) for v in variants}
            if len(prompts) <= 1:
                item_flags.append("ZERO_ENTROPY_STATIC_PROMPT")
            if len(answers) <= 1:
                item_flags.append("ZERO_ENTROPY_STATIC_ANSWER")

            # 2. Generic Hint Detection
            t1, t2, t3 = _extract_hints_tuple(q0)
            if _is_generic_hint(t1):
                item_flags.append("GENERIC_HINT_T1")
            if _is_generic_hint(t2):
                item_flags.append("GENERIC_HINT_T2")
            if _is_generic_hint(t3):
                item_flags.append("GENERIC_HINT_T3")

            # 3. Mark-to-Step Parity & Part-Mark Schema Readiness
            marks = int(q0.get("marks") or 1)
            schema = q0.get("marking_schema")
            mps = schema.get("marking_points") if isinstance(schema, dict) else (schema if isinstance(schema, list) else [])
            sub_parts = q0.get("sub_parts") or []
            is_mcq = isinstance(q0.get("options"), list) and len(q0["options"]) >= 2

            if marks >= 2 and not is_mcq:
                has_discrete = bool(mps and len(mps) >= 1) or bool(sub_parts and len(sub_parts) >= 2)
                if not has_discrete:
                    item_flags.append("PART_MARK_SCHEMA_GAP")
                elif isinstance(mps, list) and all(isinstance(mp, dict) and "marks" in mp for mp in mps):
                    mp_sum = sum(float(mp.get("marks") or 0) for mp in mps)
                    if abs(mp_sum - marks) > 0.5:
                        item_flags.append("MARK_STEP_SUM_MISMATCH")

            # 4. SimuLearn Readiness
            has_diag = bool(q0.get("diagram_spec") or q0.get("diagram") or q0.get("graph"))
            has_steps = bool(isinstance(q0.get("canonical_solution"), dict) and q0["canonical_solution"].get("steps")) or bool(q0.get("diagram_and_steps"))
            has_table = bool(q0.get("table_data") or q0.get("tables") or q0.get("rows"))
            if q0.get("simulearn_script"):
                tier = "Tier_A_Authored_Script"
            elif has_steps or has_table or (has_diag and t1 and t2 and t3):
                tier = "Tier_B_Structured_Visual_And_Steps"
            elif q0.get("worked_solution") or q0.get("explanation"):
                tier = "Tier_C_Text_Fallback"
                item_flags.append("SIMULEARN_TIER_C_FALLBACK_ONLY")
            else:
                tier = "Tier_None_Missing"
                item_flags.append("SIMULEARN_MISSING")
            simulearn_tiers[tier] += 1
            t_simu[tier] += 1

            # 5. Surface 1 & Surface 2 Doctrine Matrix
            diag_spec = q0.get("diagram_spec") if isinstance(q0.get("diagram_spec"), dict) else {}
            diag_kind = str(diag_spec.get("kind") or "").lower()
            plate_id = str(diag_spec.get("plate_id") or diag_spec.get("master_id") or "").lower()
            if plate_id and plate_id in plates:
                s1_status = "Present_Approach_A"
            elif has_diag or "svg" in diag_kind:
                s1_status = "Present_Inline_SVG"
            elif t_cue.get("has_anat_cue") or t_cue.get("has_diag_cue"):
                s1_status = "Needs_Diagram_Or_Plate"
                item_flags.append("SURFACE_1_DIAGRAM_MISSING")
            else:
                s1_status = "Not_Required"
            surface_1_counts[s1_status] += 1

            modality = str(q0.get("modality") or "")
            direct_aids = _match_visual_aids(t_name, modality, aids_map)
            t_direct_aids.update(direct_aids)
            if direct_aids:
                s2_status = "Mapped_Direct"
            elif t_cue.get("has_proc_cue") or any(s in subj.lower() for s in ("mathematics", "physical sciences", "life sciences", "natural sciences")):
                s2_status = "Unmapped_Fallback_Only"
                item_flags.append("SURFACE_2_UNMAPPED_VISUAL_AID")
            else:
                s2_status = "Subject_Fallback"
            surface_2_counts[s2_status] += 1

            for fl in item_flags:
                flag_counts[fl] += 1
                t_flags[fl] += 1

            if item_flags:
                flagged_items.append({
                    "subject": subj,
                    "grade": gr,
                    "topic": t_name,
                    "subskill": str(sub),
                    "marks": marks,
                    "simulearn_tier": tier,
                    "surface_1": s1_status,
                    "surface_2": s2_status,
                    "flags": item_flags,
                })

        topic_summaries.append({
            "subject": subj,
            "grade": gr,
            "topic": t_name,
            "archetypes": len(subskills),
            "direct_visual_aids": sorted(t_direct_aids),
            "simulearn_tiers": dict(t_simu),
            "flags": dict(t_flags),
        })

    report = {
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "stage": "pedagogical_stage_a",
        "topics_scanned": len(topics),
        "archetypes_checked": total_checked,
        "seeds_tested": seeds,
        "approach_a_plates_on_disk": len(plates),
        "approach_a_anchors_on_disk": len(anchors),
        "visual_aid_registry_entries": len(aids_map),
        "simulearn_tiers": dict(simulearn_tiers),
        "surface_1_breakdown": dict(surface_1_counts),
        "surface_2_breakdown": dict(surface_2_counts),
        "flag_breakdown": dict(flag_counts),
        "topic_summaries": topic_summaries,
        "flagged_items": flagged_items,
    }

    REPORTS_DATA_DIR.mkdir(parents=True, exist_ok=True)
    out_json = REPORTS_DATA_DIR / "pedagogical_stage_a_report.json"
    out_json.write_text(json.dumps(report, indent=2), encoding="utf-8")

    # Write concise human-readable triage summary
    md_lines = [
        "# Pedagogical Audit Funnel — Stage A Triage Summary",
        "",
        f"- **Timestamp (UTC)**: `{report['timestamp_utc']}`",
        f"- **Topics Scanned**: `{len(topics)}` | **Archetypes Checked**: `{total_checked}` (`seeds={seeds}`)",
        f"- **Approach A Plates on Disk**: `{len(plates)}` | **Anchors**: `{len(anchors)}` | **VisualAidRegistry Entries**: `{len(aids_map)}`",
        "",
        "## Flag Breakdown",
        "| Flag | Count |",
        "| :--- | ---: |",
    ]
    for fl, cnt in flag_counts.most_common():
        md_lines.append(f"| `{fl}` | {cnt} |")

    md_lines += [
        "",
        "## SimuLearn Tiers",
        "| Tier | Count |",
        "| :--- | ---: |",
    ]
    for k, cnt in simulearn_tiers.most_common():
        md_lines.append(f"| `{k}` | {cnt} |")

    md_lines += [
        "",
        "## Surface 1 (Static Plates / SVG) & Surface 2 (Live Visual Aids)",
        "| Surface | Status | Count |",
        "| :--- | :--- | ---: |",
    ]
    for k, cnt in surface_1_counts.most_common():
        md_lines.append(f"| Surface 1 | `{k}` | {cnt} |")
    for k, cnt in surface_2_counts.most_common():
        md_lines.append(f"| Surface 2 | `{k}` | {cnt} |")

    TRIAGE_MD_PATH.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    print(f"  [PED-1 STAGE A] Checked {total_checked} archetypes | flags={dict(flag_counts)}")
    print(f"  [PED-1 OUTPUT] JSON -> {out_json}")
    print(f"  [PED-1 OUTPUT] MD   -> {TRIAGE_MD_PATH}")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description="PED-1 Stage A Pedagogical Audit Funnel")
    parser.add_argument("--stage", choices=["a"], default="a")
    parser.add_argument("--subject", default=None, help="Optional single subject filter")
    parser.add_argument("--strict-report", action="store_true", help="Write full Stage A report and exit 0")
    args = parser.parse_args()
    run_stage_a(subject_filter=args.subject)
    return 0


if __name__ == "__main__":
    sys.exit(main())

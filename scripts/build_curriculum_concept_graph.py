#!/usr/bin/env python3
"""Build Curriculum Concept Knowledge Graph v2.0 (MV-6, MV-8, CDG-1..CDG-3)
==========================================================================
Constructs the 458-topic (23,533-archetype) Cross-Grade & Intra-Topic Concept-DAG v2.0:
  1. Discipline-pure vertical strand lineages (0 cross-subject contaminations).
  2. Per-topic Grade G-1 -> G handoff frontier (`handoff_entry_index`, `subskill_provenance`).
  3. Decomposed `archetype_prerequisites` bricks for every C/P exam & complex archetype,
     100% resolved against live generator `SUBSKILLS` with `expected_grade` (7..12).
  4. Curated same-grade `horizontal_bridges` & quantitative `math_tool_bridge` links.

Outputs: caps-ai-backend/app/data/curriculum_concept_graph.json
"""
from __future__ import annotations

import datetime
import json
import pathlib
import re
import sys
from typing import Any, Dict, List, Optional, Set, Tuple

ROOT = pathlib.Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT / "caps-ai-backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.data.curated_subject_strands import (
    ALLOWED_VERTICAL_SUBJECT_LINEAGES,
    CURATED_HORIZONTAL_SYNERGIES,
    classify_topic_strand,
    find_math_tool_bridge,
    resolve_vertical_parent_candidates,
)
from app.services.generator_registry import get_topic_archetypes
from app.services.prerequisite_tree import PREREQUISITE_GRAPH

REGISTRY_PATH = BACKEND_DIR / "app" / "services" / "caps_term_registry_data.json"
OUTPUT_PATH = BACKEND_DIR / "app" / "data" / "curriculum_concept_graph.json"
DOCS_AUTO_DIR = ROOT / "curriculum_docs_auto"

STOPWORDS = {
    "the", "and", "with", "from", "for", "into", "over", "under", "between",
    "using", "given", "find", "solve", "determine", "calculate", "identify",
    "basic", "simple", "standard", "general", "part", "one", "two", "three",
    "first", "second", "word", "problem", "problems", "application", "applications",
    "comprehensive", "master", "synthesis", "compound", "mixed", "scenario", "scenarios",
}

BRIDGE_REVISION_CUES = {
    "meaning", "define", "definition", "identify", "recall", "concept", "concepts",
    "terminology", "types", "components", "role", "features", "list", "state",
    "classification", "characteristics", "facts", "terms", "rules", "overview",
    "introduction", "revision", "review", "monic", "one_step", "two_step",
    "common_factor", "difference_of_squares", "standard_form", "notation",
}

K_KEYWORDS = {
    "meaning", "define", "definition", "identify", "recall", "concept", "terminology",
    "types", "components", "role", "features", "list", "state", "mention", "name",
    "functions", "elements", "what_is", "nature", "purpose", "overview", "introduction",
    "classification", "characteristics", "facts", "terms", "rules",
}

R_KEYWORDS = {
    "calculate", "classify", "record", "draw", "solve", "determine", "apply", "post",
    "prepare", "compute", "find", "plot", "construct", "journal", "enter", "ledger",
    "balance", "equation", "substitution", "formula", "ratio", "crj", "cpj", "dj",
    "cj", "trial_balance", "costing", "depreciation", "vat", "perimeter", "area",
}

C_KEYWORDS = {
    "analyse", "analyze", "compare", "adjust", "reconcile", "diagnose", "interpret",
    "deduce", "distinguish", "contrast", "explain", "relate", "differentiate", "examine",
    "internal_control", "difference", "relationship", "adjustment", "bank_reconciliation",
    "debtors_reconciliation", "financial_indicators", "efficiency", "liquidity",
    "simultaneous", "inequality", "non_monic", "quartic", "discriminant", "nature_of_roots",
}

P_KEYWORDS = {
    "evaluate", "recommend", "synthesise", "synthesize", "autopsy", "capstone", "justify",
    "critique", "formulate", "strategy", "impact", "scenario", "advise", "design",
    "assess", "decision", "opinion", "recommendation", "audit_report", "ethical_dilemma",
    "business_plan", "troubleshooting", "creative_solution", "word_problem", "synthesis",
    "optimisation", "optimization", "proof", "prove",
}


def subject_to_key(subject: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "_", str(subject or "").strip().lower()).strip("_")
    if "economic" in s or "ems" in s:
        return "ems"
    if "math" in s and "lit" not in s and "tech" not in s:
        return "mathematics"
    if "math" in s and "lit" in s:
        return "mathematical_literacy"
    if "math" in s and "tech" in s:
        return "technical_mathematics"
    if "physic" in s:
        return "physical_sciences"
    if "life" in s:
        return "life_sciences"
    if "natural" in s:
        return "natural_sciences"
    if "account" in s:
        return "accounting"
    if "business" in s:
        return "business_studies"
    return s


def canonical_node_id(subject: str, grade: Any, topic: str) -> str:
    s = subject_to_key(subject)
    g = str(grade or "").strip()
    t = re.sub(r"[^a-z0-9]+", "_", str(topic or "").strip().lower()).strip("_")
    return f"{s}:{g}:{t}"


def tokenize_semantic(text: str) -> List[str]:
    cleaned = re.sub(r"^\d+_", "", str(text or "").lower())
    raw = re.findall(r"[a-z]{3,}", cleaned)
    return [w for w in raw if w not in STOPWORDS]


def humanize_subskill(subskill_id: str) -> str:
    cleaned = re.sub(r"^\d+_", "", str(subskill_id or "").strip())
    cleaned = cleaned.replace("_", " ").strip()
    if not cleaned:
        return "Core foundational concept"
    # Clean acronyms without banned UI trademarks
    words = []
    for w in cleaned.split():
        if w.lower() in {"lcd", "hcf", "vat", "crj", "cpj", "dj", "cj", "dna", "rna", "atp", "ph", "kc", "emf", "bmi", "uif", "paye"}:
            words.append(w.upper())
        else:
            words.append(w)
    res = " ".join(words)
    return res[0].upper() + res[1:]


def classify_subskill_cognitive_level(subskill_id: str, index: int, total: int) -> str:
    words = set(re.findall(r"[a-z]+", str(subskill_id).lower()))
    joined = str(subskill_id).lower()

    score_p = len(words & P_KEYWORDS) + (2 if "word_problem" in joined or "synthesis" in joined else 0)
    score_c = len(words & C_KEYWORDS) + (1 if "nature_of_roots" in joined else 0)
    score_r = len(words & R_KEYWORDS)
    score_k = len(words & K_KEYWORDS)

    ratio = index / max(1, total - 1)
    # Prevent early foundational items from being misclassified as P solely by a stray word
    if ratio < 0.20 and score_k + score_r > 0:
        return "K" if ratio < 0.14 or score_k >= score_r else "R"

    if score_p > 0 and score_p >= max(score_c, score_r, score_k) and ratio >= 0.55:
        return "P"
    if score_c > 0 and score_c >= max(score_r, score_k) and ratio >= 0.35:
        return "C"
    if score_r > 0 and score_r >= score_k and ratio >= 0.15:
        return "R"
    if score_k > 0 and ratio < 0.35:
        return "K"

    if ratio < 0.22:
        return "K"
    if ratio < 0.56:
        return "R"
    if ratio < 0.80:
        return "C"
    return "P"


def build_intra_topic_clusters(
    node_id: str,
    topic_name: str,
    subskills: List[str],
) -> List[Dict[str, Any]]:
    classified: List[Tuple[str, str]] = [
        (s, classify_subskill_cognitive_level(s, idx, len(subskills)))
        for idx, s in enumerate(subskills)
    ]
    n = len(subskills)
    q1 = max(1, int(n * 0.24))
    q2 = max(q1 + 1, int(n * 0.56))
    q3 = max(q2 + 1, int(n * 0.78))

    slices = [
        ("cluster_1", f"{topic_name}: Prior-Grade Bridge & Foundational Principles", subskills[:q1]),
        ("cluster_2", f"{topic_name}: Grade-Core Procedures & Standard Operations", subskills[q1:q2]),
        ("cluster_3", f"{topic_name}: Multi-Step Analytical Applications", subskills[q2:q3]),
        ("cluster_4", f"{topic_name}: Exam-Level Synthesis & Problem Solving", subskills[q3:]),
    ]

    clusters = []
    for c_id, c_name, c_subs in slices:
        if not c_subs:
            continue
        c_dist = {"K": 0, "R": 0, "C": 0, "P": 0}
        for s in c_subs:
            idx = subskills.index(s)
            c_dist[classified[idx][1]] += 1

        foundation = c_subs[0]
        for target_cog in ("K", "R"):
            found = False
            for s in c_subs:
                idx = subskills.index(s)
                if classified[idx][1] == target_cog:
                    foundation = s
                    found = True
                    break
            if found:
                break

        clusters.append({
            "cluster_id": f"{node_id}_{c_id}",
            "name": c_name,
            "subskills": c_subs,
            "subskill_count": len(c_subs),
            "foundation_subskill": foundation,
            "cognitive_distribution": c_dist,
        })
    return clusters


def compute_handoff_and_provenance(
    subskills: List[str],
    src_grade: int,
    parent_grade: Optional[int],
) -> Tuple[int, int, List[Dict[str, Any]]]:
    """Determines handoff_entry_index, exam_synthesis_start_index, and per-subskill grade provenance."""
    # Count numbered 01..50 core items if trailing aliases ('compound', 'mixed') exist
    numbered_len = len([s for s in subskills if re.match(r"^\d{2}_", s)])
    core_n = numbered_len if numbered_len >= 40 else len(subskills)

    exam_idx = max(int(core_n * 0.72), min(core_n - 5, 35))
    exam_idx = min(exam_idx, len(subskills) - 2)

    if src_grade <= 7 or parent_grade is None:
        handoff_idx = 0
    else:
        # Detect prefix-family transition or revision cue boundary within [6 .. 13]
        lo = max(5, int(core_n * 0.14))
        hi = min(14, int(core_n * 0.26))
        first_stem = "_".join(tokenize_semantic(subskills[0])[:2]) if subskills else ""
        transition_idx = None
        for idx in range(lo, hi + 1):
            if idx >= len(subskills):
                break
            cur_stem = "_".join(tokenize_semantic(subskills[idx])[:2])
            prev_stem = "_".join(tokenize_semantic(subskills[idx - 1])[:2])
            if first_stem and prev_stem == first_stem and cur_stem != first_stem:
                transition_idx = idx
                break
        if transition_idx is not None:
            handoff_idx = transition_idx
        else:
            # Count early revision-cue items
            last_bridge = lo - 1
            for idx in range(0, hi):
                words = set(re.findall(r"[a-z_]+", re.sub(r"^\d+_", "", subskills[idx].lower())))
                toks = set(tokenize_semantic(subskills[idx]))
                if (words & BRIDGE_REVISION_CUES) or (toks & BRIDGE_REVISION_CUES) or idx < lo:
                    last_bridge = idx
            handoff_idx = max(lo, min(hi, last_bridge + 1))

    provenance: List[Dict[str, Any]] = []
    for idx, s in enumerate(subskills):
        cog = classify_subskill_cognitive_level(s, idx, len(subskills))
        if idx < handoff_idx and parent_grade is not None:
            role = "prior_grade_bridge"
            exp_gr = str(parent_grade)
        elif idx < exam_idx:
            role = "grade_core"
            exp_gr = str(src_grade)
        else:
            role = "exam_synthesis"
            exp_gr = str(src_grade)
            if cog in ("K", "R"):
                cog = "C"
        provenance.append({
            "subskill_id": s,
            "index": idx,
            "cognitive_level": cog,
            "tier_role": role,
            "expected_grade": exp_gr,
        })

    return handoff_idx, exam_idx, provenance


def build_concept_families(subskills: List[str]) -> List[Dict[str, Any]]:
    """Partitions topic subskills into 6 semantic Concept Families."""
    numbered = [s for s in subskills if re.match(r"^\d{2}_", s)]
    work = numbered if len(numbered) >= 30 else subskills
    n = len(work)
    num_fam = min(6, max(4, n // 8))
    chunk = max(1, n // num_fam)
    families = []
    for f_idx in range(num_fam):
        start = f_idx * chunk
        end = n if f_idx == num_fam - 1 else (f_idx + 1) * chunk
        f_subs = work[start:end]
        if not f_subs:
            continue
        # Extract dominant semantic tokens for family label
        freq: Dict[str, int] = {}
        for s in f_subs:
            for tok in set(tokenize_semantic(s)):
                freq[tok] = freq.get(tok, 0) + 1
        top_toks = [k for k, _ in sorted(freq.items(), key=lambda x: (-x[1], x[0]))[:3]]
        label = " ".join(w.upper() if w in {"vat", "crj", "cpj", "lcd", "dna", "ph", "kc"} else w.capitalize() for w in top_toks) or f"Concept Family {f_idx + 1}"
        families.append({
            "family_id": f"family_{f_idx + 1}",
            "label": label,
            "subskills": f_subs,
            "entry_subskill": f_subs[0],
        })
    return families


def match_best_subskill(
    query_text: str,
    candidate_subskills: List[str],
    max_index: Optional[int] = None,
    exclude: Optional[Set[str]] = None,
) -> str:
    """Resolves a semantic query or legacy alias to an exact subskill ID in candidate_subskills."""
    if not candidate_subskills:
        return ""
    pool = candidate_subskills[:max_index] if max_index is not None else list(candidate_subskills)
    if exclude:
        pool = [s for s in pool if s not in exclude]
    if not pool:
        pool = [s for s in candidate_subskills if not exclude or s not in exclude] or list(candidate_subskills)

    # Prefer numbered subskills over trailing 'compound'/'mixed' aliases
    numbered_pool = [s for s in pool if re.match(r"^\d{2}_", s)]
    if numbered_pool:
        pool = numbered_pool

    if query_text in pool:
        return query_text

    q_toks = set(tokenize_semantic(query_text))
    # Expand common shorthand synonyms
    synonyms = {
        "soh": {"right", "triangle", "sin", "cos", "tan", "ratio", "ratios"},
        "trinomial": {"trinomial", "factorise", "factorisation", "monic", "quadratic"},
        "lcd": {"fraction", "fractions", "denominator", "denominators", "lcd", "clearing"},
        "speed": {"speed", "distance", "time", "rate", "linear", "fraction"},
        "inequality": {"inequality", "inequalities", "negative", "reversal", "division", "interval"},
        "negative": {"negative", "reversal", "leading", "sign", "coef", "coeff"},
        "pythagoras": {"pythagoras", "hypotenuse", "right", "triangle"},
        "simultaneous": {"simultaneous", "substitution", "elimination", "intersection"},
    }
    expanded_toks = set(q_toks)
    for t in list(q_toks):
        for k, vals in synonyms.items():
            if k in t:
                expanded_toks |= vals

    best_s = pool[0]
    best_score = -1.0
    for idx, cand in enumerate(pool):
        c_toks = set(tokenize_semantic(cand))
        direct = len(q_toks & c_toks)
        exp = len(expanded_toks & c_toks)
        substr = sum(1 for qt in q_toks if len(qt) >= 4 and qt[:4] in cand.lower())
        # Mild preference for foundational/core indices over late exam indices when choosing a prerequisite brick
        pos_bonus = max(0.0, 1.2 - (idx / max(1, len(pool))))
        score = direct * 6.0 + exp * 2.5 + substr * 1.5 + pos_bonus
        if score > best_score:
            best_score = score
            best_s = cand
    return best_s


def match_best_lower_topic(
    src_node: Dict[str, Any],
    candidates: List[Dict[str, Any]],
    topic_hint: str = "",
) -> Optional[Dict[str, Any]]:
    if not candidates:
        return None
    query = f"{topic_hint} {src_node['topic_name']}".strip()
    q_toks = set(tokenize_semantic(query))
    src_strand = classify_topic_strand(src_node["subject_key"], src_node["topic_name"])

    best = None
    best_score = -1.0
    for cand in candidates:
        c_toks = set(tokenize_semantic(cand["topic_name"]))
        c_strand = classify_topic_strand(cand["subject_key"], cand["topic_name"])
        strand_bonus = 25.0 if c_strand == src_strand else 0.0
        overlap = len(q_toks & c_toks) * 12.0
        substr = sum(4.0 for qt in q_toks if len(qt) >= 4 and qt[:4] in cand["topic_name"].lower())
        term_bonus = 2.0 if int(cand.get("term", 1)) <= int(src_node.get("term", 1)) else 0.5
        score = strand_bonus + overlap + substr + term_bonus
        if score > best_score:
            best_score = score
            best = cand
    return best or candidates[0]


def decompose_node_archetypes(
    src_node: Dict[str, Any],
    vertical_edge: Optional[Dict[str, Any]],
    nodes_by_id: Dict[str, Dict[str, Any]],
    all_nodes_list: List[Dict[str, Any]],
) -> Dict[str, List[Dict[str, Any]]]:
    """Decomposes every grade_core and exam_synthesis archetype into 2-3 concrete prerequisite bricks."""
    subs = src_node["subskills"]
    prov = src_node["subskill_provenance"]
    handoff_idx = int(src_node["handoff_entry_index"])
    exam_idx = int(src_node["exam_synthesis_start_index"])
    src_gr = int(src_node["grade"])
    src_id = src_node["node_id"]

    # Pre-compute lower-grade candidate nodes at G-1 and G-2 for rich multi-topic brick matching
    g_minus_1_cands = resolve_vertical_parent_candidates(src_node, all_nodes_list) if src_gr >= 8 else []
    primary_parent = nodes_by_id.get(vertical_edge["target_node"]) if vertical_edge else (g_minus_1_cands[0] if g_minus_1_cands else None)
    if primary_parent and primary_parent not in g_minus_1_cands:
        g_minus_1_cands = [primary_parent] + g_minus_1_cands

    deep_parent = None
    if primary_parent and int(primary_parent["grade"]) >= 8:
        deep_cands = resolve_vertical_parent_candidates(primary_parent, all_nodes_list)
        if deep_cands:
            deep_parent = match_best_lower_topic(primary_parent, deep_cands)

    decomp: Dict[str, List[Dict[str, Any]]] = {}

    for idx, arch_id in enumerate(subs):
        p_info = prov[idx]
        is_exam = idx >= exam_idx
        is_complex_core = idx >= max(1, handoff_idx) and p_info["cognitive_level"] in ("R", "C", "P")
        if not (is_exam or is_complex_core):
            continue

        bricks: List[Dict[str, Any]] = []

        # Brick 1: Earlier component subskill inside the SAME topic (idx_target < idx)
        if idx > 0:
            upper_bound = exam_idx if is_exam and exam_idx < idx else idx
            same_sub = match_best_subskill(arch_id, subs, max_index=upper_bound, exclude={arch_id})
            same_sub_idx = subs.index(same_sub) if same_sub in subs else 0
            same_exp_gr = prov[same_sub_idx]["expected_grade"]
            kw = tokenize_semantic(same_sub)[:5] or ["foundation"]
            bricks.append({
                "brick_role": "same_grade_component",
                "expected_grade": same_exp_gr,
                "target_node": src_id,
                "target_subject": src_node["subject"],
                "target_grade": src_node["grade"],
                "target_topic": src_node["topic_name"],
                "target_subskill": same_sub,
                "concept_label": f"{humanize_subskill(same_sub)} (Expected in Grade {same_exp_gr})",
                "trigger_keywords": kw,
            })
        elif len(subs) > 1:
            # Edge case when handoff_idx == 0 and idx == 0 is skipped above, safe guard
            pass

        # Brick 2: Prior-Grade Vertical Prerequisite Brick (strictly G_target < src_gr)
        if src_gr >= 8 and g_minus_1_cands:
            # Score across all discipline-pure G-1 topics to find the best subskill match for this specific archetype!
            best_parent_node = primary_parent or g_minus_1_cands[0]
            best_parent_sub = best_parent_node["subskills"][0]
            best_score = -1.0
            a_toks = set(tokenize_semantic(arch_id))

            for p_cand in g_minus_1_cands[:5]:
                cand_sub = match_best_subskill(
                    arch_id,
                    p_cand["subskills"],
                    max_index=max(10, int(len(p_cand["subskills"]) * 0.92)),
                )
                c_toks = set(tokenize_semantic(cand_sub)) | set(tokenize_semantic(p_cand["topic_name"]))
                overlap = len(a_toks & c_toks) * 8.0 + (4.0 if p_cand["node_id"] == (primary_parent["node_id"] if primary_parent else "") else 0.0)
                if overlap > best_score:
                    best_score = overlap
                    best_parent_node = p_cand
                    best_parent_sub = cand_sub

            p_kw = tokenize_semantic(best_parent_sub)[:5] or tokenize_semantic(best_parent_node["topic_name"])[:4] or ["prerequisite"]
            bricks.append({
                "brick_role": "prior_grade_prerequisite",
                "expected_grade": str(best_parent_node["grade"]),
                "target_node": best_parent_node["node_id"],
                "target_subject": best_parent_node["subject"],
                "target_grade": str(best_parent_node["grade"]),
                "target_topic": best_parent_node["topic_name"],
                "target_subskill": best_parent_sub,
                "concept_label": f"{humanize_subskill(best_parent_sub)} — {best_parent_node['topic_name']} (Expected in Grade {best_parent_node['grade']})",
                "trigger_keywords": p_kw,
            })

            # Brick 3 (on Exam-Synthesis items when G-2 root exists): Deeper foundational anchor
            if is_exam and deep_parent and int(deep_parent["grade"]) < int(best_parent_node["grade"]):
                deep_sub = match_best_subskill(
                    arch_id,
                    deep_parent["subskills"],
                    max_index=max(8, int(len(deep_parent["subskills"]) * 0.65)),
                )
                d_kw = tokenize_semantic(deep_sub)[:5] or ["root"]
                bricks.append({
                    "brick_role": "deep_root_prerequisite",
                    "expected_grade": str(deep_parent["grade"]),
                    "target_node": deep_parent["node_id"],
                    "target_subject": deep_parent["subject"],
                    "target_grade": str(deep_parent["grade"]),
                    "target_topic": deep_parent["topic_name"],
                    "target_subskill": deep_sub,
                    "concept_label": f"{humanize_subskill(deep_sub)} — {deep_parent['topic_name']} (Expected in Grade {deep_parent['grade']})",
                    "trigger_keywords": d_kw,
                })

        if bricks:
            decomp[arch_id] = bricks

    return decomp


CURATED_ALIAS_MAP = {
    "mathematics:12:calculus": "mathematics:12:differential_calculus",
    "mathematics:12:differential calculus": "mathematics:12:differential_calculus",
    "mathematics:12:trigonometry": "mathematics:12:trigonometry",
    "mathematics:12:patterns, sequences and series": "mathematics:12:sequences_and_series",
    "mathematics:11:quadratic equations": "mathematics:11:equations_and_inequalities",
    "mathematics:11:equations and inequalities": "mathematics:11:equations_and_inequalities",
    "mathematics:11:exponents and surds": "mathematics:11:exponents_and_surds",
    "mathematics:11:analytical geometry": "mathematics:11:analytical_geometry",
    "mathematics:11:trigonometry": "mathematics:11:trigonometry",
    "mathematics:10:algebraic expressions": "mathematics:10:algebraic_expressions",
    "mathematics:10:equations and inequalities": "mathematics:10:equations_and_inequalities",
    "mathematics:10:exponents": "mathematics:10:exponents",
    "mathematics:10:trigonometry": "mathematics:10:trigonometry_1",
    "mathematics:9:algebraic expressions": "mathematics:9:algebraic_expressions_1",
    "mathematics:9:algebraic equations": "mathematics:9:equations_1",
    "mathematics:9:exponents": "mathematics:9:exponents",
    "mathematics:8:algebraic expressions": "mathematics:8:algebraic_expressions_1",
    "mathematics:8:integers": "mathematics:8:integers",
    "mathematics:8:exponents": "mathematics:8:exponents",
    "accounting:11:partnerships": "accounting:11:partnerships_income_statement",
    "accounting:11:bank reconciliation": "accounting:11:bank_reconciliation",
    "accounting:10:sole trader": "accounting:10:financial_accounting_of_a_sole_trader",
    "ems:9:financial literacy": "ems:9:cash_receipts_journal_and_cash_payments_journal_sole_trader",
    "ems:8:financial literacy": "ems:8:general_ledger_and_trial_balance_of_a_service_business",
    "physical sciences:11:newton's laws": "physical_sciences:11:newton_s_laws",
    "physical sciences:11:stoichiometry": "physical_sciences:11:quantitative_aspects_of_chemical_change",
    "physical sciences:10:mechanics": "physical_sciences:10:motion_in_one_dimension",
}


def build_concept_knowledge_graph() -> Dict[str, Any]:
    print("=" * 72)
    print("BUILDING 458-TOPIC CURRICULUM CONCEPT KNOWLEDGE GRAPH v2.0.0")
    print("=" * 72)

    if not REGISTRY_PATH.exists():
        raise FileNotFoundError(f"Registry not found: {REGISTRY_PATH}")

    registry_data: List[Dict[str, Any]] = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    print(f"Loaded {len(registry_data)} topics from caps_term_registry_data.json")

    nodes: Dict[str, Dict[str, Any]] = {}
    for t in registry_data:
        subj = t["subject"]
        subj_k = subject_to_key(subj)
        gr = str(t["grade"])
        name = t["name"]
        gen_key = t.get("generator_key", "")
        term = int(t.get("term", 1))
        node_key = canonical_node_id(subj, gr, name)

        arch = get_topic_archetypes(name, grade=gr, subject=subj)
        subskills = list(arch.get("archetypes", [])) if arch else []
        if not subskills:
            raise RuntimeError(f"Topic {node_key} returned 0 subskills from generator_registry!")

        clusters = build_intra_topic_clusters(node_key, name, subskills)
        strand = classify_topic_strand(subj_k, name)
        families = build_concept_families(subskills)

        nodes[node_key] = {
            "node_id": node_key,
            "subject": subj,
            "subject_key": subj_k,
            "strand": strand,
            "grade": gr,
            "term": term,
            "topic_name": name,
            "generator_key": gen_key,
            "subskill_count": len(subskills),
            "subskills": subskills,
            "clusters": clusters,
            "concept_families": families,
        }

    all_nodes_list = list(nodes.values())
    print(f"Initialized {len(nodes)} nodes ({sum(n['subskill_count'] for n in all_nodes_list)} total archetypes).")

    # 2. Build Discipline-Pure Vertical Prerequisites with 100% Resolved Subskills
    vertical_prerequisites: Dict[str, Dict[str, Any]] = {}
    curated_count = 0

    for cur_key, cur_data in PREREQUISITE_GRAPH.items():
        can_src_key = CURATED_ALIAS_MAP.get(cur_key)
        if not can_src_key or can_src_key not in nodes:
            continue
        src_node = nodes[can_src_key]
        tgt_gr = int(cur_data["target_grade"])
        candidates = resolve_vertical_parent_candidates(src_node, all_nodes_list, target_grade=tgt_gr)
        if not candidates:
            candidates = resolve_vertical_parent_candidates(src_node, all_nodes_list)
        target_node = match_best_lower_topic(src_node, candidates, topic_hint=cur_data.get("target_topic", ""))
        if target_node:
            resolved_sub = match_best_subskill(
                cur_data.get("target_subskill") or src_node["topic_name"],
                target_node["subskills"],
                max_index=max(10, int(len(target_node["subskills"]) * 0.85)),
            )
            vertical_prerequisites[can_src_key] = {
                "source_node": can_src_key,
                "target_node": target_node["node_id"],
                "target_subject": target_node["subject"],
                "target_grade": str(target_node["grade"]),
                "target_topic": target_node["topic_name"],
                "target_subskill": resolved_sub,
                "expected_grade": str(target_node["grade"]),
                "gap_title": cur_data["gap_title"],
                "explanation": cur_data["explanation"],
                "micro_drill_title": cur_data["micro_drill_title"],
                "route": cur_data.get("route", ""),
                "is_curated": True,
            }
            curated_count += 1

    for node_key, src_node in nodes.items():
        if node_key in vertical_prerequisites:
            continue
        gr_int = int(src_node["grade"])
        if gr_int <= 7:
            continue
        candidates = resolve_vertical_parent_candidates(src_node, all_nodes_list)
        target_node = match_best_lower_topic(src_node, candidates)
        if target_node:
            resolved_sub = match_best_subskill(
                src_node["topic_name"],
                target_node["subskills"],
                max_index=max(10, int(len(target_node["subskills"]) * 0.70)),
            )
            vertical_prerequisites[node_key] = {
                "source_node": node_key,
                "target_node": target_node["node_id"],
                "target_subject": target_node["subject"],
                "target_grade": str(target_node["grade"]),
                "target_topic": target_node["topic_name"],
                "target_subskill": resolved_sub,
                "expected_grade": str(target_node["grade"]),
                "gap_title": f"{humanize_subskill(resolved_sub)} — {target_node['topic_name']} (Expected in Grade {target_node['grade']})",
                "explanation": (
                    f"Grade {src_node['grade']} {src_node['topic_name']} builds directly on "
                    f"Grade {target_node['grade']} {target_node['topic_name']} ({humanize_subskill(resolved_sub)})."
                ),
                "micro_drill_title": f"Grade {target_node['grade']} {target_node['topic_name']} Foundation Drill",
                "route": f"grade{target_node['grade']}_{re.sub(r'[^a-z0-9]+', '_', target_node['topic_name'].lower())}_practice",
                "is_curated": False,
            }

    print(f"Constructed {len(vertical_prerequisites)} discipline-pure vertical edges ({curated_count} curated).")

    # 3. Compute Handoff Frontiers & Subskill Grade Provenance on all 458 nodes
    for node_key, node in nodes.items():
        v_edge = vertical_prerequisites.get(node_key)
        parent_gr = int(v_edge["target_grade"]) if v_edge else None
        h_idx, ex_idx, prov = compute_handoff_and_provenance(
            node["subskills"],
            src_grade=int(node["grade"]),
            parent_grade=parent_gr,
        )
        node["handoff_entry_index"] = h_idx
        node["handoff_entry_subskill"] = node["subskills"][h_idx]
        node["exam_synthesis_start_index"] = ex_idx
        node["exam_synthesis_entry_subskill"] = node["subskills"][ex_idx]
        node["subskill_provenance"] = prov

        # Attach optional quantitative math_tool_bridge at topic level when applicable
        mb = find_math_tool_bridge(
            subject_key=node["subject_key"],
            grade=node["grade"],
            topic_name=node["topic_name"],
            nodes=nodes,
        )
        if mb:
            node["math_tool_bridge"] = mb

    # 4. Decompose Exam & Complex Archetypes into Prerequisite Bricks (CDG-3)
    total_bricks = 0
    for node_key, node in nodes.items():
        v_edge = vertical_prerequisites.get(node_key)
        decomp = decompose_node_archetypes(node, v_edge, nodes, all_nodes_list)
        node["archetype_prerequisites"] = decomp
        total_bricks += sum(len(v) for v in decomp.values())

    print(f"Decomposed archetype_prerequisites across all {len(nodes)} nodes ({total_bricks} concrete bricks).")

    # 5. Build Clean Curated Horizontal Bridges (0 random English word-overlap noise)
    horizontal_bridges: Dict[str, List[Dict[str, Any]]] = {}
    for node_key, node in nodes.items():
        bridges: List[Dict[str, Any]] = []
        s_key = node["subject_key"]
        s_strand = node["strand"]
        gr = node["grade"]

        for subj_a, strand_a, subj_b, strand_b, rel in CURATED_HORIZONTAL_SYNERGIES:
            target_subj = None
            target_strand = None
            if s_key == subj_a and s_strand == strand_a:
                target_subj, target_strand = subj_b, strand_b
            elif s_key == subj_b and s_strand == strand_b:
                target_subj, target_strand = subj_a, strand_a
            if not target_subj:
                continue

            siblings = [
                n for n in all_nodes_list
                if n["grade"] == gr and n["subject_key"] == target_subj and n["strand"] == target_strand
            ]
            if siblings:
                best_sib = match_best_lower_topic(node, siblings)
                if best_sib and not any(b["target_node"] == best_sib["node_id"] for b in bridges):
                    bridges.append({
                        "target_node": best_sib["node_id"],
                        "target_subject": best_sib["subject"],
                        "target_grade": best_sib["grade"],
                        "target_topic": best_sib["topic_name"],
                        "relationship": rel,
                    })
            if len(bridges) >= 3:
                break

        if bridges:
            horizontal_bridges[node_key] = bridges

    total_hb = sum(len(v) for v in horizontal_bridges.values())
    print(f"Constructed {total_hb} curated horizontal bridges across {len(horizontal_bridges)} topics.")

    now_iso = datetime.datetime.now(datetime.timezone.utc).isoformat()
    payload = {
        "version": "2.0.0",
        "_meta": {
            "version": "2.0.0",
            "generated_at_utc": now_iso,
            "total_topics": len(nodes),
            "total_archetypes": sum(n["subskill_count"] for n in all_nodes_list),
            "total_vertical_edges": len(vertical_prerequisites),
            "total_archetype_bricks": total_bricks,
            "total_horizontal_bridges": total_hb,
        },
        "generated_at_utc": now_iso,
        "total_topics": len(nodes),
        "total_vertical_edges": len(vertical_prerequisites),
        "total_archetype_bricks": total_bricks,
        "total_horizontal_bridges": total_hb,
        "nodes": nodes,
        "vertical_prerequisites": vertical_prerequisites,
        "horizontal_bridges": horizontal_bridges,
    }

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[PASS] Wrote {OUTPUT_PATH} (v2.0.0: {len(nodes)} nodes, {len(vertical_prerequisites)} vertical edges, {total_bricks} bricks)")
    return payload


if __name__ == "__main__":
    build_concept_knowledge_graph()

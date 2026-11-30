#!/usr/bin/env python3
"""Audit Curriculum Concept Knowledge Graph v2.0 (MV-6, MV-8b, CDG-4)
====================================================================
Audits caps-ai-backend/app/data/curriculum_concept_graph.json asserting:
  1. 100% Registry Parity (all 458 topics present, 0 missing, 0 orphan nodes).
  2. Intra-Topic Cluster Completeness (>= 3 clusters, valid foundation_subskill).
  3. Strict Topic-DAG Acyclicity (0 directed cycles).
  4. Grade Monotonicity (G_target < G_source for 100% of vertical edges).
  5. Horizontal Bridge Consistency & Purity (0 cross-discipline noise).
  6. 100% Subskill Resolution (all vertical & archetype brick target_subskills exist in SUBSKILLS).
  7. Discipline-Pure Vertical Lineages (0 Accounting->Business Studies or Physics->Life Sciences leaks).
  8. Grade-Handoff Frontier & Full Archetype-Level DAG Acyclicity across all 458 topics.

Usage:
  python scripts/audit_concept_knowledge_graph.py --strict
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import sys
from typing import Any, Dict, List, Set, Tuple

ROOT = pathlib.Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT / "caps-ai-backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.data.curated_subject_strands import (
    ALLOWED_VERTICAL_SUBJECT_LINEAGES,
    is_ems_financial_literacy,
    is_ns_life_and_living,
)
from app.services.prerequisite_tree import canonical_node_id

GRAPH_PATH = BACKEND_DIR / "app" / "data" / "curriculum_concept_graph.json"
REGISTRY_PATH = BACKEND_DIR / "app" / "services" / "caps_term_registry_data.json"
REPORTS_DATA_DIR = ROOT / "reports" / "data"
REPORT_PATH = REPORTS_DATA_DIR / "audit_concept_graph.json"


def run_audit(stage: str = "all", strict: bool = False) -> int:
    print("=" * 72)
    print("AUDITING CURRICULUM CONCEPT KNOWLEDGE GRAPH v2.0 (Checks 1-8)")
    print("=" * 72)

    if not GRAPH_PATH.exists():
        print(f"[FAIL] Graph file missing: {GRAPH_PATH}")
        return 1
    if not REGISTRY_PATH.exists():
        print(f"[FAIL] Registry file missing: {REGISTRY_PATH}")
        return 1

    graph = json.loads(GRAPH_PATH.read_text(encoding="utf-8"))
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))

    nodes: Dict[str, Any] = graph.get("nodes", {})
    vertical_prereqs: Dict[str, Any] = graph.get("vertical_prerequisites", {})
    horizontal_bridges: Dict[str, Any] = graph.get("horizontal_bridges", {})

    print(f"Loaded {len(registry)} registry topics, {len(nodes)} graph nodes (v{graph.get('version', '1.0')}).")
    print(f"Loaded {len(vertical_prereqs)} vertical edges, {len(horizontal_bridges)} horizontal bridge hubs.")

    violations: List[str] = []

    # ── CHECK 1: 100% Registry Parity ──
    print("\n--- Check 1: 100% Registry Parity ---")
    registry_keys = set()
    for t in registry:
        k = canonical_node_id(t["subject"], t["grade"], t["name"])
        registry_keys.add(k)
        if k not in nodes:
            violations.append(f"MISSING_TOPIC_NODE: {k}")
    for k in nodes:
        if k not in registry_keys:
            violations.append(f"ORPHAN_GRAPH_NODE: {k}")

    if any("TOPIC_NODE" in v for v in violations):
        print("[FAIL] Check 1 failed.")
    else:
        print(f"[PASS] Check 1: 100% Registry Parity ({len(registry_keys)} topics, 0 missing, 0 orphans).")

    # ── CHECK 2: Intra-Topic Prerequisite Clusters (MV-6) ──
    print("\n--- Check 2: Intra-Topic Prerequisite Clusters (MV-6) ---")
    cluster_violations = []
    total_clusters = 0
    for k, node in nodes.items():
        clusters = node.get("clusters", [])
        if len(clusters) < 3:
            cluster_violations.append(f"INSUFFICIENT_CLUSTERS: {k}")
        subskills_set = set(node.get("subskills", []))
        part = []
        for c in clusters:
            total_clusters += 1
            f_sub = c.get("foundation_subskill")
            if not f_sub or f_sub not in subskills_set:
                cluster_violations.append(f"INVALID_FOUNDATION_SUBSKILL: {k} -> {f_sub}")
            dist = c.get("cognitive_distribution", {})
            if not any(dist.get(cog, 0) > 0 for cog in ("K", "R", "C", "P")):
                cluster_violations.append(f"EMPTY_COGNITIVE_DISTRIBUTION: {k}")
            part.extend(c.get("subskills", []))
        if len(part) != len(node.get("subskills", [])):
            cluster_violations.append(f"SUBSKILL_PARTITION_MISMATCH: {k}")
    if cluster_violations:
        print(f"[FAIL] Check 2 failed ({len(cluster_violations)} violations).")
        violations.extend(cluster_violations)
    else:
        print(f"[PASS] Check 2: {total_clusters} intra-topic clusters verified.")

    # ── CHECK 3: Strict Topic-DAG Acyclicity ──
    print("\n--- Check 3: Strict Topic-DAG Acyclicity ---")
    cycle_violations = []
    visited: Set[str] = set()
    rec_stack: Set[str] = set()

    def dfs_topic(n: str, path: List[str]) -> bool:
        visited.add(n)
        rec_stack.add(n)
        edge = vertical_prereqs.get(n)
        if edge:
            tgt = edge.get("target_node")
            if tgt and tgt in nodes:
                if tgt not in visited:
                    if not dfs_topic(tgt, path + [tgt]):
                        return False
                elif tgt in rec_stack:
                    cycle_violations.append(f"TOPIC_CYCLE: {' -> '.join(path + [tgt])}")
                    return False
        rec_stack.remove(n)
        return True

    for n in nodes:
        if n not in visited:
            dfs_topic(n, [n])

    if cycle_violations:
        print(f"[FAIL] Check 3 failed ({len(cycle_violations)} cycles).")
        violations.extend(cycle_violations)
    else:
        print("[PASS] Check 3: 0 topic-level directed cycles.")

    # ── CHECK 4: Grade Monotonicity ──
    print("\n--- Check 4: Grade Monotonicity (G_target < G_source) ---")
    mono_v = []
    for src_k, edge in vertical_prereqs.items():
        src_node = nodes.get(src_k)
        if not src_node:
            continue
        if int(edge.get("target_grade", 99)) >= int(src_node["grade"]):
            mono_v.append(f"MONOTONICITY_VIOLATION: {src_k} -> {edge.get('target_node')}")
    if mono_v:
        print(f"[FAIL] Check 4 failed ({len(mono_v)} violations).")
        violations.extend(mono_v)
    else:
        print(f"[PASS] Check 4: 100% of {len(vertical_prereqs)} vertical edges satisfy G_target < G_source.")

    # ── CHECK 5: Horizontal Bridge Consistency & Purity ──
    print("\n--- Check 5: Horizontal Bridge Consistency & Purity ---")
    bridge_v = []
    total_bridges = 0
    banned_pairs = [{"physical_sciences", "business_studies"}, {"life_sciences", "accounting"}]
    for src_k, b_list in horizontal_bridges.items():
        src_node = nodes.get(src_k)
        if not src_node:
            continue
        for b in b_list:
            total_bridges += 1
            tgt_k = b.get("target_node", "")
            if tgt_k not in nodes:
                bridge_v.append(f"INVALID_BRIDGE_TARGET: {src_k} -> {tgt_k}")
            elif nodes[tgt_k]["grade"] != src_node["grade"]:
                bridge_v.append(f"BRIDGE_GRADE_MISMATCH: {src_k} -> {tgt_k}")
            else:
                pair = {src_k.split(":")[0], tgt_k.split(":")[0]}
                if pair in banned_pairs:
                    bridge_v.append(f"NOISE_BRIDGE_PAIR: {src_k} <-> {tgt_k}")
    if bridge_v:
        print(f"[FAIL] Check 5 failed ({len(bridge_v)} violations).")
        violations.extend(bridge_v)
    else:
        print(f"[PASS] Check 5: {total_bridges} clean curated horizontal bridges verified.")

    # ── CHECK 6: 100% Subskill Resolution ──
    print("\n--- Check 6: 100% Subskill Resolution (Vertical & Archetype Bricks) ---")
    sub_v = []
    for src_k, edge in vertical_prereqs.items():
        tn = nodes.get(edge.get("target_node", ""))
        ts = edge.get("target_subskill", "")
        if not tn or ts not in tn.get("subskills", []):
            sub_v.append(f"UNRESOLVED_VERTICAL_SUBSKILL: {src_k} -> {edge.get('target_node')} :: {ts}")

    total_bricks = 0
    for nid, n in nodes.items():
        for arch_id, bricks in (n.get("archetype_prerequisites") or {}).items():
            for b in bricks:
                total_bricks += 1
                tn = nodes.get(b.get("target_node", ""))
                ts = b.get("target_subskill", "")
                if not tn or ts not in tn.get("subskills", []):
                    sub_v.append(f"UNRESOLVED_BRICK_SUBSKILL: {nid}::{arch_id} -> {b.get('target_node')}::{ts}")

    if sub_v:
        print(f"[FAIL] Check 6 failed ({len(sub_v)} unresolved subskill pointers).")
        violations.extend(sub_v)
    else:
        print(f"[PASS] Check 6: 100% subskill resolution verified across {len(vertical_prereqs)} vertical edges & {total_bricks} bricks.")

    # ── CHECK 7: Discipline-Pure Vertical Lineages ──
    print("\n--- Check 7: Discipline-Pure Vertical Lineages ---")
    disc_v = []
    for src_k, edge in vertical_prereqs.items():
        s_node = nodes.get(src_k, {})
        t_node = nodes.get(edge.get("target_node", ""), {})
        s_subj = s_node.get("subject_key") or src_k.split(":")[0]
        t_subj = t_node.get("subject_key") or edge.get("target_node", "").split(":")[0]
        allowed = ALLOWED_VERTICAL_SUBJECT_LINEAGES.get(s_subj, set())
        if t_subj not in allowed:
            disc_v.append(f"CROSS_SUBJECT_LEAK: {src_k} -> {edge.get('target_node')}")
        elif s_subj == "accounting" and t_subj == "ems" and not is_ems_financial_literacy(t_node.get("topic_name", "")):
            disc_v.append(f"ACCOUNTING_TO_NON_FIN_EMS: {src_k} -> {edge.get('target_node')}")
        elif s_subj == "physical_sciences" and t_subj == "natural_sciences" and is_ns_life_and_living(t_node.get("topic_name", "")):
            disc_v.append(f"PHYSICS_TO_LIFE_NS: {src_k} -> {edge.get('target_node')}")
        elif s_subj == "life_sciences" and t_subj == "natural_sciences" and not is_ns_life_and_living(t_node.get("topic_name", "")):
            disc_v.append(f"LIFE_TO_NON_LIFE_NS: {src_k} -> {edge.get('target_node')}")
    if disc_v:
        print(f"[FAIL] Check 7 failed ({len(disc_v)} lineage contaminations).")
        violations.extend(disc_v)
    else:
        print("[PASS] Check 7: 0 cross-discipline vertical contaminations.")

    # ── CHECK 8: Grade-Handoff Frontier & Full Archetype-Level DAG Acyclicity ──
    print("\n--- Check 8: Grade-Handoff Frontier & Full Archetype-DAG Acyclicity ---")
    front_v = []
    arch_adj: Dict[Tuple[str, str], List[Tuple[str, str]]] = {}

    for nid, n in nodes.items():
        subs = n.get("subskills", [])
        prov = n.get("subskill_provenance", [])
        h_idx = n.get("handoff_entry_index")
        h_sub = n.get("handoff_entry_subskill")
        ex_idx = n.get("exam_synthesis_start_index")
        src_gr = int(n.get("grade", 7))
        ap = n.get("archetype_prerequisites") or {}

        if h_idx is None or ex_idx is None or not h_sub:
            front_v.append(f"MISSING_FRONTIER: {nid}")
            continue
        if not (0 <= h_idx < ex_idx < len(subs)) or subs[h_idx] != h_sub or len(prov) != len(subs):
            front_v.append(f"INVALID_FRONTIER_BOUNDS: {nid}")
            continue

        for exam_sub in subs[ex_idx:]:
            bricks = ap.get(exam_sub, [])
            if not bricks or (src_gr >= 8 and len(bricks) < 2):
                front_v.append(f"MISSING_EXAM_DECOMPOSITION: {nid}::{exam_sub}")
                break

        for arch_id, bricks in ap.items():
            u = (nid, arch_id)
            arch_adj.setdefault(u, [])
            for b in bricks:
                eg = int(b.get("expected_grade", 99))
                if not (7 <= eg <= src_gr):
                    front_v.append(f"INVALID_EXPECTED_GRADE: {nid}::{arch_id} -> Gr{eg}")
                v = (b.get("target_node", ""), b.get("target_subskill", ""))
                if u == v:
                    front_v.append(f"ARCHETYPE_SELF_LOOP: {nid}::{arch_id}")
                arch_adj[u].append(v)

    # Full DFS cycle detection over the 23,533-archetype brick graph
    a_state: Dict[Tuple[str, str], int] = {}  # 0=unvisited, 1=visiting, 2=done
    for start_u in list(arch_adj.keys()):
        if a_state.get(start_u, 0) != 0:
            continue
        stack: List[Tuple[Tuple[str, str], int]] = [(start_u, 0)]
        a_state[start_u] = 1
        while stack:
            curr, idx_nb = stack[-1]
            nbs = arch_adj.get(curr, [])
            if idx_nb < len(nbs):
                stack[-1] = (curr, idx_nb + 1)
                nxt = nbs[idx_nb]
                st = a_state.get(nxt, 0)
                if st == 1:
                    front_v.append(f"ARCHETYPE_DAG_CYCLE: {curr} -> {nxt}")
                    break
                elif st == 0 and nxt in arch_adj:
                    a_state[nxt] = 1
                    stack.append((nxt, 0))
            else:
                a_state[curr] = 2
                stack.pop()

    if front_v:
        print(f"[FAIL] Check 8 failed ({len(front_v)} frontier/archetype-DAG violations).")
        violations.extend(front_v)
    else:
        print(f"[PASS] Check 8: All {len(nodes)} handoff frontiers valid & 0 cycles across {len(arch_adj)} decomposed archetypes.")

    report = {
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "version": graph.get("version", "2.0.0"),
        "stage": stage,
        "strict": strict,
        "total_nodes": len(nodes),
        "total_vertical_prerequisites": len(vertical_prereqs),
        "total_archetype_bricks": total_bricks,
        "total_horizontal_bridges": total_bridges,
        "total_clusters": total_clusters,
        "violations_count": len(violations),
        "violations": violations[:50],
        "status": "PASS" if len(violations) == 0 else "FAIL",
    }

    REPORTS_DATA_DIR.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nAudit Report written to: {REPORT_PATH}")

    if violations:
        print(f"[FAIL] Total Violations: {len(violations)}")
        for v in violations[:10]:
            print(f"  - {v}")
        return 1

    print("=" * 72)
    print("[PASS] ALL 8 CONCEPT KNOWLEDGE GRAPH v2.0 AUDIT GATES PASSED (Exit Code 0)")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Audit Concept Knowledge Graph v2.0")
    parser.add_argument("--stage", choices=["all", "tiers"], default="all")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()
    sys.exit(run_audit(stage=args.stage, strict=args.strict))

"""
Rule 31 Verification Items for Curriculum Concept-DAG v2.0, Grade-Handoff Entry Frontier
& Closed-Loop Archetype Regression Plan (--plan concept_dag_handoff: CDG-0 .. CDG-16).
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "caps-ai-backend"))

EXPECTED_AUDIT_SHA256 = "9597c0a254b51399b0b6d3246e4cdc090912e45e0ace04b6d4bfabb06e3dd128"
EXPECTED_LEAK_SHA256 = "ab4ccd3fd393da8c377a2a52286b789f806813d6486c3ee4e36f029265aeff14"
EXPECTED_UNIV_AUDIT_SHA256 = "5e203a10b97138325b7f20e51f51e4d707a8d33916e8d4f5b61c8a25f77ee373"


def _check_referees() -> tuple[bool, str]:
    pairs = [
        ("scripts/run_mathlit_comprehensive_diagram_audit.py", EXPECTED_AUDIT_SHA256),
        ("scripts/audit_diagram_description_leak.py", EXPECTED_LEAK_SHA256),
        ("scripts/run_universal_comprehensive_diagram_audit.py", EXPECTED_UNIV_AUDIT_SHA256),
    ]
    for rel, expected in pairs:
        p = ROOT / rel
        if not p.exists():
            return False, f"Missing referee {rel}"
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        if digest != expected:
            return False, f"Referee tampered: {rel} ({digest[:12]} != {expected[:12]})"
    return True, "3 locked referees SHA-256 intact"


def check_cdg0():
    cmd = "python scripts/verify_plan.py --plan concept_dag_handoff --list"
    ok, msg = _check_referees()
    if not ok:
        return "FAIL", cmd, msg
    if len(CDG_ITEMS) != 17:
        return "FAIL", cmd, f"Expected 17 CDG items, found {len(CDG_ITEMS)}"
    p = subprocess.run(
        [sys.executable, "scripts/verify_plan.py", "--plan", "concept_dag_handoff", "--list"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8",
    )
    if p.returncode == 0 and "CDG-0" in p.stdout and "CDG-16" in p.stdout:
        return "PASS", cmd, f"All 17 items (CDG-0..CDG-16) registered; {msg}"
    return "FAIL", cmd, p.stderr.strip() or p.stdout.strip()


def check_cdg1():
    cmd = "verify curated_subject_strands.py & 0 cross-discipline vertical contaminations"
    p = ROOT / "caps-ai-backend" / "app" / "data" / "curated_subject_strands.py"
    if not p.exists():
        return "NOT DONE: Pending Batch 1 (curated_subject_strands.py)", cmd, "File missing"

    from app.data.curated_subject_strands import (
        ALLOWED_VERTICAL_SUBJECT_LINEAGES,
        QUANTITATIVE_MATH_TOOL_BRIDGES,
        resolve_vertical_parent_candidates,
    )
    if "accounting" not in ALLOWED_VERTICAL_SUBJECT_LINEAGES:
        return "FAIL", cmd, "Missing accounting vertical lineage"
    if "business_studies" in ALLOWED_VERTICAL_SUBJECT_LINEAGES["accounting"]:
        return "FAIL", cmd, "Accounting vertical lineage contaminated by business_studies"
    if "life_sciences" in ALLOWED_VERTICAL_SUBJECT_LINEAGES["physical_sciences"]:
        return "FAIL", cmd, "Physical Sciences vertical lineage contaminated by life_sciences"
    if len(QUANTITATIVE_MATH_TOOL_BRIDGES) < 8:
        return "FAIL", cmd, f"Expected >= 8 quantitative math tool bridges, got {len(QUANTITATIVE_MATH_TOOL_BRIDGES)}"

    graph_p = ROOT / "caps-ai-backend" / "app" / "data" / "curriculum_concept_graph.json"
    if not graph_p.exists():
        return "FAIL", cmd, "curriculum_concept_graph.json missing"
    graph = json.loads(graph_p.read_text(encoding="utf-8"))
    nodes = graph.get("nodes", {})
    vert_raw = graph.get("vertical_prerequisites", {})
    vert_edges = list(vert_raw.values()) if isinstance(vert_raw, dict) else list(vert_raw)
    contaminated = []
    for e in vert_edges:
        src = nodes.get(e["source_node"], {})
        tgt = nodes.get(e["target_node"], {})
        s_subj = src.get("subject_key") or e["source_node"].split(":")[0]
        t_subj = tgt.get("subject_key") or e["target_node"].split(":")[0]
        allowed = ALLOWED_VERTICAL_SUBJECT_LINEAGES.get(s_subj, set())
        if t_subj not in allowed:
            contaminated.append((e["source_node"], e["target_node"]))
        if s_subj == "accounting" and t_subj == "ems":
            # Accounting may only descend to EMS Financial Literacy topics, never Economy/Entrepreneurship
            t_topic = (tgt.get("topic_name") or tgt.get("topic") or "").lower()
            fin_kw = ("accounting", "journal", "ledger", "trial balance", "source document", "cash", "credit", "financial", "net worth", "savings", "budget", "income", "transaction")
            if not any(k in t_topic for k in fin_kw):
                contaminated.append((e["source_node"], e["target_node"]))
    if contaminated:
        return "FAIL", cmd, f"{len(contaminated)} cross-discipline vertical contaminations: {contaminated[:3]}"
    return "PASS", cmd, f"0 cross-discipline vertical contaminations across {len(vert_edges)} vertical edges; {len(QUANTITATIVE_MATH_TOOL_BRIDGES)} Maths tool bridges defined"


def check_cdg2():
    cmd = "verify curriculum_concept_graph.json v2.0.0 handoff_entry_index & subskill_provenance across 458 topics"
    graph_p = ROOT / "caps-ai-backend" / "app" / "data" / "curriculum_concept_graph.json"
    if not graph_p.exists():
        return "FAIL", cmd, "curriculum_concept_graph.json missing"
    graph = json.loads(graph_p.read_text(encoding="utf-8"))
    ver = str(graph.get("version") or graph.get("_meta", {}).get("version") or "")
    if not ver.startswith("2."):
        return "NOT DONE: Graph still at version " + ver, cmd, "Upgrade to v2.0.0 pending"

    nodes = graph.get("nodes", {})
    if len(nodes) < 458:
        return "FAIL", cmd, f"Expected >= 458 nodes, found {len(nodes)}"

    bad = []
    non_zero_handoffs = 0
    for nid, n in nodes.items():
        subs = n.get("subskills", [])
        prov = n.get("subskill_provenance", [])
        h_idx = n.get("handoff_entry_index")
        h_sub = n.get("handoff_entry_subskill")
        ex_idx = n.get("exam_synthesis_start_index")
        grade = int(n.get("grade", 7))
        if h_idx is None or ex_idx is None or not h_sub:
            bad.append((nid, "missing handoff/exam index"))
            continue
        if not (0 <= h_idx < ex_idx < len(subs)):
            bad.append((nid, f"invalid bounds h={h_idx}, ex={ex_idx}, len={len(subs)}"))
            continue
        if subs[h_idx] != h_sub:
            bad.append((nid, f"handoff_entry_subskill {h_sub} != subs[{h_idx}]"))
            continue
        if len(prov) != len(subs):
            bad.append((nid, f"subskill_provenance len {len(prov)} != {len(subs)}"))
            continue
        if grade >= 8 and h_idx > 0:
            non_zero_handoffs += 1
        for item in prov:
            eg = int(item.get("expected_grade", 99))
            if not (7 <= eg <= grade):
                bad.append((nid, f"invalid expected_grade={eg} for grade {grade}"))
                break
    if bad:
        return "FAIL", cmd, f"{len(bad)} invalid node handoff definitions: {bad[:3]}"
    if non_zero_handoffs < 350:
        return "FAIL", cmd, f"Too few Grade 8-12 topics have prior_grade_bridge handoff_entry_index > 0 ({non_zero_handoffs})"
    return "PASS", cmd, f"v{ver}: all {len(nodes)} topics have valid handoff_entry_index ({non_zero_handoffs} Gr8-12 bridges), exam_synthesis_start_index, and subskill_provenance"


def check_cdg3():
    cmd = "verify archetype_prerequisites decomposition & 100% resolved target_subskills"
    graph_p = ROOT / "caps-ai-backend" / "app" / "data" / "curriculum_concept_graph.json"
    graph = json.loads(graph_p.read_text(encoding="utf-8"))
    nodes = graph.get("nodes", {})

    vert_raw = graph.get("vertical_prerequisites", {})
    vert_edges = list(vert_raw.values()) if isinstance(vert_raw, dict) else list(vert_raw)

    unresolved_vert = []
    for e in vert_edges:
        tnode = nodes.get(e["target_node"])
        tsub = e.get("target_subskill")
        if not tnode or tsub not in tnode.get("subskills", []):
            unresolved_vert.append((e["source_node"], e["target_node"], tsub))
    if unresolved_vert:
        return "FAIL", cmd, f"{len(unresolved_vert)} unresolved vertical target_subskills: {unresolved_vert[:3]}"

    missing_decomp = []
    unresolved_bricks = []
    total_exam_archetypes = 0
    total_bricks = 0

    for nid, n in nodes.items():
        ap = n.get("archetype_prerequisites")
        if not isinstance(ap, dict) or not ap:
            missing_decomp.append((nid, "no archetype_prerequisites"))
            continue
        ex_idx = int(n.get("exam_synthesis_start_index", 35))
        subs = n.get("subskills", [])
        src_grade = int(n.get("grade", 7))
        for s in subs[ex_idx:]:
            total_exam_archetypes += 1
            bricks = ap.get(s)
            if not bricks or len(bricks) < 1:
                missing_decomp.append((nid, f"missing bricks for exam archetype {s}"))
                break
            if src_grade >= 8 and len(bricks) < 2:
                missing_decomp.append((nid, f"expected >=2 bricks (same-grade + prior-grade) for Gr{src_grade} {s}"))
                break
        for arch_id, bricks in ap.items():
            for b in bricks:
                total_bricks += 1
                tn = nodes.get(b.get("target_node", ""))
                ts = b.get("target_subskill", "")
                eg = int(b.get("expected_grade", 99))
                if not tn or ts not in tn.get("subskills", []):
                    unresolved_bricks.append((nid, arch_id, b.get("target_node"), ts))
                if eg > src_grade or eg < 7:
                    unresolved_bricks.append((nid, arch_id, f"bad expected_grade={eg}", src_grade))
                if b.get("target_node") == nid and ts == arch_id:
                    unresolved_bricks.append((nid, arch_id, "self-loop", ts))

    # Also verify horizontal bridges have 0 absurd cross-subject noise
    bad_bridges = []
    hb_raw = graph.get("horizontal_bridges", {})
    hb_pairs = []
    if isinstance(hb_raw, dict):
        for src_k, blist in hb_raw.items():
            for b in blist:
                hb_pairs.append((src_k, b.get("target_node", "")))
    else:
        for b in hb_raw:
            hb_pairs.append((b.get("node_a", ""), b.get("node_b", "")))
    for a, b in hb_pairs:
        pair = {a.split(":")[0], b.split(":")[0]}
        if pair == {"physical_sciences", "business_studies"} or pair == {"life_sciences", "accounting"}:
            bad_bridges.append((a, b))

    if missing_decomp:
        return "NOT DONE" if len(missing_decomp) == len(nodes) else "FAIL", cmd, f"{len(missing_decomp)} nodes missing archetype_prerequisites: {missing_decomp[:3]}"
    if unresolved_bricks:
        return "FAIL", cmd, f"{len(unresolved_bricks)} invalid prerequisite bricks: {unresolved_bricks[:3]}"
    if bad_bridges:
        return "FAIL", cmd, f"Noise horizontal bridges remain: {bad_bridges[:3]}"

    return "PASS", cmd, f"100% resolved subskills across {len(vert_edges)} vertical edges & {total_bricks} archetype bricks covering {total_exam_archetypes} exam archetypes; 0 noise bridges"


def check_cdg4():
    cmd = "python scripts/audit_concept_knowledge_graph.py --strict"
    p = subprocess.run(
        [sys.executable, "scripts/audit_concept_knowledge_graph.py", "--strict"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8",
    )
    if p.returncode != 0:
        return "FAIL", cmd, (p.stderr.strip() or p.stdout.strip())[-200:]
    for req in ("Check 6", "Check 7", "Check 8", "PASS"):
        if req not in p.stdout:
            return "FAIL", cmd, f"Missing '{req}' in strict audit output"
    return "PASS", cmd, p.stdout.strip().splitlines()[-1]


def check_cdg5():
    cmd = "verify get_topic_handoff_frontier in prerequisite_tree.py"
    from app.services import prerequisite_tree as pt
    if not hasattr(pt, "get_topic_handoff_frontier"):
        return "NOT DONE: Pending Batch 2 (get_topic_handoff_frontier)", cmd, "Function missing"

    f_hi = pt.get_topic_handoff_frontier("Mathematics", "11", "Equations and inequalities", diagnostic_pct=75)
    f_lo = pt.get_topic_handoff_frontier("Mathematics", "11", "Equations and inequalities", diagnostic_pct=35)
    if not f_hi or not f_lo:
        return "FAIL", cmd, "Empty frontier response"
    if f_hi.get("recommended_start_index", 0) <= 0:
        return "FAIL", cmd, f"High diagnostic (>=60%) did not start at Grade 11 handoff frontier: {f_hi}"
    if f_hi.get("recommended_stage") != "practice":
        return "FAIL", cmd, f"Expected recommended_stage='practice' for 75% diagnostic, got {f_hi.get('recommended_stage')}"
    if f_lo.get("recommended_start_index") != 0 or f_lo.get("recommended_stage") != "scaffold":
        return "FAIL", cmd, f"Low diagnostic (<60%) did not start at 01 scaffold bridge: {f_lo}"
    return "PASS", cmd, f"Gr11 Equations frontier: >=60% -> idx {f_hi['recommended_start_index']} ({f_hi['recommended_start_subskill']}); <60% -> idx 0 ({f_lo['recommended_start_subskill']})"


def check_cdg6():
    cmd = "verify misconception-aware resolve_archetype_regression in prerequisite_tree.py"
    from app.services import prerequisite_tree as pt
    if not hasattr(pt, "resolve_archetype_regression"):
        return "NOT DONE: Pending Batch 2 (resolve_archetype_regression)", cmd, "Function missing"

    # Strike 1 vs Strike 2 on Grade 11 Equations & Inequalities Archetype 49 (speed-distance-time)
    r1 = pt.resolve_archetype_regression(
        "Mathematics", "11", "Equations and inequalities",
        failing_subskill="49_word_problem_speed_distance_time",
        consecutive_errors=1,
        misconception_tags=["rational_lcd_error"],
    )
    r2 = pt.resolve_archetype_regression(
        "Mathematics", "11", "Equations and inequalities",
        failing_subskill="49_word_problem_speed_distance_time",
        consecutive_errors=2,
        misconception_tags=["rational_lcd_error"],
    )
    # Different archetype in same topic (e.g. quadratic inequality 35)
    r_ineq = pt.resolve_archetype_regression(
        "Mathematics", "11", "Equations and inequalities",
        failing_subskill="35_quadratic_inequality_negative_leading_coef",
        consecutive_errors=2,
        misconception_tags=["inequality_sign_flip"],
    )
    # Science quantitative archetype with math_tool_bridge
    r_phys = pt.resolve_archetype_regression(
        "Physical Sciences", "11", "Vectors in two dimensions",
        failing_subskill="",
        consecutive_errors=2,
        misconception_tags=["trig_component_swap"],
    )
    if not r1 or not r2 or not r_ineq or not r_phys:
        return "FAIL", cmd, f"Missing regression result: r1={bool(r1)} r2={bool(r2)} r_ineq={bool(r_ineq)} r_phys={bool(r_phys)}"
    if int(r1.get("expected_grade", 0)) != 11 and r1.get("brick_role") != "same_grade_component":
        return "FAIL", cmd, f"Strike 1 should target same-grade component first: {r1}"
    if int(r2.get("expected_grade", 99)) >= 11:
        return "FAIL", cmd, f"Strike 2 should step down to prior grade (<11): {r2}"
    if (r2.get("target_subskill") == r_ineq.get("target_subskill")) and (r2.get("concept_label") == r_ineq.get("concept_label")):
        return "FAIL", cmd, f"Different exam archetypes (49 vs 35) resolved to identical prerequisite brick: {r2.get('target_subskill')}"
    if r_phys.get("subject_key") not in ("physical_sciences", "natural_sciences"):
        return "FAIL", cmd, f"Primary Physics regression left science discipline: {r_phys}"
    if not r_phys.get("math_tool_bridge"):
        return "FAIL", cmd, f"Physics vector regression missing optional math_tool_bridge: {r_phys}"
    return "PASS", cmd, f"Strike 1 -> Gr{r1['expected_grade']} ({r1['target_subskill']}); Strike 2 -> Gr{r2['expected_grade']} ({r2['target_subskill']}); Physics math_tool_bridge present"


def check_cdg7():
    cmd = "verify adaptive_progression.py emits decomposed brick metadata"
    from app.services import adaptive_progression as ap
    if not hasattr(ap, "decide_next_step"):
        return "NOT DONE: Pending Batch 2 (decide_next_step in adaptive_progression.py)", cmd, "Function missing"

    dec = ap.decide_next_step(
        subject="Mathematics",
        topic="Equations and inequalities",
        subskill="49_word_problem_speed_distance_time",
        current_stage="practice",
        grade="11",
        score=0.0,
        max_score=5.0,
        consecutive_errors=2,
        misconception_tags=["rational_lcd_error"],
    )
    prereq = dec.get("prerequisite") or {}
    if dec.get("action") not in ("regress_to_prerequisite", "regress_prerequisite"):
        return "FAIL", cmd, f"Expected action='regress_to_prerequisite', got {dec}"
    for req_k in ("expected_grade", "concept_label", "target_subskill", "brick_role"):
        if not prereq.get(req_k):
            return "FAIL", cmd, f"Missing '{req_k}' in progression prerequisite payload: {prereq}"
    return "PASS", cmd, f"decide_next_step returned brick '{prereq['concept_label']}' (Expected Grade {prereq['expected_grade']}, subskill {prereq['target_subskill']})"


def check_cdg8():
    cmd = "verify GET /api/curriculum/topic-frontier & POST /api/mark progression_decision"
    from app import create_app
    app = create_app()
    client = app.test_client()

    r_front = client.get(
        "/api/curriculum/topic-frontier?subject=Mathematics&grade=11&topic=Equations%20and%20inequalities&diagnostic_pct=75"
    )
    if r_front.status_code != 200:
        return "NOT DONE" if r_front.status_code == 404 else "FAIL", cmd, f"GET /api/curriculum/topic-frontier returned {r_front.status_code}"
    front_json = r_front.get_json() or {}
    if "handoff_entry_index" not in front_json or "handoff_entry_subskill" not in front_json:
        return "FAIL", cmd, f"Incomplete topic-frontier payload: {front_json}"

    # Verify /api/mark passes misconception_tags & returns enriched progression_decision
    r_mark = client.post(
        "/api/mark",
        json={
            "subject": "Mathematics",
            "grade": "11",
            "topic": "Equations and inequalities",
            "subskill": "49_word_problem_speed_distance_time",
            "stage": "practice",
            "consecutive_errors": 2,
            "questions": [
                {
                    "id": "q1",
                    "marks": 5,
                    "question_type": "typed",
                    "correct_answer": "60",
                    "subskill": "49_word_problem_speed_distance_time",
                    "misconception_tags": ["rational_lcd_error"],
                }
            ],
            "answers": {"q1": "999"},
        },
    )
    if r_mark.status_code != 200:
        return "FAIL", cmd, f"POST /api/mark returned {r_mark.status_code}"
    m_json = r_mark.get_json() or {}
    pd = m_json.get("progression_decision") or {}
    prereq = pd.get("prerequisite") or {}
    if not prereq.get("expected_grade") or not prereq.get("concept_label") or not pd.get("return_frame"):
        return "FAIL", cmd, f"Missing expected_grade/concept_label/return_frame in /api/mark: {pd}"
    return "PASS", cmd, f"/api/curriculum/topic-frontier (handoff idx={front_json['handoff_entry_index']}) & /api/mark return_frame + Expected Grade {prereq['expected_grade']} verified"


def check_cdg9():
    cmd = "python scripts/audit_progressive_complexity_ramp.py --strict"
    script_p = ROOT / "scripts" / "audit_progressive_complexity_ramp.py"
    if not script_p.exists():
        return "NOT DONE: Pending Batch 3 (audit_progressive_complexity_ramp.py)", cmd, "Script missing"
    p = subprocess.run(
        [sys.executable, "scripts/audit_progressive_complexity_ramp.py", "--strict"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8",
    )
    if p.returncode != 0:
        return "FAIL", cmd, (p.stderr.strip() or p.stdout.strip())[-220:]
    return "PASS", cmd, p.stdout.strip().splitlines()[-1]


def check_cdg10():
    cmd = "verify progressive complexity report covers all 458 topics & 9 subjects with 0 inversions"
    rep_p = ROOT / "reports" / "data" / "progressive_complexity_ramp_report.json"
    if not rep_p.exists():
        return "NOT DONE: Pending Batch 3 report generation", cmd, "progressive_complexity_ramp_report.json missing"
    data = json.loads(rep_p.read_text(encoding="utf-8"))
    topics_checked = int(data.get("topics_checked", 0))
    subjects_checked = int(data.get("subjects_checked", 0))
    violations = data.get("violations", [])
    if topics_checked < 458 or subjects_checked < 9:
        return "FAIL", cmd, f"Incomplete sweep: {topics_checked} topics, {subjects_checked} subjects"
    if violations:
        return "FAIL", cmd, f"{len(violations)} complexity ramp violations remain: {violations[:2]}"
    return "PASS", cmd, f"All {topics_checked} topics across {subjects_checked} subjects ({data.get('archetypes_checked')} archetypes) verified monotonic with 0 complexity inversions"


def check_cdg11():
    cmd = "node -e 'verify studentStore.getNextSubskillIndex respects handoff_entry_index & exam_synthesis_start_index'"
    js = r"""
    const fs = require('fs');
    const code = fs.readFileSync('src/services/studentStore.js', 'utf8');
    if (!code.includes('handoff_entry_index') || !code.includes('exam_synthesis_start_index')) {
      console.error('Missing handoff_entry_index support in studentStore.js');
      process.exit(1);
    }
    console.log('studentStore frontier cursor verified');
    """
    p = subprocess.run(["node", "-e", js], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        return "NOT DONE" if "Missing" in p.stderr else "FAIL", cmd, p.stderr.strip() or p.stdout.strip()

    # Functional ESM check using node --input-type=module with mocked window/localStorage
    esm = r"""
    const storeMap = new Map();
    globalThis.localStorage = {
      getItem: (k) => storeMap.has(k) ? storeMap.get(k) : null,
      setItem: (k, v) => storeMap.set(k, String(v)),
      removeItem: (k) => storeMap.delete(k),
      clear: () => storeMap.clear(),
      key: (i) => Array.from(storeMap.keys())[i] || null,
      get length() { return storeMap.size; }
    };
    globalThis.sessionStorage = globalThis.localStorage;
    globalThis.window = { dispatchEvent: () => {}, addEventListener: () => {} };
    const { studentStore } = await import('./src/services/studentStore.js');
    const frontier = { handoff_entry_index: 11, exam_synthesis_start_index: 36 };
    const pIdx0 = studentStore.getNextSubskillIndex('mathematics', 'Equations and inequalities', 'practice', 50, false, frontier);
    const pIdx1 = studentStore.getNextSubskillIndex('mathematics', 'Equations and inequalities', 'practice', 50, true, frontier);
    const sIdx0 = studentStore.getNextSubskillIndex('mathematics', 'Equations and inequalities', 'scaffold', 50, false, frontier);
    const eIdx0 = studentStore.getNextSubskillIndex('mathematics', 'Equations and inequalities', 'assessment', 50, false, frontier);
    if (pIdx0 !== 11 || pIdx1 !== 12 || sIdx0 !== 0 || eIdx0 !== 36) {
      console.error('Unexpected indices:', { pIdx0, pIdx1, sIdx0, eIdx0 });
      process.exit(1);
    }
    console.log(`Cursor verified: scaffold=${sIdx0}, practice=${pIdx0}->${pIdx1}, exam=${eIdx0}`);
    """
    p2 = subprocess.run(["node", "--input-type=module", "-e", esm], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if p2.returncode != 0:
        return "FAIL", cmd, p2.stderr.strip() or p2.stdout.strip()
    return "PASS", cmd, p2.stdout.strip()


def check_cdg12():
    cmd = "node --input-type=module -e 'verify studentStore regressionStack push/2-win climb-up/pop'"
    esm = r"""
    const storeMap = new Map();
    globalThis.localStorage = {
      getItem: (k) => storeMap.has(k) ? storeMap.get(k) : null,
      setItem: (k, v) => storeMap.set(k, String(v)),
      removeItem: (k) => storeMap.delete(k),
      clear: () => storeMap.clear(),
      key: (i) => Array.from(storeMap.keys())[i] || null,
      get length() { return storeMap.size; }
    };
    globalThis.sessionStorage = globalThis.localStorage;
    globalThis.window = { dispatchEvent: () => {}, addEventListener: () => {} };
    const { studentStore } = await import('./src/services/studentStore.js');
    if (typeof studentStore.pushRegressionFrame !== 'function' || typeof studentStore.recordRepairProgress !== 'function') {
      console.error('Missing regressionStack methods');
      process.exit(2);
    }
    studentStore.pushRegressionFrame('mathematics', {
      returnSubject: 'mathematics',
      returnGrade: '11',
      returnTopic: 'Equations and inequalities',
      returnSubskill: '49_word_problem_speed_distance_time',
      returnStage: 'practice',
      repairSubject: 'mathematics',
      repairGrade: '10',
      repairTopic: 'Equations and inequalities',
      repairSubskill: '06_fractional_equations_variable_denominator',
      expectedGrade: '10',
      conceptLabel: 'Fractional equations with LCD',
    });
    const st1 = studentStore.getRegressionStack('mathematics');
    if (st1.length !== 1) { console.error('Stack len != 1'); process.exit(1); }
    const w1 = studentStore.recordRepairProgress('mathematics', 80);
    if (w1.readyToClimbUp || w1.consecutiveWins !== 1) { console.error('Bad w1', w1); process.exit(1); }
    // Miss resets streak
    const miss = studentStore.recordRepairProgress('mathematics', 40);
    if (miss.consecutiveWins !== 0) { console.error('Miss did not reset streak', miss); process.exit(1); }
    // Two consecutive >=75% wins pop frame
    studentStore.recordRepairProgress('mathematics', 85);
    const w2 = studentStore.recordRepairProgress('mathematics', 90);
    if (!w2.readyToClimbUp || !w2.poppedFrame || w2.poppedFrame.returnGrade !== '11') {
      console.error('2nd win did not pop frame', w2);
      process.exit(1);
    }
    if (studentStore.getRegressionStack('mathematics').length !== 0) {
      console.error('Stack not empty after pop');
      process.exit(1);
    }
    console.log('regressionStack push, reset-on-miss, and 2-win >=75% auto-pop verified');
    """
    p = subprocess.run(["node", "--input-type=module", "-e", esm], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if p.returncode == 2:
        return "NOT DONE: Pending Batch 4 (regressionStack in studentStore.js)", cmd, p.stderr.strip()
    if p.returncode != 0:
        return "FAIL", cmd, p.stderr.strip() or p.stdout.strip()
    return "PASS", cmd, p.stdout.strip()


def check_cdg13():
    cmd = "verify LearnerAppContainer.jsx topic-frontier wiring, regressionStack push & 2-win climb-up"
    lac = (ROOT / "src" / "components" / "student" / "LearnerAppContainer.jsx").read_text(encoding="utf-8")
    required_tokens = [
        "/api/curriculum/topic-frontier",
        "pushRegressionFrame",
        "recordRepairProgress",
        "popRegressionFrame",
    ]
    missing = [t for t in required_tokens if t not in lac]
    if missing:
        return "NOT DONE: Missing tokens in LearnerAppContainer.jsx: " + ", ".join(missing), cmd, str(missing)
    line_count = len(lac.splitlines())
    if line_count >= 2000:
        return "FAIL", cmd, f"LearnerAppContainer.jsx exceeds Rule 4 2000-line limit ({line_count} lines)"
    return "PASS", cmd, f"LearnerAppContainer.jsx ({line_count} lines < 2000) wired to topic-frontier & regressionStack climb-up"


def check_cdg14():
    cmd = "verify UniversalWorkspace.jsx Expected Grade badge, Maths bridge chip & climb-back trail (0 UI trademarks)"
    uw = (ROOT / "src" / "components" / "workspace" / "UniversalWorkspace.jsx").read_text(encoding="utf-8")
    # Also check any extracted helper component if modularized
    extra = ""
    rb_p = ROOT / "src" / "components" / "workspace" / "RegressionClimbBanner.jsx"
    if rb_p.exists():
        extra = rb_p.read_text(encoding="utf-8")
    combined = uw + "\n" + extra

    req_testids = [
        "badge-expected-grade",
        "btn-start-math-bridge-drill",
        "banner-regression-climb-trail",
        "btn-pop-regression-return",
    ]
    missing = [t for t in req_testids if t not in combined]
    if missing:
        return "NOT DONE: Missing UI testIds: " + ", ".join(missing), cmd, str(missing)

    if len(uw.splitlines()) >= 2000:
        return "FAIL", cmd, f"UniversalWorkspace.jsx exceeds Rule 4 2000-line limit ({len(uw.splitlines())} lines)"

    # Rule 2b: Check new component for banned UI trademarks
    if rb_p.exists():
        banned = re.findall(r"\b(CAPS|IEB|SACAI|DBE|NSC)\b", extra)
        if banned:
            return "FAIL", cmd, f"Rule 2b trademark violation in RegressionClimbBanner.jsx: {banned}"

    return "PASS", cmd, f"All 4 Concept-DAG UI testIds present; UniversalWorkspace.jsx ({len(uw.splitlines())} lines < 2000); 0 trademark leaks"


def check_cdg15():
    cmd = "npx playwright test e2e/engine/concept_dag_handoff_and_regression.spec.js --project=fundile-autopilot"
    spec_p = ROOT / "e2e" / "engine" / "concept_dag_handoff_and_regression.spec.js"
    if not spec_p.exists():
        return "NOT DONE: Pending Batch 5 (concept_dag_handoff_and_regression.spec.js)", cmd, "Spec missing"

    p_aud = subprocess.run(
        [sys.executable, "scripts/audit_e2e_specs.py"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8",
    )
    if p_aud.returncode != 0:
        return "FAIL", cmd, f"audit_e2e_specs.py failed: {(p_aud.stdout + p_aud.stderr)[-200:]}"

    env = dict(os.environ)
    env["SLOWMO"] = "10"
    p_pw = subprocess.run(
        ["npx", "playwright", "test", "e2e/engine/concept_dag_handoff_and_regression.spec.js", "--project=fundile-autopilot", "--timeout=45000"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", shell=True, env=env,
    )
    if p_pw.returncode != 0:
        return "FAIL", cmd, (p_pw.stdout + p_pw.stderr).strip()[-240:]
    return "PASS", cmd, "audit_e2e_specs.py 0 violations; concept_dag_handoff_and_regression.spec.js PASS"


def check_cdg16():
    cmd = "verify dist (<450KB entry), 23.5k Stage D6, npm run test:audit, architecture sync & walkthrough"
    ok, msg = _check_referees()
    if not ok:
        return "FAIL", cmd, msg

    # 1. Verify dist entry chunk < 450 KB
    assets_dir = ROOT / "dist" / "assets"
    if not assets_dir.exists():
        return "FAIL", cmd, "dist/assets missing — run npm run build"
    index_js = sorted(assets_dir.glob("index-*.js"))
    if not index_js:
        return "FAIL", cmd, "No index-*.js found in dist/assets"
    size_kb = index_js[0].stat().st_size / 1024.0
    if size_kb >= 450.0:
        return "FAIL", cmd, f"Entry bundle {index_js[0].name} is {size_kb:.1f} KB (>= 450 KB)"

    # 2. Verify 23.5k Stage D6 report via verify_23k_no_shortcuts.py --verify-reports
    p_rep = subprocess.run(
        [sys.executable, "scripts/verify_23k_no_shortcuts.py", "--verify-reports"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8",
    )
    if p_rep.returncode != 0:
        return "FAIL", cmd, f"verify_23k_no_shortcuts failed: {(p_rep.stdout + p_rep.stderr)[-200:]}"

    # 3. Verify architecture manifest documents /api/curriculum/topic-frontier & Concept-DAG v2.0
    arch_txt = (ROOT / "fundile-architecture.json").read_text(encoding="utf-8")
    if "/api/curriculum/topic-frontier" not in arch_txt or "curated_subject_strands" not in arch_txt:
        return "NOT DONE: fundile-architecture.json not yet updated for Concept-DAG v2.0", cmd, "Manifest update pending"

    html_p = ROOT / "fundile-architecture.html"
    json_p = ROOT / "fundile-architecture.json"
    if not html_p.exists() or html_p.stat().st_mtime < json_p.stat().st_mtime - 2:
        return "FAIL", cmd, "fundile-architecture.html is older than fundile-architecture.json — run python generate_architecture_html.py"

    # 4. Holistic test:audit gate
    p_hol = subprocess.run(
        ["npm", "run", "test:audit"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", shell=True,
    )
    if p_hol.returncode != 0:
        return "FAIL", cmd, f"npm run test:audit failed: {(p_hol.stdout + p_hol.stderr)[-220:]}"

    return "PASS", cmd, f"Entry JS {size_kb:.1f} KB; 23.5k D6 verified; npm run test:audit PASS; architecture HTML synced"


CDG_ITEMS = [
    {"id": "CDG-0", "batch": 0, "deliverable": "Register --plan concept_dag_handoff (CDG-0..CDG-16) & lock referee SHA-256 hashes", "exit_test": "python scripts/verify_plan.py --plan concept_dag_handoff --list", "check": check_cdg0},
    {"id": "CDG-1", "batch": 1, "deliverable": "Authoritative vertical strand lineages & quantitative Maths tool bridges (0 cross-subject leaks)", "exit_test": "verify curated_subject_strands.py & 0 cross-discipline vertical edges", "check": check_cdg1},
    {"id": "CDG-2", "batch": 1, "deliverable": "Concept-DAG v2.0.0 with handoff_entry_index, exam_synthesis_start_index & subskill_provenance across 458 topics", "exit_test": "verify curriculum_concept_graph.json v2.0.0 handoff frontiers", "check": check_cdg2},
    {"id": "CDG-3", "batch": 1, "deliverable": "Exam-archetype prerequisite decomposition (archetype_prerequisites) & 100% resolved target_subskills", "exit_test": "verify 100% resolved subskills & archetype_prerequisites across 458 topics", "check": check_cdg3},
    {"id": "CDG-4", "batch": 1, "deliverable": "Strict Concept Knowledge Graph v2.0 Auditor (Checks 1-8 including 0 cycles & subskill existence)", "exit_test": "python scripts/audit_concept_knowledge_graph.py --strict", "check": check_cdg4},
    {"id": "CDG-5", "batch": 2, "deliverable": "Grade G-1 -> G handoff frontier selector (get_topic_handoff_frontier) in prerequisite_tree.py", "exit_test": "verify >=60% diagnostic starts at handoff_entry_index & <60% starts at 01 bridge", "check": check_cdg5},
    {"id": "CDG-6", "batch": 2, "deliverable": "Misconception- & step-aware brick selector (resolve_archetype_regression) + Maths tool bridge", "exit_test": "verify Strike 1 same-grade vs Strike 2 prior-grade & archetype differentiation", "check": check_cdg6},
    {"id": "CDG-7", "batch": 2, "deliverable": "Upgrade adaptive_progression.py to emit decomposed expected_grade, concept_label & brick_role", "exit_test": "verify decide_next_step returns archetype-specific prerequisite brick metadata", "check": check_cdg7},
    {"id": "CDG-8", "batch": 2, "deliverable": "Expose GET /api/curriculum/topic-frontier & enrich POST /api/mark progression_decision + return_frame", "exit_test": "Flask test_client assertions on /api/curriculum/topic-frontier and /api/mark", "check": check_cdg8},
    {"id": "CDG-9", "batch": 3, "deliverable": "Cross-subject Progressive Complexity Ramp Auditor across all 9 subjects (23,533 archetypes)", "exit_test": "python scripts/audit_progressive_complexity_ramp.py --strict", "check": check_cdg9},
    {"id": "CDG-10", "batch": 3, "deliverable": "Calibrate any inverted subskill ramps across all 458 topics & verify 0 inversions", "exit_test": "verify reports/data/progressive_complexity_ramp_report.json (458 topics, 0 violations)", "check": check_cdg10},
    {"id": "CDG-11", "batch": 3, "deliverable": "Frontier-aware subskill cursor in studentStore.getNextSubskillIndex", "exit_test": "Node ESM check of scaffold/practice/exam cursor bounds with frontierMeta", "check": check_cdg11},
    {"id": "CDG-12", "batch": 4, "deliverable": "Persistent per-subject regressionStack (push, reset-on-miss, 2-win >=75% auto-pop) in studentStore.js", "exit_test": "Node ESM check of pushRegressionFrame & recordRepairProgress 2-win climb-up", "check": check_cdg12},
    {"id": "CDG-13", "batch": 4, "deliverable": "Wire topic-frontier, regressionStack push, 2-win climb-back-up & manual return in LearnerAppContainer.jsx", "exit_test": "verify LearnerAppContainer.jsx (<2000 lines) frontier + stack integration", "check": check_cdg13},
    {"id": "CDG-14", "batch": 4, "deliverable": "Expected Grade badge, Maths tool bridge chip & climb-back trail UI in UniversalWorkspace.jsx", "exit_test": "verify 4 Concept-DAG testIds, <2000 lines & 0 UI trademarks", "check": check_cdg14},
    {"id": "CDG-15", "batch": 5, "deliverable": "Zero-Theater Playwright E2E suite for Grade Handoff, Archetype Decomposition & 2-Win Climb-Back-Up", "exit_test": "npx playwright test e2e/engine/concept_dag_handoff_and_regression.spec.js --project=fundile-autopilot", "check": check_cdg15},
    {"id": "CDG-16", "batch": 5, "deliverable": "Production build (<450KB), 23.5k Stage D6, npm run test:audit, architecture HTML sync & walkthrough", "exit_test": "verify dist, verify_23k_no_shortcuts, test:audit & fundile-architecture.html", "check": check_cdg16},
]

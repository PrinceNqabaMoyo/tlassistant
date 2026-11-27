"""Exam-on-Demand & Diagnostic Baseline Engine (Pillar 2).

Implements:
1. Calendar-Scoped Mock Exam Generation (enforcing topic.term <= selected_term).
2. Diagnostic Baseline Calibration Engine (unassisted beta in {0.30, 0.60, 0.85}).
3. Post-Exam Triage Autopsy Report & 3-Step Cognitive Repair Sequence.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .caps_term_curriculum_registry import (
    get_all_topics_for_subject_grade,
    get_term_for_topic,
    get_topic_meta,
)
from .generator_registry import generate_variant


def generate_diagnostic_baseline_assessment(
    subject: str,
    grade: str | int,
    topic: str,
    seed: Optional[int] = 42,
) -> Dict[str, Any]:
    """Generates an unassisted 3-item diagnostic benchmark for calibrating BKT prior P(L0).
    Difficulty levels:
    - Item 1: Foundational Recall (beta = 0.30)
    - Item 2: Routine Procedure (beta = 0.60)
    - Item 3: Complex Synthesis (beta = 0.85)
    Invariants: Zero hint leakage.
    """
    rng = random.Random(seed)
    difficulties = [
        {"level": "easy", "beta": 0.30, "label": "Foundational Concept"},
        {"level": "medium", "beta": 0.60, "label": "Routine Procedure"},
        {"level": "hard", "beta": 0.85, "label": "Complex Synthesis"},
    ]

    items = []
    total_marks = 0

    for idx, d in enumerate(difficulties):
        item_seed = rng.randint(1000, 999999) if seed else None
        try:
            questions = generate_variant(
                topic=topic,
                difficulty=d["level"],
                count=1,
                seed=item_seed,
                grade=str(grade),
                subject=subject,
            )
            if questions:
                q = dict(questions[0])
                # Invariant: Zero hint leakage during diagnostic baseline
                q["hints"] = {
                    "tier_1": "Diagnostic calibration mode — hints disabled.",
                    "tier_2": "Diagnostic calibration mode — hints disabled.",
                    "tier_3": "Diagnostic calibration mode — hints disabled.",
                }
                q["is_diagnostic"] = True
                q["calibration_beta"] = d["beta"]
                q["checkpoint_label"] = d["label"]
                items.append(q)
                total_marks += q.get("marks", 2)
        except Exception:
            continue

    return {
        "assessment_type": "diagnostic_baseline",
        "subject": subject,
        "grade": str(grade),
        "topic": topic,
        "total_items": len(items),
        "total_marks": total_marks,
        "questions": items,
        "calibration_checkpoints": [d["beta"] for d in difficulties[: len(items)]],
    }


def generate_calendar_mock_exam(
    subject: str,
    grade: str | int,
    term: int = 1,
    paper: int = 1,
    total_marks: int = 50,
    seed: Optional[int] = None,
) -> Dict[str, Any]:
    """Generates an authentic examination paper strictly constrained to term <= selected_term.
    Enforces Rule 20, Rule 0d-14, and authentic CAPS cognitive distribution:
    - K (Knowledge / Recall): ~20% marks (easy)
    - R (Routine Procedures): ~35% marks (medium)
    - C (Complex Procedures): ~30% marks (medium/compound)
    - P (Problem Solving): ~15% marks (hard)
    Invariants: 100% Hint-Free (zero hint leakage into exams).
    """
    rng = random.Random(seed)
    all_topics = get_all_topics_for_subject_grade(grade=grade, subject=subject)

    # 1. Strict calendar guardrail: only content taught up to selected term
    eligible_topics = [t for t in all_topics if int(t.get("term", 1)) <= int(term)]
    if not eligible_topics:
        eligible_topics = all_topics[:4] if all_topics else [{"name": "Foundations", "term": 1}]

    # Define stratified cognitive targets (CAPS weighting)
    target_k_marks = max(2, round(total_marks * 0.20))
    target_r_marks = max(2, round(total_marks * 0.35))
    target_c_marks = max(2, round(total_marks * 0.30))
    target_p_marks = max(2, total_marks - (target_k_marks + target_r_marks + target_c_marks))

    buckets = [
        {"level": "K", "label": "Knowledge & Recall", "target": target_k_marks, "diff": "easy", "current": 0},
        {"level": "R", "label": "Routine Procedures", "target": target_r_marks, "diff": "medium", "current": 0},
        {"level": "C", "label": "Complex Procedures", "target": target_c_marks, "diff": "medium", "current": 0},
        {"level": "P", "label": "Problem Solving", "target": target_p_marks, "diff": "hard", "current": 0},
    ]

    questions = []
    current_marks = 0
    q_index = 1

    topic_idx = 0
    max_iterations = 40
    iteration = 0

    while current_marks < total_marks and iteration < max_iterations:
        iteration += 1
        for b in buckets:
            if b["current"] >= b["target"] and current_marks >= total_marks:
                continue

            t_meta = eligible_topics[topic_idx % len(eligible_topics)]
            topic_idx += 1
            t_name = t_meta["name"]
            item_seed = rng.randint(1000, 999999) if seed else None

            try:
                extra_cfg = {
                    "mode": "compound" if b["level"] in ("C", "P") else "elementary",
                    "term": t_meta.get("term", term),
                    "paper": paper,
                }
                generated = generate_variant(
                    topic=t_name,
                    difficulty=b["diff"],
                    count=1,
                    seed=item_seed,
                    grade=str(grade),
                    subject=subject,
                    extra_config=extra_cfg,
                )
                if generated:
                    q = dict(generated[0])
                    # Mandatory Exam Invariant: Strip all hints completely (zero pre-submit leak in exams)
                    q.pop("hints", None)
                    q["hints"] = None
                    q["exam_question_number"] = f"Question {q_index}"
                    q["cognitive_level"] = b["level"]
                    q["cognitive_label"] = b["label"]
                    q["term"] = t_meta.get("term", term)
                    q["calculator_allowed"] = q.get("calculator_allowed", True)

                    q_marks = int(q.get("marks") or 2)
                    questions.append(q)
                    current_marks += q_marks
                    b["current"] += q_marks
                    q_index += 1

                    if current_marks >= total_marks:
                        break
            except Exception:
                continue

    # Exam title
    paper_str = f"Paper {paper}" if int(grade) >= 10 and subject in ["Mathematics", "Physical Sciences", "Accounting"] else ""
    term_title = f"Term {term} Examination" if int(term) < 4 else "Final Examination"
    exam_title = f"Grade {grade} {subject} {term_title} {paper_str}".strip()

    cognitive_summary = {b["level"]: b["current"] for b in buckets}

    return {
        "success": True,
        "exam_title": exam_title,
        "subject": subject,
        "grade": str(grade),
        "selected_term": int(term),
        "paper": paper,
        "total_marks": current_marks,
        "time_limit_mins": max(30, int(current_marks * 1.2)),
        "question_count": len(questions),
        "cognitive_distribution": cognitive_summary,
        "questions": questions,
    }


def _build_remediation_bundle(missed_item: Dict[str, Any], subject: str = "", grade: str = "") -> Dict[str, Any]:
    """Constructs dynamic 3-step cognitive repair bundle:
    1. Cognitive Conflict Probe
    2. SimuLearn Canonical Rule Replay
    3. Isomorphic Verification Pair
    """
    topic = missed_item.get("topic", "Core Curriculum Concept")
    subskill = missed_item.get("subskill", "")
    tags = missed_item.get("misconception_tags", ["general_procedural_error"])
    tag = tags[0] if tags else "general_procedural_error"
    readable_tag = tag.replace("_", " ").title()
    prompt = missed_item.get("prompt") or missed_item.get("question_text") or missed_item.get("text") or "Problem solving exercise"
    correct_ans = str(missed_item.get("correct_answer") or missed_item.get("answer") or "Governing Rule").strip()
    student_ans = str(missed_item.get("student_answer") or "Incomplete substitution").strip()
    lost_marks = int(missed_item.get("lost_marks", 2))

    # Dynamic conflict probe
    conflict_probe = {
        "title": f"Examine This {topic} Contradiction:",
        "context": f"In {topic}, addressing '{readable_tag}':\nProblem: {prompt[:160]}...\nGiven answer: '{student_ans}', but correct resolution is '{correct_ans}'.",
        "question": f"Which fundamental governing principle resolves this contradiction?",
        "options": [
            {
                "id": "A",
                "text": f"Governing Rule: Always execute the standard curriculum theorem ({correct_ans}). The assumption leading to '{student_ans}' violates the rule.",
                "isCorrect": True,
            },
            {
                "id": "B",
                "text": f"Alternative: Disregard standard definitions and accept '{student_ans}'.",
                "isCorrect": False,
            },
        ],
        "realization_text": f"Schema Conflict Resolved: In {topic}, '{readable_tag}' is averted by strictly maintaining governing definitions. Expected result: {correct_ans}."
    }

    # Dynamic SimuLearn worked solution replay steps
    expl = missed_item.get("explanation") or missed_item.get("worked_solution")
    steps = []
    if isinstance(expl, str) and len(expl) > 20:
        lines = [line.strip() for line in expl.split("\n") if line.strip() and not line.startswith("#")]
        if len(lines) >= 3:
            steps = lines[:4]
    if not steps:
        steps = [
            f"Step 1: Identify given parameters and governing formula for {topic}.",
            f"Step 2: Isolate the target variable or ledger classification without sign errors.",
            f"Step 3: Substitute authenticated parameters: {correct_ans}.",
            f"Step 4: Verify dimensions, units, and debit/credit balance parity."
        ]

    # 2 Isomorphic verification drill items
    verification_drills = [
        {
            "id": "v1",
            "title": f"Verification Drill 1: {topic} Core Rule",
            "prompt": f"State the first governing operation required to resolve a problem involving {readable_tag}.",
            "expected_answer": correct_ans[:30],
            "hint": f"Follow the verified procedure: {steps[0]}",
        },
        {
            "id": "v2",
            "title": f"Verification Drill 2: {topic} Application",
            "prompt": f"Apply the corrected rule to determine the outcome for a parallel variant in {topic}.",
            "expected_answer": correct_ans[:30],
            "hint": f"Notice how {readable_tag} is resolved.",
        }
    ]

    return {
        "topic": topic,
        "subskill": subskill,
        "primary_misconception_tag": tag,
        "readable_misconception": readable_tag,
        "lost_marks": lost_marks,
        "missed_question_prompt": prompt,
        "student_answer": student_ans,
        "correct_answer": correct_ans,
        "conflict_probe": conflict_probe,
        "worked_solution_steps": steps,
        "verification_drills": verification_drills,
    }


def generate_post_exam_triage_report(
    submission_results: List[Dict[str, Any]],
    exam_metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Generates the post-exam diagnostic autopsy report and dispatches
    the 3-step cognitive repair sequence with dynamic remediation bundles.
    """
    total_marks_possible = 0
    total_marks_earned = 0
    misconception_counter: Dict[str, int] = {}
    flagged_topics: List[Dict[str, Any]] = []

    subject = str(exam_metadata.get("subject", "") if exam_metadata else "")
    grade = str(exam_metadata.get("grade", "") if exam_metadata else "")

    for res in submission_results:
        marks_avail = int(res.get("marks", 2))
        marks_awarded = int(res.get("marks_awarded", 0))
        total_marks_possible += marks_avail
        total_marks_earned += marks_awarded

        # Check for missed marks
        if marks_awarded < marks_avail:
            tags = res.get("misconception_tags") or ["general_procedural_error"]
            for tag in tags:
                misconception_counter[tag] = misconception_counter.get(tag, 0) + (marks_avail - marks_awarded)

            flagged_item = {
                "topic": res.get("topic", "Core Procedure"),
                "question_id": res.get("question_id") or res.get("id"),
                "prompt": res.get("prompt") or res.get("question_text") or res.get("text"),
                "student_answer": res.get("student_answer") or res.get("user_answer"),
                "correct_answer": res.get("correct_answer") or res.get("answer"),
                "explanation": res.get("explanation") or res.get("worked_solution"),
                "lost_marks": marks_avail - marks_awarded,
                "misconception_tags": tags,
                "remediation_drill": f"elementary_{tags[0]}" if tags else "elementary_foundation",
            }
            flagged_topics.append(flagged_item)

    # Sort top misconceptions by lost marks
    sorted_misconceptions = sorted(misconception_counter.items(), key=lambda x: x[1], reverse=True)
    overall_percentage = (total_marks_earned / total_marks_possible * 100) if total_marks_possible > 0 else 0.0

    top_blocker = sorted_misconceptions[0] if sorted_misconceptions else ("none", 0)

    # Build dynamic remediation bundles for each flagged question
    remediation_bundles = [
        _build_remediation_bundle(item, subject=subject, grade=grade)
        for item in flagged_topics
    ]
    primary_bundle = remediation_bundles[0] if remediation_bundles else None

    return {
        "total_marks_earned": total_marks_earned,
        "total_marks_possible": total_marks_possible,
        "overall_percentage": round(overall_percentage, 1),
        "pass_status": overall_percentage >= 50.0,
        "top_misconception_blocker": {
            "tag": top_blocker[0],
            "marks_lost": top_blocker[1],
        },
        "all_flagged_misconceptions": [
            {"tag": tag, "marks_lost": lost} for tag, lost in sorted_misconceptions
        ],
        "flagged_questions_count": len(flagged_topics),
        "three_step_repair_plan": {
            "step_1_autopsy": f"You lost {top_blocker[1]} marks purely due to '{top_blocker[0].replace('_', ' ')}'.",
            "step_2_micro_drill": f"Assigned 5-minute targeted drill on {top_blocker[0].replace('_', ' ')}.",
            "step_3_simulearn": "SimuLearn visual animation replay recommended for step-by-step review.",
        },
        "flagged_items": flagged_topics,
        "primary_remediation_bundle": primary_bundle,
        "remediation_bundles": remediation_bundles,
    }

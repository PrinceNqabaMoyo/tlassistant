from typing import Dict, Any, List, Optional

from app.services.student_model import StudentModel
from app.services.generator_registry import generate_variant
from app.services.prerequisite_tree import (
    get_prerequisite,
    get_intra_topic_foundation,
    resolve_archetype_regression,
)


def decide_next_step(
    student_model: Any = None,
    *,
    subject: str,
    topic: str,
    subskill: str = "",
    current_stage: str = "practice",
    grade: str = "10",
    score: float = 0.0,
    max_score: float = 1.0,
    consecutive_errors: int = 0,
    misconception_tags: Optional[List[str]] = None,
    missed_criteria: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Deterministic Concept-DAG v2.0 progression & archetype-brick regression selector."""
    mastery = (float(score) / float(max_score)) if float(max_score or 0) > 0 else 0.0
    if mastery >= 0.50 and consecutive_errors <= 0:
        return evaluate_standard_progression(current_stage, score, max_score)

    err_count = max(1, int(consecutive_errors or 1))
    brick = resolve_archetype_regression(
        subject=subject,
        grade=grade,
        topic=topic,
        failing_subskill=subskill,
        consecutive_errors=err_count,
        misconception_tags=misconception_tags,
        missed_criteria=missed_criteria,
    )
    if not brick:
        return evaluate_standard_progression(current_stage, score, max_score)

    action = (
        "regress_intra_topic_foundation"
        if brick.get("brick_role") == "same_grade_component" and err_count <= 1
        else "regress_prerequisite"
    )
    return_frame = {
        "returnSubject": subject,
        "returnGrade": str(grade),
        "returnTopic": topic,
        "returnSubskill": subskill,
        "returnStage": current_stage or "practice",
    }
    return {
        "action": action,
        "next_mode": "scaffold" if action == "regress_prerequisite" else "practice",
        "mastery": round(mastery, 3),
        "streak": err_count,
        "target_subject": brick.get("target_subject") or subject,
        "target_grade": brick.get("target_grade") or str(grade),
        "target_topic": brick.get("target_topic") or topic,
        "target_subskill": brick.get("target_subskill") or "",
        "expected_grade": brick.get("expected_grade") or str(grade),
        "concept_label": brick.get("concept_label") or topic,
        "brick_role": brick.get("brick_role") or "prior_grade_prerequisite",
        "gap_title": brick.get("gap_title") or brick.get("concept_label") or topic,
        "explanation": brick.get("explanation") or "",
        "math_tool_bridge": brick.get("math_tool_bridge"),
        "prerequisite": brick,
        "return_frame": return_frame,
    }


# Standard package thresholds
STANDARD_THRESHOLDS = {
    "scaffold_to_practice": 0.6,
    "practice_to_assessment": 0.8,
}


def evaluate_standard_progression(
    mode: str,
    score: float,
    max_score: float,
) -> Dict[str, Any]:
    """Rule-based linear progression for Standard package.

    Returns:
        {
            "action": "advance" | "stay" | "repeat",
            "next_mode": "scaffold" | "practice" | "assessment" | "complete",
            "mastery": float,
            "reason": str,
        }
    """
    mastery = score / max_score if max_score > 0 else 0.0

    if mode == "scaffold":
        if mastery >= STANDARD_THRESHOLDS["scaffold_to_practice"]:
            return {"action": "advance", "next_mode": "practice", "mastery": mastery, "reason": "Scaffold passed"}
        return {"action": "repeat", "next_mode": "scaffold", "mastery": mastery, "reason": "Need more scaffold practice"}

    if mode == "practice":
        if mastery >= STANDARD_THRESHOLDS["practice_to_assessment"]:
            return {"action": "advance", "next_mode": "assessment", "mastery": mastery, "reason": "Practice mastered"}
        return {"action": "repeat", "next_mode": "practice", "mastery": mastery, "reason": "Practice not yet mastered"}

    if mode == "assessment":
        if mastery >= STANDARD_THRESHOLDS["practice_to_assessment"]:
            return {"action": "advance", "next_mode": "complete", "mastery": mastery, "reason": "Assessment passed"}
        return {"action": "repeat", "next_mode": "practice", "mastery": mastery, "reason": "Assessment failed; return to practice"}

    return {"action": "stay", "next_mode": mode, "mastery": mastery, "reason": "Unknown mode"}


def evaluate_pro_progression(
    student_model: StudentModel,
    user_id: str,
    subject: str,
    grade: str,
    topic: str,
    subskill: str,
    score: float,
    max_score: float,
    mode: str,
    metadata: Dict[str, Any] = None,
) -> Dict[str, Any]:
    """Non-linear adaptive progression for Pro package.

    Records the submission, updates streaks, and checks if the student is weak
    on this or any subskill. If weak, injects targeted micro-practice.
    On 3 consecutive correct answers, triggers level-up for the subskill.
    """
    if not student_model or not user_id:
        return evaluate_standard_progression(mode, score, max_score)

    mastery_record = student_model.record_submission(
        user_id=user_id,
        subject=subject,
        grade=grade,
        topic=topic,
        subskill=subskill,
        score=score,
        max_score=max_score,
        metadata=metadata,
    )
    mastery = mastery_record.get("mastery_score", 0.0)
    is_struggling = mastery_record.get("is_struggling", False)

    # Record attempt for streak tracking
    is_correct = mastery >= 0.6  # consider >= 60% as a "correct" attempt for streak purposes
    streak_record = student_model.record_attempt(
        user_id=user_id,
        subject=subject,
        grade=grade,
        topic=topic,
        subskill=subskill,
        is_correct=is_correct,
    )
    consecutive_correct = streak_record.get("consecutive_correct", 0)
    consecutive_incorrect = streak_record.get("consecutive_incorrect", 0)

    # Record success / struggle into legacy collections
    if mastery >= 0.8:
        student_model.record_success(
            user_id=user_id,
            subject=subject,
            grade=grade,
            topic=topic,
            subskill=subskill,
            score=score,
        )
    if mastery < 0.5 or consecutive_incorrect >= 3:
        student_model.record_struggle(
            user_id=user_id,
            subject=subject,
            grade=grade,
            topic=topic,
            subskill=subskill,
            reason=f"mastery={mastery:.2f}, consecutive_incorrect={consecutive_incorrect}",
        )

    # Level-up: 3 consecutive correct answers at current subskill
    if consecutive_correct >= 3:
        return {
            "action": "level_up",
            "next_mode": mode,
            "target_subskill": subskill,
            "mastery": mastery,
            "streak": consecutive_correct,
            "reason": f"{consecutive_correct} consecutive correct answers on {subskill}. Ready for next section.",
            "intervention": None,
        }

    weak_subskills = student_model.get_weak_subskills(
        user_id=user_id,
        subject=subject,
        grade=grade,
        topic=topic,
        threshold=0.6,
    )

    if mode in ("practice", "assessment") and (is_struggling or weak_subskills or consecutive_incorrect >= 1):
        target = weak_subskills[0] if weak_subskills else {"subskill": subskill, "mastery_score": mastery}

        # Stage 1: On 1st struggle (consecutive_incorrect == 1), regress first to intra-topic foundation subskill
        if consecutive_incorrect == 1:
            foundation = get_intra_topic_foundation(subject, grade, topic, target.get("subskill"))
            if foundation and foundation.get("target_subskill") and foundation["target_subskill"] != target.get("subskill"):
                target_sub = foundation["target_subskill"]
                try:
                    variants = generate_variant(
                        topic=topic,
                        subskill=target_sub,
                        difficulty="easy",
                        count=1,
                    )
                except Exception:
                    variants = []

                return {
                    "action": "regress_intra_topic_foundation",
                    "next_mode": "practice",
                    "target_subskill": target_sub,
                    "mastery": mastery,
                    "streak": consecutive_incorrect,
                    "reason": f"Initial struggle on {target.get('subskill')} — Regressing to intra-topic foundation: {target_sub} ({foundation.get('cluster_name')})",
                    "prerequisite_banner": None,
                    "intervention": {
                        "type": "intra_topic_foundation_practice",
                        "cluster_id": foundation.get("cluster_id"),
                        "cluster_name": foundation.get("cluster_name"),
                        "questions": variants,
                    },
                }

        # Stage 2: On repeated struggle (consecutive_incorrect >= 2 or persistent weakness), trigger cross-grade prerequisite descent
        try:
            variants = generate_variant(
                topic=topic,
                subskill=target["subskill"],
                difficulty="medium",
                count=1,
            )
        except Exception:
            variants = []

        prereq = get_prerequisite(subject, grade, topic, target.get("subskill"))
        prerequisite_banner = None
        if prereq and str(grade).isdigit() and str(prereq.get("target_grade", "")).isdigit():
            if int(grade) > int(prereq["target_grade"]):
                prerequisite_banner = {
                    "gap_title": prereq["gap_title"],
                    "target_grade": prereq["target_grade"],
                    "target_topic": prereq["target_topic"],
                    "target_subskill": prereq["target_subskill"],
                    "explanation": prereq["explanation"],
                    "micro_drill_title": prereq["micro_drill_title"],
                    "route": prereq.get("route", ""),
                }

        action = "regress_prerequisite" if prerequisite_banner else "intervene"
        reason = (
            f"Prerequisite gap detected — step down to Grade {prerequisite_banner['target_grade']}: {prerequisite_banner['gap_title']}"
            if prerequisite_banner
            else f"Weak subskill detected: {target['subskill']} (mastery={mastery:.2f})"
        )

        return {
            "action": action,
            "next_mode": "practice",
            "target_subskill": target["subskill"],
            "mastery": mastery,
            "streak": consecutive_incorrect,
            "reason": reason,
            "prerequisite_banner": prerequisite_banner,
            "intervention": {
                "type": "micro_practice",
                "questions": variants,
            },
        }

    return evaluate_standard_progression(mode, score, max_score)


def get_progression_recommendation(
    student_model: StudentModel,
    user_id: str,
    subject: str,
    grade: str,
    topic: str,
) -> List[Dict[str, Any]]:
    """Returns a list of focus areas for the student based on their mastery data."""
    if not student_model or not user_id:
        return []

    weak = student_model.get_weak_subskills(user_id, subject, grade, topic, threshold=0.6)
    return [
        {
            "subskill": w["subskill"],
            "mastery_score": w["mastery_score"],
            "recommendation": "practice",
        }
        for w in weak
    ]

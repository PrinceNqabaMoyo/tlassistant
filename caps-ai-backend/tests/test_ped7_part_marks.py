import asyncio
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.services.evaluation_service import grade_submission


def test_partial_mark_breakdown_awarded_for_method_step():
    question = {
        "id": "q_ped7_1",
        "question_type": "calc",
        "prompt": "Solve for x: 3x + 5 = 20. Show your intermediate step.",
        "correct_answer": "5",
        "marks": 3,
        "marking_schema": {
            "total_marks": 3,
            "marking_points": [
                {"id": "mp1", "desc": "Subtract 5 from both sides: 3x = 15", "marks": 2, "mark_type": "M", "target_val": "15"},
                {"id": "mp2", "desc": "Divide by 3 to obtain final answer x = 5", "marks": 1, "mark_type": "A", "target_val": "5"},
            ],
        },
    }

    # Student gets intermediate step 3x = 15 right, but slips on final division (x = 4)
    student_working = "3x = 15\nx = 4"
    report = asyncio.run(grade_submission([question], {"q_ped7_1": student_working}))
    res = report["results"]["q_ped7_1"]

    assert 0 < res["earned_marks"] < res["max_marks"], f"Expected partial marks (0 < earned < max), got: {res}"
    assert res["earned_marks"] == 2.0 and res["max_marks"] == 3.0, f"Unexpected mark split: {res}"
    assert res["is_correct"] is False
    bd = res.get("marking_breakdown")
    assert isinstance(bd, list) and len(bd) == 2, f"Expected 2-point breakdown, got: {bd}"
    assert bd[0]["status"] == "full" and bd[0]["mark_type"] == "M" and bd[0]["earned_marks"] == 2.0
    assert bd[1]["status"] == "missed" and bd[1]["mark_type"] == "A" and bd[1]["earned_marks"] == 0.0

    # Full-credit submission awards all marking points
    full_report = asyncio.run(grade_submission([question], {"q_ped7_1": "5"}))
    full_res = full_report["results"]["q_ped7_1"]
    assert full_res["earned_marks"] == 3.0 and full_res["is_correct"] is True
    assert all(p["status"] == "full" for p in full_res["marking_breakdown"])

    print(
        f"[PED-7 BACKEND PASS] Partial marks awarded: {res['earned_marks']}/{res['max_marks']} (M={bd[0]['earned_marks']}/{bd[0]['max_marks']}, A={bd[1]['earned_marks']}/{bd[1]['max_marks']}); Full credit: {full_res['earned_marks']}/{full_res['max_marks']}"
    )


if __name__ == "__main__":
    test_partial_mark_breakdown_awarded_for_method_step()

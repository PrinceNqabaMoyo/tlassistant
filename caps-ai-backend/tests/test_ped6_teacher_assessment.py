import sys
from pathlib import Path
from flask import Flask

BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.api.teacher import teacher_bp


def _make_client():
    app = Flask(__name__)
    app.register_blueprint(teacher_bp, url_prefix="/api/teacher")
    return app.test_client()


def test_curriculum_registry_endpoint():
    client = _make_client()
    res = client.get("/api/teacher/curriculum-registry?subject=Mathematics&grade=7")
    assert res.status_code == 200, res.get_data(as_text=True)
    data = res.get_json()
    topics = data["registry"]["Mathematics"]["7"]
    assert len(topics) >= 10, f"Expected >= 10 Grade 7 Math topics, got {len(topics)}"
    fn2 = [t for t in topics if "Functions and relationships 2" in t["name"]]
    assert fn2 and len(fn2[0]["subtopics"]) >= 50, "Authoritative snake_case subskills missing!"


def test_duration_packed_assessment_45_mins():
    client = _make_client()
    payload = {
        "subject": "Mathematics",
        "grade": "7",
        "topics": ["Functions and relationships 2"],
        "subskills": [
            "01_table_linear_forward_fill_consecutive_x",
            "02_table_linear_forward_fill_step_size_two",
            "03_table_linear_forward_fill_large_x",
        ],
        "durationMinutes": 45,
        "assessment_format": "control_test",
        "seed": 5001,
    }
    res = client.post("/api/teacher/create-assessment", json=payload)
    assert res.status_code == 200, res.get_data(as_text=True)
    data = res.get_json()

    total_dur = data["total_duration_mins"]
    assert 45 * 0.95 <= total_dur <= 45 * 1.05, f"Duration {total_dur} outside 45 +/- 5%!"
    qs = data["questions"]
    assert len(qs) >= 3, f"Expected >=3 packed questions, got {len(qs)}"
    assert data["total_marks"] > 0
    assert "Functions and relationships 2" in data["topic_coverage_breakdown"]

    seen = set()
    for q in qs:
        txt = q.get("question_text") or ""
        assert "Explain and apply the principles of" not in txt, "Generic fallback detected!"
        assert q.get("worked_solution"), "Missing worked_solution in teacher memo!"
        assert q.get("marking_schema", {}).get("marking_points"), "Missing marking_schema!"
        pair = (q["topic"], q["subskill"], q["seed"])
        assert pair not in seen, f"Duplicate pair generated: {pair}"
        seen.add(pair)

    print(
        f"[PED-6 PASS] Packed {len(qs)} deterministic questions | total_duration_mins={total_dur} (target=45 +/- 5%) | total_marks={data['total_marks']} | 0 generic fallbacks"
    )


if __name__ == "__main__":
    test_curriculum_registry_endpoint()
    test_duration_packed_assessment_45_mins()

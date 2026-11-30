from flask import Blueprint, request, jsonify

from app.services.agent_service import run_agent
from app.services.teach_back_evaluator import evaluate_teach_back
from app.utils.auth_guard import require_auth
from app.utils.http_rate_limiter import rate_limit

agent_bp = Blueprint('agent', __name__)


@agent_bp.route('/teach-back', methods=['POST'])
@rate_limit('agent_teach_back', max_requests=40, window_seconds=60)
def handle_teach_back():
    """Cognitive Teach-Back Evaluator endpoint. Zero-LLM deterministic semantic matching."""
    data = request.get_json() or {}
    subject = data.get("subject", "")
    topic = data.get("topic", "")
    subskill = data.get("subskill", "")
    explanation = str(data.get("explanation", ""))[:1500]
    misconception_tag = data.get("misconception_tag")

    if not explanation:
        return jsonify({"error": "Missing explanation"}), 400

    try:
        result = evaluate_teach_back(
            subject=subject,
            topic=topic,
            subskill=subskill,
            student_explanation=explanation,
            misconception_tag=misconception_tag
        )
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@agent_bp.route('/chat', methods=['POST'])
@require_auth(require_pro=True)
@rate_limit('agent_pro_chat', max_requests=20, window_seconds=60)
def handle_agent_chat():
    """Topic-bound Pro Agent endpoint. Tier verified strictly server-side from Firebase token + Firestore."""
    profile = getattr(request, "auth_profile", {}) or {}
    data = request.get_json() or {}
    user_input = str(data.get("input") or "")[:1000]
    context = data.get("context", {}) or {}
    chat_history = (data.get("chat_history") or [])[-10:]

    if not user_input:
        return jsonify({"error": "Missing input"}), 400

    if not all(k in context for k in ("subject", "grade", "topic", "subskill")):
        return jsonify({"error": "Missing agent context. Required: subject, grade, topic, subskill"}), 400

    # POPIA Sec 35 PII egress sanitization: pass only curriculum context keys
    sanitized_context = {
        k: context[k]
        for k in ("subject", "grade", "topic", "subskill", "sample_answer", "marking_points", "wiki_content")
        if k in context
    }

    try:
        response = run_agent(
            user_input=user_input,
            context=sanitized_context,
            chat_history=chat_history,
            user_id=profile.get("uid"),
            tier="pro",
        )
        return jsonify(response)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

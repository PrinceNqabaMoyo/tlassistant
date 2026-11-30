from flask import Blueprint, jsonify, request
from app.utils.firebase_admin_client import get_firestore_client
from app.utils.auth_guard import require_auth
from app.utils.http_rate_limiter import rate_limit

school_admin_bp = Blueprint('school_admin', __name__)


def _matches_caller_school(doc_data: dict, profile: dict) -> bool:
    if profile.get("is_owner"):
        return True
    caller_school = profile.get("schoolId")
    if not caller_school:
        return False
    doc_school = doc_data.get("schoolId") or doc_data.get("schoolCode") or doc_data.get("school")
    return bool(doc_school and str(doc_school) == str(caller_school))


@school_admin_bp.route('/teachers', methods=['GET'])
@require_auth(roles=('admin', 'school_admin'))
@rate_limit('school_admin_read', max_requests=30, window_seconds=60)
def get_all_teachers():
    """Get teacher profiles strictly scoped to the authenticated school administrator's institution."""
    try:
        profile = getattr(request, 'auth_profile', {}) or {}
        firestore_db = get_firestore_client()
        query = (
            firestore_db.collection('users')
            .where('role', '==', 'teacher')
            .select(['name', 'displayName', 'email', 'role', 'schoolId', 'schoolCode', 'school', 'subjects'])
            .limit(250)
        )
        teachers = []
        for doc in query.stream():
            data = doc.to_dict() or {}
            if _matches_caller_school(data, profile):
                teachers.append({"id": doc.id, **data})
        return jsonify({"teachers": teachers}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@school_admin_bp.route('/classes', methods=['GET'])
@require_auth(roles=('admin', 'school_admin'))
@rate_limit('school_admin_read', max_requests=30, window_seconds=60)
def get_all_classes():
    """Aggregate classes strictly scoped to the authenticated school administrator's institution."""
    try:
        profile = getattr(request, 'auth_profile', {}) or {}
        firestore_db = get_firestore_client()
        classes_query = firestore_db.collection('classes').limit(300)
        all_classes = []
        for cls_doc in classes_query.stream():
            data = cls_doc.to_dict() or {}
            if _matches_caller_school(data, profile):
                all_classes.append({"id": cls_doc.id, **data})
        return jsonify({"classes": all_classes}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@school_admin_bp.route('/marks-summary', methods=['GET'])
@require_auth(roles=('admin', 'school_admin'))
@rate_limit('school_admin_read', max_requests=30, window_seconds=60)
def get_marks_summary():
    """Aggregate marks summary for authorized institutional administrators."""
    return jsonify({"message": "Marks summary endpoint ready for scoped school export"}), 200


@school_admin_bp.route('/subscription-check', methods=['GET'])
@require_auth(roles=('admin', 'school_admin'))
@rate_limit('school_admin_read', max_requests=30, window_seconds=60)
def check_subscriptions():
    """Count active vs unsubscribed students strictly within the caller's school."""
    try:
        profile = getattr(request, 'auth_profile', {}) or {}
        firestore_db = get_firestore_client()
        query = (
            firestore_db.collection('users')
            .where('role', '==', 'student')
            .select(['role', 'subscriptionStatus', 'schoolId', 'schoolCode', 'school'])
            .limit(1000)
        )
        subscribed = 0
        unsubscribed = 0
        for doc in query.stream():
            data = doc.to_dict() or {}
            if not _matches_caller_school(data, profile):
                continue
            if data.get('subscriptionStatus') == 'active':
                subscribed += 1
            else:
                unsubscribed += 1
        return jsonify({"subscribed": subscribed, "unsubscribed": unsubscribed}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

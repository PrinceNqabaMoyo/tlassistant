"""
Server-Side Authentication, Role/Tier Authorization, Strict CORS & Exam Anti-Cheat Guards.

Enforces:
  1. Verified Firebase ID Bearer tokens (`verify_firebase_id_token`) on protected endpoints.
  2. Server-side role, schoolId, and subscription-tier lookup from Firestore `users/{uid}`
     using field projections (never trusting client request body `subscription` or `role`).
  3. Explicit CORS origin allowlist (never `*` combined with credentials).
  4. Ephemeral/env-keyed HMAC-SHA256 `exam_token` signing and answer-key stripping for
     `0. Diagnostic` and `3. Exam Mode` payloads.
"""
from __future__ import annotations

import functools
import hashlib
import hmac
import json
import os
import re
import secrets
import time
from typing import Any, Callable, Dict, Iterable, List, Optional, Tuple

from flask import jsonify, request

OWNER_EMAILS = {"princenqaba@gmail.com", "princenqabamoyo@outlook.com"}

# Explicit production + local development origin allowlist (zero wildcard '*')
DEFAULT_ALLOWED_ORIGINS: List[Any] = [
    "https://fundile.co.za",
    "https://www.fundile.co.za",
    "https://fundile-tlassistant.web.app",
    "https://fundile-tlassistant.firebaseapp.com",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:4173",
    "http://127.0.0.1:4173",
    re.compile(r"^http://(?:192\.168|10)\.\d{1,3}\.\d{1,3}:(?:5173|4173)$"),
]


def get_allowed_cors_origins() -> List[Any]:
    extra = os.getenv("EXTRA_ALLOWED_ORIGINS", "")
    extra_list = [o.strip() for o in extra.split(",") if o.strip() and o.strip() != "*"]
    return DEFAULT_ALLOWED_ORIGINS + extra_list


SECURITY_HEADERS: Dict[str, str] = {
    "Content-Security-Policy": (
        "default-src 'self'; "
        "script-src 'self' 'unsafe-inline' https://apis.google.com https://*.firebaseio.com https://*.googleapis.com; "
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
        "font-src 'self' data: https://fonts.gstatic.com; "
        "img-src 'self' data: blob: https://*.googleusercontent.com https://*.googleapis.com https://*.firebasestorage.app; "
        "connect-src 'self' http://localhost:5001 http://127.0.0.1:5001 https://*.googleapis.com https://*.firebaseio.com wss://*.firebaseio.com https://*.hf.space; "
        "frame-ancestors 'none'; "
        "base-uri 'self'; "
        "object-src 'none'"
    ),
    "Strict-Transport-Security": "max-age=63072000; includeSubDomains; preload",
    "X-Frame-Options": "DENY",
    "X-Content-Type-Options": "nosniff",
    "Referrer-Policy": "strict-origin-when-cross-origin",
    "Permissions-Policy": "camera=(self), microphone=(), geolocation=()",
}


def apply_security_headers(response):
    for key, val in SECURITY_HEADERS.items():
        response.headers.setdefault(key, val)
    return response


# Per-process cryptographic HMAC key if EXAM_HMAC_SECRET is not provided in environment
_RUNTIME_EXAM_KEY: bytes = (
    (os.getenv("EXAM_HMAC_SECRET") or os.getenv("FLASK_SECRET_KEY") or "").encode("utf-8")
    or secrets.token_bytes(32)
)


def _extract_bearer_token() -> Optional[str]:
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return None
    tok = auth_header.split(" ", 1)[1].strip()
    return tok or None


def verify_bearer_and_profile(
    allowed_roles: Optional[Iterable[str]] = None,
    require_pro: bool = False,
) -> Tuple[Optional[Dict[str, Any]], Optional[Tuple[Any, int]]]:
    """Verify Firebase ID token and load projected user role/tier profile from Firestore."""
    tok = _extract_bearer_token()
    if not tok:
        return None, (jsonify({"error": "Authentication required: missing Bearer token."}), 401)

    try:
        from app.utils.firebase_admin_client import get_firestore_client, verify_firebase_id_token
        decoded = verify_firebase_id_token(tok)
    except Exception:
        return None, (jsonify({"error": "Invalid or expired authentication token."}), 401)

    uid = decoded.get("uid")
    email = (decoded.get("email") or "").lower()
    is_owner = email in OWNER_EMAILS

    profile: Dict[str, Any] = {
        "uid": uid,
        "email": email,
        "is_owner": is_owner,
        "role": "admin" if is_owner else "student",
        "tier": "pro" if is_owner else "standard",
        "schoolId": None,
    }

    try:
        db = get_firestore_client()
        if db and uid:
            snap = (
                db.collection("users")
                .document(uid)
                .get(field_paths=[
                    "role", "isOwner", "isSuperAdmin", "isTeacher",
                    "isInstitutionalAdmin", "tier", "subscriptionStatus",
                    "paymentStatus", "trialActive", "schoolId", "schoolCode", "school",
                ])
            )
            if snap.exists:
                d = snap.to_dict() or {}
                if d.get("isOwner") or d.get("isSuperAdmin") or d.get("role") == "admin":
                    is_owner = True
                    profile["is_owner"] = True
                    profile["role"] = "admin"
                elif d.get("isTeacher") or d.get("role") == "teacher":
                    profile["role"] = "teacher"
                elif d.get("isInstitutionalAdmin") or d.get("role") in ("school_admin", "school", "principal"):
                    profile["role"] = "school_admin"
                elif d.get("role"):
                    profile["role"] = str(d.get("role"))

                raw_tier = str(d.get("tier") or "standard").lower()
                has_pro = (
                    is_owner
                    or raw_tier in ("pro", "school")
                    or bool(d.get("trialActive"))
                    or d.get("paymentStatus") in ("approved", "trial_active")
                )
                profile["tier"] = "pro" if has_pro else raw_tier
                profile["schoolId"] = d.get("schoolId") or d.get("schoolCode") or d.get("school")
    except Exception:
        pass

    if allowed_roles and not profile["is_owner"]:
        allowed_set = {r.lower() for r in allowed_roles}
        if profile["role"].lower() not in allowed_set:
            return None, (jsonify({"error": "Forbidden: insufficient role privileges."}), 403)

    if require_pro and not profile["is_owner"] and profile["tier"] not in ("pro", "school"):
        return None, (jsonify({"error": "Pro subscription required."}), 403)

    return profile, None


def require_auth(
    roles: Optional[Iterable[str]] = None,
    require_pro: bool = False,
) -> Callable:
    def _decorator(fn: Callable) -> Callable:
        @functools.wraps(fn)
        def _wrapped(*args: Any, **kwargs: Any):
            profile, err_resp = verify_bearer_and_profile(allowed_roles=roles, require_pro=require_pro)
            if err_resp is not None:
                return err_resp
            request.auth_profile = profile  # type: ignore[attr-defined]
            return fn(*args, **kwargs)
        return _wrapped
    return _decorator


# ---------------------------------------------------------------------------
# Exam & Diagnostic Mode Server-Side Answer Stripping & HMAC Token Verification
# ---------------------------------------------------------------------------

def sign_exam_token(meta: Dict[str, Any]) -> str:
    body = json.dumps(
        {
            "subject": str(meta.get("subject") or ""),
            "grade": str(meta.get("grade") or ""),
            "topic": str(meta.get("topic") or ""),
            "subskill": str(meta.get("subskill") or ""),
            "seed": int(meta.get("seed") or 101),
            "stage": str(meta.get("stage") or "assessment"),
            "iat": int(time.time()),
        },
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    import base64
    b64 = base64.urlsafe_b64encode(body).decode("ascii").rstrip("=")
    sig = hmac.new(_RUNTIME_EXAM_KEY, b64.encode("ascii"), hashlib.sha256).hexdigest()
    return f"{b64}.{sig}"


def verify_exam_token(token: str, max_age_seconds: int = 14400) -> Optional[Dict[str, Any]]:
    if not token or "." not in token:
        return None
    b64, sig = token.rsplit(".", 1)
    expected = hmac.new(_RUNTIME_EXAM_KEY, b64.encode("ascii"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        return None
    import base64
    pad = "=" * (-len(b64) % 4)
    try:
        data = json.loads(base64.urlsafe_b64decode((b64 + pad).encode("ascii")).decode("utf-8"))
        if int(time.time()) - int(data.get("iat", 0)) > max_age_seconds:
            return None
        return data
    except Exception:
        return None


def strip_answers_for_exam(
    q: Dict[str, Any],
    *,
    subject: str,
    grade: str,
    topic: str,
    seed: Optional[int],
    stage: str,
) -> Dict[str, Any]:
    """Return a client-safe copy of `q` with all answer keys, hints, and memos stripped."""
    safe = dict(q)
    eff_seed = int(seed if seed is not None else (safe.get("seed") or 101))
    subskill = str(safe.get("subskill") or safe.get("subskill_id") or safe.get("archetype") or "")

    safe["seed"] = eff_seed
    safe["exam_token"] = sign_exam_token({
        "subject": subject,
        "grade": grade,
        "topic": topic,
        "subskill": subskill,
        "seed": eff_seed,
        "stage": stage,
    })

    for secret_key in (
        "correct_map", "correct_answer", "expected_answer", "sample_answer",
        "answer", "correct_index", "correct_idx", "answer_index",
        "worked_solution", "explanation", "canonical_solution",
        "hints", "cell_hints", "cell_teaching_map", "derivation_map",
    ):
        safe.pop(secret_key, None)

    if isinstance(safe.get("journal"), dict):
        j_safe = dict(safe["journal"])
        for jk in ("correct_map", "cell_hints", "cell_teaching_map", "derivation_map"):
            j_safe.pop(jk, None)
        safe["journal"] = j_safe

    if isinstance(safe.get("sub_questions"), list):
        cleaned_parts = []
        for sp in safe["sub_questions"]:
            if isinstance(sp, dict):
                sp_copy = dict(sp)
                for sk in ("correct_answer", "expected_answer", "answer", "worked_solution", "explanation"):
                    sp_copy.pop(sk, None)
                cleaned_parts.append(sp_copy)
            else:
                cleaned_parts.append(sp)
        safe["sub_questions"] = cleaned_parts

    return safe

"""
Thread-safe Sliding-Window HTTP Rate Limiter for Flask Endpoints.

Prevents brute-force enumeration on class join codes, family link codes,
institutional passkeys, submission endpoints, and LLM endpoints without
external Redis dependencies (gracefully bounded in-process memory).
"""
from __future__ import annotations

import collections
import functools
import math
import threading
import time
from typing import Any, Callable, Deque, Dict, Tuple

from flask import jsonify, request


class SlidingWindowRateLimiter:
    def __init__(self, max_requests: int = 30, window_seconds: int = 60, max_keys: int = 10000):
        self.max_requests = int(max_requests)
        self.window_seconds = float(window_seconds)
        self.max_keys = int(max_keys)
        self._buckets: Dict[str, Deque[float]] = {}
        self._lock = threading.Lock()

    def check(self, key: str) -> Tuple[bool, int]:
        now = time.monotonic()
        cutoff = now - self.window_seconds
        with self._lock:
            if len(self._buckets) >= self.max_keys and key not in self._buckets:
                # Evict oldest bucket key to guarantee bounded memory
                oldest_key = next(iter(self._buckets))
                self._buckets.pop(oldest_key, None)

            dq = self._buckets.get(key)
            if dq is None:
                dq = collections.deque()
                self._buckets[key] = dq

            while dq and dq[0] <= cutoff:
                dq.popleft()

            if len(dq) >= self.max_requests:
                retry_after = max(1, int(math.ceil(self.window_seconds - (now - dq[0]))))
                return False, retry_after

            dq.append(now)
            return True, 0


_LIMITERS: Dict[str, SlidingWindowRateLimiter] = {}
_REG_LOCK = threading.Lock()


def get_limiter(name: str, max_requests: int, window_seconds: int) -> SlidingWindowRateLimiter:
    with _REG_LOCK:
        lim = _LIMITERS.get(name)
        if lim is None:
            lim = SlidingWindowRateLimiter(max_requests=max_requests, window_seconds=window_seconds)
            _LIMITERS[name] = lim
        return lim


def _client_identity() -> str:
    forwarded = request.headers.get("X-Forwarded-For", "")
    ip = forwarded.split(",")[0].strip() if forwarded else (request.remote_addr or "local")
    profile = getattr(request, "auth_profile", None)
    uid = profile.get("uid") if isinstance(profile, dict) else None
    return f"uid:{uid}" if uid else f"ip:{ip}"


def rate_limit(name: str, max_requests: int = 30, window_seconds: int = 60) -> Callable:
    limiter = get_limiter(name, max_requests=max_requests, window_seconds=window_seconds)

    def _decorator(fn: Callable) -> Callable:
        @functools.wraps(fn)
        def _wrapped(*args: Any, **kwargs: Any):
            allowed, retry_after = limiter.check(f"{name}:{_client_identity()}")
            if not allowed:
                resp = jsonify({
                    "error": "Too many requests. Please slow down and try again shortly.",
                    "retry_after_seconds": retry_after,
                })
                resp.status_code = 429
                resp.headers["Retry-After"] = str(retry_after)
                return resp
            return fn(*args, **kwargs)

        return _wrapped

    return _decorator

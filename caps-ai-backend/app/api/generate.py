"""FastAPI Endpoint for Unified Question Generation: POST /api/generate
Connects client requests (practice, assessment, mock exams) to deterministic generators.
Adheres to Systems Security rules: CPU offloading to worker threads with 2.5s timeout.
"""
from __future__ import annotations

import asyncio
import random
from typing import Any, Dict, List, Optional
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field

from app.services.generator_registry import generate_variant, resolve_generator_key

router = APIRouter(tags=["Question Generation"])


class GenerateRequest(BaseModel):
    subject: str = Field(default="Mathematics", description="Subject name e.g. Mathematics, Accounting, Business Studies")
    grade: str = Field(default="10", description="Grade string 7 through 12")
    topic: str = Field(..., description="Topic name, slug, or slice alias")
    subskill: Optional[str] = Field(default="mixed", description="Target subskill parameter")
    difficulty: Optional[str] = Field(default="medium", description="easy | medium | hard")
    mode: Optional[str] = Field(default="compound", description="compound | elementary_<subskill>")
    seed: Optional[int] = Field(default=None, description="Deterministic integer seed")
    exclude_seed: Optional[int] = Field(default=None, description="Previous seed to exclude (e.g. post-SimuLearn retry)")
    count: Optional[int] = Field(default=1, ge=1, le=50, description="Number of questions to generate")
    exam_type: Optional[str] = Field(default=None, description="topic | term | mock")
    paper: Optional[int] = Field(default=1, description="Paper 1 or Paper 2 for mock exams")
    term: Optional[int] = Field(default=1, ge=1, le=4, description="CAPS school calendar term (1..4)")


class GenerateResponse(BaseModel):
    success: bool
    questions: List[Dict[str, Any]]
    metadata: Dict[str, Any]


@router.get("/generate", response_model=GenerateResponse)
@router.get("/api/generate", response_model=GenerateResponse)
async def generate_questions_get(
    subject: str = "Mathematics",
    grade: str = "10",
    topic: str = "",
    subskill: Optional[str] = "mixed",
    difficulty: Optional[str] = "medium",
    mode: Optional[str] = "compound",
    seed: Optional[int] = None,
    exclude_seed: Optional[int] = None,
    count: int = 1,
    exam_type: Optional[str] = None,
    paper: Optional[int] = 1,
    term: Optional[int] = 1,
):
    req = GenerateRequest(
        subject=subject,
        grade=grade,
        topic=topic or "Algebra",
        subskill=subskill or "mixed",
        difficulty=difficulty or "medium",
        mode=mode or "compound",
        seed=seed,
        exclude_seed=exclude_seed,
        count=max(1, min(50, count)),
        exam_type=exam_type,
        paper=paper,
        term=term,
    )
    return await generate_questions(req)


@router.post("/generate", response_model=GenerateResponse)
@router.post("/api/generate", response_model=GenerateResponse)
async def generate_questions(req: GenerateRequest):
    """Generates seeded questions deterministically using the 6-pillar generator registry."""
    effective_seed = req.seed
    if effective_seed is None:
        effective_seed = random.SystemRandom().randint(100_000, 999_999)
    if req.exclude_seed is not None and effective_seed == req.exclude_seed:
        effective_seed = int(req.exclude_seed) + 17

    resolved_key = resolve_generator_key(req.topic, grade=req.grade, subject=req.subject)

    extra_config = {
        "mode": req.mode,
        "exam_type": req.exam_type,
        "paper": req.paper,
        "term": req.term,
    }

    try:
        # Offload CPU-bound SymPy calculations to a worker thread with 2.5s hard timeout
        # (systems_security_architect rule to prevent event loop blocking)
        questions = await asyncio.wait_for(
            asyncio.to_thread(
                generate_variant,
                topic=req.topic,
                subskill=req.subskill or "mixed",
                difficulty=req.difficulty or "medium",
                count=req.count or 1,
                seed=effective_seed,
                grade=req.grade,
                subject=req.subject,
                extra_config=extra_config,
            ),
            timeout=2.5,
        )

        stamped_questions: List[Dict[str, Any]] = []
        for idx, q in enumerate(questions):
            if isinstance(q, dict):
                q_copy = dict(q)
                if q_copy.get("seed") is None:
                    q_copy["seed"] = int(effective_seed) + idx
                q_copy.setdefault("generator_key", resolved_key)
                q_copy.setdefault("grade", str(req.grade))
                q_copy.setdefault("subject", req.subject)
                q_copy.setdefault("topic", req.topic)
                stamped_questions.append(q_copy)
            else:
                stamped_questions.append(q)

        return GenerateResponse(
            success=True,
            questions=stamped_questions,
            metadata={
                "subject": req.subject,
                "grade": req.grade,
                "topic": req.topic,
                "subskill": req.subskill or "mixed",
                "resolved_key": resolved_key,
                "seed": effective_seed,
                "exclude_seed": req.exclude_seed,
                "total_questions": len(stamped_questions),
            }
        )

    except asyncio.TimeoutError:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="Question generation computation exceeded 2.5s timeout",
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Internal generator error: {str(e)}",
        )

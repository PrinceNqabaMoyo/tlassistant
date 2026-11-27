"""Grade 12 Accounting Term 2 Reconciliation Router.

Routes bank reconciliation to the full 50-archetype bank_reconciliation_generator,
and preserves creditors reconciliation compatibility.
"""

from __future__ import annotations

from typing import Any, Dict, List, Optional

from app.utils.grade12_accounting.term2.bank_reconciliation_generator import (
    ARCHETYPES,
    BUILDERS,
    LEGACY_ALIASES,
    ORDERED_SUBSKILLS,
    SUBSKILLS,
    generate,
    generate_batch,
    generate_single_archetype,
    generate_variant,
    get_topic_archetypes,
    list_archetypes,
)
from app.utils.grade12_accounting.term2.bank_reconciliation_generator import (
    generate_questions as generate_bank_reconciliation_questions,
)
from app.utils.grade12_accounting.term2.reconciliation_legacy_generator import (
    generate_creditors_reconciliation_questions,
)


def generate_questions(
    count: int = 1,
    seed: Optional[int] = None,
    difficulty: str = "medium",
    subskill: Optional[str] = None,
    mode: str = "compound",
    **kwargs: Any,
) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility adapter for legacy callers."""
    return generate_bank_reconciliation_questions(
        count=count, seed=seed, difficulty=difficulty, subskill=subskill, mode=mode, **kwargs
    )

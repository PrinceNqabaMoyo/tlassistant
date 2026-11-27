"""Term 2/3 Forwarding Module for Final Accounts Generator.
Re-exports the 50-archetype generator from app.utils.grade10_accounting.final_accounts_generator.
"""

from __future__ import annotations
from app.utils.grade10_accounting.final_accounts_generator import (
    ARCHETYPES,
    BUILDERS,
    LEGACY_ALIASES,
    ORDERED_SUBSKILLS,
    SUBSKILLS,
    generate,
    generate_batch,
    generate_questions,
)

__all__ = [
    "ARCHETYPES",
    "BUILDERS",
    "LEGACY_ALIASES",
    "ORDERED_SUBSKILLS",
    "SUBSKILLS",
    "generate",
    "generate_batch",
    "generate_questions",
]

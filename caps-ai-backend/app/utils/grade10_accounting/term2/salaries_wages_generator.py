"""Term 2 Forwarding Module for Salaries and Wages Generator.
Re-exports the 50-archetype generator from app.utils.grade10_accounting.salaries_wages_generator.
"""

from __future__ import annotations
from app.utils.grade10_accounting.salaries_wages_generator import (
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

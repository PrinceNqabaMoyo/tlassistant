"""Grade 12 Accounting: Analysis & Interpretation of Financial Statements.

Re-exports financial_indicators_generator for unified 6-pillar contract dispatching.
"""

from __future__ import annotations

from app.utils.grade12_accounting.financial_indicators_generator import (
    ARCHETYPES,
    BUILDERS,
    LEGACY_ALIASES,
    ORDERED_SUBSKILLS,
    SUBSKILLS,
    generate,
    generate_batch,
    generate_financial_indicators_questions,
    generate_questions,
    generate_single_archetype,
    generate_variant,
    get_topic_archetypes,
    list_archetypes,
)

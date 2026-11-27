"""vat_analysis_generator.py — Grade 12 Term 4 Value Added Tax.
Forwards to modern 50-archetype vat_generator while preserving legacy symbols.
"""
from __future__ import annotations

# Modern 50-Archetype Engine
from app.utils.grade12_accounting.vat_generator import (
    ALL_SUBSKILLS,
    ARCHETYPES,
    ARCHETYPE_BUILDERS,
    SUBSKILLS,
    generate,
    generate_batch,
    generate_questions,
    generate_single_archetype,
    generate_variant,
    get_topic_archetypes,
    list_archetypes,
)

# Legacy symbols preserved for backward compatibility
from app.utils.grade12_accounting.vat_analysis_legacy_generator import (
    _build_compound,
    _build_vat_calc,
    _build_vat_ethical,
    _build_vat_schedule,
    _fmt,
    _make_id,
    _rng,
    generate as legacy_generate,
    generate_sa_enterprise,
)

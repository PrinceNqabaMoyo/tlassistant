"""inventory_systems_generator.py — Grade 12 Term 3 Inventories.
Forwards to modern 50-archetype inventories_generator while preserving legacy symbols.
"""
from __future__ import annotations

# Modern 50-Archetype Engine
from app.utils.grade12_accounting.term2.inventories_generator import (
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
from app.utils.grade12_accounting.term2.inventory_systems_legacy_generator import (
    _BUSINESSES,
    _PRODUCTS,
    _gen_cost_of_sales,
    _gen_ethics_inventory,
    _gen_fifo_closing_stock,
    _gen_fifo_vs_wavg_typed,
    _gen_gross_profit,
    _gen_internal_control_inventory,
    _gen_markup_comparison,
    _gen_perpetual_periodic_mcq,
    _gen_specific_identification_table,
    _gen_stock_holding_period,
    _gen_stock_theft,
    _gen_stock_turnover_rate,
    _gen_weighted_avg_closing,
    _make_calc,
    _make_id,
    _make_mcq,
    _make_typed,
    _money,
    _rm,
    _rng,
)

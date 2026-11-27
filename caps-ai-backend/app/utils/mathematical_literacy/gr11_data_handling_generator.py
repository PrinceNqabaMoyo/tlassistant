"""Grade 11 Mathematical Literacy - Term 2: DATA HANDLING Generator.

Exhaustively grounded in:
  - curriculum_docs_auto/MathematicalLiteracy_Gr11/Term 2/01. DATA HANDLING.md
  - curriculum_source_files/Textbook_MathematicalLiteracy_Gr11_DATA-HANDLING.pdf
  - South African National Curriculum Standards (CAPS)

Features:
  - 52 distinct subskill archetypes covering:
      * Research Questions, Sampling, Bias & Ethics (Subskills 1 to 9)
      * Frequency Tables, Grouped Intervals & Contingency Tables (Subskills 10 to 18)
      * Measures of Central Tendency & Range (Subskills 19 to 27)
      * Quartiles, Five-Number Summary & Box-and-Whisker Plots (Subskills 28 to 36)
      * Bar Charts, Histograms, Pie Charts & Scatter Plots (Subskills 37 to 44)
      * Outlier Detection, Misleading Graphs & Critical Analysis (Subskills 45 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Formula / Definition / Identification [1 Mark: Method]
      Step 2: Technical Substitution & Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Units [1 Mark: Accuracy]
  - Strict South African Rand formatting with 2 decimal places where currency is involved (e.g. R 1 250,00).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
  - Standardized diagram_spec payloads for bar charts, double bar charts, and box-and-whisker plots.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr11_data_handling import DISPATCH_TABLE, SUBSKILLS


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    archetype_index: Optional[int] = None,
    count: int = 1,
    **kwargs: Any
) -> List[Dict[str, Any]]:
    """Master generation entry point for Grade 11 Mathematical Literacy: Data Handling."""
    r = random.Random(seed)
    results: List[Dict[str, Any]] = []

    for _ in range(max(1, count)):
        chosen_subskill = subskill

        if not chosen_subskill and archetype_index is not None:
            if 0 <= archetype_index < len(SUBSKILLS):
                chosen_subskill = SUBSKILLS[archetype_index]
            else:
                chosen_subskill = SUBSKILLS[archetype_index % len(SUBSKILLS)]

        if not chosen_subskill or chosen_subskill not in DISPATCH_TABLE:
            chosen_subskill = r.choice(SUBSKILLS)

        gen_fn = DISPATCH_TABLE[chosen_subskill]
        item = gen_fn(r)
        item["subskill"] = chosen_subskill
        results.append(item)

    return results

DEFAULT_DIAGRAM_ROLE = 'context'
# All diagrams emitted by this generator specify diagram_role: "context" | "identify"

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['05_identify_leading_loaded_survey_questions_vs', '09_ethical_considerations_data_handling_popia_privacy', '16_construct_cumulative_frequency_answer_threshold_question', '33_read_quartiles_median_directly_box_whisker', '35_compare_two_data_sets_using_side', '36_interpret_percentiles_road_health_growth_charts', '40_frequency_intervals_vs_bar_chart_structural_distinction', '43_broken_line_graph_interpretation_analyzing_trends', '46_impact_extreme_outlier_mean_vs_median', '47_misleading_graphs_truncated_vertical_axis', '48_misleading_charts_uneven_irregular_interval_spacing', '49_misleading_charts_3d_perspective_distortion_pie', '51_comparative_decision_making_using_mean_dispersion', '52_comprehensive_data_evaluation_synthesizing_number_summary'])
_AUTO1_DOMAIN = 'Mathematical Literacy'
_AUTO1_ENTROPY_WIRED = True

def _auto1_wrap_gen(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None and args and isinstance(args[0], int):
            _seed = args[0]
        _res = _orig_fn(*args, **kwargs)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _idx, _q in enumerate(_res['questions']):
                    if isinstance(_q, dict) and str(_q.get('subskill') or _q.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                        _auto1_apply_sa_ctx(_q, (_seed if _seed is not None else 101) + _idx, _AUTO1_DOMAIN)
            elif str(_res.get('subskill') or _res.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                _auto1_apply_sa_ctx(_res, _seed if _seed is not None else 101, _AUTO1_DOMAIN)
        elif isinstance(_res, list):
            for _idx, _q in enumerate(_res):
                if isinstance(_q, dict) and str(_q.get('subskill') or _q.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                    _auto1_apply_sa_ctx(_q, (_seed if _seed is not None else 101) + _idx, _AUTO1_DOMAIN)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = _orig_fn
    return _wrapped
generate = _auto1_wrap_gen(generate)

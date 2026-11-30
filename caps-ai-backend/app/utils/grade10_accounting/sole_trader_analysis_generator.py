"""Grade 10 Accounting Term 3 Topic 1: Analysis and Interpretation of Financial Statements of a Sole Trader.

Orchestrates 50 distinct semantic question archetypes across:
- Profitability & Operating Efficiency (01–10):
  * 01: Gross profit on sales percentage (% Gross margin on turnover)
  * 02: Gross profit on cost of sales percentage (% Mark-up achieved)
  * 03: Mark-up vs Margin mathematical relationship and conversion
  * 04: Deviation from budgeted mark-up diagnostic analysis (trade discounts, theft, wastage)
  * 05: Operating expenses on sales percentage (Expense ratio control)
  * 06: Operating profit on sales percentage (Trading operational efficiency)
  * 07: Net profit on sales percentage (Bottom-line profit margin)
  * 08: Diagnostic evaluation of major expense increases (Rent, salaries, advertising)
  * 09: Comparison of profitability indicators over consecutive financial years
  * 10: Remedial strategies to improve profitability and control overheads
- Liquidity Management & Working Capital (11–20):
  * 11: Concept and purpose of liquidity evaluation for sole traders
  * 12: Current ratio calculation (Current Assets : Current Liabilities)
  * 13: Current ratio evaluation against recommended norm (2 : 1)
  * 14: Acid-test ratio calculation ((Current Assets - Trading Stock) : Current Liabilities)
  * 15: Acid-test ratio evaluation against recommended norm (1 : 1)
  * 16: Diagnostic comparison between Current ratio and Acid-test ratio (Overstocking risks)
  * 17: Impact of excessive bank overdraft on liquidity and cash flow strain
  * 18: Impact of delayed debtors collection and poor credit policy on liquidity
  * 19: Remedial strategies to improve liquidity (Discounting, debt factoring, inventory control)
  * 20: Working Capital (Net Current Assets) calculation and liquidity correlation
- Solvency & Financial Stability (21–30):
  * 21: Concept and definition of solvency (Total Assets vs Total Liabilities)
  * 22: Solvency ratio calculation (Total Assets : Total Liabilities)
  * 23: Solvency ratio evaluation against recommended benchmark norm (> 1 : 1 / > 2 : 1)
  * 24: Technical insolvency versus legal bankruptcy (Total Liabilities exceeding Total Assets)
  * 25: Solvency vs Liquidity contrast (Long-term survival vs short-term bill payments)
  * 26: Diagnostic scenario: Solvent business facing liquidation due to acute cash crisis
  * 27: Diagnostic scenario: Liquid business with negative long-term solvency
  * 28: Impact of mortgage bonds and long-term liabilities on financial stability
  * 29: Impact of asset revaluations and accumulated depreciation on solvency
  * 30: Remedial strategies to restore solvency (Owner equity injection, debt restructuring)
- Return on Owner's Equity & Risk Profile (31–40):
  * 31: Return on Owner's Equity (ROE) calculation ((Net Profit / Average Equity) x 100)
  * 32: Average Owner's Equity calculation ((Beginning Equity + Ending Equity) / 2)
  * 33: Comparison of ROE against external benchmarks (Fixed deposit interest, inflation)
  * 34: Evaluating owner satisfaction considering risk, effort, and opportunity cost
  * 35: Impact of owner's excessive drawings on ROE and business capitalization
  * 36: Impact of additional capital contributions on ROE and growth capacity
  * 37: Financial gearing / debt-equity ratio concept (Non-Current Liabilities : Owner's Equity)
  * 38: Positive financial gearing (Return on capital exceeds cost of borrowed funds)
  * 39: Negative financial gearing (Cost of borrowing exceeds return on investment)
  * 40: Financial risk assessment of borrowing funds for expansion in a sole trader
- Comprehensive Analysis, Trend Evaluation & Management Advisory (41–50):
  * 41: Horizontal trend analysis: Percentage changes in line items across financial periods
  * 42: Vertical analysis / Common-size statements: Expressing line items as % of turnover
  * 43: Diagnostic evaluation of declining net profit despite expanding sales revenue
  * 44: Cash flow vs Net profit paradox (Profitable firm suffering cash deficit)
  * 45: Comparison of credit terms: Debtors collection period vs Creditors payment period
  * 46: Evaluating risks of slow-moving inventory and excessive holding costs
  * 47: Advisory report to sole trader on operational performance and financial health
  * 48: Commercial bank loan evaluation: Assessing sole trader creditworthiness
  * 49: Diagnostic evaluation of overtrading (Rapid sales growth straining capital base)
  * 50: Comprehensive master analysis case integrating profitability, liquidity, solvency, and ROE

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_accounting.sole_trader_analysis_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade10_accounting.sole_trader_analysis_archetypes_26_50 import (
    BUILDERS_26_50,
    SUBSKILLS_26_50,
)

BUILDERS: Dict[str, Any] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(SUBSKILLS)
ARCHETYPES: List[str] = list(SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {
    f"subskill_{i+1}": name for i, name in enumerate(SUBSKILLS)
}

# Legacy mappings for backward compatibility
LEGACY_ALIASES["profitability_ratios_table"] = SUBSKILLS[0]                 # 01_gross_profit_on_sales_percentage
LEGACY_ALIASES["liquidity_ratios_table"] = SUBSKILLS[11]                     # 12_current_ratio_calculation
LEGACY_ALIASES["solvency_ratio_and_net_assets"] = SUBSKILLS[21]              # 22_solvency_ratio_calculation
LEGACY_ALIASES["return_on_owners_equity"] = SUBSKILLS[30]                    # 31_return_on_owners_equity_formula
LEGACY_ALIASES["profitability_and_markup_commentary"] = SUBSKILLS[3]         # 04_deviation_from_budgeted_markup_analysis
LEGACY_ALIASES["liquidity_and_working_capital_commentary"] = SUBSKILLS[15]   # 16_high_current_ratio_vs_poor_acid_test_overstocking
LEGACY_ALIASES["comprehensive_sole_trader_financial_analysis"] = SUBSKILLS[49] # 50_comprehensive_financial_analysis_master_problem

# Elementary aliases
LEGACY_ALIASES["elementary_profitability"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_markup"] = SUBSKILLS[1]
LEGACY_ALIASES["elementary_markup_margin_conversion"] = SUBSKILLS[2]
LEGACY_ALIASES["elementary_operating_expenses"] = SUBSKILLS[4]
LEGACY_ALIASES["elementary_operating_profit"] = SUBSKILLS[5]
LEGACY_ALIASES["elementary_net_profit"] = SUBSKILLS[6]
LEGACY_ALIASES["elementary_current_ratio"] = SUBSKILLS[11]
LEGACY_ALIASES["elementary_acid_test_ratio"] = SUBSKILLS[13]
LEGACY_ALIASES["elementary_solvency_ratio"] = SUBSKILLS[21]
LEGACY_ALIASES["elementary_roe"] = SUBSKILLS[30]
LEGACY_ALIASES["elementary_average_equity"] = SUBSKILLS[31]
LEGACY_ALIASES["elementary_gearing"] = SUBSKILLS[36]
LEGACY_ALIASES["elementary_working_capital"] = SUBSKILLS[19]


def _mask_svg_target_value(d_spec, ans_val):
    """Masks the active question's exact target answer inside the SVG <text> node at source."""
    if not ans_val or not d_spec:
        return d_spec
    import re as _re
    ans_s = str(ans_val).strip()
    if len(ans_s) < 3:
        return d_spec
    svg_s = d_spec.get("svg") if isinstance(d_spec, dict) else (d_spec if isinstance(d_spec, str) else "")
    if not svg_s or "<svg" not in svg_s:
        return d_spec
    pat = _re.compile(r"(<text[^>]*>\s*)" + _re.escape(ans_s) + r"(\s*</text>)", _re.IGNORECASE)
    if pat.search(svg_s):
        new_svg = pat.sub(r"\1?\2", svg_s)
        if isinstance(d_spec, dict):
            return {**d_spec, "svg": new_svg}
        return new_svg
    return d_spec


def _resolve_subskill(subskill: Optional[str], seed: int) -> str:
    """Resolves subskill string or aliases into a canonical registered subskill key."""
    if subskill is not None and subskill in LEGACY_ALIASES:
        return LEGACY_ALIASES[subskill]
    if subskill is not None and subskill in BUILDERS:
        return subskill
    r = random.Random(seed)
    return r.choice(SUBSKILLS)


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Central entry point complying with the 6-pillar contract."""
    r = random.Random(seed)
    actual_seed = seed if seed is not None else r.randint(1, 1_000_000_000)

    chosen_subskill = _resolve_subskill(subskill, actual_seed)
    builder_fn = BUILDERS[chosen_subskill]

    question = builder_fn(actual_seed, mode=mode)
    question["difficulty"] = difficulty
    return question


def generate_batch(
    seed: int,
    count: int = 50,
    mode: str = "practice",
) -> List[Dict[str, Any]]:
    """Generates a batch of questions covering the full spectrum of subskills."""
    results: List[Dict[str, Any]] = []
    rng = random.Random(seed)
    for i in range(count):
        subskill = SUBSKILLS[i % len(SUBSKILLS)]
        item_seed = rng.randint(100, 999999)
        results.append(generate(subskill=subskill, seed=item_seed, mode=mode))
    return results


def generate_questions(
    count: int = 1,
    seed: Optional[int] = None,
    difficulty: str = "medium",
    subskill: Optional[str] = None,
    mode: str = "compound",
    **kwargs: Any,
) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility adapter for legacy multi-item calls."""
    if count == 1:
        return generate(subskill=subskill, difficulty=difficulty, mode=mode, seed=seed, **kwargs)
    return generate_batch(seed=seed or random.randint(1, 999999), count=count, mode=mode)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['25_solvency_vs_liquidity_contrast'])
_AUTO1_DOMAIN = 'Accounting'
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
generate_questions = _auto1_wrap_gen(generate_questions)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=10, topic_family='sole_trader_analysis')

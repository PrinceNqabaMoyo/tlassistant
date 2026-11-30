"""Grade 10 Accounting Term 1 Topic: Financial Information and GAAP Generator.

Orchestrates 50 distinct semantic question archetypes across:
- Algebraic Foundations of the Fundamental Accounting Equation:
  * A = OE + L, OE = A - L, L = A - OE missing variable calculations
  * Net working capital calculation (Current Assets - Current Liabilities)
  * Owner's equity composition & closing balance determination
  * Financial ratios: Solvency ratio, Current ratio (2:1 norm), Acid-test ratio (1:1 norm), Return on Equity (ROE)
  * Multi-period equation equilibrium reconciliation at year-end
- Transaction Analysis on the Accounting Equation (Two-fold double entry):
  * Capital contributions: in cash and fixed assets
  * Cash purchases: fixed assets and trading stock
  * Cash and credit sales with cost of sales (two-fold entry)
  * Credit purchases: trading stock and equipment
  * Operating expenses paid and operating incomes received
  * Debtor receipts with discount allowed
  * Creditor payments with discount received
  * Owner drawings of cash and drawings of trading stock (at cost price)
  * Bad debts written off as irrecoverable
- Classification of Accounting Elements:
  * Non-current vs Current Assets (operating lifespan > 12 months vs <= 12 months)
  * Order of liquidity ladder (Trading Stock -> Debtors -> Bank -> Cash Float -> Petty Cash)
  * Non-current vs Current Liabilities (12-month debt maturity rule)
  * Owner's Equity components (Capital, Incomes, Expenses, Drawings)
  * Capital Expenditure (capitalized, depreciated) vs Operating Expenditure (expensed immediately)
  * Trading stock (merchandise for resale) vs Consumable stores on hand
  * Debtors Control (Asset receivable) vs Creditors Control (Liability payable)
  * Fixed Asset register concepts (Historical cost, Accumulated depreciation, Carrying value)
  * Operating income vs Capital contribution
  * Financial structure: Debt vs Equity financing
- Users of Financial Information and Specific Informational Needs:
  * Internal users: Owner (ROE, solvency, drawings sustainability), Managers (budgets, cost control), Employees & Unions (job security, fair wages)
  * External users: SARS (taxable income, VAT compliance), Commercial banks (solvency, liquidity collateral), Trade creditors (30-day liquidity), Prospective buyers (sustainable earnings valuation)
- Qualitative Characteristics & GAAP Synthesis:
  * Fundamental characteristics: Relevance (predictive/confirmatory value, materiality) & Faithful representation (complete, neutral, free from error)
  * Enhancing characteristics: Comparability, Verifiability (source documents), Timeliness, Understandability
  * GAAP principles: Historical Cost Principle, Prudence (lower of cost or NRV), Business Entity Rule
  * Comprehensive accounting equation simulation synthesizing multi-transaction effects

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_accounting.financial_info_concepts_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade10_accounting.financial_info_concepts_archetypes_26_50 import (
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
# Legacy 6-subskill mappings for backward compatibility
LEGACY_ALIASES["users_of_financial_information"] = SUBSKILLS[35]  # 36_users_financial_information_sole_proprietor_owner
LEGACY_ALIASES["qualitative_characteristics"] = SUBSKILLS[42]     # 43_qualitative_characteristics_relevance_and_materiality
LEGACY_ALIASES["business_forms_and_sectors"] = SUBSKILLS[0]       # 01_accounting_equation_solve_missing_oe
LEGACY_ALIASES["accounting_elements_classification"] = SUBSKILLS[25]  # 26_classification_non_current_vs_current_assets
LEGACY_ALIASES["capital_vs_operating_expenditure"] = SUBSKILLS[29]    # 30_classification_capital_vs_operating_expenditure
LEGACY_ALIASES["gaap_in_financial_reporting"] = SUBSKILLS[47]        # 48_gaap_synthesis_historical_cost_principle

# Elementary aliases
LEGACY_ALIASES["elementary_accounting_equation"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_working_capital"] = SUBSKILLS[3]
LEGACY_ALIASES["elementary_transaction_analysis"] = SUBSKILLS[10]
LEGACY_ALIASES["elementary_sales_cost_of_sales"] = SUBSKILLS[14]
LEGACY_ALIASES["elementary_element_classification"] = SUBSKILLS[25]
LEGACY_ALIASES["elementary_liquidity_ladder"] = SUBSKILLS[26]
LEGACY_ALIASES["elementary_users_financial_info"] = SUBSKILLS[35]
LEGACY_ALIASES["elementary_qualitative_characteristics"] = SUBSKILLS[42]
LEGACY_ALIASES["elementary_gaap_principles"] = SUBSKILLS[47]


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
_AUTO1_STATIC_SUBSKILLS = set(['43_qualitative_characteristics_relevance_and_materiality', '44_qualitative_characteristics_faithful_representation'])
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
wrap_accounting_module_exports(globals(), grade=10, topic_family='financial_info_concepts')

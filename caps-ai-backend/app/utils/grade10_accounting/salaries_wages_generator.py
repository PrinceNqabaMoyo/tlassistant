"""Grade 10 Accounting Term 2 Topic 3: Salaries and Wages Journal Generator.

Orchestrates 50 distinct semantic question archetypes across:
- Fundamental Concepts, Definitions & Salary Scales:
  * 01: Glossary distinction: Salary (monthly, permanent) vs Wage (weekly, hourly)
  * 02: Employer vs Employee definitions and contractual responsibilities
  * 03: Gross Salary calculation from annual remuneration package (Annual / 12)
  * 04: Salary scales/notches progression (Start x Inc1 - Barrier x Inc2 - Ceiling)
  * 05: Pro-rata salary calculations for mid-month commencement or departure
  * 06: Thirteenth cheque / annual bonus calculation (percentage of basic salary)
  * 07: Salary advice / payslip architecture (Gross, deductions, net, contributions)
  * 08: Wage calculations: ordinary hours (40 hrs/week) at normal hourly rate
  * 09: Overtime wage calculations: 1.5x weekday rate and 2.0x Sunday/holiday rate
  * 10: Piecework and production-incentive wage calculations
- Statutory Deductions & Contributions:
  * 11: PAYE (Pay-As-You-Earn) income tax deduction via SARS monthly tables
  * 12: SITE (Standard Income Tax on Employees) historical role and annual reconciliation
  * 13: Unemployment Insurance Fund (UIF) employee deduction (1% of gross remuneration)
  * 14: UIF employer contribution (1% matching contribution on behalf of employee)
  * 15: Skills Development Levy (SDL: 1% employer-only contribution to SARS)
  * 16: SARS as a creditor: monthly combined liability for PAYE + UIF + SDL
  * 17: SARS payment deadline: EMP201 submitted by 7th of following month
  * 18: Compensation for Occupational Injuries & Diseases (COIDA) employer assessment
  * 19: Distinguishing statutory compulsory deductions from voluntary deductions
  * 20: Total Cost of Employment (TCOE) to business: Gross + Employer Contributions
- Non-Statutory / Voluntary Deductions & Contributions:
  * 21: Pension Fund employee deduction: fixed percentage of basic salary
  * 22: Pension Fund employer contribution: matching or weighted ratio
  * 23: Provident Fund vs Pension Fund (lump sum vs compulsory retirement annuity)
  * 24: Medical Aid employee deduction: scheme tier for member + dependents
  * 25: Medical Aid employer contribution: employer subsidy (e.g. 1:1 or 60/40)
  * 26: Trade union dues stop order (Subscriptions deducted and remitted to trade unions)
  * 27: Group life insurance deduction (Employee deduction and employer policy contribution)
  * 28: Staff social club deductions (Voluntary social, sports, or tea fund deductions)
  * 29: Garnishee / Emolument attachment order (Court-mandated debt deduction to attorneys)
  * 30: Net salary calculation formula (Gross Salary less Total Deductions = Net Take-Home Pay)
- Salaries Journal & Wages Journal Multi-Column Structure:
  * 31: Salaries Journal multi-column layout (Gross, PAYE, UIF, Pension, Medical, Total Ded, Net)
  * 32: Salaries Journal employer contributions (Pension, Medical, UIF, SDL, Total Contributions)
  * 33: Salaries Journal cross-balancing (Gross Salary = Net Salaries + Total Deductions)
  * 34: Wages Journal layout and hours (Ordinary, Overtime 1.5x, Overtime 2.0x, Gross, Net)
  * 35: Wage envelopes coin denotation (Banknote and coin denomination breakdown for cash wages)
  * 36: Posting Salaries Journal to General Ledger (Monthly debit and credit posting schedule)
  * 37: Creditors for Salaries liability (Recognizing current liability for unpaid net salaries)
  * 38: CPJ payment of net salaries via EFT (Bank credit and Creditors for Salaries debit)
  * 39: CPJ cashing wage cheque (Cheque drawn to cash for physical wage envelope distribution)
  * 40: Unclaimed wages accounting (Redepositing cash in Bank and recording Unclaimed Wages liability)
- General Ledger Postings, Financial Statements & Internal Control:
  * 41: General Ledger Salaries expense account (Debited with TOTAL Gross Salaries, not net)
  * 42: General Ledger contributions expense accounts (Separate nominal debit accounts)
  * 43: General Ledger benefit funds creditors (Current liabilities for SARS, Pension, Medical)
  * 44: CPJ settling benefit funds and SARS (Clearing liabilities with monthly EFT payments)
  * 45: Accounting equation for Salaries Journal (Assets = 0, OE = -Gross -Contrib, L = +Net +Ded +Contrib)
  * 46: Accounting equation for CPJ salary payment (Assets = -Bank, OE = 0, Liabilities = -Net)
  * 47: Financial Statement disclosure of staff costs (Note 1 Operating Expenses / Staff Costs)
  * 48: Internal control over payroll segregation (HR appointment vs timekeeping vs payroll vs payment)
  * 49: Preventing ghost workers and fraud (Biometrics, physical payout verification, supervisory sign-offs)
  * 50: Comprehensive Salaries and Wages master problem (End-to-end multi-employee journal and ledger)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_accounting.salaries_wages_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade10_accounting.salaries_wages_archetypes_26_50 import (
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
LEGACY_ALIASES["glossary_matching"] = SUBSKILLS[0]            # 01_glossary_salary_vs_wage
LEGACY_ALIASES["salary_scale"] = SUBSKILLS[3]                 # 04_salary_scales_notches_progression
LEGACY_ALIASES["gross_wage"] = SUBSKILLS[7]                   # 08_basic_wage_hourly_calculation
LEGACY_ALIASES["deductions"] = SUBSKILLS[10]                  # 11_paye_income_tax_deduction
LEGACY_ALIASES["employer_contributions"] = SUBSKILLS[13]      # 14_uif_employer_contribution_rate
LEGACY_ALIASES["salary_journal"] = SUBSKILLS[30]              # 31_salaries_journal_multicolumn_layout
LEGACY_ALIASES["wage_journal"] = SUBSKILLS[33]                # 34_wages_journal_layout_and_hours
LEGACY_ALIASES["general_ledger"] = SUBSKILLS[40]              # 41_general_ledger_salaries_expense_account
LEGACY_ALIASES["ethics"] = SUBSKILLS[48]                      # 49_preventing_ghost_workers_and_fraud
LEGACY_ALIASES["table_rows"] = SUBSKILLS[30]
LEGACY_ALIASES["prefixed_row"] = SUBSKILLS[30]
LEGACY_ALIASES["answer_part_hints"] = SUBSKILLS[0]

# Elementary aliases
LEGACY_ALIASES["elementary_salary_vs_wage"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_salary_scale"] = SUBSKILLS[3]
LEGACY_ALIASES["elementary_hourly_wage"] = SUBSKILLS[7]
LEGACY_ALIASES["elementary_overtime"] = SUBSKILLS[8]
LEGACY_ALIASES["elementary_paye_tax"] = SUBSKILLS[10]
LEGACY_ALIASES["elementary_uif_contributions"] = SUBSKILLS[13]
LEGACY_ALIASES["elementary_sdl_levy"] = SUBSKILLS[14]
LEGACY_ALIASES["elementary_tcoe"] = SUBSKILLS[19]
LEGACY_ALIASES["elementary_pension"] = SUBSKILLS[20]
LEGACY_ALIASES["elementary_medical_aid"] = SUBSKILLS[23]
LEGACY_ALIASES["elementary_net_salary"] = SUBSKILLS[29]
LEGACY_ALIASES["elementary_salaries_journal"] = SUBSKILLS[30]
LEGACY_ALIASES["elementary_wages_journal"] = SUBSKILLS[33]
LEGACY_ALIASES["elementary_accounting_equation"] = SUBSKILLS[44]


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
_AUTO1_STATIC_SUBSKILLS = set(['12_site_tax_system_definition', '18_coida_workmens_compensation', '49_preventing_ghost_workers_and_fraud'])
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
wrap_accounting_module_exports(globals(), grade=10, topic_family='salaries_wages')

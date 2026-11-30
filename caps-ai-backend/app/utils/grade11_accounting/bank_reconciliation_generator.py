"""Grade 11 Accounting Term 1 Topic 1: Bank Reconciliation.

Orchestrates 50 distinct semantic question archetypes across:
- Bank Reconciliation Principles & Dual Perspective (01–10):
  * 01: Definition and primary objectives of bank reconciliation (internal control, error detection, fraud deterrence).
  * 02: The dual perspective: Business Bank Account (Asset: Dr +, Cr -) vs Bank's books (Liability: Cr +, Dr -).
  * 03: Causes of differences between Bank Account and Bank Statement: Timing differences vs Errors/Omissions.
  * 04: Timing differences: Outstanding deposits made by business not yet credited by bank.
  * 05: Timing differences: Outstanding cheques / EFT payments issued by business not yet presented or cleared.
  * 06: Bank charges: monthly service fees, transaction fees, cash deposit fees, cash handling charges.
  * 07: Interest on current bank account: interest received on credit balance vs interest charged on bank overdraft.
  * 08: Direct deposits / electronic transfers into bank account by customers without prior notification.
  * 09: Automatic regular bank debits: stop orders (fixed amount, e.g. insurance) vs debit orders (variable amount, e.g. electricity).
  * 10: Dishonoured cheques: 'Refer to Drawer' (RD / R/D) cheques received from debtors and returned by bank.
- Cash Receipts Journal (CRJ) & Cash Payments Journal (CPJ) Updating (11–20):
  * 11: Updating CRJ: recording direct electronic deposits by trade debtors (Credit Debtors Control).
  * 12: Updating CRJ: recording investment dividends and fixed deposit interest credited directly by bank.
  * 13: Updating CRJ: cancelling stale cheques (cheques unpresented after 6 months: Debit Bank, Credit original expense/creditor).
  * 14: Updating CRJ: correcting over-stated payments previously recorded in CPJ.
  * 15: Updating CPJ: recording monthly bank service fees and electronic transaction charges.
  * 16: Updating CPJ: recording interest charged on bank overdraft facility.
  * 17: Updating CPJ: recording stop orders paid by bank (insurance premiums, loan installments).
  * 18: Updating CPJ: recording debit orders paid by bank (municipal accounts, telephone, security services).
  * 19: Updating CPJ: recording dishonoured (RD) customer cheques and writing back any discount allowed.
  * 20: Updating CPJ: correcting under-stated payments previously recorded in CPJ.
- Bank Account in the General Ledger: Balancing & Overdraft (21–30):
  * 21: Posting updated CRJ and CPJ totals to Bank Account in General Ledger.
  * 22: Balancing the Bank Account at month-end: determining favourable balance (Balance c/d on Credit, Balance b/d on Debit [Current Asset]).
  * 23: Balancing the Bank Account in an overdraft position: unfavourable balance (Balance c/d on Debit, Balance b/d on Credit [Current Liability]).
  * 24: Interpreting conflicting balances: Bank Account in debit while Bank Statement in overdraft (or vice versa).
  * 25: Impact of electronic banking (online banking / real-time EFT) on traditional clearing lag.
  * 26: The Accounting Equation analysis of bank reconciliation journal entries (Assets, Equity, Liabilities).
  * 27: Correction of business bookkeeping errors in cash journals (e.g. transposition errors, wrong column posting).
  * 28: Correction of business errors where payment was posted as a receipt (or vice versa).
  * 29: Re-establishing debtor liabilities after cheque dishonour (Debit Debtors Control, Credit Bank; reverse discount in GJ).
  * 30: Evaluating bank overdraft facility limits and interest charges.
- Bank Reconciliation Statement (BRS) Architecture & Mechanics (31–40):
  * 31: Purpose and format of Bank Reconciliation Statement (compiled by business, not bank!).
  * 32: Starting with Balance as per Bank Statement: Favourable balance (Credit column) vs Overdraft balance (Debit column).
  * 33: Recording Outstanding Deposits: entered in the Credit column of the BRS.
  * 34: Recording Outstanding Cheques / Outstanding EFT payments: entered in the Debit column of the BRS.
  * 35: Stale cheques treatment in BRS: why cheques older than 6 months must be removed from BRS and cancelled in CRJ.
  * 36: Post-dated cheques received from debtors: kept in cash drawer until due date (not in BRS, not in CRJ until matured).
  * 37: Post-dated cheques issued to creditors: recorded in CPJ on date issued, listed as outstanding cheque in BRS until presented.
  * 38: Correction of Bank Errors: bank incorrectly debited our account with another client's cheque (Credit in BRS).
  * 39: Correction of Bank Errors: bank incorrectly credited our account with another firm's deposit (Debit in BRS).
  * 40: Balancing the BRS: calculating final balancing figure and verifying perfect agreement with General Ledger Bank Account.
- Internal Control, Fraud Prevention & Master Integration (41–50):
  * 41: The principle of segregation of duties in cash management (cashier depositing funds vs accountant reconciling bank).
  * 42: Identifying rolling cash theft / teeming and lading by comparing deposit dates on CRJ slips with Bank Statement dates.
  * 43: Delayed banking risk: identifying cash held on premises over weekends and investigating delayed deposit entries.
  * 44: Independent supervisory sign-off: senior manager or internal auditor reviewing and signing off monthly BRS.
  * 45: Evaluating internal controls over cheque payments: consecutive cheque numbers, two authorized signatories, no pre-signed blank cheques.
  * 46: Evaluating internal controls over electronic funds transfers (EFT): dual authorization tokens, multi-factor authentication, payee confirmation.
  * 47: Diagnostic audit case: detecting unauthorized debit orders and fraudulent account debits.
  * 48: Diagnostic audit case: tracing outstanding items from previous month's BRS to verify clearance or carry forward.
  * 49: Reporting bank balances in the Balance Sheet / Statement of Financial Position (Cash and cash equivalents vs Current liabilities).
  * 50: Comprehensive Bank Reconciliation Master Problem: comparing preliminary cash journals with bank statement, updating CRJ/CPJ, posting Bank ledger, compiling BRS, and reporting discrepancies.

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_accounting.bank_reconciliation_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade11_accounting.bank_reconciliation_archetypes_26_50 import (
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
LEGACY_ALIASES["bank"] = SUBSKILLS[0]                                            # 01_definition_and_objectives_of_bank_reconciliation
LEGACY_ALIASES["bank_reconciliation"] = SUBSKILLS[0]
LEGACY_ALIASES["reconciliation"] = SUBSKILLS[0]
LEGACY_ALIASES["dual_perspective"] = SUBSKILLS[1]                                # 02_dual_perspective_business_bank_vs_bank_statement
LEGACY_ALIASES["timing_differences"] = SUBSKILLS[2]                              # 03_causes_of_differences_timing_vs_errors
LEGACY_ALIASES["outstanding_deposits"] = SUBSKILLS[3]                            # 04_timing_differences_outstanding_deposits
LEGACY_ALIASES["outstanding_cheques"] = SUBSKILLS[4]                             # 05_timing_differences_outstanding_cheques_eft
LEGACY_ALIASES["bank_charges"] = SUBSKILLS[5]                                    # 06_bank_charges_classification_and_verification
LEGACY_ALIASES["bank_interest"] = SUBSKILLS[6]                                   # 07_interest_on_current_account_vs_overdraft_interest
LEGACY_ALIASES["direct_deposits"] = SUBSKILLS[7]                                 # 08_direct_deposits_by_debtors_and_third_parties
LEGACY_ALIASES["stop_orders_debit_orders"] = SUBSKILLS[8]                         # 09_automatic_bank_debits_stop_orders_vs_debit_orders
LEGACY_ALIASES["dishonoured_cheques"] = SUBSKILLS[9]                             # 10_dishonoured_cheques_refer_to_drawer_rd
LEGACY_ALIASES["crj_updating"] = SUBSKILLS[10]                                   # 11_updating_crj_direct_deposits_from_debtors
LEGACY_ALIASES["stale_cheques"] = SUBSKILLS[12]                                  # 13_updating_crj_cancelling_stale_cheques
LEGACY_ALIASES["cpj_updating"] = SUBSKILLS[14]                                   # 15_updating_cpj_monthly_bank_service_fees
LEGACY_ALIASES["overdraft_interest"] = SUBSKILLS[15]                             # 16_updating_cpj_interest_on_bank_overdraft
LEGACY_ALIASES["posting_bank_account"] = SUBSKILLS[20]                           # 21_posting_updated_crj_and_cpj_totals_to_bank_account
LEGACY_ALIASES["balancing_bank"] = SUBSKILLS[21]                                 # 22_balancing_bank_account_favourable_balance
LEGACY_ALIASES["overdraft_balancing"] = SUBSKILLS[22]                            # 23_balancing_bank_account_overdraft_unfavourable
LEGACY_ALIASES["accounting_equation_bank"] = SUBSKILLS[25]                       # 26_accounting_equation_analysis_of_bank_adjustments
LEGACY_ALIASES["brs_statement"] = SUBSKILLS[30]                                  # 31_purpose_and_format_of_bank_reconciliation_statement
LEGACY_ALIASES["brs_balancing"] = SUBSKILLS[39]                                  # 40_balancing_the_brs_agreeing_with_general_ledger_bank
LEGACY_ALIASES["segregation_of_duties"] = SUBSKILLS[40]                          # 41_segregation_of_duties_in_cash_and_bank_management
LEGACY_ALIASES["teeming_and_lading"] = SUBSKILLS[41]                             # 42_detecting_rolling_cash_theft_teeming_and_lading
LEGACY_ALIASES["eft_internal_control"] = SUBSKILLS[45]                           # 46_internal_controls_over_electronic_funds_transfers_eft
LEGACY_ALIASES["master_reconciliation"] = SUBSKILLS[49]                          # 50_comprehensive_bank_reconciliation_master_case

# Elementary aliases
LEGACY_ALIASES["elementary_bank_principles"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_dual_perspective"] = SUBSKILLS[1]
LEGACY_ALIASES["elementary_outstanding_deposit"] = SUBSKILLS[3]
LEGACY_ALIASES["elementary_outstanding_cheque"] = SUBSKILLS[4]
LEGACY_ALIASES["elementary_crj_updating"] = SUBSKILLS[10]
LEGACY_ALIASES["elementary_cpj_updating"] = SUBSKILLS[14]
LEGACY_ALIASES["elementary_bank_ledger"] = SUBSKILLS[21]
LEGACY_ALIASES["elementary_brs_statement"] = SUBSKILLS[30]
LEGACY_ALIASES["elementary_internal_control"] = SUBSKILLS[40]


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


def generate_bank_reconciliation_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper specifically matching g11_acct_recon signature."""
    return generate_questions(**kwargs)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['31_purpose_and_format_of_bank_reconciliation_statement'])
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
wrap_accounting_module_exports(globals(), grade=11, topic_family='reconciliation')

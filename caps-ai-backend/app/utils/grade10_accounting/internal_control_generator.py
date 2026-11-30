"""Grade 10 Accounting Term 2 Topic 2: Internal Control Generator.

Orchestrates 50 distinct semantic question archetypes across:
- Internal Control Foundations, Objectives & Principles:
  * 01: Concept definition (Internal + Control = management actions for efficiency and maximum profit)
  * 02: Universal responsibility (Shared responsibility of all employees, not solely managers/owners)
  * 03: Four-step control process cycle (1. Set Objectives -> 2. Information Gathering -> 3. Analysis -> 4. Action)
  * 04: Setting operational objectives (Defining short-term and long-term performance targets)
  * 05: Information gathering (Identifying business strengths and shortcomings)
  * 06: Analysis of operational shortcomings (Probing causes of waste, fuel overruns, bottlenecks)
  * 07: Corrective action implementation (Executing immediate remedial control protocols)
  * 08: Division / Segregation of duties principle (Authorizing, Custody, Recording, Reconciliation)
  * 09: Preventing fraud, theft, and collusion (Job rotation, mandatory leave, surprise audits)
  * 10: Cost-benefit principle of internal control (Control cost must not exceed economic risk prevented)
- Stock / Inventory Control:
  * 11: Stock physical security & storage (Weatherproof warehousing, locked storerooms, CCTV)
  * 12: Comprehensive stock insurance coverage (Protection against fire, storm, flood, burglary, transit)
  * 13: Accurate inventory record-keeping (Continuous perpetual stock sheets / inventory ledger cards)
  * 14: Stock issue requisitions & authorization (Formal requisition documents signed before release)
  * 15: Maintaining optimum inventory levels (Balancing stockouts vs excessive holding costs)
  * 16: Regular physical stocktaking procedures (Independent count teams, blind count sheets)
  * 17: Investigating stock discrepancies (Theft/shrinkage, damage/spoilage vs clerical errors)
  * 18: Accounting for inventory deficit (Debit Trading Stock Deficit expense, Credit Trading Stock)
  * 19: Quality inspection & returns tracking (Inspecting deliveries, tracking packaging defects)
  * 20: Seasonal inventory planning (Forecasting seasonal demand peaks, managing supplier lead times)
- Cash Control (Receipts, Banking, Payments, and Petty Cash):
  * 21: Cash receipts control (Cash registers with locked audit rolls, immediate receipt issuance)
  * 22: Prompt and intact daily banking (Banking all cash takings intact; zero payments from till)
  * 23: Segregation of cashier vs ledger clerk (Cashier collecting funds never posts to ledgers)
  * 24: Electronic Funds Transfer (EFT) dual authorization (Dual approval tokens / password holders)
  * 25: Cheque payment controls & signatories (Consecutively numbered cheques, two signatures, no blank cheques)
  * 26: Petty cash imprest system (Fixed float amount, authorized vouchers with supporting slips)
  * 27: Cash float daily verification (Daily till float counts before trade begins)
  * 28: Safe custody and cash-in-transit (Drop safes, delay time-locks, armed CIT services)
  * 29: Bank reconciliation detective control (Monthly independent reconciliation by non-cashier)
  * 30: Surprise unannounced cash counts (Unannounced inspection of registers and petty cash box)
- Debtors & Creditors Controls:
  * 31: Debtors credit vetting and screening (Credit bureau checks, trade references)
  * 32: Debtors credit limits and payment terms (Enforcing limits, strict 30-day terms)
  * 33: Monthly debtor statement dispatch (Timely mailing/emailing to enable prompt verification)
  * 34: Debtors age analysis monitoring (Tracking Current, 30d, 60d, 90d, 120+ days)
  * 35: Debt collection procedures and penalties (Reminders, letters of demand, interest, attorneys)
  * 36: Prompt settlement discount incentives (Offering discounts to accelerate cash collections)
  * 37: Creditor procurement vetting (Approved supplier list, competitive bidding/quotes)
  * 38: Three-way matching control (Verifying Purchase Order, Goods Received Note, Supplier Invoice)
  * 39: Monthly creditor statement reconciliation (Reconciling supplier statement against Creditors Ledger)
  * 40: Optimizing creditor settlement discounts (Securing early payment discounts while managing cash)
- Fixed Assets, Consumables & Systems Governance:
  * 41: Fixed Asset Register maintenance (Serial numbers, location, purchase date, cost, depreciation rate)
  * 42: Physical asset tagging and verification (Barcode/RFID tagging, physical count against register)
  * 43: Asset maintenance and servicing (Preserving operating capacity and vehicle roadworthiness)
  * 44: Asset disposal authorization (Formal management approval for scrapping/trade-in)
  * 45: Fixed asset insurance coverage (Adequate coverage for land, buildings, vehicles, equipment)
  * 46: Consumable stores control (Stationery, fuel, cleaning requisitions, preventing waste)
  * 47: Information technology controls (Strong passwords, role-based user access, MFA)
  * 48: Automated data backups (Daily cloud backups, offsite disaster recovery planning)
  * 49: Internal audit function (Independent operational reviews, surprise checks, compliance)
  * 50: Comprehensive diagnostic control audit (Identifying multi-area weaknesses & remediation)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_accounting.internal_control_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade10_accounting.internal_control_archetypes_26_50 import (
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
# Legacy 9-subskill mappings for backward compatibility
LEGACY_ALIASES["internal_control_definition"] = SUBSKILLS[0]       # 01_concept_definition_internal_control
LEGACY_ALIASES["control_processes"] = SUBSKILLS[2]                 # 03_control_process_cycle_four_steps
LEGACY_ALIASES["internal_control_matching_table"] = SUBSKILLS[7]   # 08_division_of_duties_principle
LEGACY_ALIASES["trading_stock_controls"] = SUBSKILLS[10]           # 11_stock_physical_security_and_storage
LEGACY_ALIASES["cash_and_petty_cash_controls"] = SUBSKILLS[20]     # 21_cash_receipts_cash_registers_and_receipts
LEGACY_ALIASES["debtors_controls"] = SUBSKILLS[30]                 # 31_debtors_credit_vetting_and_screening
LEGACY_ALIASES["creditors_controls"] = SUBSKILLS[37]               # 38_creditors_three_way_matching_control
LEGACY_ALIASES["fixed_assets_controls"] = SUBSKILLS[40]            # 41_fixed_assets_register_maintenance
LEGACY_ALIASES["consumables_controls"] = SUBSKILLS[45]             # 46_consumable_goods_stores_control

# Elementary aliases
LEGACY_ALIASES["elementary_control_definition"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_control_process"] = SUBSKILLS[2]
LEGACY_ALIASES["elementary_division_of_duties"] = SUBSKILLS[7]
LEGACY_ALIASES["elementary_stock_security"] = SUBSKILLS[10]
LEGACY_ALIASES["elementary_stocktaking"] = SUBSKILLS[15]
LEGACY_ALIASES["elementary_cash_banking"] = SUBSKILLS[21]
LEGACY_ALIASES["elementary_petty_cash"] = SUBSKILLS[25]
LEGACY_ALIASES["elementary_debtors_vetting"] = SUBSKILLS[30]
LEGACY_ALIASES["elementary_creditors_matching"] = SUBSKILLS[37]
LEGACY_ALIASES["elementary_fixed_assets"] = SUBSKILLS[40]
LEGACY_ALIASES["elementary_it_controls"] = SUBSKILLS[46]
LEGACY_ALIASES["elementary_diagnostic_audit"] = SUBSKILLS[49]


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

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=10, topic_family='internal_control')

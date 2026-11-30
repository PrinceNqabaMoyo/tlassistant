"""Grade 10 Accounting Term 4 Topic 2: Difference Between Financial and Managerial Accounting.

Orchestrates 50 distinct semantic question archetypes across:
- Fundamental Distinctions & Target Audience (01–10):
  * 01: Primary users of accounting information (External stakeholders vs Internal decision-makers)
  * 02: Purpose of reporting (Stewardship and compliance vs Planning, control, and decision-making)
  * 03: Time dimension (Historical past orientation vs Future projections and budgets)
  * 04: Legal requirement and statutory mandates (Mandatory compliance vs Voluntary management discretion)
  * 05: Governing standards (Strict GAAP/IFRS compliance vs Flexible internal utility)
  * 06: Information scope and aggregation (Enterprise-wide totals vs Granular segmental breakdowns)
  * 07: Verification and auditability (Objective audit trails vs Subjective management estimates)
  * 08: Reporting frequency and timeliness (Periodic with reporting lag vs Real-time continuous reports)
  * 09: Precision vs Timeliness trade-off (Exact balanced accuracy vs Fast actionable approximations)
  * 10: Types of reports produced (Financial statements vs Budgets, CVP charts, Variance reports)
- Managerial Cost Concepts & Classifications (11–20):
  * 11: Definition of Product Costing and resource sacrifice
  * 12: Direct Costs definition and physical traceability to cost objects
  * 13: Indirect Costs (Factory Overheads) definition and shared cost allocation
  * 14: Direct Material identification (Raw materials physically in finished products)
  * 15: Indirect Material identification (Operating supplies, consumables, and cleaning agents)
  * 16: Direct Labour identification (Wages of artisans and machine operators)
  * 17: Indirect Labour identification (Salaries of supervisors, storekeepers, and maintenance)
  * 18: Factory Overheads composition (Sum of indirect materials, indirect labour, rent, power, depr)
  * 19: Prime Cost calculation (Direct Material + Direct Labour)
  * 20: Total Cost of Production calculation (Prime Cost + Factory Overheads) and cost per unit
- Cost Behaviour Patterns: Fixed vs Variable (21–30):
  * 21: Variable costs definition and behavioural response to volume changes
  * 22: Fixed costs definition and behaviour in total vs per unit
  * 23: Unit cost behaviour paradox (Fixed cost per unit drops with volume; Variable cost per unit is constant)
  * 24: Semi-variable (mixed) costs structure (Fixed standing charge plus variable consumption charge)
  * 25: Cost behaviour classification drill across typical business expenses
  * 26: Linear total cost model: Total Cost = Fixed Cost + (Variable Cost per unit x Units)
  * 27: Cost projections at differing production levels
  * 28: High-Low method: separating mixed costs into fixed and variable components
  * 29: Relevant Range concept and boundaries of cost behaviour assumptions
  * 30: Step-fixed costs in capacity expansion
- Managerial Decision-Making Tools: CVP & Budgeting (31–40):
  * 31: Contribution Margin per unit (Selling Price per unit - Variable Cost per unit)
  * 32: Contribution Margin Ratio calculation ((Contribution per unit / Selling Price per unit) x 100)
  * 33: Break-Even Point (BEP) in units (Total Fixed Costs / Contribution per unit)
  * 34: Break-Even Point in Rands (BEP units x Selling Price per unit)
  * 35: Margin of Safety in units (Expected Sales - Break-Even Sales)
  * 36: Margin of Safety percentage ((Margin of Safety / Expected Sales) x 100)
  * 37: Target profit volume calculation ((Fixed Costs + Target Profit) / Contribution per unit)
  * 38: Cash flow forecasting vs Profit forecasting reconciliation
  * 39: Make or Buy decision analysis (Comparing relevant avoidable costs vs external purchase price)
  * 40: Special order pricing decision (Accepting incremental order when spare capacity exists)
- Performance Evaluation, Variance Control & Governance (41–50):
  * 41: Budgetary control cycle mechanics (Plan -> Execute -> Record -> Analyze -> Act)
  * 42: Calculating cost and revenue variances (Actual - Budgeted)
  * 43: Classifying variances: Favourable (F) vs Unfavourable (U)
  * 44: Investigating material cost variances (Price variance vs Quantity/Usage variance)
  * 45: Investigating labour cost variances (Rate/Overtime variance vs Worker efficiency variance)
  * 46: Investigating factory overhead spending variances (Utility tariffs, maintenance fees)
  * 47: Responsibility accounting centres (Cost Centre vs Profit Centre vs Investment Centre)
  * 48: Ethical dimensions in managerial accounting (Avoiding budgetary slack and distorted estimates)
  * 49: Integration of managerial cost records into annual Financial Statements (Stock & Cost of Sales)
  * 50: Comprehensive Financial vs Managerial Master Case with complete worked solutions

100% compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade10_accounting.financial_vs_managerial_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade10_accounting.financial_vs_managerial_archetypes_26_50 import (
    BUILDERS_26_50,
    SUBSKILLS_26_50,
)

BUILDERS: Dict[str, Callable[[int, str], Dict[str, Any]]] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

ARCHETYPE_KEYS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(ARCHETYPE_KEYS)
SUBSKILLS: List[str] = list(ARCHETYPE_KEYS)
VALID_SUBSKILLS: List[str] = list(ARCHETYPE_KEYS)

# Legacy aliases for backward compatibility with older test harnesses and stubs
LEGACY_ALIASES: Dict[str, str] = {
    f"subskill_{i+1}": name for i, name in enumerate(ARCHETYPE_KEYS)
}
LEGACY_ALIASES["financial_vs_managerial_comparison_table"] = "01_primary_users_internal_vs_external"
LEGACY_ALIASES["internal_vs_external_decision_makers"] = "02_purpose_of_reporting_stewardship_vs_decision_making"
LEGACY_ALIASES["historical_reports_vs_future_projections"] = "03_time_orientation_historical_vs_future_projections"
LEGACY_ALIASES["classifying_accounting_reports_table"] = "10_types_of_reports_produced_comparative_table"
LEGACY_ALIASES["case_study_financial_and_managerial_integration"] = "50_comprehensive_financial_vs_managerial_master_case"

# Elementary aliases
LEGACY_ALIASES["elementary_primary_users"] = "01_primary_users_internal_vs_external"
LEGACY_ALIASES["elementary_purpose"] = "02_purpose_of_reporting_stewardship_vs_decision_making"
LEGACY_ALIASES["elementary_time_focus"] = "03_time_orientation_historical_vs_future_projections"
LEGACY_ALIASES["elementary_cost_concepts"] = "11_costing_definition_and_resource_sacrifice"
LEGACY_ALIASES["elementary_direct_costs"] = "12_direct_costs_traceability"
LEGACY_ALIASES["elementary_indirect_costs"] = "13_indirect_costs_overheads_definition"
LEGACY_ALIASES["elementary_direct_material"] = "14_direct_material_identification"
LEGACY_ALIASES["elementary_direct_labour"] = "16_direct_labour_wages_identification"
LEGACY_ALIASES["elementary_factory_overheads"] = "18_factory_overheads_composition"
LEGACY_ALIASES["elementary_prime_cost"] = "19_prime_cost_calculation"
LEGACY_ALIASES["elementary_total_cost"] = "20_total_cost_of_production_calculation"
LEGACY_ALIASES["elementary_variable_costs"] = "21_variable_costs_definition_and_behaviour"
LEGACY_ALIASES["elementary_fixed_costs"] = "22_fixed_costs_definition_and_behaviour"
LEGACY_ALIASES["elementary_high_low"] = "28_high_low_method_cost_separation"
LEGACY_ALIASES["elementary_contribution_margin"] = "31_contribution_margin_per_unit_calculation"
LEGACY_ALIASES["elementary_break_even"] = "33_break_even_point_in_units_calculation"
LEGACY_ALIASES["elementary_margin_of_safety"] = "35_margin_of_safety_in_units_calculation"
LEGACY_ALIASES["elementary_variances"] = "42_calculating_cost_and_revenue_variances"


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


def _normalize_subskill_key(target: Optional[str]) -> Optional[str]:
    """Normalizes subskill target key, mapping legacy aliases to canonical registered keys."""
    if not target:
        return None
    target_clean = target.strip().lower()
    if target_clean in BUILDERS:
        return target_clean
    if target_clean in LEGACY_ALIASES:
        return LEGACY_ALIASES[target_clean]
    for k in BUILDERS:
        if target_clean in k.lower():
            return k
    return None


def generate_single_archetype(subskill_id: str, seed: int, mode: str = "compound") -> Dict[str, Any]:
    """Generates a single question payload for the given subskill ID and seed."""
    canon = _normalize_subskill_key(subskill_id)
    if not canon or canon not in BUILDERS:
        canon = ARCHETYPE_KEYS[seed % len(ARCHETYPE_KEYS)]

    builder = BUILDERS[canon]
    q = builder(seed, mode=mode)
    return _normalize_payload(q)


def _normalize_payload(q: Dict[str, Any]) -> Dict[str, Any]:
    """Ensures compliance with universal question contract."""
    q.setdefault("topic", "Difference between financial and managerial accounting")
    q.setdefault("subject", "Accounting")
    q.setdefault("grade", 10)
    q.setdefault("term", 4)
    q.setdefault("caps_weight_percent", 15)
    q.setdefault("suggested_duration_mins", 3)
    return q


def generate_questions(
    seed: Optional[int] = None,
    count: int = 1,
    subskill: Optional[str] = None,
    subskill_id: Optional[str] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Multi-item generator entry point for platform adapters."""
    base_seed = seed if seed is not None else random.randint(1000, 99999)
    target = _normalize_subskill_key(subskill or subskill_id or kwargs.get("archetype"))

    results: List[Dict[str, Any]] = []
    for i in range(count):
        s_seed = base_seed + (i * 1007)
        if target and target in BUILDERS:
            active_sub = target
        else:
            active_sub = ARCHETYPE_KEYS[(base_seed + i) % len(ARCHETYPE_KEYS)]
        q = generate_single_archetype(active_sub, s_seed)
        results.append(q)

    return results


def generate(
    subskill: Optional[str] = None,
    subskill_id: Optional[str] = None,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Single question generation entry point."""
    actual_seed = seed if seed is not None else random.randint(1000, 99999)
    target = _normalize_subskill_key(subskill or subskill_id or kwargs.get("archetype"))
    if not target or target not in BUILDERS:
        target = ARCHETYPE_KEYS[actual_seed % len(ARCHETYPE_KEYS)]
    return generate_single_archetype(target, actual_seed)


def generate_variant(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Compatibility wrapper returning a single variant payload."""
    return generate(subskill=subskill, seed=seed, **kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of 50 subskill IDs."""
    return list(ARCHETYPE_KEYS)


def get_topic_archetypes() -> Dict[str, Any]:
    """Returns archetype inventory for registry discovery."""
    return {
        "topic": "Difference between financial and managerial accounting",
        "grade": "10",
        "subject": "Accounting",
        "archetypes": list(ARCHETYPE_KEYS),
        "count": len(ARCHETYPE_KEYS),
    }

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=10, topic_family='financial_vs_managerial')

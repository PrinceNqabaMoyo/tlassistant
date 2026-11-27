"""Difference Between Financial and Managerial Accounting - Archetypes 01 to 25
Core Comparative Distinctions, Cost Concepts, Classifications, and Initial Cost Behaviour.

Strictly aligned with South African South African National Curriculum Standards for Grade 10 Accounting Term 4 Topic 2.
6-Pillar Generator Contract compliance. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_accounting.financial_vs_managerial_common import (
    BUSINESS_NAMES,
    MANAGER_NAMES,
    T,
    build_cost_classification_hierarchy_svg,
    build_cvp_break_even_graph_svg,
    build_financial_vs_managerial_matrix_svg,
    finish,
    pct_fmt,
    pick,
    rand_fmt,
)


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


def b01_primary_users_internal_vs_external(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    mgr = pick(r, MANAGER_NAMES)

    q = (
        f"At {biz}, {mgr} is reviewing how accounting information is distributed across different groups. "
        f"Which statement correctly distinguishes the primary user groups of Financial Accounting from those of Managerial Accounting?"
    )
    c = "Financial Accounting primarily serves external parties (SARS, commercial banks, suppliers, and potential investors); Managerial Accounting strictly serves internal decision-makers (managers, proprietors, and supervisors)."
    d = [
        "Financial Accounting is designed solely for shopfloor machine operators; Managerial Accounting is prepared exclusively for SARS and external auditors.",
        "Both branches of accounting are designed exclusively for external statutory regulators and credit rating agencies.",
        "Managerial Accounting is published in newspapers for public shareholders, while Financial Accounting is confidential internal data.",
    ]
    exp = (
        f"Financial Accounting produces general-purpose financial reports for external stakeholders who lack direct access to internal operations (e.g. SARS, banks, creditors). "
        f"Managerial Accounting produces confidential, tailored information for internal executives and operational managers ({mgr}) to guide planning and day-to-day control."
    )
    hint = "Financial accounting reports to outsiders; managerial accounting informs internal leadership."
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Primary Users"))
    return finish(seed, 1, "01_primary_users_internal_vs_external", item, "multiple_choice", ["misconception_confusing_internal_and_external_accounting_users"])


def b02_purpose_of_reporting_stewardship_vs_decision_making(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Contrast the primary purpose and core reporting objective of Financial Accounting against "
        f"Managerial Accounting for {biz}."
    )
    c = "Financial Accounting demonstrates external stewardship, financial position, and statutory compliance; Managerial Accounting enables forward planning, operational cost control, and strategic decision-making."
    d = [
        "Financial Accounting is used to set machine maintenance schedules; Managerial Accounting calculates business tax liabilities for SARS.",
        "Financial Accounting forecasts next year's monthly cash inflows; Managerial Accounting compiles past balance sheets for external banks.",
        "Both accounting branches exist solely to satisfy the requirements of the South African Companies Act.",
    ]
    exp = (
        f"Financial Accounting focuses on accountability and stewardship—showing external parties how capital was preserved and earnings generated. "
        f"Managerial Accounting is action-oriented—providing management with cost analyses, forecasts, and performance metrics to make operational decisions."
    )
    hint = "Stewardship and compliance belong to financial accounting; forward planning belongs to managerial accounting."
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Primary Purpose"))
    return finish(seed, 2, "02_purpose_of_reporting_stewardship_vs_decision_making", item, "multiple_choice", ["misconception_confusing_stewardship_with_managerial_planning"])


def b03_time_orientation_historical_vs_future_projections(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Regarding time horizon and temporal orientation, how do the reports prepared in Financial Accounting "
        f"differ from those in Managerial Accounting at {biz}?"
    )
    c = "Financial Accounting has a historical orientation (recording past completed transactions); Managerial Accounting has a future orientation (compiling budgets, forecasts, and estimates)."
    d = [
        "Financial Accounting focuses exclusively on the next 5 years; Managerial Accounting only records transactions completed in past centuries.",
        "Both accounting disciplines record past events only, as future forecasting is strictly prohibited in accounting.",
        "Financial Accounting predicts future sales trends; Managerial Accounting audits historical trial balances.",
    ]
    exp = (
        f"Financial statements summarize historical performance over an expired financial year (looking backward at what happened). "
        f"Managerial accounting looks forward, projecting sales budgets, standard costs, and cash flows to steer future actions."
    )
    hint = "Financial accounting looks backward at historical facts; managerial accounting looks forward to future budgets."
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Time Focus"))
    return finish(seed, 3, "03_time_orientation_historical_vs_future_projections", item, "multiple_choice", ["misconception_treating_financial_accounting_as_forward_looking"])


def b04_statutory_mandates_and_legal_requirements(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Is {biz} legally required by South African law to prepare both Financial Accounting statements "
        f"and Managerial Accounting reports?"
    )
    c = "Financial Accounting statements are legally mandatory for tax and regulatory compliance; Managerial Accounting reports are completely voluntary and prepared at the discretion of management."
    d = [
        "Both Financial and Managerial accounting reports are strictly mandatory under the South African Revenue Act.",
        "Neither system is mandatory; enterprises may run without any accounting records.",
        "Managerial accounting budgets are legally mandatory for SARS submission, whereas financial statements are optional.",
    ]
    exp = (
        f"Financial accounting is compulsory: sole traders and companies must maintain books of account for SARS income tax assessment and statutory accountability. "
        f"Managerial accounting is entirely discretionary: businesses only generate internal cost reports if management considers the benefits exceed the cost of preparation."
    )
    hint = "External tax and legal reporting is compulsory; internal management reporting is voluntary."
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Governing Rules"))
    return finish(seed, 4, "04_statutory_mandates_and_legal_requirements", item, "multiple_choice", ["misconception_believing_managerial_accounting_is_statutorily_mandatory"])


def b05_governing_accounting_standards_gaap_vs_flexible(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Which regulatory frameworks and accounting standards govern the preparation of Financial Accounting "
        f"versus Managerial Accounting at {biz}?"
    )
    c = "Financial Accounting must strictly adhere to GAAP (Generally Accepted Accounting Practice) / IFRS; Managerial Accounting is not constrained by GAAP and follows whatever format is most useful to management."
    d = [
        "Both branches must adhere strictly and exclusively to IFRS rules without deviation.",
        "Financial Accounting is unconstrained by any rules, while Managerial Accounting is regulated by the JSE Listing Requirements.",
        "Managerial Accounting must follow South African Income Tax Act rules, whereas Financial Accounting uses informal notes.",
    ]
    exp = (
        f"Financial statements must comply with recognized accounting standards (GAAP/IFRS) to ensure consistency, comparability, and reliability across different entities. "
        f"Managerial accounting has no external rulebook; its only standard is whether the data helps managers make better decisions."
    )
    hint = "GAAP/IFRS governs external financial statements; internal management reports have flexible formats."
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Governing Rules"))
    return finish(seed, 5, "05_governing_accounting_standards_gaap_vs_flexible", item, "multiple_choice", ["misconception_applying_gaap_rules_to_internal_managerial_reports"])


def b06_information_scope_enterprise_vs_segmental(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Contrast the organizational scope of reporting between Financial Accounting and Managerial Accounting "
        f"for {biz}."
    )
    c = "Financial Accounting emphasizes the enterprise as a whole (consolidated total performance); Managerial Accounting emphasizes granular segments (departments, production lines, branches, or individual jobs)."
    d = [
        "Financial Accounting only reports on the cleaning staff, while Managerial Accounting reports on the whole national economy.",
        "Both branches only report on individual machines and never produce enterprise-wide totals.",
        "Financial Accounting produces individual worker timesheets, while Managerial Accounting only reports total company tax.",
    ]
    exp = (
        f"Financial Accounting reports present an aggregated picture of the entire business entity (Total Sales, Total Assets, Net Profit). "
        f"Managerial Accounting drills down into granular operational details—e.g., profitability of Line A vs Line B, cost per department, or variance per job."
    )
    hint = "Financial reports look at the whole company; managerial reports zoom in on individual departments or products."
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Information Scope"))
    return finish(seed, 6, "06_information_scope_enterprise_vs_segmental", item, "multiple_choice", ["misconception_assuming_financial_accounting_reports_segmental_jobs"])


def b07_verification_and_auditability_objective_vs_estimates(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"How do the requirements for objective verification and independent external auditing differ "
        f"between Financial Accounting and Managerial Accounting at {biz}?"
    )
    c = "Financial Accounting demands objective, verifiable historical source documents and can be audited by registered auditors; Managerial Accounting relies on subjective estimates, expectations, and internal projections that are not audited externally."
    d = [
        "Managerial Accounting forecasts must be audited by the Auditor-General of South Africa before use.",
        "Financial Accounting is based purely on managerial intuition without any physical invoices or receipts.",
        "Both systems require annual audits by external registered chartered accountants.",
    ]
    exp = (
        f"Financial accounting requires objective verifiable evidence (receipts, invoices, cheques, contracts) so independent auditors can express an opinion on fair presentation. "
        f"Managerial accounting frequently relies on subjective estimates (e.g. estimated sales growth of 12%, expected machine life) to enable timely decision-making."
    )
    hint = "Financial accounting requires an objective audit trail; managerial accounting uses internal estimates."
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Primary Purpose"))
    return finish(seed, 7, "07_verification_and_auditability_objective_vs_estimates", item, "multiple_choice", ["misconception_subjecting_managerial_accounting_to_external_audit"])


def b08_reporting_frequency_and_timeliness_periodic_vs_continuous(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Regarding reporting frequency and delivery speed, compare the operational rhythm of Financial Accounting "
        f"with that of Managerial Accounting at {biz}."
    )
    c = "Financial Accounting produces periodic reports (annually, bi-annually, or quarterly) with significant post-period lag; Managerial Accounting produces continuous, real-time reports (daily, weekly, or monthly on demand)."
    d = [
        "Financial Accounting must be updated every 5 minutes by law; Managerial Accounting is published once a decade.",
        "Both systems only report on 28 February each year and are forbidden from producing interim figures.",
        "Managerial Accounting only produces reports after a business has closed down permanently.",
    ]
    exp = (
        f"Financial statements take weeks or months to compile, balance, and audit after year-end. "
        f"Managerial accounting provides immediate operational feedback (e.g., daily scrap rates, weekly cash collections, monthly budget reviews) to fix problems as they occur."
    )
    hint = "Financial statements are periodic (annual/interim); managerial reports are frequent and on-demand."
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Reporting Speed"))
    return finish(seed, 8, "08_reporting_frequency_and_timeliness_periodic_vs_continuous", item, "multiple_choice", ["misconception_assuming_financial_reports_are_generated_daily"])


def b09_precision_vs_timeliness_tradeoff(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Explain how the trade-off between exact precision and timeliness manifests differently in "
        f"Financial Accounting versus Managerial Accounting at {biz}."
    )
    c = "Financial Accounting prioritizes exact precision and balanced rand-for-rand accuracy; Managerial Accounting prioritizes timeliness and reasonable estimates over exact perfection."
    d = [
        "Financial Accounting prefers guesswork over receipts; Managerial Accounting rejects any report that is not balanced to the nearest cent.",
        "Both systems completely ignore numerical precision and rely solely on narrative text.",
        "Financial Accounting only rounds figures to the nearest million, whereas Managerial Accounting tracks every cent.",
    ]
    exp = (
        f"In financial accounting, the Trial Balance must balance down to the last cent. "
        f"In managerial accounting, waiting weeks for a 100% exact figure makes the data useless for immediate operational decisions; a 95% accurate estimate available today is far more valuable."
    )
    hint = "Financial accounting requires exact balancing; managerial accounting values fast, actionable estimates."
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Reporting Speed"))
    return finish(seed, 9, "09_precision_vs_timeliness_tradeoff", item, "multiple_choice", ["misconception_demanding_perfection_over_timeliness_in_management_accounting"])


def b10_types_of_reports_produced_comparative_table(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"The executive committee of {biz} is reviewing a bundle of accounting documents. "
        f"Which option correctly pairs the specific reports with their respective accounting discipline?"
    )
    c = "Financial Accounting: Income Statement, Balance Sheet, Cash Flow Statement; Managerial Accounting: Cash Budget, Break-Even Analysis, Departmental Cost Sheet, Variance Report."
    d = [
        "Financial Accounting: Cash Budget and Production Variance; Managerial Accounting: Balance Sheet and SARS Return.",
        "Financial Accounting: Daily machine scrap report; Managerial Accounting: Published Annual Financial Statements.",
        "Both disciplines produce identical documents with different coloured covers.",
    ]
    exp = (
        f"Financial Accounting outputs are standardized general-purpose statements: Statement of Comprehensive Income, Statement of Financial Position, and Notes. "
        f"Managerial Accounting outputs are internal operational tools: budgets, standard cost cards, CVP charts, and variance reports."
    )
    hint = "Income Statement and Balance Sheet are financial accounting; budgets and variance reports are managerial."
    table = {
        "headers": ["Report Title", "Accounting Discipline", "Primary Usage"],
        "rows": [
            [{"value": "Statement of Comprehensive Income", "type": "given"}, {"value": "Financial Accounting", "type": "given"}, {"value": "Net Profit reporting for SARS & Banks", "type": "given"}],
            [{"value": "Statement of Financial Position", "type": "given"}, {"value": "Financial Accounting", "type": "given"}, {"value": "Solvency & Asset-Liability position", "type": "given"}],
            [{"value": "Monthly Cash Budget", "type": "required"}, {"value": "Managerial Accounting", "type": "required"}, {"value": "Forecasting short-term cash flow needs", "type": "given"}],
            [{"value": "Cost per Unit & Break-Even Chart", "type": "required"}, {"value": "Managerial Accounting", "type": "required"}, {"value": "Setting selling prices & determining BEP", "type": "given"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_financial_vs_managerial_matrix_svg(seed, "Primary Purpose"), table)
    return finish(seed, 10, "10_types_of_reports_produced_comparative_table", item, "tabular_calculation", ["misconception_classifying_budgets_as_financial_accounting"])


def b11_costing_definition_and_resource_sacrifice(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"In the context of {biz}, define the term 'Costing' (Product Costing) and its core objective "
        f"in managerial decision-making."
    )
    c = "Costing is the process of tracking, accumulating, and analyzing all resource sacrifices (materials, labour, and overheads) incurred in manufacturing and selling a product."
    d = [
        "Costing is the legal method used to minimize SARS tax payments by hiding revenue.",
        "Costing refers exclusively to the markup percentage added to retail merchandise.",
        "Costing is the process of counting physical cash in the business cash register at 17:00.",
    ]
    exp = (
        f"Product costing measures the economic resources sacrificed to produce and deliver goods or services. "
        f"It allows management to set profitable selling prices, identify waste, and value inventory on the balance sheet."
    )
    hint = "Costing tracks and measures all expenses involved in manufacturing a product."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Prime Cost", 140000, 90000, 70000))
    return finish(seed, 11, "11_costing_definition_and_resource_sacrifice", item, "multiple_choice", ["misconception_confusing_costing_with_markup_pricing"])


def b12_direct_costs_traceability(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Explain the defining characteristic of a 'Direct Cost' in the manufacturing operations of {biz}."
    )
    c = "It is an expense that can be directly, physically, and economically traced to a specific cost object (such as an individual unit of product or job)."
    d = [
        "It is an expense that is shared among all departments and allocated using an estimated percentage.",
        "It is a cost that never changes regardless of how many units are manufactured.",
        "It is an expense paid directly to the South African government in taxes.",
    ]
    exp = (
        f"A direct cost has an unambiguous, traceable physical relationship to the product—for example, the timber used in a desk or the wages paid to the carpenter who assembled it."
    )
    hint = "Direct costs can be traced straight to the specific product or job."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Direct Material", 150000, 95000, 65000))
    return finish(seed, 12, "12_direct_costs_traceability", item, "multiple_choice", ["misconception_confusing_direct_costs_with_fixed_costs"])


def b13_indirect_costs_overheads_definition(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Explain why factory overheads such as factory rent, supervisor salaries, and machine maintenance "
        f"are classified as 'Indirect Costs' for {biz}."
    )
    c = "They are common shared costs incurred to support the overall manufacturing process and cannot be directly traced to any single unit of product without an allocation base."
    d = [
        "They are illegal expenses that cannot be disclosed in financial statements.",
        "They are variable costs that disappear when production increases.",
        "They represent raw materials that physically form part of the final finished item.",
    ]
    exp = (
        f"Indirect costs (factory overheads) are necessary for the factory to operate, but they benefit multiple products simultaneously. "
        f"Because they cannot be traced directly to an individual unit, they must be apportioned or allocated using a cost driver."
    )
    hint = "Indirect costs are shared expenses that cannot be traced to a single product."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Factory Overheads", 130000, 85000, 75000))
    return finish(seed, 13, "13_indirect_costs_overheads_definition", item, "multiple_choice", ["misconception_treating_indirect_costs_as_direct_materials"])


def b14_direct_material_identification(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    timber_cost = r.randint(60, 110) * 1000
    sandpaper_cost = r.randint(2, 6) * 1000
    glue_screws = r.randint(3, 8) * 1000
    fabrics = r.randint(30, 60) * 1000
    tot_dm = timber_cost + fabrics

    q = (
        f"{biz} manufactures wooden dining suites. In October, the workshop incurred the following material costs:\n"
        f"- Solid oak and pine timber: {rand_fmt(timber_cost)}\n"
        f"- Upholstery seating fabrics: {rand_fmt(fabrics)}\n"
        f"- Sandpaper and polishing rags: {rand_fmt(sandpaper_cost)}\n"
        f"- Wood glue and assembly screws: {rand_fmt(glue_screws)}\n\n"
        f"Calculate the total Direct Material cost for October."
    )
    c = rand_fmt(tot_dm)
    d = [
        rand_fmt(tot_dm + sandpaper_cost + glue_screws),
        rand_fmt(timber_cost),
        rand_fmt(tot_dm - sandpaper_cost),
    ]
    exp = (
        f"Direct Materials are the major raw materials physically incorporated into the finished furniture:\n"
        f"Timber ({rand_fmt(timber_cost)}) + Upholstery Fabric ({rand_fmt(fabrics)}) = {rand_fmt(tot_dm)}.\n"
        f"Sandpaper ({rand_fmt(sandpaper_cost)}) and Glue/Screws ({rand_fmt(glue_screws)}) are minor consumables classified as Indirect Materials (Factory Overheads)."
    )
    hint = "Direct materials physically form the main body of the product; minor consumables are indirect."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Direct Material", tot_dm, 80000, 50000))
    return finish(seed, 14, "14_direct_material_identification", item, "single_choice", ["misconception_including_minor_consumables_in_direct_materials"])


def b15_indirect_material_identification(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    lubricants = r.randint(3, 7) * 1000
    cleaners = r.randint(2, 5) * 1000
    protective_gloves = r.randint(1500, 4000)
    timber = r.randint(80, 140) * 1000  # Direct material!
    tot_indirect = lubricants + cleaners + protective_gloves

    q = (
        f"The workshop requisitions of {biz} show the following materials issued during the month:\n"
        f"- Machine lubricants and cutting oils: {rand_fmt(lubricants)}\n"
        f"- Factory workshop cleaning chemicals: {rand_fmt(cleaners)}\n"
        f"- Safety gloves and protective goggles for workers: {rand_fmt(protective_gloves)}\n"
        f"- Raw timber planks: {rand_fmt(timber)}\n\n"
        f"Calculate the total Indirect Materials to be classified under Factory Overheads."
    )
    c = rand_fmt(tot_indirect)
    d = [
        rand_fmt(tot_indirect + timber),
        rand_fmt(lubricants + cleaners),
        rand_fmt(timber - tot_indirect),
    ]
    exp = (
        f"Indirect Materials are operating supplies that do not form a major physical part of the finished good:\n"
        f"Lubricants ({rand_fmt(lubricants)}) + Cleaning Chemicals ({rand_fmt(cleaners)}) "
        f"+ Protective Gear ({rand_fmt(protective_gloves)}) = {rand_fmt(tot_indirect)}.\n"
        f"Raw timber ({rand_fmt(timber)}) is a Direct Material."
    )
    hint = "Indirect materials support factory operations but do not become part of the finished product."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Factory Overheads", timber, 70000, tot_indirect + 35000))
    return finish(seed, 15, "15_indirect_material_identification", item, "single_choice", ["misconception_including_raw_timber_in_indirect_materials"])


def b16_direct_labour_wages_identification(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    machine_operators = r.randint(60, 110) * 1000
    artisans = r.randint(40, 80) * 1000
    supervisor_salary = r.randint(25, 45) * 1000  # Indirect labour!
    cleaner_wage = r.randint(8, 16) * 1000  # Indirect labour!
    tot_dl = machine_operators + artisans

    q = (
        f"The payroll records of {biz} list the following monthly production wages and salaries:\n"
        f"- Machine Operators converting raw materials: {rand_fmt(machine_operators)}\n"
        f"- Skilled Artisans assembling products: {rand_fmt(artisans)}\n"
        f"- Factory Supervisor's monthly salary: {rand_fmt(supervisor_salary)}\n"
        f"- Factory Floor Cleaner's wages: {rand_fmt(cleaner_wage)}\n\n"
        f"Calculate the total Direct Labour cost for the month."
    )
    c = rand_fmt(tot_dl)
    d = [
        rand_fmt(tot_dl + supervisor_salary + cleaner_wage),
        rand_fmt(tot_dl + supervisor_salary),
        rand_fmt(machine_operators),
    ]
    exp = (
        f"Direct Labour comprises the remuneration of employees who physically transform the raw materials into finished goods:\n"
        f"Machine Operators ({rand_fmt(machine_operators)}) + Skilled Artisans ({rand_fmt(artisans)}) = {rand_fmt(tot_dl)}.\n"
        f"The Factory Supervisor ({rand_fmt(supervisor_salary)}) and Floor Cleaner ({rand_fmt(cleaner_wage)}) are Indirect Labour (Factory Overheads)."
    )
    hint = "Direct labour workers physically make the product; supervisors and cleaners are indirect labour."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Direct Labour", 120000, tot_dl, 55000))
    return finish(seed, 16, "16_direct_labour_wages_identification", item, "single_choice", ["misconception_including_supervisors_in_direct_labour"])


def b17_indirect_labour_salaries_identification(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    supervisor = r.randint(28, 50) * 1000
    storekeeper = r.randint(14, 26) * 1000
    maintenance_tech = r.randint(18, 32) * 1000
    operators = r.randint(85, 140) * 1000  # Direct labour!
    tot_il = supervisor + storekeeper + maintenance_tech

    q = (
        f"At {biz}, factory personnel remuneration for March was recorded as follows:\n"
        f"- Workshop Supervisor: {rand_fmt(supervisor)}\n"
        f"- Raw Materials Storekeeper: {rand_fmt(storekeeper)}\n"
        f"- Machinery Maintenance Technician: {rand_fmt(maintenance_tech)}\n"
        f"- Assembly Line Operators: {rand_fmt(operators)}\n\n"
        f"Calculate total Indirect Labour to be transferred to Factory Overheads."
    )
    c = rand_fmt(tot_il)
    d = [
        rand_fmt(tot_il + operators),
        rand_fmt(supervisor + storekeeper),
        rand_fmt(operators - tot_il),
    ]
    exp = (
        f"Indirect Labour includes factory staff who support the production environment but do not physically construct the products:\n"
        f"Supervisor ({rand_fmt(supervisor)}) + Storekeeper ({rand_fmt(storekeeper)}) "
        f"+ Maintenance Tech ({rand_fmt(maintenance_tech)}) = {rand_fmt(tot_il)}.\n"
        f"Assembly Operators ({rand_fmt(operators)}) are Direct Labour."
    )
    hint = "Storekeepers, supervisors, and maintenance technicians are indirect labour."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Factory Overheads", 150000, operators, tot_il + 40000))
    return finish(seed, 17, "17_indirect_labour_salaries_identification", item, "single_choice", ["misconception_treating_storekeepers_as_direct_labour"])


def b18_factory_overheads_composition(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    indirect_mat = r.randint(8, 16) * 1000
    indirect_lab = r.randint(35, 65) * 1000
    factory_rent = r.randint(24, 48) * 1000
    factory_depr = r.randint(15, 30) * 1000
    factory_power = r.randint(12, 25) * 1000
    office_salaries = r.randint(40, 80) * 1000  # Administrative expense, NOT factory overhead!
    tot_foh = indirect_mat + indirect_lab + factory_rent + factory_depr + factory_power

    q = (
        f"The cost accountant of {biz} assembled the following factory cost schedule for the quarter:\n"
        f"- Indirect materials used: {rand_fmt(indirect_mat)}\n"
        f"- Indirect labour incurred: {rand_fmt(indirect_lab)}\n"
        f"- Factory building rent: {rand_fmt(factory_rent)}\n"
        f"- Depreciation of factory machinery: {rand_fmt(factory_depr)}\n"
        f"- Factory water and electricity: {rand_fmt(factory_power)}\n"
        f"- Head office administrative salaries: {rand_fmt(office_salaries)}\n\n"
        f"Calculate the total Factory Overheads."
    )
    c = rand_fmt(tot_foh)
    d = [
        rand_fmt(tot_foh + office_salaries),
        rand_fmt(tot_foh - indirect_mat),
        rand_fmt(factory_rent + factory_depr + factory_power),
    ]
    exp = (
        f"Factory Overheads comprises all manufacturing costs other than Direct Materials and Direct Labour:\n"
        f"Indirect Materials ({rand_fmt(indirect_mat)}) + Indirect Labour ({rand_fmt(indirect_lab)}) "
        f"+ Factory Rent ({rand_fmt(factory_rent)}) + Machine Depreciation ({rand_fmt(factory_depr)}) "
        f"+ Factory Power ({rand_fmt(factory_power)}) = {rand_fmt(tot_foh)}.\n"
        f"Note: Office administrative salaries ({rand_fmt(office_salaries)}) are period administrative expenses, not factory overheads."
    )
    hint = "Include all indirect factory costs, but exclude head office administrative expenses."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Factory Overheads", 160000, 110000, tot_foh))
    return finish(seed, 18, "18_factory_overheads_composition", item, "single_choice", ["misconception_including_office_salaries_in_factory_overheads"])


def b19_prime_cost_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    dm = r.randint(110, 220) * 1000
    dl = r.randint(80, 160) * 1000
    foh = r.randint(50, 100) * 1000
    prime_cost = dm + dl

    q = (
        f"In the production records of {biz}, Direct Material costs total {rand_fmt(dm)}, "
        f"Direct Labour costs total {rand_fmt(dl)}, and Factory Overheads are {rand_fmt(foh)}. "
        f"Calculate the Prime Cost of production."
    )
    c = rand_fmt(prime_cost)
    d = [
        rand_fmt(prime_cost + foh),
        rand_fmt(dm + foh),
        rand_fmt(dl + foh),
    ]
    exp = (
        f"Prime Cost represents the direct primary manufacturing investment:\n"
        f"Prime Cost = Direct Material ({rand_fmt(dm)}) + Direct Labour ({rand_fmt(dl)}) = {rand_fmt(prime_cost)}.\n"
        f"Factory Overheads ({rand_fmt(foh)}) are indirect costs and are added after Prime Cost to find Total Manufacturing Cost."
    )
    hint = "Prime Cost = Direct Materials + Direct Labour."
    table = {
        "headers": ["Cost Category", "Classification", "Amount"],
        "rows": [
            [{"value": "Direct Material Cost", "type": "given"}, {"value": "Direct Product Resource", "type": "given"}, {"value": rand_fmt(dm), "type": "given"}],
            [{"value": "Direct Labour Cost", "type": "given"}, {"value": "Direct Transformation Wages", "type": "given"}, {"value": rand_fmt(dl), "type": "given"}],
            [{"value": "Prime Cost", "type": "required"}, {"value": "Sum of Direct Costs", "type": "given"}, {"value": rand_fmt(prime_cost), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Prime Cost", dm, dl, foh), table)
    return finish(seed, 19, "19_prime_cost_calculation", item, "tabular_calculation", ["misconception_including_factory_overheads_in_prime_cost"])


def b20_total_cost_of_production_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    prime_cost = r.randint(180, 320) * 1000
    foh = r.randint(60, 120) * 1000
    tot_cost = prime_cost + foh
    units_produced = r.choice([2000, 2500, 4000, 5000])
    unit_cost = tot_cost // units_produced

    q = (
        f"During the financial year, {biz} manufactured {units_produced:,} units of finished goods. "
        f"Prime Cost totaled {rand_fmt(prime_cost)} and Factory Overheads totaled {rand_fmt(foh)}. "
        f"Calculate the Total Cost of Production and the manufacturing cost per unit."
    )
    c = f"Total Cost of Production = {rand_fmt(tot_cost)}; Cost per unit = {rand_fmt(unit_cost)}."
    d = [
        f"Total Cost of Production = {rand_fmt(prime_cost)}; Cost per unit = {rand_fmt(prime_cost // units_produced)}.",
        f"Total Cost of Production = {rand_fmt(tot_cost + 20000)}; Cost per unit = {rand_fmt((tot_cost + 20000) // units_produced)}.",
        f"Total Cost of Production = {rand_fmt(tot_cost)}; Cost per unit = {rand_fmt(unit_cost + 10)}.",
    ]
    exp = (
        f"Total Manufacturing Cost = Prime Cost ({rand_fmt(prime_cost)}) + Factory Overheads ({rand_fmt(foh)}) = {rand_fmt(tot_cost)}.\n"
        f"Cost per unit = Total Cost ({rand_fmt(tot_cost)}) / Units Produced ({units_produced:,}) = {rand_fmt(unit_cost)} per unit."
    )
    hint = "Total Cost = Prime Cost + Factory Overheads; Unit Cost = Total Cost / Units."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Total Cost", int(prime_cost * 0.6), int(prime_cost * 0.4), foh))
    return finish(seed, 20, "20_total_cost_of_production_calculation", item, "multiple_choice", ["misconception_omitting_factory_overheads_from_total_cost"])


def b21_variable_costs_definition_and_behaviour(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"Explain the defining behavioural characteristic of a 'Variable Cost' as production volume changes "
        f"at {biz}."
    )
    c = "Total variable cost increases or decreases in direct proportion to changes in production output, while variable cost per unit remains constant."
    d = [
        "Total variable cost remains completely unchanged regardless of how many units are produced.",
        "Variable cost per unit increases sharply as more units are produced.",
        "Variable costs only exist when the factory is completely closed down.",
    ]
    exp = (
        f"Variable costs (such as raw materials and piece-rate labour) are activity-dependent. If production doubles, total variable cost doubles. "
        f"However, the variable cost to make one single unit remains constant within the relevant range."
    )
    hint = "Total variable cost changes directly with volume; unit variable cost stays constant."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, 140000, 35, 65, 4667))
    return finish(seed, 21, "21_variable_costs_definition_and_behaviour", item, "multiple_choice", ["misconception_assuming_unit_variable_cost_changes_with_volume"])


def b22_fixed_costs_definition_and_behaviour(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    rent_amt = r.randint(30, 60) * 1000

    q = (
        f"{biz} pays factory building rent of {rand_fmt(rent_amt)} per month. "
        f"Describe how this fixed cost behaves in total and on a per-unit basis as monthly production expands "
        f"from 1 000 units to 2 500 units within the relevant range."
    )
    c = f"Total rent remains fixed at {rand_fmt(rent_amt)}; the rent cost per unit decreases from {rand_fmt(rent_amt // 1000)} to {rand_fmt(rent_amt // 2500)}."
    d = [
        f"Total rent increases to {rand_fmt(int(rent_amt * 2.5))}; rent per unit remains identical.",
        f"Both total rent and rent per unit increase in direct proportion to production.",
        f"Total rent decreases, while rent per unit increases.",
    ]
    exp = (
        f"Fixed costs remain constant in total within the relevant range. "
        f"As output increases, the fixed cost is spread over more units, causing fixed cost per unit to decline (economies of scale): "
        f"At 1 000 units: {rand_fmt(rent_amt)} / 1 000 = {rand_fmt(rent_amt // 1000)}; at 2 500 units: {rand_fmt(rent_amt)} / 2 500 = {rand_fmt(rent_amt // 2500)}."
    )
    hint = "Total fixed costs stay constant; fixed cost per unit drops as output rises."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, rent_amt * 4, 30, 60, 4000))
    return finish(seed, 22, "22_fixed_costs_definition_and_behaviour", item, "multiple_choice", ["misconception_assuming_total_fixed_cost_increases_with_volume"])


def b23_unit_cost_behaviour_paradox(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"In managerial cost accounting at {biz}, what is the 'unit cost behaviour paradox' "
        f"governing fixed versus variable costs?"
    )
    c = "Costs that are fixed in total vary per unit (dropping as volume rises), whereas costs that vary in total are fixed per unit."
    d = [
        "Fixed costs can never be calculated on a per-unit basis by law.",
        "Both fixed and variable costs behave identically per unit at all activity levels.",
        "Variable costs disappear entirely when production exceeds 10 000 units.",
    ]
    exp = (
        f"The fundamental paradox: \n"
        f"- Variable Cost: Total changes with volume; per-unit cost is fixed.\n"
        f"- Fixed Cost: Total is fixed; per-unit cost varies inversely with volume."
    )
    hint = "Fixed in total = variable per unit; variable in total = fixed per unit."
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, 160000, 25, 50, 6400))
    return finish(seed, 23, "23_unit_cost_behaviour_paradox", item, "multiple_choice", ["misconception_confusing_total_cost_behaviour_with_unit_cost_behaviour"])


def b24_semi_variable_mixed_costs_structure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    standing_charge = r.randint(4, 9) * 1000
    rate_per_kwh = r.choice([2.50, 3.00, 3.50])
    kwh_used = r.randint(5, 12) * 1000
    var_charge = int(kwh_used * rate_per_kwh)
    tot_power = standing_charge + var_charge

    q = (
        f"The municipal electricity tariff for {biz} consists of a basic network standing charge of {rand_fmt(standing_charge)} per month "
        f"plus R{rate_per_kwh:.2f} per kilowatt-hour (kWh) consumed. "
        f"In July, the factory consumed {kwh_used:,} kWh. "
        f"Explain why this is a 'Semi-Variable (Mixed) Cost' and calculate the total electricity expense for July."
    )
    c = f"It is semi-variable because it has both a fixed capacity component ({rand_fmt(standing_charge)}) and a variable usage component ({rand_fmt(var_charge)}); Total expense = {rand_fmt(tot_power)}."
    d = [
        f"It is a pure fixed cost because electricity is essential; Total expense = {rand_fmt(standing_charge)}.",
        f"It is a pure variable cost because electricity fluctuates; Total expense = {rand_fmt(var_charge)}.",
        f"It is semi-variable; Total expense = {rand_fmt(tot_power + 10000)}.",
    ]
    exp = (
        f"A semi-variable (mixed) cost has both a fixed element (standing charge incurred even at zero output) "
        f"and a variable element (consumption charges): \n"
        f"Fixed standing fee: {rand_fmt(standing_charge)}\n"
        f"Variable charge: {kwh_used:,} kWh x R{rate_per_kwh:.2f} = {rand_fmt(var_charge)}\n"
        f"Total Mixed Cost = {rand_fmt(standing_charge)} + {rand_fmt(var_charge)} = {rand_fmt(tot_power)}."
    )
    hint = "Semi-variable costs have a fixed base fee plus a variable rate per unit consumed."
    item = T(q, c, d, exp, hint, build_cost_classification_hierarchy_svg(seed, "Factory Overheads", 150000, 90000, tot_power + 30000))
    return finish(seed, 24, "24_semi_variable_mixed_costs_structure", item, "multiple_choice", ["misconception_classifying_mixed_costs_as_purely_fixed_or_variable"])


def b25_cost_behaviour_classification_drill(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"The cost accountant of {biz} is classifying four expense items according to cost behaviour:\n"
        f"1. Factory building insurance policy\n"
        f"2. Raw leather used in manufacturing shoes\n"
        f"3. Sales staff commissions of 5% on sales revenue\n"
        f"4. Factory machinery depreciation on the straight-line method\n\n"
        f"Which option correctly classifies each item as Fixed (F) or Variable (V)?"
    )
    c = "1: Fixed; 2: Variable; 3: Variable; 4: Fixed."
    d = [
        "1: Variable; 2: Fixed; 3: Fixed; 4: Variable.",
        "1: Fixed; 2: Fixed; 3: Variable; 4: Variable.",
        "1: Variable; 2: Variable; 3: Fixed; 4: Fixed.",
    ]
    exp = (
        f"Cost Behaviour Classification:\n"
        f"1. Factory insurance: Fixed (annual contract unchanged by production volume).\n"
        f"2. Raw leather: Variable (tied directly to units of shoes manufactured).\n"
        f"3. Sales commission: Variable (tied directly to sales revenue achieved).\n"
        f"4. Straight-line depreciation: Fixed (equal annual cost irrespective of hours run)."
    )
    hint = "Insurance and straight-line depreciation are fixed; materials and commissions are variable."
    table = {
        "headers": ["Expense Item", "Cost Behaviour", "Operational Justification"],
        "rows": [
            [{"value": "Factory building insurance", "type": "required"}, {"value": "Fixed (F)", "type": "required"}, {"value": "Annual premium constant within relevant range", "type": "given"}],
            [{"value": "Raw leather material", "type": "required"}, {"value": "Variable (V)", "type": "required"}, {"value": "Directly proportional to shoe production volume", "type": "given"}],
            [{"value": "Sales commissions", "type": "required"}, {"value": "Variable (V)", "type": "required"}, {"value": "5% of achieved sales volume", "type": "given"}],
            [{"value": "Straight-line depreciation", "type": "required"}, {"value": "Fixed (F)", "type": "required"}, {"value": "Time-based allocation independent of usage", "type": "given"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_cvp_break_even_graph_svg(seed, 150000, 30, 60, 5000), table)
    return finish(seed, 25, "25_cost_behaviour_classification_drill", item, "tabular_calculation", ["misconception_classifying_straight_line_depreciation_as_variable"])


BUILDERS_01_25: Dict[str, Callable[[int, str], Dict[str, Any]]] = {
    "01_primary_users_internal_vs_external": b01_primary_users_internal_vs_external,
    "02_purpose_of_reporting_stewardship_vs_decision_making": b02_purpose_of_reporting_stewardship_vs_decision_making,
    "03_time_orientation_historical_vs_future_projections": b03_time_orientation_historical_vs_future_projections,
    "04_statutory_mandates_and_legal_requirements": b04_statutory_mandates_and_legal_requirements,
    "05_governing_accounting_standards_gaap_vs_flexible": b05_governing_accounting_standards_gaap_vs_flexible,
    "06_information_scope_enterprise_vs_segmental": b06_information_scope_enterprise_vs_segmental,
    "07_verification_and_auditability_objective_vs_estimates": b07_verification_and_auditability_objective_vs_estimates,
    "08_reporting_frequency_and_timeliness_periodic_vs_continuous": b08_reporting_frequency_and_timeliness_periodic_vs_continuous,
    "09_precision_vs_timeliness_tradeoff": b09_precision_vs_timeliness_tradeoff,
    "10_types_of_reports_produced_comparative_table": b10_types_of_reports_produced_comparative_table,
    "11_costing_definition_and_resource_sacrifice": b11_costing_definition_and_resource_sacrifice,
    "12_direct_costs_traceability": b12_direct_costs_traceability,
    "13_indirect_costs_overheads_definition": b13_indirect_costs_overheads_definition,
    "14_direct_material_identification": b14_direct_material_identification,
    "15_indirect_material_identification": b15_indirect_material_identification,
    "16_direct_labour_wages_identification": b16_direct_labour_wages_identification,
    "17_indirect_labour_salaries_identification": b17_indirect_labour_salaries_identification,
    "18_factory_overheads_composition": b18_factory_overheads_composition,
    "19_prime_cost_calculation": b19_prime_cost_calculation,
    "20_total_cost_of_production_calculation": b20_total_cost_of_production_calculation,
    "21_variable_costs_definition_and_behaviour": b21_variable_costs_definition_and_behaviour,
    "22_fixed_costs_definition_and_behaviour": b22_fixed_costs_definition_and_behaviour,
    "23_unit_cost_behaviour_paradox": b23_unit_cost_behaviour_paradox,
    "24_semi_variable_mixed_costs_structure": b24_semi_variable_mixed_costs_structure,
    "25_cost_behaviour_classification_drill": b25_cost_behaviour_classification_drill,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

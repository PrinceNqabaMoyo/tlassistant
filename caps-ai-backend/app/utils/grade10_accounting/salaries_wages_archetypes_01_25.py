"""Grade 10 Accounting Term 2 Topic 3: Salaries and Wages Journal - Archetypes 01 to 25.

Grounding: curriculum_docs_auto/Accounting_Gr10/Term 2/01. Salaries and wages journal.md
Subskills 01 to 25:
- 01 to 10: Fundamental Concepts, Definitions & Salary Scales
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
- 11 to 20: Statutory Deductions & Contributions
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
- 21 to 25: Non-Statutory / Voluntary Deductions & Contributions (Part 1)
  * 21: Pension Fund employee deduction: fixed percentage of basic salary
  * 22: Pension Fund employer contribution: matching or weighted ratio
  * 23: Provident Fund vs Pension Fund (lump sum vs compulsory retirement annuity)
  * 24: Medical Aid employee deduction: scheme tier for member + dependents
  * 25: Medical Aid employer contribution: employer subsidy (e.g. 1:1 or 60/40)
"""

from __future__ import annotations
import random
from typing import Any, Dict, List

from .salaries_wages_common import (
    BUSINESS_NAMES,
    OWNER_NAMES,
    EMPLOYEE_NAMES,
    JOB_TITLES,
    QItem,
    T,
    pick,
    finish,
    rand_fmt,
    build_salary_breakdown_waterfall_svg,
    build_payroll_journal_columns_svg,
    build_statutory_vs_voluntary_svg,
    build_payroll_accounting_equation_svg,
    build_salary_scale_progression_svg,
)


# ============================================================================
# ARCHETYPES 01–10: CONCEPTS, DEFINITIONS & SALARY SCALES
# ============================================================================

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


def archetype_01_salary_vs_wage(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_salary_breakdown_waterfall_svg(r, 20000, 3600, 200, 1600, 1800, 12800, 2800)

    q_text = (
        f"At {biz}, management employs both administrative office staff and weekly warehouse packers.\n\n"
        f"What is the key accounting distinction between a Salary and a Wage?"
    )
    correct = (
        "A Salary is a fixed monthly remuneration paid to permanent administrative employees, "
        "whereas a Wage is paid on a weekly basis calculated on hours worked or pieces produced."
    )
    distractors = [
        "A Salary is paid exclusively in physical cash envelopes, whereas a Wage is paid via commercial bank EFT.",
        "A Salary is exempt from SARS PAYE income tax, whereas a Wage is taxed at 50% under national tax laws.",
        "A Salary is recorded in the Cash Receipts Journal, whereas a Wage is recorded in the Debtors Journal.",
    ]
    expl = (
        "In South African accounting: Salaries represent fixed monthly remuneration paid to permanent staff (recorded in the "
        "Salaries Journal), while Wages represent weekly earnings based on hourly rates or piecework (recorded in the Wages Journal)."
    )
    hint = "Salaries are fixed and paid monthly; wages are hourly/piece-rate and paid weekly."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 1, "01_glossary_salary_vs_wage", item, "mcq", ["salary_vs_wage"])


def archetype_02_employer_vs_employee(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    worker = pick(r, EMPLOYEE_NAMES)
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"In the employment relationship at {biz}, {owner} is the owner and {worker} is the appointed store manager.\n\n"
        f"Which statement correctly defines their respective accounting roles and legal obligations?"
    )
    correct = (
        f"{owner} is the Employer who provides employment and is legally required to pay remuneration and statutory contributions; "
        f"{worker} is the Employee who provides labour and receives remuneration subject to authorized deductions."
    )
    distractors = [
        f"{worker} is the Employer who owns all business assets, while {owner} is the Employee who must pay personal taxes to {worker}.",
        f"Both {owner} and {worker} are classified as external trade debtors who owe monthly trading revenue to the enterprise.",
        f"{owner} is legally permitted to withhold all net salary payments indefinitely without employee consent.",
    ]
    expl = (
        "The Employer is the person or entity providing employment and remuneration. The Employee is the worker providing services "
        "under an employment contract. The employer bears statutory duty to withhold PAYE/UIF and remit contributions to SARS."
    )
    hint = "The employer provides the job and pays; the employee does the work and receives wages/salary."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 2, "02_employer_vs_employee_definitions", item, "mcq", ["employer_employee_roles"])


def archetype_03_gross_salary_annual_monthly(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    monthly_sal = r.randint(15, 35) * 1000
    annual_package = monthly_sal * 12
    diag = build_salary_breakdown_waterfall_svg(r, monthly_sal, int(monthly_sal * 0.18), int(monthly_sal * 0.01), int(monthly_sal * 0.075), 1500, int(monthly_sal * 0.65), int(monthly_sal * 0.15))

    q_text = (
        f"{emp} is appointed as a supervisor at {biz} on an agreed annual salary package of {rand_fmt(annual_package)}.\n\n"
        f"What is {emp}'s basic Gross Monthly Salary prior to any deductions?"
    )
    correct = rand_fmt(monthly_sal)
    distractors = [
        rand_fmt(annual_package // 10),
        rand_fmt(annual_package // 52),
        rand_fmt(monthly_sal + 5000),
    ]
    expl = (
        f"The gross monthly salary is calculated by dividing the agreed annual salary by 12 months: "
        f"{rand_fmt(annual_package)} / 12 = {rand_fmt(monthly_sal)} per month."
    )
    hint = "Divide the full annual remuneration package by 12 to determine the basic monthly salary."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 3, "03_gross_salary_annual_to_monthly", item, "mcq", ["annual_to_monthly_salary"])


def archetype_04_salary_scale_notches(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    emp = pick(r, EMPLOYEE_NAMES)
    start_notch = r.choice([120000, 144000, 180000])
    inc1 = r.choice([12000, 15000, 18000])
    barrier = start_notch + 2 * inc1
    inc2 = inc1 + 6000
    ceiling = barrier + 2 * inc2
    diag = build_salary_scale_progression_svg(r, start_notch, inc1, barrier, inc2, ceiling)

    year3_annual = barrier
    year3_monthly = year3_annual // 12

    q_text = (
        f"{emp} was appointed on 1 January 2022 on the following agreed salary scale:\n"
        f"**{rand_fmt(start_notch)} x {rand_fmt(inc1)} - {rand_fmt(barrier)} x {rand_fmt(inc2)} - {rand_fmt(ceiling)}**\n\n"
        f"What will {emp}'s Gross Monthly Salary be in Year 3 (starting 1 January 2024), assuming satisfactory performance?"
    )
    correct = f"{rand_fmt(year3_monthly)} per month (Annual: {rand_fmt(year3_annual)})"
    distractors = [
        f"{rand_fmt(start_notch // 12)} per month (Annual: {rand_fmt(start_notch)})",
        f"{rand_fmt((start_notch + inc1) // 12)} per month (Annual: {rand_fmt(start_notch + inc1)})",
        f"{rand_fmt(ceiling // 12)} per month (Annual: {rand_fmt(ceiling)})",
    ]
    expl = (
        f"In Year 1 (2022), annual salary is {rand_fmt(start_notch)}. "
        f"In Year 2 (2023), it increases by {rand_fmt(inc1)} to {rand_fmt(start_notch + inc1)}. "
        f"In Year 3 (2024), it increases by another {rand_fmt(inc1)} reaching the notch barrier of {rand_fmt(barrier)}. "
        f"Dividing by 12 yields a monthly salary of {rand_fmt(year3_monthly)}."
    )
    hint = "Calculate Year 1 starting notch, add increment for Year 2, and add increment for Year 3, then divide by 12."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 4, "04_salary_scales_notches_progression", item, "mcq", ["salary_scale_progression"])


def archetype_05_pro_rata_salary(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    full_month = r.choice([24000, 30000, 36000])
    diag = build_salary_breakdown_waterfall_svg(r, full_month // 2, 2200, 120, 900, 1000, (full_month // 2) - 4220, 1800)

    q_text = (
        f"{emp} commences employment at {biz} on 16 September. "
        f"The agreed monthly salary is {rand_fmt(full_month)} for a full calendar month of 30 days. "
        f"{emp} works exactly 15 days out of the 30 days in September.\n\n"
        f"What is {emp}'s Gross Pro-Rata Salary for September prior to deductions?"
    )
    half_sal = full_month // 2
    correct = rand_fmt(half_sal)
    distractors = [
        rand_fmt(full_month),
        rand_fmt(full_month // 4),
        rand_fmt(half_sal - 2000),
    ]
    expl = (
        f"Pro-rata remuneration is calculated based on days worked: "
        f"15 / 30 * {rand_fmt(full_month)} = {rand_fmt(half_sal)}."
    )
    hint = "Multiply the monthly salary by the fraction of days worked in the month (15/30)."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 5, "05_pro_rata_salary_calculation", item, "mcq", ["pro_rata_salary"])


def archetype_06_thirteenth_cheque_bonus(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    monthly_sal = r.choice([20000, 25000, 30000, 35000])
    bonus_pct = r.choice([50, 75, 100])
    bonus_amt = int(monthly_sal * (bonus_pct / 100))
    total_gross = monthly_sal + bonus_amt
    diag = build_salary_breakdown_waterfall_svg(r, total_gross, int(total_gross * 0.2), int(total_gross * 0.01), int(total_gross * 0.075), 1800, int(total_gross * 0.65), int(total_gross * 0.15))

    q_text = (
        f"At {biz}, {emp} earns a regular basic monthly salary of {rand_fmt(monthly_sal)}. "
        f"In December, {emp} receives an annual bonus (thirteenth cheque) equal to {bonus_pct}% of the basic monthly salary.\n\n"
        f"What is {emp}'s Total Gross Remuneration in December before deductions?"
    )
    correct = rand_fmt(total_gross)
    distractors = [
        rand_fmt(monthly_sal),
        rand_fmt(bonus_amt),
        rand_fmt(monthly_sal * 2),
    ]
    expl = (
        f"The bonus is {bonus_pct}% of {rand_fmt(monthly_sal)} = {rand_fmt(bonus_amt)}. "
        f"Total Gross Remuneration for December = Basic Salary ({rand_fmt(monthly_sal)}) + Bonus ({rand_fmt(bonus_amt)}) "
        f"= {rand_fmt(total_gross)}."
    )
    hint = "Add the bonus amount to the regular basic monthly salary to obtain total gross remuneration."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 6, "06_thirteenth_cheque_bonus_calculation", item, "mcq", ["bonus_calculation"])


def archetype_07_salary_advice_payslip(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    diag = build_salary_breakdown_waterfall_svg(r, 22000, 3960, 220, 1650, 1800, 14370, 3100)

    q_text = (
        f"At month-end, {biz} issues a formal Salary Advice (payslip) to {emp}.\n\n"
        f"Which comprehensive set of details must legally appear on {emp}'s salary advice slip?"
    )
    correct = (
        "Gross Salary, itemized statutory deductions (PAYE, UIF), voluntary deductions (Pension, Medical Aid), "
        "Net Take-Home Pay, and employer contributions made on the employee's behalf."
    )
    distractors = [
        "The business's annual taxable trading profit and the owner's personal vehicle loan balance.",
        "A confidential list of the bank account balances of all fellow co-workers in the company.",
        "The personal credit bureau scores of all credit customers who purchased merchandise during the month.",
    ]
    expl = (
        "A salary advice slip is a legally mandated document showing employee earnings: Gross Salary, itemized statutory "
        "and voluntary deductions, the resulting Net Salary paid, and the employer's contributions to benefit funds."
    )
    hint = "A payslip discloses gross earnings, all individual deductions, net pay, and employer contributions."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 7, "07_salary_advice_payslip_structure", item, "mcq", ["payslip_structure"])


def archetype_08_basic_wage_hourly(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    worker = pick(r, EMPLOYEE_NAMES)
    hourly_rate = r.choice([35, 40, 45, 50, 60])
    ord_hours = 40
    basic_wage = ord_hours * hourly_rate
    diag = build_salary_breakdown_waterfall_svg(r, basic_wage, int(basic_wage * 0.1), int(basic_wage * 0.01), int(basic_wage * 0.05), 200, int(basic_wage * 0.75), int(basic_wage * 0.08))

    q_text = (
        f"At {biz}, {worker} is employed as a weekly-paid warehouse assistant at an ordinary hourly wage rate of {rand_fmt(hourly_rate)}. "
        f"During a normal week with no overtime, {worker} works the standard 40 ordinary hours.\n\n"
        f"What is {worker}'s basic weekly wage prior to deductions?"
    )
    correct = rand_fmt(basic_wage)
    distractors = [
        rand_fmt(basic_wage + 250),
        rand_fmt(basic_wage - 200),
        rand_fmt(hourly_rate * 35),
    ]
    expl = (
        f"Basic wage is calculated as: Ordinary Hours (40) * Hourly Rate ({rand_fmt(hourly_rate)}) "
        f"= {rand_fmt(basic_wage)}."
    )
    hint = "Multiply the 40 standard weekly hours by the agreed ordinary hourly rate."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 8, "08_basic_wage_hourly_calculation", item, "mcq", ["basic_wage_calculation"])


def archetype_09_overtime_wage_rates(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    worker = pick(r, EMPLOYEE_NAMES)
    norm_rate = r.choice([40, 50, 60])
    wkday_ot_hours = r.randint(4, 8)
    sunday_ot_hours = r.randint(2, 5)

    wkday_rate = int(norm_rate * 1.5)
    sunday_rate = norm_rate * 2

    basic_wage = 40 * norm_rate
    wkday_ot_pay = wkday_ot_hours * wkday_rate
    sunday_ot_pay = sunday_ot_hours * sunday_rate
    gross_wage = basic_wage + wkday_ot_pay + sunday_ot_pay
    diag = build_salary_breakdown_waterfall_svg(r, gross_wage, int(gross_wage * 0.12), int(gross_wage * 0.01), int(gross_wage * 0.05), 250, int(gross_wage * 0.72), int(gross_wage * 0.09))

    q_text = (
        f"At {biz}, {worker} earns a normal wage rate of {rand_fmt(norm_rate)} per hour. In a particular week, {worker} works:\n"
        f"- 40 normal hours\n"
        f"- {wkday_ot_hours} hours weekday overtime (paid at 1.5 times the normal rate)\n"
        f"- {sunday_ot_hours} hours Sunday overtime (paid at double the normal rate: 2.0 times)\n\n"
        f"What is {worker}'s Total Gross Wage for the week?"
    )
    correct = rand_fmt(gross_wage)
    distractors = [
        rand_fmt(basic_wage + (wkday_ot_hours + sunday_ot_hours) * norm_rate),
        rand_fmt(gross_wage - 300),
        rand_fmt(basic_wage * 2),
    ]
    expl = (
        f"Normal wage: 40 hrs * {rand_fmt(norm_rate)} = {rand_fmt(basic_wage)}.\n"
        f"Weekday overtime: {wkday_ot_hours} hrs * {rand_fmt(wkday_rate)} (1.5x) = {rand_fmt(wkday_ot_pay)}.\n"
        f"Sunday overtime: {sunday_ot_hours} hrs * {rand_fmt(sunday_rate)} (2.0x) = {rand_fmt(sunday_ot_pay)}.\n"
        f"Total Gross Wage = {rand_fmt(basic_wage)} + {rand_fmt(wkday_ot_pay)} + {rand_fmt(sunday_ot_pay)} = {rand_fmt(gross_wage)}."
    )
    hint = "Weekday overtime is 1.5x normal rate; Sunday/holiday overtime is 2.0x normal rate."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 9, "09_overtime_wage_calculation_rates", item, "mcq", ["overtime_wage_rates"])


def archetype_10_piecework_wages(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    worker = pick(r, EMPLOYEE_NAMES)
    units_produced = r.randint(250, 450)
    rate_per_unit = r.choice([8, 10, 12, 15])
    gross_piecework = units_produced * rate_per_unit
    diag = build_salary_breakdown_waterfall_svg(r, gross_piecework, int(gross_piecework * 0.1), int(gross_piecework * 0.01), int(gross_piecework * 0.05), 180, int(gross_piecework * 0.74), int(gross_piecework * 0.08))

    q_text = (
        f"At {biz}, factory assembler {worker} is remunerated under a piecework incentive wage system at "
        f"{rand_fmt(rate_per_unit)} per completed unit. During the week, {worker} inspects and packs {units_produced} completed units.\n\n"
        f"What is {worker}'s Gross Piecework Wage for the week prior to deductions?"
    )
    correct = rand_fmt(gross_piecework)
    distractors = [
        rand_fmt(gross_piecework + 500),
        rand_fmt(units_produced * 5),
        rand_fmt(gross_piecework - 400),
    ]
    expl = (
        f"Under piecework remuneration, wages are directly tied to output: "
        f"{units_produced} units * {rand_fmt(rate_per_unit)} per unit = {rand_fmt(gross_piecework)}."
    )
    hint = "Multiply the number of completed units by the agreed piece rate per unit."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 10, "10_piecework_incentive_wages", item, "mcq", ["piecework_wages"])


# ============================================================================
# ARCHETYPES 11–20: STATUTORY DEDUCTIONS & CONTRIBUTIONS
# ============================================================================

def archetype_11_paye_income_tax(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    gross_sal = r.choice([22000, 26000, 30000, 34000])
    pension_ded = int(gross_sal * 0.075)
    taxable_inc = gross_sal - pension_ded
    tax_amt = int(taxable_inc * 0.18)
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"{emp} earns a gross monthly salary of {rand_fmt(gross_sal)} at {biz}. "
        f"The pension deduction of {rand_fmt(pension_ded)} is tax-deductible, resulting in a taxable income of {rand_fmt(taxable_inc)}. "
        f"According to the SARS monthly tax deduction tables, the PAYE tax liability is {rand_fmt(tax_amt)}.\n\n"
        f"What is the statutory role of the employer ({biz}) in collecting PAYE?"
    )
    correct = (
        f"The employer acts as a statutory tax collecting agent for SARS, deducting {rand_fmt(tax_amt)} from {emp}'s salary "
        f"and remitting it to SARS by the 7th of the following month."
    )
    distractors = [
        f"The employer retains {rand_fmt(tax_amt)} as extra business trading profit and never pays it to SARS.",
        f"The employer refunds {rand_fmt(tax_amt)} to {emp} as an untaxed fuel allowance at month-end.",
        f"The employer uses {rand_fmt(tax_amt)} to purchase trading inventory on credit.",
    ]
    expl = (
        "Under the PAYE (Pay-As-You-Earn) system, employers are legally required to deduct income tax from employees' "
        "taxable earnings monthly and pay it over to the South African Revenue Service (SARS)."
    )
    hint = "Employers act as collecting agents for SARS, withholding tax and paying it to the revenue service."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 11, "11_paye_income_tax_deduction", item, "mcq", ["paye_deduction"])


def archetype_12_site_system_role(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"In South African payroll administration, what was the primary statutory role of the "
        f"Standard Income Tax on Employees (SITE) system?"
    )
    correct = (
        "A system designed to deduct final income tax on lower-income employee earnings during the year so that "
        "qualifying individuals did not need to submit annual individual tax returns to SARS."
    )
    distractors = [
        "A 50% municipal surcharge added to business water bills to fund local stadium construction.",
        "A voluntary medical insurance scheme operated exclusively by registered commercial banks.",
        "A penalty fine charged to employers who fail to keep stock sheets updated in the warehouse.",
    ]
    expl = (
        "SITE was introduced to tax employees whose earnings fell below a statutory threshold as a final deduction, "
        "relieving low-income workers from the administrative burden of filing annual tax returns."
    )
    hint = "SITE functioned as a final tax deduction mechanism for employees within specified earnings thresholds."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 12, "12_site_tax_system_definition", item, "mcq", ["site_system"])


def archetype_13_uif_employee_deduction(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    gross_sal = r.choice([14000, 16000, 17712, 20000])
    capped_gross = min(gross_sal, 17712)
    uif_employee = int(round(capped_gross * 0.01))
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"{emp} earns a gross monthly salary of {rand_fmt(gross_sal)} at {biz}. "
        f"Under the Unemployment Insurance Act, what is the employee's mandatory UIF deduction rate and monthly deduction?"
    )
    correct = f"1% of gross remuneration (capped at monthly ceiling) = {rand_fmt(uif_employee)}."
    distractors = [
        f"5% of gross remuneration = {rand_fmt(int(gross_sal * 0.05))}.",
        f"7.5% of gross remuneration = {rand_fmt(int(gross_sal * 0.075))}.",
        f"10% of gross remuneration = {rand_fmt(int(gross_sal * 0.10))}.",
    ]
    expl = (
        f"Under South African law, the employee UIF deduction is strictly 1% of gross earnings (up to the statutory monthly "
        f"earnings ceiling of R17 712, giving a maximum deduction of R177.12). For {rand_fmt(gross_sal)}, deduction is {rand_fmt(uif_employee)}."
    )
    hint = "The employee UIF deduction rate is always 1% of gross remuneration."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 13, "13_uif_employee_deduction_rate", item, "mcq", ["uif_employee_deduction"])


def archetype_14_uif_employer_contribution(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    gross_sal = r.choice([15000, 16500, 17712])
    uif_ded = int(round(gross_sal * 0.01))
    total_uif_sars = uif_ded * 2
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"For employee {emp} earning {rand_fmt(gross_sal)}, {biz} deducts 1% UIF ({rand_fmt(uif_ded)}) from the salary.\n\n"
        f"What is the employer's statutory matching contribution, and what is the total amount remitted to SARS for UIF?"
    )
    correct = (
        f"The employer contributes a matching 1% ({rand_fmt(uif_ded)}), making a total of 2% ({rand_fmt(total_uif_sars)}) "
        f"payable to SARS."
    )
    distractors = [
        f"The employer contributes 0%, so only the employee's {rand_fmt(uif_ded)} is paid to SARS.",
        f"The employer contributes 10% ({rand_fmt(gross_sal // 10)}), making {rand_fmt(uif_ded + gross_sal // 10)} payable.",
        f"The employer contributes 5% directly into {emp}'s personal savings account.",
    ]
    expl = (
        f"UIF is a dual contributory system: 1% deducted from employee + 1% matching contribution paid by employer = 2% total "
        f"({rand_fmt(total_uif_sars)}) remitted to SARS monthly via the EMP201 return."
    )
    hint = "The employer matches the employee's 1% deduction with an additional 1% contribution (2% total)."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 14, "14_uif_employer_contribution_rate", item, "mcq", ["uif_employer_contribution"])


def archetype_15_skills_development_levy(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    total_payroll = r.randint(60, 120) * 1000
    sdl_amt = int(total_payroll * 0.01)
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"{biz} has a total monthly staff remuneration payroll of {rand_fmt(total_payroll)} and is registered for SDL with SARS.\n\n"
        f"What is the employer's statutory Skills Development Levy (SDL) contribution, and is it deducted from employees?"
    )
    correct = (
        f"The SDL is 1% of total payroll ({rand_fmt(sdl_amt)}), paid exclusively by the employer as a business expense; "
        f"it is NEVER deducted from employees' salaries."
    )
    distractors = [
        f"The SDL is 1% ({rand_fmt(sdl_amt)}) deducted entirely from employee net pay packets.",
        f"The SDL is 5% ({rand_fmt(total_payroll // 20)}) split equally between the employer and employee.",
        f"The SDL is paid only if employees fail their annual workplace performance reviews.",
    ]
    expl = (
        f"The Skills Development Levy is an employer-only statutory contribution of 1% on total payroll ({rand_fmt(sdl_amt)}). "
        f"It funds national SETA training initiatives and is strictly illegal to deduct from employee remuneration."
    )
    hint = "SDL is an employer-paid expense (1% of payroll); it is never deducted from employee salaries."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 15, "15_skills_development_levy_sdl", item, "mcq", ["sdl_contribution"])


def archetype_16_sars_creditor_combined(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    paye_tot = r.randint(18, 30) * 1000
    uif_emp = r.randint(1200, 1800)
    uif_empr = uif_emp
    sdl_tot = r.randint(1400, 2000)
    total_sars = paye_tot + uif_emp + uif_empr + sdl_tot
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"At month-end, the payroll summary of {biz} shows the following statutory obligations to SARS:\n"
        f"- PAYE income tax deducted: {rand_fmt(paye_tot)}\n"
        f"- UIF deducted from employees: {rand_fmt(uif_emp)}\n"
        f"- UIF employer contribution: {rand_fmt(uif_empr)}\n"
        f"- Skills Development Levy (SDL): {rand_fmt(sdl_tot)}\n\n"
        f"What is the total combined liability owed to the South African Revenue Service (SARS) as a current liability?"
    )
    correct = rand_fmt(total_sars)
    distractors = [
        rand_fmt(paye_tot + uif_emp),
        rand_fmt(total_sars - uif_empr),
        rand_fmt(paye_tot + sdl_tot),
    ]
    expl = (
        f"SARS is a single creditor for all statutory payroll liabilities: "
        f"PAYE ({rand_fmt(paye_tot)}) + Employee UIF ({rand_fmt(uif_emp)}) + Employer UIF ({rand_fmt(uif_empr)}) + "
        f"SDL ({rand_fmt(sdl_tot)}) = {rand_fmt(total_sars)}."
    )
    hint = "Add PAYE, both employee and employer UIF, and the SDL to determine the total SARS liability."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 16, "16_sars_creditor_combined_liability", item, "mcq", ["sars_creditor_liability"])


def archetype_17_sars_payment_deadline(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    month_name = r.choice(["April", "May", "June", "July", "August", "September", "October"])
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"{biz} compiles its Salaries Journal for {month_name}.\n\n"
        f"By which statutory deadline must the business submit its EMP201 return and pay the total PAYE, UIF, "
        f"and SDL to SARS to avoid statutory interest and penalty charges?"
    )
    correct = "By the 7th day of the following month (or the preceding business day if the 7th falls on a weekend or public holiday)."
    distractors = [
        "By the last day of the following financial year (28 February).",
        "Within 90 days after receiving written approval from the Department of Labour.",
        "Whenever the enterprise has surplus cash remaining in its petty cash float.",
    ]
    expl = (
        "Statutory payroll taxes (PAYE, UIF, and SDL) must be remitted to SARS together with the EMP201 return "
        "on or before the 7th day of the month following the payroll deduction."
    )
    hint = "SARS statutory payroll taxes must be settled by the 7th of the following month."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 17, "17_sars_payment_deadline_emp201", item, "mcq", ["sars_deadline"])


def archetype_18_coida_assessment(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"Under the Compensation for Occupational Injuries and Diseases Act (COIDA / Workmen's Compensation), "
        f"employers pay an annual assessment fee to the Compensation Fund.\n\n"
        f"What is the statutory nature of this assessment fee?"
    )
    correct = (
        "It is an annual employer-only expense based on total employee earnings and risk category; "
        "it may NEVER be deducted from employee remuneration."
    )
    distractors = [
        "It is a monthly deduction of 5% subtracted from employee take-home pay packets.",
        "It is a voluntary donation paid only by employees who participate in staff sporting activities.",
        "It is paid directly to commercial banks to cover employee personal vehicle finance.",
    ]
    expl = (
        "COIDA is an annual employer insurance assessment that indemnifies employers against civil claims if workers "
        "are injured on duty. Employers are legally barred from recovering any portion from employees."
    )
    hint = "COIDA is an employer assessment providing workplace injury compensation; workers never pay it."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 18, "18_coida_workmens_compensation", item, "mcq", ["coida_assessment"])


def archetype_19_statutory_vs_voluntary(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"Management at {biz} is classifying payroll deductions into Statutory Compulsory Deductions versus Voluntary Deductions.\n\n"
        f"Which group consists EXCLUSIVELY of statutory compulsory deductions required by South African law?"
    )
    correct = "PAYE (Pay-As-You-Earn income tax) and UIF (Unemployment Insurance Fund)."
    distractors = [
        "Pension Fund contributions and Medical Aid Scheme contributions.",
        "Staff Social Club subscriptions and Trade Union dues.",
        "Staff holiday savings scheme and life insurance policy premiums.",
    ]
    expl = (
        "Statutory deductions are mandated by parliamentary legislation (Income Tax Act for PAYE, Unemployment Insurance Act for UIF). "
        "Pension, Medical Aid, Union dues, and social clubs are contractual or voluntary."
    )
    hint = "Only PAYE and UIF are compulsory by law for all qualifying employees."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 19, "19_statutory_vs_voluntary_distinction", item, "mcq", ["statutory_vs_voluntary"])


def archetype_20_tcoe_total_cost_employment(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    gross_sal = r.choice([25000, 30000, 35000])
    pension_contrib = int(gross_sal * 0.10)
    medical_contrib = 2500
    uif_contrib = int(gross_sal * 0.01)
    sdl_contrib = int(gross_sal * 0.01)

    tot_contrib = pension_contrib + medical_contrib + uif_contrib + sdl_contrib
    tcoe = gross_sal + tot_contrib
    diag = build_salary_breakdown_waterfall_svg(r, gross_sal, int(gross_sal * 0.18), uif_contrib, int(gross_sal * 0.075), 1800, gross_sal - int(gross_sal * 0.265) - 1800, tot_contrib)

    q_text = (
        f"For employee {emp}, {biz} incurs the following monthly payroll costs:\n"
        f"- Gross Salary: {rand_fmt(gross_sal)}\n"
        f"- Pension Fund employer contribution: {rand_fmt(pension_contrib)}\n"
        f"- Medical Aid employer contribution: {rand_fmt(medical_contrib)}\n"
        f"- UIF employer contribution: {rand_fmt(uif_contrib)}\n"
        f"- SDL employer contribution: {rand_fmt(sdl_contrib)}\n\n"
        f"What is the Total Cost of Employment (TCOE) to {biz} for this employee?"
    )
    correct = rand_fmt(tcoe)
    distractors = [
        rand_fmt(gross_sal),
        rand_fmt(gross_sal - tot_contrib),
        rand_fmt(tcoe + 5000),
    ]
    expl = (
        f"Total Cost of Employment to the business = Gross Remuneration ({rand_fmt(gross_sal)}) + "
        f"Total Employer Contributions ({rand_fmt(tot_contrib)}) = {rand_fmt(tcoe)}."
    )
    hint = "Add the Gross Salary to all employer benefit and statutory contributions."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 20, "20_total_cost_of_employment_tcoe", item, "mcq", ["tcoe_calculation"])


# ============================================================================
# ARCHETYPES 21–25: VOLUNTARY DEDUCTIONS & CONTRIBUTIONS (PART 1)
# ============================================================================

def archetype_21_pension_employee_deduction(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    gross_sal = r.choice([20000, 24000, 28000, 32000])
    pct = r.choice([7.5, 8.0])
    pension_ded = int(gross_sal * (pct / 100))
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"{emp} earns a gross monthly basic salary of {rand_fmt(gross_sal)} at {biz}. "
        f"Under the employment contract, the employee contributes {pct}% of basic salary to the Protea Pension Fund.\n\n"
        f"What is the monthly pension deduction subtracted from {emp}'s salary?"
    )
    correct = rand_fmt(pension_ded)
    distractors = [
        rand_fmt(int(gross_sal * 0.01)),
        rand_fmt(pension_ded + 400),
        rand_fmt(int(gross_sal * 0.15)),
    ]
    expl = (
        f"The pension deduction is calculated as: {pct}% of {rand_fmt(gross_sal)} = {rand_fmt(pension_ded)}."
    )
    hint = "Calculate the specified percentage (7.5% or 8%) of the gross basic monthly salary."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 21, "21_pension_fund_employee_deduction", item, "mcq", ["pension_deduction"])


def archetype_22_pension_employer_contribution(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    gross_sal = r.choice([20000, 25000, 30000])
    emp_pct = 7.5
    empr_pct = 10.5
    pension_emp = int(gross_sal * (emp_pct / 100))
    pension_empr = int(gross_sal * (empr_pct / 100))
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"At {biz}, {emp} contributes {emp_pct}% ({rand_fmt(pension_emp)}) to the pension fund. "
        f"The employment agreement stipulates that the employer contributes {empr_pct}% of the employee's basic salary ({rand_fmt(gross_sal)}).\n\n"
        f"What is {biz}'s monthly pension contribution, and how is it treated in the business accounts?"
    )
    correct = (
        f"The employer contribution is {rand_fmt(pension_empr)}, recorded as a separate nominal expense in the General Ledger "
        f"(Debit Pension Contribution, Credit Pension Fund Creditors)."
    )
    distractors = [
        f"The employer contribution is {rand_fmt(pension_emp)}, deducted directly from {emp}'s net salary.",
        f"The employer contribution is {rand_fmt(pension_empr)}, credited directly to Capital.",
        f"The employer pays R0 because employers are legally exempt from contributing to pension schemes.",
    ]
    expl = (
        f"Employer contribution = {empr_pct}% of {rand_fmt(gross_sal)} = {rand_fmt(pension_empr)}. "
        f"Employer contributions are business operating expenses, debited to Pension Fund Contribution and credited to Pension Fund (Liability)."
    )
    hint = "The employer contribution is a business expense (Debit Pension Contribution, Credit Pension Fund)."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 22, "22_pension_fund_employer_contribution", item, "mcq", ["pension_employer_contribution"])


def archetype_23_provident_vs_pension(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"During employee orientation at {biz}, HR explains the difference between a Pension Fund and a Provident Fund.\n\n"
        f"What is the historical structural difference regarding how retirement benefits are paid to members?"
    )
    correct = (
        "A Pension Fund traditionally pays up to one-third as a lump sum and the remaining two-thirds as an ongoing monthly annuity, "
        "whereas a Provident Fund historically allowed the member to take the entire retirement balance as a single lump sum."
    )
    distractors = [
        "A Pension Fund is paid by the government, whereas a Provident Fund is operated by trade unions.",
        "A Pension Fund is only available to delivery drivers, whereas a Provident Fund is restricted to business owners.",
        "A Pension Fund deduction is illegal in South Africa, whereas Provident Funds are compulsory for all citizens.",
    ]
    expl = (
        "Traditionally, Pension Funds require at least two-thirds of retirement capital to purchase an ongoing pension annuity, "
        "whereas Provident Funds permitted members to withdraw the full amount as a cash lump sum upon retirement."
    )
    hint = "Pension funds require ongoing annuity payments upon retirement; provident funds historically permitted full lump-sum cash payouts."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 23, "23_provident_fund_vs_pension_fund", item, "mcq", ["provident_vs_pension"])


def archetype_24_medical_aid_employee_deduction(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    member_fee = r.choice([1600, 1800, 2000])
    dependents = r.randint(1, 3)
    dep_fee = 800
    total_scheme_fee = member_fee + dependents * dep_fee
    employee_share = total_scheme_fee // 2
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"{emp} joins the Discovery Health Medical Scheme through {biz}. "
        f"The total monthly premium is {rand_fmt(total_scheme_fee)} (primary member {rand_fmt(member_fee)} plus "
        f"{dependents} dependents at {rand_fmt(dep_fee)} each). Under company policy, the employee pays 50% of the premium.\n\n"
        f"What is the monthly medical aid deduction subtracted from {emp}'s salary?"
    )
    correct = rand_fmt(employee_share)
    distractors = [
        rand_fmt(total_scheme_fee),
        rand_fmt(member_fee),
        rand_fmt(employee_share + 500),
    ]
    expl = (
        f"The employee's deduction is 50% of the total monthly scheme premium: "
        f"50% of {rand_fmt(total_scheme_fee)} = {rand_fmt(employee_share)}."
    )
    hint = "Calculate the employee's 50% portion of the total medical aid premium."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 24, "24_medical_aid_employee_deduction", item, "mcq", ["medical_aid_deduction"])


def archetype_25_medical_aid_employer_contribution(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    emp_ded = r.choice([1400, 1600, 1800, 2000])
    empr_contrib = emp_ded  # Rand-for-Rand 1:1
    tot_med_creditor = emp_ded + empr_contrib
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"At {biz}, employee {emp} has {rand_fmt(emp_ded)} deducted for medical aid. "
        f"{biz} contributes on a Rand-for-Rand basis (1:1 matching contribution: {rand_fmt(empr_contrib)}).\n\n"
        f"What is the total liability payable to the Medical Aid Scheme creditor at month-end?"
    )
    correct = rand_fmt(tot_med_creditor)
    distractors = [
        rand_fmt(emp_ded),
        rand_fmt(tot_med_creditor + 1000),
        rand_fmt(emp_ded // 2),
    ]
    expl = (
        f"The total liability payable to the medical aid scheme equals the employee's deduction ({rand_fmt(emp_ded)}) "
        f"plus the employer's matching subsidy ({rand_fmt(empr_contrib)}) = {rand_fmt(tot_med_creditor)}."
    )
    hint = "Combine the employee deduction and the employer's matching contribution to find total creditor liability."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 25, "25_medical_aid_employer_contribution", item, "mcq", ["medical_aid_employer_contribution"])


# ============================================================================
# EXPORT REGISTRY BUILDERS 01–25
# ============================================================================

BUILDERS_01_25: Dict[str, Any] = {
    "01_glossary_salary_vs_wage": archetype_01_salary_vs_wage,
    "02_employer_vs_employee_definitions": archetype_02_employer_vs_employee,
    "03_gross_salary_annual_to_monthly": archetype_03_gross_salary_annual_monthly,
    "04_salary_scales_notches_progression": archetype_04_salary_scale_notches,
    "05_pro_rata_salary_calculation": archetype_05_pro_rata_salary,
    "06_thirteenth_cheque_bonus_calculation": archetype_06_thirteenth_cheque_bonus,
    "07_salary_advice_payslip_structure": archetype_07_salary_advice_payslip,
    "08_basic_wage_hourly_calculation": archetype_08_basic_wage_hourly,
    "09_overtime_wage_calculation_rates": archetype_09_overtime_wage_rates,
    "10_piecework_incentive_wages": archetype_10_piecework_wages,
    "11_paye_income_tax_deduction": archetype_11_paye_income_tax,
    "12_site_tax_system_definition": archetype_12_site_system_role,
    "13_uif_employee_deduction_rate": archetype_13_uif_employee_deduction,
    "14_uif_employer_contribution_rate": archetype_14_uif_employer_contribution,
    "15_skills_development_levy_sdl": archetype_15_skills_development_levy,
    "16_sars_creditor_combined_liability": archetype_16_sars_creditor_combined,
    "17_sars_payment_deadline_emp201": archetype_17_sars_payment_deadline,
    "18_coida_workmens_compensation": archetype_18_coida_assessment,
    "19_statutory_vs_voluntary_distinction": archetype_19_statutory_vs_voluntary,
    "20_total_cost_of_employment_tcoe": archetype_20_tcoe_total_cost_employment,
    "21_pension_fund_employee_deduction": archetype_21_pension_employee_deduction,
    "22_pension_fund_employer_contribution": archetype_22_pension_employer_contribution,
    "23_provident_fund_vs_pension_fund": archetype_23_provident_vs_pension,
    "24_medical_aid_employee_deduction": archetype_24_medical_aid_employee_deduction,
    "25_medical_aid_employer_contribution": archetype_25_medical_aid_employer_contribution,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

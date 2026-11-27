"""Managing Resources - Grade 10 Accounting Term 1
Archetypes 26 to 50:
26-34: Labour Costs, Wage Structure & Statutory Deductions
35-42: Managing Cash & Working Capital Resources (Cash Float, Petty Cash, Debtors, Creditors)
43-50: Break-Even Foundations & Fixed Capital Asset Management

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R380 000)
- Complete Break-even and Working Capital calculations
- Zero synthetic shims.
"""

from __future__ import annotations
import random
from typing import Dict, Any, List, Callable

from app.utils.grade10_accounting.managing_resources_common import (
    T,
    pick,
    finish,
    rand_fmt,
    BUSINESS_NAMES,
    OWNER_NAMES,
    EMPLOYEE_NAMES,
    PRODUCT_NAMES,
    break_even_chart_svg,
    inventory_reorder_level_svg,
    wage_payslip_breakdown_svg,
)


# ----------------------------------------------------------------------------
# 26. Labour Costs: Statutory Deduction - UIF Calculation (1% Employee + 1% Employer)
# ----------------------------------------------------------------------------
S26 = "26_labour_costs_statutory_deduction_uif_calculation"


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


def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    emp = pick(r, EMPLOYEE_NAMES)
    biz = pick(r, BUSINESS_NAMES)
    gross_wage = r.choice([6000, 7500, 8400, 9600, 12000, 15000])
    uif_deduct = int(round(gross_wage * 0.01))
    uif_contrib = uif_deduct
    uif_total = uif_deduct + uif_contrib
    
    gw_str = rand_fmt(gross_wage)
    d_str = rand_fmt(uif_deduct)
    tot_str = rand_fmt(uif_total)
    
    spec = wage_payslip_breakdown_svg(r, gross_wage - 1000, 1000, gross_wage, uif_deduct, gross_wage - uif_deduct)
    
    q_text = (
        f"**{emp}** earns a gross monthly wage of **{gw_str}** at **{biz}**.\n"
        f"Under the Unemployment Insurance Act (UIF):\n"
        f"- The employee contributes **1%** deducted from gross wages.\n"
        f"- The employer contributes an equal **1%** on behalf of the employee.\n\n"
        f"Calculate the employee's UIF deduction and the total monthly amount payable to the UIF commissioner."
    )
    correct = (
        f"Employee deduction = {d_str} (1%); Employer contribution = {d_str} (1%); "
        f"Total payment to UIF commissioner = {tot_str} (2% of gross wage)."
    )
    distractors = [
        f"Employee deduction = {tot_str} (2%); Employer contribution = R0; Total payment = {tot_str}.",
        f"Employee deduction = {d_str}; Employer contribution = {rand_fmt(gross_wage * 0.05)}; Total payment = {rand_fmt(gross_wage * 0.06)}.",
        f"Employee deduction = R0; UIF is paid entirely by the South African Reserve Bank.",
    ]
    expl = (
        f"UIF Statutory Calculation:\n"
        f"1. Employee Deduction (1%): $${gw_str} \\times 1\\% = {d_str}$$\n"
        f"2. Employer Contribution (1%): $${gw_str} \\times 1\\% = {d_str}$$\n"
        f"3. Total Payment to UIF: $${d_str} + {d_str} = {tot_str}$$\n\n"
        f"*Note:* The employer is legally required to pay 2% of gross payroll to the UIF by the 7th of the following month."
    )
    hint = f"Employee pays 1% (deducted from wage); employer matches 1% (business expense); total paid to UIF is 2%."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 26, S26, pick(seed, v), "labour_calculation", ["uif_statutory_deduction", "unemployment_insurance_act"])


# ----------------------------------------------------------------------------
# 27. Labour Costs: Statutory Employer Levy - Skills Development Levy (SDL 1%)
# ----------------------------------------------------------------------------
S27 = "27_labour_costs_statutory_employer_levy_sdl"


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    payroll = r.choice([45000, 60000, 80000, 100000, 150000])
    sdl = int(round(payroll * 0.01))
    
    p_str = rand_fmt(payroll)
    sdl_str = rand_fmt(sdl)
    
    q_text = (
        f"**{biz}** has a total monthly staff payroll (gross wages and salaries) of **{p_str}**.\n"
        f"The business is registered for the **Skills Development Levy (SDL)** at the statutory rate of **1%**.\n\n"
        f"Calculate the monthly SDL payable by the employer and state whether this levy is deducted from employee wages."
    )
    correct = (
        f"SDL payable = {sdl_str}; it is an employer contribution paid entirely by the business "
        f"and is NEVER deducted from employee earnings."
    )
    distractors = [
        f"SDL payable = {sdl_str}; it is deducted directly from employee net take-home pay.",
        f"SDL payable = {rand_fmt(payroll * 0.05)}; it is shared equally between the employer and the trade union.",
        f"SDL payable = R0; retail sole proprietors are exempt from all training levies under GAAP.",
    ]
    expl = (
        f"Skills Development Levy (SDL):\n"
        f"$$SDL = Total\\ Gross\\ Payroll \\times 1\\% = {p_str} \\times 1\\% = {sdl_str}$$\n\n"
        f"Legal Principle: SDL is an employer-only statutory contribution used to fund national SETA skills training. "
        f"It is an operational expense for the business and cannot be deducted from employees' wages."
    )
    hint = f"SDL is 1% of total gross payroll paid entirely by the employer; it is never deducted from employees."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 27, S27, pick(seed, v), "labour_calculation", ["skills_development_levy_sdl", "employer_statutory_contributions"])


# ----------------------------------------------------------------------------
# 28. Labour Costs: Non-Statutory Voluntary Deductions
# ----------------------------------------------------------------------------
S28 = "28_labour_costs_non_statutory_voluntary_deductions"


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    
    q_text = (
        f"In compiling the monthly Wage Register, which of the following deductions are classified as "
        f"**Statutory (compulsory by national law)** versus **Non-Statutory (voluntary agreements)**?"
    )
    correct = (
        "Statutory (compulsory): UIF (Unemployment Insurance Fund) and PAYE (Income Tax); "
        "Non-Statutory (voluntary): Pension fund, Medical aid scheme, and Staff social club."
    )
    distractors = [
        "Statutory: Pension fund and Medical aid; Non-Statutory: UIF and PAYE income tax.",
        "All deductions are compulsory statutory deductions under the Basic Conditions of Employment Act.",
        "All deductions are strictly voluntary; employees can choose whether to pay UIF or income tax.",
    ]
    expl = (
        f"Statutory vs Non-Statutory Wage Deductions:\n"
        f"- **Statutory Deductions:** Enforced by South African law (UIF at 1%, PAYE income tax under the Income Tax Act). Employers face severe criminal penalties for failure to deduct.\n"
        f"- **Non-Statutory Deductions:** Agreed voluntarily in the employment contract between worker and employer (Pension/Provident fund, Medical Aid, Union dues, staff loan repayments)."
    )
    hint = f"UIF and PAYE are required by law (statutory); Pension, Medical Aid, and Social Club are voluntary agreements."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 28, S28, pick(seed, v), "labour_theory", ["statutory_vs_voluntary_deductions", "wage_register_classification"])


# ----------------------------------------------------------------------------
# 29. Labour Costs: Gross vs Net Wage Calculation
# ----------------------------------------------------------------------------
S29 = "29_labour_costs_gross_vs_net_wage_calculation"


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    emp = pick(r, EMPLOYEE_NAMES)
    biz = pick(r, BUSINESS_NAMES)
    basic = r.choice([6000, 7200, 8000, 9000])
    ot = r.choice([1200, 1600, 2000])
    gross = basic + ot
    uif = int(gross * 0.01)
    pension = int(gross * 0.075)  # 7.5%
    med = r.choice([400, 500, 600])
    total_deduct = uif + pension + med
    net_wage = gross - total_deduct
    
    b_str = rand_fmt(basic)
    ot_str = rand_fmt(ot)
    gw_str = rand_fmt(gross)
    uif_str = rand_fmt(uif)
    pen_str = rand_fmt(pension)
    med_str = rand_fmt(med)
    tot_ded_str = rand_fmt(total_deduct)
    net_str = rand_fmt(net_wage)
    
    spec = wage_payslip_breakdown_svg(r, basic, ot, gross, total_deduct, net_wage)
    
    q_text = (
        f"**{emp}**'s monthly remuneration details at **{biz}** for April 2026 reflect:\n"
        f"- Basic wage: **{b_str}**\n"
        f"- Overtime earned: **{ot_str}**\n"
        f"- UIF deduction (1%): **{uif_str}**\n"
        f"- Pension fund deduction (7.5% of gross): **{pen_str}**\n"
        f"- Staff medical aid contribution: **{med_str}**\n\n"
        f"Calculate the **Gross Wage**, **Total Deductions**, and the **Net Wage Payable**."
    )
    correct = f"Gross Wage = {gw_str} | Total Deductions = {tot_ded_str} | Net Wage Payable = {net_str}."
    distractors = [
        f"Gross Wage = {b_str} | Total Deductions = {tot_ded_str} | Net Wage Payable = {rand_fmt(basic - total_deduct)}.",
        f"Gross Wage = {gw_str} | Total Deductions = {uif_str} | Net Wage Payable = {rand_fmt(gross - uif)}.",
        f"Gross Wage = {rand_fmt(gross + total_deduct)} | Total Deductions = {tot_ded_str} | Net Wage Payable = {gw_str}.",
    ]
    expl = (
        f"Wage Register Computation:\n"
        f"1. Gross Wage: $$Basic ({b_str}) + Overtime ({ot_str}) = {gw_str}$$\n"
        f"2. Total Deductions: $$UIF ({uif_str}) + Pension ({pen_str}) + Medical ({med_str}) = {tot_ded_str}$$\n"
        f"3. Net Wage Payable: $$Gross ({gw_str}) - Total\\ Deductions ({tot_ded_str}) = {net_str}$$\n\n"
        f"The Net Wage ({net_str}) is the take-home cash transferred into the employee's bank account."
    )
    hint = f"Gross Wage = Basic + Overtime. Net Wage = Gross Wage minus Total Deductions (UIF + Pension + Medical)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 29, S29, pick(seed, v), "labour_calculation", ["gross_to_net_wage_computation", "take_home_pay_calculation"])


# ----------------------------------------------------------------------------
# 30. Labour Costs: Total Cost of Employment to the Business
# ----------------------------------------------------------------------------
S30 = "30_labour_costs_total_cost_of_employment_to_business"


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    emp = pick(r, EMPLOYEE_NAMES)
    biz = pick(r, BUSINESS_NAMES)
    gross = r.choice([8000, 10000, 12000, 14000])
    uif_er = int(gross * 0.01)
    sdl_er = int(gross * 0.01)
    pension_er = int(gross * 0.08)  # 8% employer pension contribution
    er_contributions = uif_er + sdl_er + pension_er
    total_cost = gross + er_contributions
    
    gw_str = rand_fmt(gross)
    uif_str = rand_fmt(uif_er)
    sdl_str = rand_fmt(sdl_er)
    pen_str = rand_fmt(pension_er)
    tot_str = rand_fmt(total_cost)
    
    q_text = (
        f"**{biz}** employs **{emp}** at a monthly gross wage of **{gw_str}**.\n"
        f"In addition to gross pay, the employer pays the following statutory and company contributions:\n"
        f"- Employer UIF contribution (1%): **{uif_str}**\n"
        f"- Skills Development Levy (1%): **{sdl_str}**\n"
        f"- Employer pension fund contribution (8%): **{pen_str}**\n\n"
        f"Calculate the **Total Cost of Employment (CTC)** to the business for employing {emp} for the month."
    )
    correct = tot_str
    distractors = [
        gw_str,
        rand_fmt(gross - er_contributions),
        rand_fmt(total_cost + 1000),
    ]
    expl = (
        f"Total Cost of Employment Formula:\n"
        f"$$Total\\ Employment\\ Cost = Gross\\ Wage + Employer\\ Contributions$$\n"
        f"$$Employer\\ Contributions = UIF ({uif_str}) + SDL ({sdl_str}) + Pension ({pen_str}) = {rand_fmt(er_contributions)}$$\n"
        f"$$Total\\ Cost = {gw_str} + {rand_fmt(er_contributions)} = {tot_str}$$\n\n"
        f"*Crucial Concept:* An employee costs the enterprise significantly more than their gross wage due to mandatory and contractual employer-side contributions."
    )
    hint = f"Add the employer's contributions (UIF + SDL + Pension) to the Gross Wage to find Total Employment Cost."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 30, S30, pick(seed, v), "labour_calculation", ["total_cost_of_employment", "employer_contributions_burden"])


# ----------------------------------------------------------------------------
# 31. Labour Costs: Wage Register Ledger Recording
# ----------------------------------------------------------------------------
S31 = "31_labour_costs_wage_register_ledger_recording"


def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    gross = 50000
    uif_ee = 500
    uif_er = 500
    uif_total = 1000
    net_paid = 49500
    
    q_text = (
        f"At the end of the month, the total Wage Register of a trading business shows:\n"
        f"- Gross wages: **R50 000**\n"
        f"- Employee UIF deductions (1%): **R500**\n"
        f"- Net wages paid to employees by EFT: **R49 500**\n"
        f"- Employer UIF contribution (1%): **R500**\n\n"
        f"How is this monthly wage run recorded in the General Ledger?"
    )
    correct = (
        "Debit: Wages Expense (R50 000) & UIF Contribution Expense (R500) | "
        "Credit: Bank (R49 500) & UIF Creditors / SARS (R1 000)"
    )
    distractors = [
        "Debit: Bank (R49 500) | Credit: Wages Expense (R49 500) [Deductions omitted]",
        "Debit: Wages Expense (R49 500) | Credit: Bank (R49 500) [Gross wage ignored]",
        "Debit: UIF Creditors (R1 000) | Credit: Bank (R1 000) [Only deductions recorded]",
    ]
    expl = (
        f"General Ledger Posting for Wages:\n"
        f"1. **Debit Wages (Nominal Expense):** R50 000 (Gross wage earned by workers)\n"
        f"2. **Debit UIF Contribution (Expense):** R500 (Employer's 1% cost)\n"
        f"3. **Credit Bank (Asset reduction):** R49 500 (Actual cash disbursed to workers)\n"
        f"4. **Credit UIF Creditors (Liability):** R1 000 (Combined 1% employee + 1% employer owed to the state).\n\n"
        f"Check: Total Debits (R50 500) = Total Credits (R50 500)."
    )
    hint = f"Wages expense is debited at Gross; Bank is credited at Net; deductions are credited to liability accounts."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 31, S31, pick(seed, v), "labour_ledger", ["wage_register_ledger_posting", "payroll_accounting_entries"])


# ----------------------------------------------------------------------------
# 32. Labour Costs: Piece Work vs Time Rate Incentives
# ----------------------------------------------------------------------------
S32 = "32_labour_costs_piece_work_vs_time_rate_incentives"


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    
    q_text = (
        f"In manufacturing and commercial trades, how does a **Piecework remuneration system** "
        f"differ from a **Time-rate remuneration system**, and what is its primary operational benefit?"
    )
    correct = (
        "Piecework pays workers based on the number of acceptable units produced (rewarding high productivity), "
        "whereas time-rate pays a fixed hourly or monthly wage regardless of output volume."
    )
    distractors = [
        "Piecework pays workers in free company merchandise, whereas time-rate pays in physical gold bullion.",
        "Piecework is permitted only on weekends, whereas time-rate applies exclusively to night shifts.",
        "Piecework guarantees that no worker can make mistakes, whereas time-rate leads to 100% defective products.",
    ]
    expl = (
        f"Remuneration Methods:\n"
        f"- **Time-Rate System:** Workers are paid for time spent on the job (R/hour or R/month). Simpler to calculate, but offers little incentive for exceptional speed or output.\n"
        f"- **Piecework System:** Remuneration is directly tied to output (R per completed unit). It directly incentivizes workers to increase productivity, although strict quality control is required to prevent rushed, defective work."
    )
    hint = f"Piecework pays per unit produced (incentivizes volume); time-rate pays per hour worked."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 32, S32, pick(seed, v), "labour_theory", ["piecework_vs_time_rate", "worker_incentive_systems"])


# ----------------------------------------------------------------------------
# 33. Labour Costs: Minimum Wage Legislation Compliance
# ----------------------------------------------------------------------------
S33 = "33_labour_costs_minimum_wage_legislation_compliance"


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"Under the South African **National Minimum Wage Act**, what is the legal obligation of **{biz}** "
        f"regarding employee remuneration?"
    )
    correct = (
        "The business is legally prohibited from paying any worker an hourly rate below the statutory national minimum wage, "
        "and this minimum rate cannot be waived by private contract or employee agreement."
    )
    distractors = [
        "The business can pay whatever rate the owner chooses, provided the employee signs a private waiver.",
        "Minimum wage applies only to government departments and excludes all private sector retail shops.",
        "The business must pay all general assistants the exact same salary as the chief executive manager.",
    ]
    expl = (
        f"National Minimum Wage Compliance:\n"
        f"- The National Minimum Wage Act sets a legally binding hourly wage floor below which no worker may be remunerated.\n"
        f"- Contracts that attempt to pay less are null and void under South African labour law, exposing the business to heavy Department of Employment and Labour penalties."
    )
    hint = f"The National Minimum Wage is a legally binding floor; private agreements to pay less are completely illegal."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 33, S33, pick(seed, v), "labour_theory", ["national_minimum_wage_compliance", "statutory_labour_protection"])


# ----------------------------------------------------------------------------
# 34. Labour Costs: Productivity and Idle Time Management
# ----------------------------------------------------------------------------
S34 = "34_labour_costs_productivity_and_idle_time_management"


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"In analyzing labour efficiency, the production supervisor of **{biz}** notices that workers were paid "
        f"for 40 hours during a week, but machine load-shedding and raw material delays caused **8 hours of unallocated idle time**.\n\n"
        f"What is the financial impact of unmanaged **idle time** on the business's unit cost of production?"
    )
    correct = (
        "It increases the effective labour cost per unit produced, because the business incurs the full wage expense "
        "without obtaining productive output during the idle hours."
    )
    distractors = [
        "It automatically reduces total fixed costs by 50% across all departments.",
        "It generates extra tax credits from the South African Revenue Service to offset the loss.",
        "Idle time has zero financial impact because workers are paid on an hourly basis.",
    ]
    expl = (
        f"Financial Impact of Idle Time:\n"
        f"- Idle time occurs when workers are available and paid, but cannot produce due to machine breakdowns, power outages, or material shortages.\n"
        f"- Because wages continue to be paid, total output drops, which drives up the **effective labour cost per unit**, eroding the business's gross profit margin."
    )
    hint = f"Idle time means paying wages without getting output, which drives up the cost per unit produced."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 34, S34, pick(seed, v), "labour_theory", ["idle_time_management", "labour_productivity_unit_cost"])


# ----------------------------------------------------------------------------
# 35. Cash Management: Daily Takings and Prompt Banking
# ----------------------------------------------------------------------------
S35 = "35_cash_management_daily_takings_and_prompt_banking"


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"Which internal cash control practice is essential to prevent theft and cash shortages at **{biz}**?"
    )
    correct = (
        "Reconciling the daily cash register roll (CRT) against actual cash counted, maintaining a constant cash float, "
        "and banking each day's takings intact without using till money to make ad-hoc cash payments."
    )
    distractors = [
        "Allowing store cashiers to take cash home over the weekend to deposit on Monday afternoon.",
        "Using cash directly from till drawers to pay suppliers and personal owner drawings without receipts.",
        "Keeping all sales takings in an unlocked cardboard box next to the front door.",
    ]
    expl = (
        f"Internal Control Over Cash Receipts (CAPS Unit 3):\n"
        f"1. **Reconciliation:** Match physical cash in till with the electronic Cash Register Tape (CRT) daily.\n"
        f"2. **Banking Intact:** Deposit the exact total sales takings into the bank account without dipping into it for expenses.\n"
        f"3. **Fixed Float:** Keep a small, recorded change float and never mix float money with trading sales."
    )
    hint = f"Always bank daily takings INTACT and reconcile cash counted with the cash register tape daily."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 35, S35, pick(seed, v), "cash_management", ["banking_daily_takings_intact", "internal_cash_controls"])


# ----------------------------------------------------------------------------
# 36. Cash Management: Petty Cash Imprest System
# ----------------------------------------------------------------------------
S36 = "36_cash_management_petty_cash_imprest_system"


def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    float_amt = r.choice([1000, 1500, 2000])
    spent = r.choice([650, 820, 1150])
    remaining = float_amt - spent
    
    f_str = rand_fmt(float_amt)
    s_str = rand_fmt(spent)
    r_str = rand_fmt(remaining)
    
    q_text = (
        f"**{biz}** operates its Petty Cash under the **Imprest System** with a fixed float of **{f_str}**.\n"
        f"During the month, authorized petty cash vouchers for minor expenses (postage, milk, cleaning) totaled **{s_str}**, "
        f"leaving **{r_str}** cash in the petty cash box.\n\n"
        f"Under the Imprest System, what amount must the reimbursement cheque/EFT be drawn for at month-end?"
    )
    correct = (
        f"Reimbursement cheque must be drawn for exactly {s_str} (the total spent), "
        f"restoring the cash float back to its original imprest balance of {f_str}."
    )
    distractors = [
        f"Reimbursement cheque must be drawn for {f_str}, doubling the total cash in the box to {rand_fmt(float_amt * 2)}.",
        f"Reimbursement cheque must be drawn for {r_str} (the amount remaining in the box).",
        f"No cheque is drawn; petty cash floats never need replenishing under GAAP.",
    ]
    expl = (
        f"Petty Cash Imprest System:\n"
        f"- An imprest system maintains a constant, predetermined cash float ({f_str}).\n"
        f"- At the end of each period, the custodian tallies approved vouchers ({s_str}) and cash remaining ({r_str}).\n"
        f"- An EFT/cheque is drawn for the **exact amount spent ({s_str})**, bringing the physical cash back to the imprest total ({f_str})."
    )
    hint = f"Under the imprest system, the replenishment equals the exact amount spent ({s_str}) to restore the float to {f_str}."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 36, S36, pick(seed, v), "cash_management", ["petty_cash_imprest_system", "imprest_float_restoration"])


# ----------------------------------------------------------------------------
# 37. Cash Management: Bank Overdraft Management
# ----------------------------------------------------------------------------
S37 = "37_cash_management_bank_overdraft_management"


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"When **{biz}** utilizes a commercial bank overdraft facility, "
        f"how is an overdrawn bank account classified on the Balance Sheet, and what commercial risk does it carry?"
    )
    correct = (
        "Classified as a Current Liability (credit balance payable on demand); "
        "it carries high interest rates and can be recalled by the bank on short notice if liquidity deteriorates."
    )
    distractors = [
        "Classified as a Non-current Asset because it represents cash granted by the bank.",
        "Classified as an Owner's Equity capital reserve that never has to be repaid.",
        "Classified as an Operating Expense in the Trading section of the Income Statement.",
    ]
    expl = (
        f"Bank Overdraft Management:\n"
        f"- An overdrawn bank account (negative cash balance) means the business is using bank credit.\n"
        f"- Disclosed as a **Current Liability** in the Statement of Financial Position.\n"
        f"- Overdrafts carry high floating interest rates and are repayable on demand, so management must prioritize returning to a positive bank balance."
    )
    hint = f"An overdrawn bank account is a Current Liability (credit balance) carrying high interest and recall risk."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 37, S37, pick(seed, v), "cash_management", ["bank_overdraft_liability", "liquidity_risk_management"])


# ----------------------------------------------------------------------------
# 38. Debtors Management: Credit Screening and Limits
# ----------------------------------------------------------------------------
S38 = "38_debtors_management_credit_screening_and_limits"


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"Before granting a new customer a 30-day credit facility at **{biz}**, "
        f"which internal credit control procedures should the credit manager perform to minimize bad debts?"
    )
    correct = (
        "Require a formal credit application, conduct credit bureau background checks, verify trade references and bank codes, "
        "and establish a strict maximum credit limit commensurate with the customer's financial capacity."
    )
    distractors = [
        "Grant unlimited credit immediately to all customers who enter the store to maximize sales volume.",
        "Require the customer to hand over their personal house keys as physical collateral.",
        "Refuse all credit sales completely, because extending credit is prohibited in retail trading.",
    ]
    expl = (
        f"Internal Controls Over Debtors:\n"
        f"- **Credit Vetting:** Verifying creditworthiness before goods are supplied prevents future bad debts.\n"
        f"- **Credit Limits:** Capping the maximum balance a debtor can owe prevents overexposure to single-customer defaults.\n"
        f"- **Monitoring:** Tracking credit balances weekly ensures customers do not exceed approved limits."
    )
    hint = f"Vetting customers through credit checks and setting credit limits prevents bad debt losses."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 38, S38, pick(seed, v), "debtors_management", ["credit_screening_and_limits", "credit_control_policy"])


# ----------------------------------------------------------------------------
# 39. Debtors Management: 30-Day Settlement and Discounts
# ----------------------------------------------------------------------------
S39 = "39_debtors_management_30_day_settlement_and_discounts"


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"Why does **{biz}** offer credit customers a **5% settlement discount** if they pay their accounts "
        f"within 10 days, instead of waiting for the full 30-day credit period?"
    )
    correct = (
        "To accelerate cash inflows, shorten the cash conversion cycle, reduce the risk of defaults, "
        "and diminish administrative costs of chasing overdue accounts."
    )
    distractors = [
        "Because the business is legally required to surrender 5% of all sales to commercial banks.",
        "To intentionally reduce net profit so the business avoids paying VAT to SARS.",
        "Because credit customers refuse to take delivery of goods unless a cash discount is paid in advance.",
    ]
    expl = (
        f"Rationale for Early Settlement Discounts:\n"
        f"- Offering a discount (e.g. 5% within 10 days) incentivizes debtors to pay rapidly.\n"
        f"- Although the business forfeits a small percentage of profit (Discount Allowed), it receives immediate cash to buy fresh stock, pay creditors, and eliminate bad debt risks."
    )
    hint = f"Settlement discounts accelerate cash inflows, improve working capital liquidity, and reduce bad debt risks."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 39, S39, pick(seed, v), "debtors_management", ["debtor_settlement_discounts", "cash_flow_acceleration"])


# ----------------------------------------------------------------------------
# 40. Debtors Management: Interest on Overdue Accounts
# ----------------------------------------------------------------------------
S40 = "40_debtors_management_interest_on_overdue_accounts"


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    debtor = pick(r, EMPLOYEE_NAMES)
    biz = pick(r, BUSINESS_NAMES)
    balance = r.choice([8000, 12000, 15000, 20000])
    rate = 2  # 2% per month
    interest = int(balance * (rate / 100))
    
    b_str = rand_fmt(balance)
    int_str = rand_fmt(interest)
    
    q_text = (
        f"Debtor **{debtor}** has an overdue account balance of **{b_str}** that is 60 days past the agreed payment date.\n"
        f"According to credit terms, **{biz}** charges **{rate}% interest per month** on overdue accounts.\n\n"
        f"Calculate the monthly interest charged and state the General Ledger entry."
    )
    correct = (
        f"Interest = {int_str}; Debit: Debtors Control (+Assets {int_str}) | Credit: Interest on Overdue Debtors (+Owner's Equity {int_str})."
    )
    distractors = [
        f"Interest = {int_str}; Debit: Interest Expense | Credit: Bank {int_str}.",
        f"Interest = {rand_fmt(balance * 0.20)}; Debit: Bad Debts | Credit: Debtors Control {int_str}.",
        f"Interest = {int_str}; Debit: Bank | Credit: Debtors Control {int_str}.",
    ]
    expl = (
        f"Interest on Overdue Debtors:\n"
        f"$$Interest = Overdue\\ Balance \\times Rate = {b_str} \\times {rate}\\% = {int_str}$$\n\n"
        f"General Ledger Recording:\n"
        f"- **Debit:** Debtors Control (Asset increases as the debtor now owes this extra interest: +Assets {int_str})\n"
        f"- **Credit:** Interest on Overdue Debtors (Operating Income increasing Net Profit: +Owner's Equity {int_str})."
    )
    hint = f"Interest increases the amount the debtor owes (Debit Debtors Control) and is income for the business (Credit Interest Income)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 40, S40, pick(seed, v), "debtors_management", ["interest_on_overdue_debtors", "overdue_account_penalty"])


# ----------------------------------------------------------------------------
# 41. Creditors Management: Credit Terms and Discounts
# ----------------------------------------------------------------------------
S41 = "41_creditors_management_credit_terms_and_discounts"


def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    invoice_amt = r.choice([30000, 40000, 50000, 60000])
    disc_pct = 5
    disc_amt = int(invoice_amt * (disc_pct / 100))
    pay_amt = invoice_amt - disc_amt
    
    inv_str = rand_fmt(invoice_amt)
    d_str = rand_fmt(disc_amt)
    p_str = rand_fmt(pay_amt)
    
    q_text = (
        f"**{biz}** receives an invoice of **{inv_str}** from a supplier with terms: *5% discount if paid within 15 days, net 30 days*.\n\n"
        f"If the business pays within the 15-day discount window, what is the cash payment required, "
        f"and what financial benefit does managing creditors effectively provide?"
    )
    correct = (
        f"Cash payment required = {p_str} (earning {d_str} discount);\n"
        f"taking settlement discounts directly reduces cost of stock, increases net profit, and maintains strong supplier goodwill."
    )
    distractors = [
        f"Cash payment required = {inv_str}; suppliers never allow discounts on invoices exceeding R10 000.",
        f"Cash payment required = {d_str}; the remaining balance is forgiven under the Prudence principle.",
        f"Cash payment required = {rand_fmt(invoice_amt + disc_amt)}; early payment incurs a penalty surcharge.",
    ]
    expl = (
        f"Managing Creditors & Settlement Discounts:\n"
        f"$$Discount\\ Earned = {inv_str} \\times 5\\% = {d_str}$$\n"
        f"$$Cash\\ Paid = {inv_str} - {d_str} = {p_str}$$\n\n"
        f"Taking advantage of supplier discounts provides significant risk-free financial returns and improves profitability."
    )
    hint = f"Pay within the discount window to save 5% ({d_str}), paying net {p_str}."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 41, S41, pick(seed, v), "creditors_management", ["creditor_terms_and_discounts", "discount_received_optimization"])


# ----------------------------------------------------------------------------
# 42. Working Capital: Operating Cash Conversion Cycle
# ----------------------------------------------------------------------------
S42 = "42_working_capital_operating_cash_conversion_cycle"


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    stock_days = r.choice([45, 60, 75])
    debtor_days = r.choice([35, 40, 45])
    creditor_days = r.choice([30, 40, 45])
    ccc = stock_days + debtor_days - creditor_days
    
    q_text = (
        f"The working capital metrics of **{biz}** reveal:\n"
        f"- Days stock on hand (inventory holding period): **{stock_days} days**\n"
        f"- Debtors collection period: **{debtor_days} days**\n"
        f"- Creditors payment period: **{creditor_days} days**\n\n"
        f"Calculate the **Cash Conversion Cycle (CCC in days)** and interpret the result."
    )
    correct = (
        f"Cash Conversion Cycle = {ccc} days;\n"
        f"it represents the time lag between paying cash to suppliers for inventory and collecting cash from customers."
    )
    distractors = [
        f"Cash Conversion Cycle = {stock_days + debtor_days + creditor_days} days;\ncreditor payment days must be added.",
        f"Cash Conversion Cycle = {stock_days - debtor_days} days;\ncreditors have no impact on working capital.",
        f"Cash Conversion Cycle = 365 days;\nall businesses have identical annual cash cycles.",
    ]
    expl = (
        f"Cash Conversion Cycle Formula:\n"
        f"$$Cash\\ Conversion\\ Cycle = Inventory\\ Days + Debtors\\ Days - Creditors\\ Days$$\n"
        f"$$CCC = {stock_days} + {debtor_days} - {creditor_days} = {ccc}\\ \\text{{days}}$$\n\n"
        f"The business must finance working capital for {ccc} days before cash is recovered from sales."
    )
    hint = f"Add Inventory Days + Debtors Days, then subtract Creditors Days."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 42, S42, pick(seed, v), "working_capital_management", ["cash_conversion_cycle", "working_capital_velocity"])


# ----------------------------------------------------------------------------
# 43. Break-Even: Fixed Costs vs Variable Costs
# ----------------------------------------------------------------------------
S43 = "43_break_even_fixed_costs_vs_variable_costs"


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    
    q_text = (
        f"In cost accounting and break-even analysis, how do **Fixed Costs** and **Variable Costs** "
        f"behave as the volume of business production and sales increases?"
    )
    correct = (
        "Fixed costs remain constant in total regardless of output volume (e.g. factory rent, insurance, manager salary); "
        "variable costs increase directly in proportion to output volume (e.g. raw materials, packaging, sales commission)."
    )
    distractors = [
        "Fixed costs increase with every extra unit produced; variable costs remain strictly zero.",
        "Both fixed and variable costs drop to zero once the business begins trading.",
        "Fixed costs apply only to foreign imports, while variable costs apply exclusively to domestic taxes.",
    ]
    expl = (
        f"Cost Behavior in Break-Even Analysis:\n"
        f"- **Fixed Costs (FC):** Expenses that do not fluctuate with production volume within a relevant range (Rent, Insurance, Administrative Salaries).\n"
        f"- **Variable Costs (VC):** Expenses that vary directly in proportion to the number of units produced and sold (Merchandise cost, Packing materials, Direct delivery fuel)."
    )
    hint = f"Fixed costs stay the same in total (e.g. Rent); Variable costs change with production (e.g. Raw materials)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 43, S43, pick(seed, v), "break_even_theory", ["fixed_vs_variable_costs", "cost_behavior_analysis"])


# ----------------------------------------------------------------------------
# 44. Break-Even: Unit Contribution Margin Calculation
# ----------------------------------------------------------------------------
S44 = "44_break_even_unit_contribution_margin_calculation"


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prod = pick(r, PRODUCT_NAMES)
    price = r.choice([120, 150, 200, 250, 300])
    vc = int(price * r.choice([0.5, 0.6, 0.7]))
    contrib = price - vc
    ratio = round((contrib / price) * 100, 1)
    
    p_str = rand_fmt(price)
    vc_str = rand_fmt(vc)
    c_str = rand_fmt(contrib)
    
    q_text = (
        f"A manufacturer produces **{prod}**:\n"
        f"- Selling price per unit: **{p_str}**\n"
        f"- Variable cost per unit (materials & direct labour): **{vc_str}**\n\n"
        f"Calculate the **Unit Contribution Margin** and the **Contribution Margin Ratio (%)**."
    )
    correct = f"Unit Contribution Margin = {c_str}; Contribution Margin Ratio = {ratio}%."
    distractors = [
        f"Unit Contribution Margin = {p_str}; Contribution Margin Ratio = 100%.",
        f"Unit Contribution Margin = {rand_fmt(price + vc)}; Contribution Margin Ratio = {round((price / vc) * 100, 1)}%.",
        f"Unit Contribution Margin = {c_str}; Contribution Margin Ratio = {round((vc / price) * 100, 1)}%.",
    ]
    expl = (
        f"Contribution Margin Calculations:\n"
        f"$$Contribution\\ per\\ Unit = Selling\\ Price - Variable\\ Cost = {p_str} - {vc_str} = {c_str}$$\n"
        f"$$Contribution\\ Margin\\ Ratio = \\frac{{Contribution\\ per\\ Unit}}{{Selling\\ Price}} \\times 100$$\n"
        f"$$Ratio = \\frac{{{c_str}}}{{{p_str}}} \\times 100 = {ratio}\\%$$\n\n"
        f"Every unit sold contributes {c_str} towards covering fixed overheads and generating net profit."
    )
    hint = f"Subtract Variable Cost from Selling Price to find Unit Contribution. Divide Contribution by Selling Price for the Ratio."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 44, S44, pick(seed, v), "break_even_calculation", ["unit_contribution_margin", "contribution_margin_ratio"])


# ----------------------------------------------------------------------------
# 45. Break-Even: Point in Units Calculation
# ----------------------------------------------------------------------------
S45 = "45_break_even_point_in_units_calculation"


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    fc = r.choice([60000, 80000, 90000, 120000])
    price = 150
    vc = 90
    contrib = price - vc  # R60
    be_units = fc // contrib
    be_rand = be_units * price
    
    fc_str = rand_fmt(fc)
    spec = break_even_chart_svg(r, fc, be_units, be_rand)
    
    q_text = (
        f"**{biz}** manufactures a single product with:\n"
        f"- Total Monthly Fixed Costs: **{fc_str}**\n"
        f"- Selling Price per unit: **R150**\n"
        f"- Variable Cost per unit: **R90**\n\n"
        f"Calculate the **Break-Even Point in Units**."
    )
    correct = f"{be_units:,} units".replace(",", " ")
    distractors = [
        f"{fc // price:,} units".replace(",", " "),
        f"{be_units + 400:,} units".replace(",", " "),
        f"{fc // vc:,} units".replace(",", " "),
    ]
    expl = (
        f"Break-Even Point in Units Formula:\n"
        f"$$Contribution\\ per\\ Unit = Selling\\ Price - Variable\\ Cost = R150 - R90 = R60$$\n"
        f"$$Break-Even\\ Units = \\frac{{Total\\ Fixed\\ Costs}}{{Contribution\\ per\\ Unit}}$$\n"
        f"$$Break-Even\\ Units = \\frac{{{fc_str}}}{{R60}} = {correct}$$\n\n"
        f"Selling exactly {correct} covers all fixed and variable expenses, yielding R0 net profit and R0 net loss."
    )
    hint = f"Divide Total Fixed Costs by the Unit Contribution Margin (Selling Price - Variable Cost)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 45, S45, pick(seed, v), "break_even_calculation", ["break_even_point_in_units", "cost_volume_profit_analysis"])


# ----------------------------------------------------------------------------
# 46. Break-Even: Turnover Rand Value Calculation
# ----------------------------------------------------------------------------
S46 = "46_break_even_turnover_rand_value_calculation"


def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    fc = r.choice([75000, 100000, 125000])
    price = 200
    vc = 120
    contrib = price - vc  # R80
    be_units = fc // contrib
    be_rand = be_units * price
    
    fc_str = rand_fmt(fc)
    be_rand_str = rand_fmt(be_rand)
    spec = break_even_chart_svg(r, fc, be_units, be_rand)
    
    q_text = (
        f"The cost structure of **{biz}** reflects:\n"
        f"- Monthly Fixed Costs: **{fc_str}**\n"
        f"- Selling price per unit: **R200**\n"
        f"- Variable cost per unit: **R120** (Contribution: R80 per unit)\n\n"
        f"Calculate the **Break-Even Sales Turnover (Rand Value)**."
    )
    correct = be_rand_str
    distractors = [
        rand_fmt(be_rand - 50000),
        rand_fmt(fc * 2),
        rand_fmt(be_rand + 60000),
    ]
    expl = (
        f"Break-Even Turnover Calculation:\n"
        f"1. Break-Even Units:\n"
        f"$$BE\\ Units = \\frac{{Fixed\\ Costs}}{{Contribution}} = \\frac{{{fc_str}}}{{R80}} = {be_units}\\ \\text{{units}}$$\n\n"
        f"2. Break-Even Sales Turnover:\n"
        f"$$Break-Even\\ Turnover = BE\\ Units \\times Selling\\ Price = {be_units} \\times R200 = {be_rand_str}$$\n\n"
        f"Alternative Ratio Method:\n"
        f"$$CMR = \\frac{{R80}}{{R200}} = 0.40$$\n"
        f"$$BE\\ Turnover = \\frac{{{fc_str}}}{{0.40}} = {be_rand_str}$$"
    )
    hint = f"Multiply Break-Even Units by the Selling Price per unit, or divide Fixed Costs by the Contribution Margin Ratio."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 46, S46, pick(seed, v), "break_even_calculation", ["break_even_turnover_rand", "sales_value_at_break_even"])


# ----------------------------------------------------------------------------
# 47. Break-Even: Margin of Safety Calculation
# ----------------------------------------------------------------------------
S47 = "47_break_even_margin_of_safety_calculation"


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    be_units = r.choice([800, 1000, 1200])
    actual_units = int(be_units * r.choice([1.25, 1.30, 1.40, 1.50]))
    safety_units = actual_units - be_units
    price = 100
    safety_rand = safety_units * price
    safety_pct = round((safety_units / actual_units) * 100, 1)
    
    q_text = (
        f"**{biz}** has a calculated Break-Even sales level of **{be_units:,} units**.\n"
        f"Budgeted sales for the forthcoming period are **{actual_units:,} units** at **R100** per unit.\n\n"
        f"Calculate the **Margin of Safety in Units** and the **Margin of Safety Percentage (%)**."
    ).replace(",", " ")
    correct = f"Margin of Safety = {safety_units:,} units ({safety_pct}% of sales).".replace(",", " ")
    distractors = [
        f"Margin of Safety = {be_units:,} units (50.0% of sales).".replace(",", " "),
        f"Margin of Safety = {actual_units:,} units (100.0% of sales).".replace(",", " "),
        f"Margin of Safety = {safety_units + 300:,} units (25.0% of sales).".replace(",", " "),
    ]
    expl = (
        f"Margin of Safety Calculations:\n"
        f"$$Margin\\ of\\ Safety\\ (Units) = Budgeted\\ Sales - Break-Even\\ Sales$$\n"
        f"$$Margin\\ of\\ Safety = {actual_units} - {be_units} = {safety_units}\\ \\text{{units}}$$\n\n"
        f"$$Margin\\ of\\ Safety\\ (\\%) = \\frac{{Margin\\ of\\ Safety\\ Units}}{{Budgeted\\ Sales\\ Units}} \\times 100$$\n"
        f"$$Percentage = \\frac{{{safety_units}}}{{{actual_units}}} \\times 100 = {safety_pct}\\%$$\n\n"
        f"This means sales can decline by {safety_pct}% before the business begins incurring operating losses."
    )
    hint = f"Subtract Break-Even units from Budgeted sales units to find Margin of Safety. Divide by Budgeted sales for the percentage."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 47, S47, pick(seed, v), "break_even_calculation", ["margin_of_safety_calculation", "sales_buffer_evaluation"])


# ----------------------------------------------------------------------------
# 48. Break-Even: Impact of Cost and Price Changes
# ----------------------------------------------------------------------------
S48 = "48_break_even_impact_of_cost_and_price_changes"


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = break_even_chart_svg(r, 80000, 1000, 150000)
    
    q_text = (
        f"What is the effect on the **Break-Even Point** of **{biz}** if:\n"
        f"1. Monthly factory rent increases (Fixed Costs rise);\n"
        f"2. Raw material costs increase (Variable Costs rise);\n"
        f"3. The selling price per unit is discounted (Selling Price drops)?"
    )
    correct = (
        "All three changes decrease the unit contribution margin or increase fixed costs, "
        "causing the Break-Even Point to INCREASE (the business must sell more units just to avoid losses)."
    )
    distractors = [
        "All three changes cause the Break-Even Point to drop to zero immediately.",
        "Higher rent increases profit, while higher raw material costs reduce break-even units.",
        "Cost changes have zero effect on break-even points under South African GAAP.",
    ]
    expl = (
        f"Sensitivity Analysis in Break-Even Analysis:\n"
        f"- $$Break-Even\\ Units = \\frac{{Fixed\\ Costs}}{{Selling\\ Price - Variable\\ Cost}}$$\n"
        f"- **Higher Fixed Costs:** Directly increases numerator -> Break-even units rise.\n"
        f"- **Higher Variable Costs or Lower Selling Price:** Decreases the denominator (Unit Contribution) -> Break-even units rise.\n"
        f"In all cases, the business becomes riskier and must achieve greater sales volume to break even."
    )
    hint = f"Higher costs or lower prices squeeze margins, forcing the business to sell MORE units to break even."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 48, S48, pick(seed, v), "break_even_theory", ["break_even_sensitivity_analysis", "cost_price_fluctuations"])


# ----------------------------------------------------------------------------
# 49. Fixed Assets: Capital Budgeting - Maintenance vs Replacement
# ----------------------------------------------------------------------------
S49 = "49_fixed_assets_capital_budgeting_maintenance_vs_replacement"


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"**{biz}** owns an aging delivery bakkie that requires frequent breakdowns and R35 000 annual maintenance repairs.\n"
        f"A new fuel-efficient replacement bakkie costs R250 000 and comes with a 3-year free service plan.\n\n"
        f"What capital budgeting factors should the owner evaluate when deciding whether to **repair the existing asset** "
        f"or **invest in a replacement vehicle**?"
    )
    correct = (
        "Compare ongoing repair costs, fuel inefficiency, and lost sales from delivery downtime against "
        "the capital outlay of the new vehicle, anticipated trade-in value, warranty coverage, and expected operating savings."
    )
    distractors = [
        "Ignore all operating costs and keep the old vehicle indefinitely until it completely disintegrates.",
        "Sell the bakkie immediately and instruct delivery drivers to carry heavy cement bags on foot.",
        "Capital budgeting factors only apply to overseas multinational listed corporations.",
    ]
    expl = (
        f"Capital Budgeting Decision (Repair vs Replace):\n"
        f"- Management must conduct an incremental cost-benefit analysis.\n"
        f"- While a new vehicle requires significant capital expenditure, it eliminates high recurring maintenance expenses, reduces fuel costs, improves reliability, and preserves customer service standards."
    )
    hint = f"Compare cumulative repair costs and downtime losses of the old vehicle against the purchase cost and savings of the new one."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 49, S49, pick(seed, v), "fixed_assets_management", ["capital_budgeting_repair_vs_replace", "asset_lifecycle_decisions"])


# ----------------------------------------------------------------------------
# 50. Fixed Assets: Security and Asset Register Reconciliation
# ----------------------------------------------------------------------------
S50 = "50_fixed_assets_security_and_asset_register_reconciliation"


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"To safeguard tangible resources and prevent unrecorded asset theft at **{biz}**, "
        f"what internal control procedures should be enforced regarding the **Fixed Asset Register**?"
    )
    correct = (
        "Affix unique barcoded inventory tags to all equipment, maintain detailed asset register cards "
        "(recording serial numbers, location, cost, and depreciation), and conduct regular physical audits comparing actual assets to the register."
    )
    distractors = [
        "Allow employees to take office laptops and power tools home permanently without signing register loan forms.",
        "Record fixed equipment on loose scrap paper and discard the asset register at the end of each month.",
        "Asset registers are optional; businesses only need to record physical assets when filing for bankruptcy.",
    ]
    expl = (
        f"Fixed Asset Internal Controls (CAPS Unit 3):\n"
        f"1. **Asset Tagging:** Every piece of equipment must carry a unique barcode/serial identifier.\n"
        f"2. **Detailed Register:** Records date of purchase, supplier, cost, location, depreciation rate, and responsible custodian.\n"
        f"3. **Physical Verification:** Regular surprise audits verify that assets physically exist, are properly maintained, and are insured against loss or fire."
    )
    hint = f"Tag all assets with unique barcodes, keep detailed asset cards with serial numbers, and conduct regular physical counts."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 50, S50, pick(seed, v), "fixed_assets_management", ["asset_register_reconciliation", "internal_control_fixed_assets"])


# ============================================================================
# ARCHETYPES 26-50 REGISTRY MAPPING
# ============================================================================

BUILDERS_26_50: Dict[str, Callable[..., Dict[str, Any]]] = {
    S26: builder_26,
    S27: builder_27,
    S28: builder_28,
    S29: builder_29,
    S30: builder_30,
    S31: builder_31,
    S32: builder_32,
    S33: builder_33,
    S34: builder_34,
    S35: builder_35,
    S36: builder_36,
    S37: builder_37,
    S38: builder_38,
    S39: builder_39,
    S40: builder_40,
    S41: builder_41,
    S42: builder_42,
    S43: builder_43,
    S44: builder_44,
    S45: builder_45,
    S46: builder_46,
    S47: builder_47,
    S48: builder_48,
    S49: builder_49,
    S50: builder_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

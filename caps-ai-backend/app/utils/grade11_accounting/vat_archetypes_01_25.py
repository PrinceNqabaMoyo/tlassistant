"""Grade 11 Accounting: Value Added Tax (VAT) — Archetypes 01 to 25.

Covers:
- VAT Concepts, Rates, Zero-Rated vs Exempt Supplies (01–10)
- VAT Mathematical Conversions (100 / 15 / 115 Fractions) (11–20)
- Input VAT vs Output VAT Mechanics & Allowable Deductions (21–25)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. Value added tax.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.vat_common import (
    BUSINESS_NAMES,
    CUSTOMER_NAMES,
    EXEMPT_ITEMS,
    STANDARD_RATED_ITEMS,
    SUPPLIER_NAMES,
    ZERO_RATED_ITEMS,
    build_vat_100_15_115_triangle_svg,
    build_vat_control_t_account_svg,
    build_vat_tax_flow_mechanism_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 01–10: VAT CONCEPTS, RATES, ZERO-RATED VS EXEMPT SUPPLIES
# =====================================================================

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


def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Definition and purpose of Value Added Tax in South Africa."""
    r = random.Random(seed)
    biz, partners, city = pick(r, BUSINESS_NAMES)
    purchases = r.choice([80000, 100000, 120000, 150000])
    sales = int(purchases * r.choice([1.4, 1.5, 1.6]))

    q_text = (
        f"**{biz}** ({partners}) operates as a registered VAT vendor in {city}. "
        f"The accounting clerk seeks clarification on the economic nature and purpose of Value Added Tax (VAT). "
        f"Which statement correctly defines Value Added Tax as administered in South Africa?"
    )

    options = [
        "VAT is an indirect consumption tax levied on the supply of goods and services at each stage of production and distribution, collected by registered vendors on behalf of SARS, and ultimately borne by the final consumer.",
        "VAT is a direct tax on business profits paid annually to the South African Revenue Service (SARS) by registered companies and close corporations.",
        "VAT is a progressive personal income tax deducted monthly from employees' salaries and wages under PAYE regulations.",
        "VAT is a customs import tariff charged exclusively on foreign luxury merchandise entering South African seaports.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("VAT is an indirect consumption tax levied on the supply of goods and services at each stage of production and distribution, collected by registered vendors on behalf of SARS, and ultimately borne by the final consumer.")

    worked = (
        f"**Value Added Tax (VAT) Fundamental Principles**\n\n"
        f"- **Indirect Tax**: VAT is collected by businesses (vendors) acting as tax agents for the government, but the actual tax burden falls on the final consumer.\n"
        f"- **Multi-Stage Tax**: It is levied at each stage of the supply chain (from manufacturer to wholesaler, retailer, and consumer) based on the 'value added' at each stage.\n"
        f"- **SARS Role**: The business pays over to the South African Revenue Service (SARS) the difference between the Output VAT collected on sales and the Input VAT paid on purchases."
    )

    hints = make_hints(
        "Who ultimately bears the financial burden of Value Added Tax?",
        "Registered vendors collect the tax, but the final consumer pays it.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz, purchases_excl=purchases, sales_excl=sales)
    return finish("01_definition_and_purpose_of_value_added_tax", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Standard rate of VAT in South Africa and fraction relationships."""
    r = random.Random(seed)
    excl = r.choice([20000, 30000, 40000, 50000, 60000])

    q_text = (
        f"In South African accounting practice, what is the statutory standard rate of Value Added Tax (VAT), "
        f"and what mathematical proportion represents the relationship between the Exclusive price, VAT amount, and Inclusive price?"
    )

    options = [
        "The standard rate is 15%; Exclusive price represents 100%, VAT represents 15%, and the Inclusive price represents 115%.",
        "The standard rate is 14%; Exclusive price represents 100%, VAT represents 14%, and the Inclusive price represents 114%.",
        "The standard rate is 15%; Exclusive price represents 85%, VAT represents 15%, and the Inclusive price represents 100%.",
        "The standard rate is 16%; Exclusive price represents 100%, VAT represents 16%, and the Inclusive price represents 116%.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("The standard rate is 15%; Exclusive price represents 100%, VAT represents 15%, and the Inclusive price represents 115%.")

    worked = (
        f"**Standard VAT Rate & Proportion Rules in South Africa**\n\n"
        f"- **Statutory Rate**: 15% (effective since 1 April 2018 in South Africa).\n"
        f"- **Base (Exclusive)**: 100%\n"
        f"- **VAT Portion**: 15%\n"
        f"- **Total (Inclusive)**: 100% + 15% = 115%\n\n"
        f"**Critical Exam Note**: When an inclusive price is given, VAT is calculated as: **Price × 15 ÷ 115** (never 15% of the inclusive total!)."
    )

    hints = make_hints(
        "What is the statutory standard VAT percentage in South Africa since 2018?",
        "The standard rate is 15%, meaning exclusive is 100% and inclusive is 115%.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=excl)
    return finish("02_standard_vat_rate_statutory_percentage", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Zero-rated supplies definition and input tax rights."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    purchases = r.choice([50000, 75000, 90000])

    q_text = (
        f"**{biz}** sells both standard-rated and zero-rated merchandise. "
        f"Which statement precisely describes the legal and tax status of **zero-rated supplies** under the South African VAT Act?"
    )

    options = [
        "Zero-rated supplies are subject to VAT at a rate of 0% on sales to customers, but the registered vendor is fully entitled to claim back all Input VAT incurred on producing or acquiring those goods.",
        "Zero-rated supplies are completely outside the VAT system, meaning no VAT is charged and no Input VAT may ever be claimed by the vendor.",
        "Zero-rated supplies are taxed at the standard rate of 15%, but the government refunds the tax directly to the buyer via municipal vouchers.",
        "Zero-rated supplies are subject to a provisional 7,5% rate, with the remaining 7,5% deferred until the end of the financial year.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Zero-rated supplies are subject to VAT at a rate of 0% on sales to customers, but the registered vendor is fully entitled to claim back all Input VAT incurred on producing or acquiring those goods.")

    worked = (
        f"**Zero-Rated Supplies Invariant**\n\n"
        f"- **VAT Charged on Sales**: 0% (Customers pay zero VAT).\n"
        f"- **Input VAT Deduction**: **Permitted** (The vendor may claim back 100% of the Input VAT paid on purchases and allowable operational expenses).\n"
        f"- **Economic Purpose**: To provide targeted financial relief to lower-income households on essential basic foodstuffs and agriculture."
    )

    hints = make_hints(
        "Is input VAT claimable on zero-rated supplies?",
        "Yes, the seller charges 0% VAT to customers but can still claim input VAT from SARS.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz, purchases_excl=purchases, sales_excl=purchases * 2)
    return finish("03_zero_rated_supplies_definition_and_input_tax_rights", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Identification of zero-rated basic foodstuffs."""
    r = random.Random(seed)
    zero_item = pick(r, ZERO_RATED_ITEMS)
    standard_item = pick(r, STANDARD_RATED_ITEMS)
    exempt_item = pick(r, EXEMPT_ITEMS)

    q_text = (
        f"Under South African VAT regulations, the government designates specific basic foodstuffs as zero-rated "
        f"to assist low-income earners. Which of the following items is classified as a **zero-rated supply**?"
    )

    distractors = [
        "White bread and confectionery cakes",
        "Carbonated cold drinks and fruit juices",
        exempt_item,
        standard_item,
    ]
    r.shuffle(distractors)
    options = [zero_item] + distractors[:3]
    r.shuffle(options)
    ans_idx = options.index(zero_item)

    worked = (
        f"**Zero-Rated Foodstuffs List (CAPS & SARS Regulation)**\n\n"
        f"- **Correct Zero-Rated Item**: **{zero_item}**\n"
        f"- **Key Zero-Rated Foodstuffs**: Brown bread, maize meal, samp, mealie rice, dried beans, lentils, "
        f"fresh fruit and vegetables, fresh milk, cultured milk, eggs, canned pilchards/sardines, rice, and vegetable cooking oil.\n"
        f"- **Note**: White bread is standard-rated (15%), whereas brown bread is zero-rated (0%)."
    )

    hints = make_hints(
        "Which type of bread is zero-rated in South Africa?",
        "Basic unprocessed foodstuffs (such as brown bread, maize meal, and dried legumes) are zero-rated in South Africa.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=25000)
    return finish("04_identification_of_zero_rated_basic_foodstuffs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Exempt supplies definition and input tax denial."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"In financial accounting, what is the critical legal distinction between **exempt supplies** "
        f"and taxable supplies under South African VAT legislation?"
    )

    options = [
        "Exempt supplies are not subject to VAT (no Output VAT is charged), and the supplier is strictly prohibited from claiming any Input VAT on goods or services acquired to make those supplies.",
        "Exempt supplies are charged at 15% VAT, but the supplier is exempt from submitting a VAT201 return to SARS.",
        "Exempt supplies allow the vendor to claim back 15% Input VAT from SARS even though no Output VAT is collected.",
        "Exempt supplies apply only to export transactions destined for foreign nations outside the Southern African Customs Union.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Exempt supplies are not subject to VAT (no Output VAT is charged), and the supplier is strictly prohibited from claiming any Input VAT on goods or services acquired to make those supplies.")

    worked = (
        f"**Exempt Supplies Rule**\n\n"
        f"- **VAT on Sales**: **No VAT** is levied or charged to the consumer.\n"
        f"- **Input VAT Recovery**: **Zero / Prohibited**. The business cannot claim back any Input VAT from SARS on expenses or assets purchased to generate exempt income.\n"
        f"- **VAT Incurred Becomes Cost**: Any VAT paid by an exempt supplier becomes part of their regular operational cost (expense)."
    )

    hints = make_hints(
        "Can a business providing exempt services claim back input VAT from SARS?",
        "No; on exempt supplies, input VAT can never be claimed.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz)
    return finish("05_exempt_supplies_definition_and_input_tax_denial", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Identification of exempt goods and services."""
    r = random.Random(seed)
    exempt_item = pick(r, EXEMPT_ITEMS)
    zero_item = pick(r, ZERO_RATED_ITEMS)
    std_item = pick(r, STANDARD_RATED_ITEMS)

    q_text = (
        f"Which of the following business activities or transactions is classified as an **exempt supply** "
        f"under the South African Value Added Tax Act?"
    )

    distractors = [
        f"Sale of {zero_item.lower()}",
        f"Sale of {std_item.lower()}",
        "Sale of commercial retail property",
    ]
    options = [exempt_item] + distractors
    r.shuffle(options)
    ans_idx = options.index(exempt_item)

    worked = (
        f"**Exempt Supplies in South Africa**\n\n"
        f"- **Correct Exempt Supply**: **{exempt_item}**\n"
        f"- **Statutory Exempt Categories**:\n"
        f"  1. Passenger public road/rail transport (commuter buses and minibus taxis).\n"
        f"  2. Long-term residential rent (letting of private dwellings).\n"
        f"  3. Educational services (school fees, university tuition).\n"
        f"  4. Financial services (interest on loans, bank interest, life insurance)."
    )

    hints = make_hints(
        "Is residential rent or public passenger transport exempt from VAT?",
        "Yes, public passenger transport, residential accommodation, and financial services are exempt.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=35000)
    return finish("06_identification_of_exempt_goods_and_services", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Identification of standard-rated business supplies."""
    r = random.Random(seed)
    std_item = pick(r, STANDARD_RATED_ITEMS)
    zero_item1 = pick(r, ZERO_RATED_ITEMS)
    exempt_item1 = pick(r, EXEMPT_ITEMS)
    exempt_item2 = pick(r, [i for i in EXEMPT_ITEMS if i != exempt_item1])

    q_text = (
        f"A registered vendor operates a diverse enterprise in Gauteng. "
        f"Which of the following items or services must be invoiced with **15% standard-rated VAT**?"
    )

    options = [
        std_item,
        zero_item1,
        exempt_item1,
        exempt_item2,
    ]
    r.shuffle(options)
    ans_idx = options.index(std_item)

    worked = (
        f"**Standard-Rated Supplies (15%)**\n\n"
        f"- **Standard-Rated Item**: **{std_item}**\n"
        f"- **Rule**: Unless a supply is specifically zero-rated (0% with input credit) or exempt (no VAT, no input credit), "
        f"it defaults to standard-rated (15%) under Section 7(1)(a) of the VAT Act."
    )

    hints = make_hints(
        "Which of the options is an ordinary commercial business expense or good?",
        "Standard commercial supplies and non-exempt items attract 15% VAT.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=48000)
    return finish("07_identification_of_standard_rated_business_supplies", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Distinction between zero-rated and exempt supplies based on input VAT."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"**{biz}** ({partners}) is reviewing its financial statements. "
        f"Both zero-rated supplies and exempt supplies result in 0% VAT charged to the customer on the invoice. "
        f"What is the key difference between them regarding **Input VAT**?"
    )

    options = [
        "On zero-rated supplies, the vendor may claim back Input VAT on related expenses; on exempt supplies, no Input VAT may be claimed.",
        "On exempt supplies, the vendor may claim back Input VAT; on zero-rated supplies, no Input VAT may be claimed.",
        "Both zero-rated and exempt supplies permit 100% Input VAT deductions from SARS without restriction.",
        "Neither zero-rated nor exempt supplies ever permit any Input VAT to be claimed.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("On zero-rated supplies, the vendor may claim back Input VAT on related expenses; on exempt supplies, no Input VAT may be claimed.")

    worked = (
        f"**Zero-Rated vs Exempt Comparison**\n\n"
        f"| Feature | Zero-Rated Supplies | Exempt Supplies |\n"
        f"| :--- | :--- | :--- |\n"
        f"| Output VAT Charged | **0%** | **None (0%)** |\n"
        f"| Input VAT Claimable | **YES (Allowed)** | **NO (Prohibited)** |\n"
        f"| Registered Vendor | Can be registered | Cannot register for exempt-only |\n"
        f"| Examples | Brown bread, fresh milk | Bus passenger fares, residential rent |"
    )

    hints = make_hints(
        "Does zero-rated allow input VAT claims?",
        "Yes! Zero-rated allows input tax deductions; exempt completely denies input tax deductions.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz)
    return finish("08_distinction_between_zero_rated_and_exempt_supplies", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Compulsory vs voluntary VAT registration thresholds in South Africa."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    turnover = r.choice([40000, 60000, 850000, 1200000, 1500000])

    q_text = (
        f"Under current South African tax legislation, what are the statutory annual turnover thresholds for "
        f"**compulsory** and **voluntary** VAT registration with SARS?"
    )

    options = [
        "Compulsory registration is required when taxable turnover exceeds R1 000 000 in any 12-month period; voluntary registration is permitted once turnover exceeds R50 000.",
        "Compulsory registration is required when turnover exceeds R500 000; voluntary registration is permitted at R20 000.",
        "Compulsory registration is required when turnover exceeds R2 000 000; voluntary registration is permitted at R100 000.",
        "Compulsory registration is required for all registered businesses regardless of turnover; there is no voluntary threshold.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Compulsory registration is required when taxable turnover exceeds R1 000 000 in any 12-month period; voluntary registration is permitted once turnover exceeds R50 000.")

    worked = (
        f"**VAT Registration Thresholds in South Africa**\n\n"
        f"- **Compulsory Registration**: Taxable supplies exceed **R1 000 000** in a 12-month period, or expected to exceed it under a contractual obligation.\n"
        f"- **Voluntary Registration**: Minimum taxable supplies of **R50 000** achieved in the past 12-month period.\n"
        f"- **Legal Implication**: Once registered, the business becomes an agent for SARS and must charge 15% VAT on all taxable supplies."
    )

    hints = make_hints(
        "What is the million-rand threshold for VAT registration?",
        "Compulsory threshold is R1 000 000; voluntary threshold is R50 000.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz)
    return finish("09_compulsory_vs_voluntary_vat_registration_thresholds", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Invoice basis vs payments basis tax periods."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"South African registered vendors must account for VAT using either the **invoice basis** or the **payments basis**. "
        f"Which statement correctly describes how the **invoice basis** operates?"
    )

    options = [
        "Under the invoice basis, VAT must be accounted for in the tax period when an invoice is issued or when payment is received, whichever occurs first (accrual accounting).",
        "Under the invoice basis, VAT is only accounted for after the customer has physically deposited cash into the vendor's bank account.",
        "Under the invoice basis, all transactions are recorded at year-end regardless of when invoices were delivered.",
        "Under the invoice basis, input VAT can only be claimed once the supplier has been paid in full.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Under the invoice basis, VAT must be accounted for in the tax period when an invoice is issued or when payment is received, whichever occurs first (accrual accounting).")

    worked = (
        f"**Accounting Bases for VAT**\n\n"
        f"- **Invoice Basis (Default / Accrual Basis)**: VAT is accounted for on the issue of a tax invoice or receipt of payment, whichever comes first. This applies to most commercial vendors.\n"
        f"- **Payments Basis (Cash Basis)**: VAT is only accounted for when actual cash payment is made or received. Allowed only for natural persons / sole traders with turnover under R2.5 million or municipalities."
    )

    hints = make_hints(
        "Does the invoice basis depend on cash collection or invoice issuance?",
        "Invoice basis accounts for VAT when the invoice is issued or payment received, whichever is earlier.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz)
    return finish("10_invoice_basis_vs_payments_basis_tax_periods", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 11–20: VAT MATHEMATICAL CONVERSIONS (100 / 15 / 115 FRACTIONS)
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Calculate VAT amount from exclusive price (15/100)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    excl = r.choice([12000, 16000, 24000, 36000, 48000, 64000, 80000])

    vat = int(excl * 0.15)
    incl = excl + vat

    q_text = (
        f"**{biz}** sells merchandise with a VAT-exclusive price of **{rand_fmt(excl)}**. "
        f"At the statutory standard rate of 15%, calculate the amount of **VAT** that must be added to this sale."
    )

    wrong1 = int(excl * 15 / 115)
    wrong2 = int(excl * 0.14)
    wrong3 = int(incl * 0.15)

    options = [rand_fmt(vat), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(vat + 150 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(vat))

    worked = (
        f"**Calculating VAT from Exclusive Price**\n\n"
        f"- **Formula**: $\\text{{VAT}} = \\text{{Exclusive Price}} \\times \\frac{{15}}{{100}}$\n"
        f"- $\\text{{VAT}} = {rand_fmt(excl)} \\times 0.15 = \\mathbf{{{rand_fmt(vat)}}}$\n"
        f"- **Total Invoice Value**: {rand_fmt(excl)} + {rand_fmt(vat)} = {rand_fmt(incl)}"
    )

    hints = make_hints(
        "What fraction do you use when the price is exclusive of VAT?",
        f"Multiply the exclusive price by 15/100 (or 0.15): {rand_fmt(excl)} x 0.15.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=excl)
    return finish("11_calculate_vat_amount_from_exclusive_price", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Calculate inclusive price from exclusive price (115/100)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    excl = r.choice([15000, 25000, 35000, 45000, 55000, 70000])

    vat = int(excl * 0.15)
    incl = excl + vat

    q_text = (
        f"**{biz}** purchases inventory for **{rand_fmt(excl)}** excluding VAT. "
        f"Calculate the **VAT-inclusive total price** that appears on the supplier's commercial tax invoice."
    )

    wrong1 = int(excl * 1.14)
    wrong2 = excl + int(excl * 15 / 115)
    wrong3 = int(excl * 1.20)

    options = [rand_fmt(incl), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(incl + 250 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(incl))

    worked = (
        f"**Calculating Inclusive Price from Exclusive Price**\n\n"
        f"- **Method 1**: $\\text{{Inclusive}} = \\text{{Exclusive}} \\times 1.15$\n"
        f"  - ${rand_fmt(excl)} \\times 1.15 = \\mathbf{{{rand_fmt(incl)}}}$\n"
        f"- **Method 2**: $\\text{{Exclusive}} + \\text{{VAT}} = {rand_fmt(excl)} + {rand_fmt(vat)} = \\mathbf{{{rand_fmt(incl)}}}$"
    )

    hints = make_hints(
        "How do you add 15% VAT to an exclusive price?",
        f"Multiply by 1.15 or calculate 15% and add it to {rand_fmt(excl)}.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=excl)
    return finish("12_calculate_inclusive_price_from_exclusive_price", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Calculate VAT amount from inclusive price (15/115)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    base = r.choice([2000, 4000, 6000, 8000, 10000, 12000, 16000])
    excl = base * 23
    vat = int(excl * 0.15)
    incl = excl + vat  # Exactly divisible by 115

    q_text = (
        f"A customer paid **{rand_fmt(incl)}** (inclusive of 15% VAT) for goods purchased from **{biz}**. "
        f"Calculate the **amount of VAT** included in this transaction."
    )

    wrong1 = int(round(incl * 0.15))  # Common error: multiplying inclusive by 15%
    wrong2 = int(round(incl * 14 / 114))  # Old rate error
    wrong3 = int(round(incl * 15 / 100))  # Same as wrong1

    options = [rand_fmt(vat), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(vat + 1200)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(vat + 500 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(vat))

    worked = (
        f"**Calculating VAT from Inclusive Price**\n\n"
        f"- **Formula**: $\\text{{VAT}} = \\text{{Inclusive Price}} \\times \\frac{{15}}{{115}}$\n"
        f"- $\\text{{VAT}} = {rand_fmt(incl)} \\times \\frac{{15}}{{115}} = \\mathbf{{{rand_fmt(vat)}}}$\n\n"
        f"**Common Misconception Warning**: Multiplying {rand_fmt(incl)} by 15% gives {rand_fmt(wrong1)}, which is **incorrect** because the inclusive price represents 115%, not 100%!"
    )

    hints = make_hints(
        "Can you multiply a VAT-inclusive price by 15%?",
        f"No! Since inclusive is 115%, use the fraction 15/115: {rand_fmt(incl)} x 15 / 115.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=excl)
    return finish("13_calculate_vat_amount_from_inclusive_price", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Calculate exclusive price from inclusive price (100/115)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    base = r.choice([1500, 2500, 3500, 4500, 5500, 7500])
    excl = base * 23
    vat = int(excl * 0.15)
    incl = excl + vat  # Perfectly divisible

    q_text = (
        f"**{biz}** received a till slip from a local store for office cleaning supplies totaling **{rand_fmt(incl)}** including 15% VAT. "
        f"What is the **VAT-exclusive price** that must be debited to the Cleaning Materials expense account?"
    )

    wrong1 = int(round(incl * 0.85))  # Deducting 15% of inclusive
    wrong2 = int(round(incl - (incl * 0.15)))
    wrong3 = int(round(incl * 100 / 114))

    options = [rand_fmt(excl), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(excl + 800 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(excl))

    worked = (
        f"**Calculating Exclusive Price from Inclusive Price**\n\n"
        f"- **Formula**: $\\text{{Exclusive}} = \\text{{Inclusive}} \\times \\frac{{100}}{{115}}$ (or $\\text{{Inclusive}} \\div 1.15$)\n"
        f"- $\\text{{Exclusive}} = {rand_fmt(incl)} \\times \\frac{{100}}{{115}} = \\mathbf{{{rand_fmt(excl)}}}$\n"
        f"- **Verification**: {rand_fmt(excl)} + 15% ({rand_fmt(vat)}) = {rand_fmt(incl)}"
    )

    hints = make_hints(
        "What fraction converts an inclusive price (115%) to an exclusive price (100%)?",
        f"Divide by 1.15 or multiply by 100/115: {rand_fmt(incl)} x 100 / 115.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=excl)
    return finish("14_calculate_exclusive_price_from_inclusive_price", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Multi-line transaction VAT conversion table."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    item_a_excl = r.choice([10000, 20000, 30000])
    item_a_vat = int(item_a_excl * 0.15)
    item_a_incl = item_a_excl + item_a_vat

    item_b_base = r.choice([500, 1000, 1500])
    item_b_excl = item_b_base * 23
    item_b_vat = int(item_b_excl * 0.15)
    item_b_incl = item_b_excl + item_b_vat

    tot_vat = item_a_vat + item_b_vat
    tot_incl = item_a_incl + item_b_incl

    q_text = (
        f"**{biz}** processes two commercial invoices:\n"
        f"- **Invoice A**: Exclusive price is **{rand_fmt(item_a_excl)}** (VAT standard-rated at 15%).\n"
        f"- **Invoice B**: Inclusive price is **{rand_fmt(item_b_incl)}** (VAT standard-rated at 15%).\n\n"
        f"Calculate the **combined total VAT** from both invoices."
    )

    wrong1 = int(round(item_a_excl * 0.15 + item_b_incl * 0.15))
    wrong2 = int(round(tot_vat * 0.9))
    wrong3 = tot_vat + 1500

    options = [rand_fmt(tot_vat), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(tot_vat + 600 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(tot_vat))

    worked = (
        f"**Multi-Line VAT Calculations**\n\n"
        f"1. **Invoice A (Given Exclusive)**:\n"
        f"   - $\\text{{VAT}}_A = {rand_fmt(item_a_excl)} \\times \\frac{{15}}{{100}} = {rand_fmt(item_a_vat)}$\n"
        f"2. **Invoice B (Given Inclusive)**:\n"
        f"   - $\\text{{VAT}}_B = {rand_fmt(item_b_incl)} \\times \\frac{{15}}{{115}} = {rand_fmt(item_b_vat)}$\n"
        f"3. **Combined Total VAT**:\n"
        f"   - Total VAT = {rand_fmt(item_a_vat)} + {rand_fmt(item_b_vat)} = \\mathbf{{{rand_fmt(tot_vat)}}}$"
    )

    hints = make_hints(
        "Calculate VAT separately for each invoice using the appropriate formula.",
        f"For Invoice A use 15/100 ({rand_fmt(item_a_vat)}); for Invoice B use 15/115 ({rand_fmt(item_b_vat)}).",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=item_a_excl)
    return finish("15_multi_line_transaction_vat_conversion_table", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Handling trade discounts before VAT calculation."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    catalogue_price = r.choice([20000, 30000, 40000, 50000, 60000])
    trade_pct = r.choice([10, 20, 25])

    discount_amt = int(catalogue_price * trade_pct / 100)
    net_excl = catalogue_price - discount_amt
    vat = int(net_excl * 0.15)
    invoice_total = net_excl + vat

    q_text = (
        f"**{biz}** sells merchandise with a catalogue (list) price of **{rand_fmt(catalogue_price)}** subject to a **{trade_pct}% trade discount**. "
        f"VAT is charged at 15%. Calculate the final **invoice total (inclusive of VAT)** sent to the customer."
    )

    wrong1 = int(round(catalogue_price * 1.15 - discount_amt))
    wrong2 = catalogue_price + vat
    wrong3 = int(round(net_excl * 1.14))

    options = [rand_fmt(invoice_total), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(invoice_total + 450 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(invoice_total))

    worked = (
        f"**Trade Discount and VAT Calculation Sequence**\n\n"
        f"- **Fundamental Rule**: Trade discount must **always** be deducted from catalogue price **BEFORE** calculating VAT.\n"
        f"1. **Catalogue Price**: {rand_fmt(catalogue_price)}\n"
        f"2. **Less {trade_pct}% Trade Discount**: -{rand_fmt(discount_amt)}\n"
        f"3. **Net Selling Price (Exclusive)**: {rand_fmt(net_excl)}\n"
        f"4. **Add 15% VAT**: {rand_fmt(net_excl)} × 0.15 = +{rand_fmt(vat)}\n"
        f"5. **Final Invoice Total (Inclusive)**: {rand_fmt(net_excl)} + {rand_fmt(vat)} = \\mathbf{{{rand_fmt(invoice_total)}}}$"
    )

    hints = make_hints(
        "Is trade discount deducted before or after VAT is added?",
        f"Deduct the {trade_pct}% trade discount first to find the net price, then add 15% VAT.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=net_excl)
    return finish("16_trade_discount_deduction_prior_to_vat_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Handling early settlement discounts vs VAT."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    excl = r.choice([20000, 30000, 40000])
    cash_disc_pct = r.choice([5, 10])

    vat = int(excl * 0.15)
    inv_total = excl + vat

    q_text = (
        f"**{biz}** issues an invoice for **{rand_fmt(excl)}** (excluding 15% VAT). "
        f"The payment terms offer a **{cash_disc_pct}% cash discount** if the debtor settles the account within 15 days. "
        f"How should the initial invoice total be calculated and recorded on the date of sale?"
    )

    disc_amt = int(excl * cash_disc_pct / 100)
    net_after_disc = excl - disc_amt
    wrong_incl = int(net_after_disc * 1.15)

    options = [
        f"The invoice is issued for the full gross amount of {rand_fmt(inv_total)} (VAT is charged on {rand_fmt(excl)}); the cash discount is only recognized if and when the debtor actually pays within the 15-day window.",
        f"The cash discount is deducted immediately on the invoice, giving a total of {rand_fmt(wrong_incl)}.",
        f"The invoice is issued for {rand_fmt(excl)}, and VAT is postponed until the debtor decides whether to take the discount.",
        f"The invoice is issued for {rand_fmt(inv_total)}, but VAT is computed at only {15 - cash_disc_pct}%.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"The invoice is issued for the full gross amount of {rand_fmt(inv_total)} (VAT is charged on {rand_fmt(excl)}); the cash discount is only recognized if and when the debtor actually pays within the 15-day window.")

    worked = (
        f"**Cash Discount vs Trade Discount Accounting Treatment**\n\n"
        f"- **Trade Discount**: Always deducted upfront on the invoice before VAT is computed.\n"
        f"- **Cash Discount (Early Settlement Discount)**: A conditional financial incentive. "
        f"On the invoice date, the full amount ({rand_fmt(inv_total)}) is charged. If the customer pays early, "
        f"a discount credit note is issued, reducing the Debtors Control, Discount Allowed, and Output VAT proportionally."
    )

    hints = make_hints(
        "Do you know on the invoice date if the customer will pay early?",
        "No; the cash discount is conditional, so the initial invoice is for the full amount.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=excl)
    return finish("17_cash_settlement_discount_vat_treatment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Rounding to the nearest cent in VAT calculations."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    cents_excl = r.choice([345.67, 512.83, 789.49, 1245.33])

    vat_cents = round(cents_excl * 0.15, 2)
    incl_cents = round(cents_excl + vat_cents, 2)

    s_excl = f"R{cents_excl:.2f}".replace(".", ",")
    s_vat = f"R{vat_cents:.2f}".replace(".", ",")
    s_incl = f"R{incl_cents:.2f}".replace(".", ",")

    q_text = (
        f"**{biz}** sells commercial hardware for **{s_excl}** excluding VAT. "
        f"Applying the statutory 15% VAT rate, calculate the exact **VAT amount** rounded to the nearest cent."
    )

    unrounded_vat = cents_excl * 0.15
    w1 = f"R{round(unrounded_vat + 0.05, 2):.2f}".replace(".", ",")
    w2 = f"R{round(unrounded_vat - 0.04, 2):.2f}".replace(".", ",")
    w3 = f"R{round(cents_excl * 15 / 115, 2):.2f}".replace(".", ",")

    options = [s_vat, w1, w2, w3]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(f"R{round(vat_cents + len(options), 2):.2f}".replace(".", ","))
    r.shuffle(options)
    ans_idx = options.index(s_vat)

    worked = (
        f"**Rounding to Nearest Cent in VAT Calculations**\n\n"
        f"- **Exclusive Selling Price**: {s_excl}\n"
        f"- **Raw VAT (15%)**: {s_excl} × 0.15 = R{unrounded_vat:.4f}\n"
        f"- **Rounded to nearest cent (2 decimal places)**: **{s_vat}**\n"
        f"- **Total Inclusive Invoice**: {s_excl} + {s_vat} = {s_incl}"
    )

    hints = make_hints(
        "Multiply the price by 0.15 and round to 2 decimal places.",
        f"Evaluate {s_excl} x 0.15 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=int(cents_excl))
    return finish("18_rounding_off_to_nearest_cent_in_vat_calculations", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Reconstructing exclusive and inclusive from VAT amount."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    vat = r.choice([3000, 4500, 6000, 7500, 9000, 12000, 15000])

    excl = int(vat * 100 / 15)
    incl = excl + vat

    q_text = (
        f"An audit clerk at **{biz}** notes that the 15% VAT on a batch of goods is **{rand_fmt(vat)}**. "
        f"Determine the **VAT-exclusive price** and the **VAT-inclusive total price** of this batch."
    )

    wrong_excl1 = int(round(vat * 115 / 15))
    wrong_incl1 = wrong_excl1 + vat

    wrong_excl2 = int(round(vat * 0.85))
    wrong_incl2 = vat + wrong_excl2

    correct_str = f"Exclusive: {rand_fmt(excl)} | Inclusive: {rand_fmt(incl)}"
    w1_str = f"Exclusive: {rand_fmt(wrong_excl1)} | Inclusive: {rand_fmt(wrong_incl1)}"
    w2_str = f"Exclusive: {rand_fmt(wrong_excl2)} | Inclusive: {rand_fmt(wrong_incl2)}"
    w3_str = f"Exclusive: {rand_fmt(excl + 5000)} | Inclusive: {rand_fmt(incl + 5000)}"

    options = [correct_str, w1_str, w2_str, w3_str]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(f"Exclusive: {rand_fmt(excl + 2000 * len(options))} | Inclusive: {rand_fmt(incl + 2000 * len(options))}")
    r.shuffle(options)
    ans_idx = options.index(correct_str)

    worked = (
        f"**Reconstructing Exclusive & Inclusive from VAT Amount**\n\n"
        f"- Since VAT represents 15%:\n"
        f"  - $\\text{{Exclusive (100%)}} = \\text{{VAT}} \\times \\frac{{100}}{{15}} = {rand_fmt(vat)} \\times \\frac{{100}}{{15}} = \\mathbf{{{rand_fmt(excl)}}}$\n"
        f"  - $\\text{{Inclusive (115%)}} = \\text{{VAT}} \\times \\frac{{115}}{{15}} = {rand_fmt(vat)} \\times \\frac{{115}}{{15}} = \\mathbf{{{rand_fmt(incl)}}}$\n"
        f"- **Verification**: {rand_fmt(excl)} + {rand_fmt(vat)} = {rand_fmt(incl)}"
    )

    hints = make_hints(
        "If 15% equals the VAT amount, how do you find 100% and 115%?",
        f"Divide {rand_fmt(vat)} by 15, then multiply by 100 for Exclusive and 115 for Inclusive.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=excl)
    return finish("19_reconstruction_of_exclusive_and_inclusive_from_vat", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Commercial tax invoice arithmetic verification."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supp = pick(r, SUPPLIER_NAMES)

    item1_qty = r.choice([10, 20, 50])
    item1_unit = r.choice([100, 150, 200])
    item1_tot = item1_qty * item1_unit

    item2_qty = r.choice([5, 10, 15])
    item2_unit = r.choice([400, 600, 800])
    item2_tot = item2_qty * item2_unit

    subtotal_excl = item1_tot + item2_tot
    vat = int(subtotal_excl * 0.15)
    inv_total = subtotal_excl + vat

    q_text = (
        f"**{biz}** receives a Tax Invoice from **{supp}** detailing:\n"
        f"- Item 1: {item1_qty} units @ {rand_fmt(item1_unit)} each = {rand_fmt(item1_tot)}\n"
        f"- Item 2: {item2_qty} units @ {rand_fmt(item2_unit)} each = {rand_fmt(item2_tot)}\n\n"
        f"All items are subject to 15% VAT. Verify the invoice arithmetic and calculate the **Total Invoice Amount** payable to the supplier."
    )

    wrong1 = subtotal_excl + int(round(subtotal_excl * 15 / 115))
    wrong2 = int(round(subtotal_excl * 1.14))
    wrong3 = inv_total + 1000

    options = [rand_fmt(inv_total), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(inv_total + 500 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(inv_total))

    worked = (
        f"**Tax Invoice Verification ({supp})**\n\n"
        f"1. **Subtotal (Exclusive)**: {rand_fmt(item1_tot)} + {rand_fmt(item2_tot)} = {rand_fmt(subtotal_excl)}\n"
        f"2. **VAT @ 15%**: {rand_fmt(subtotal_excl)} × 0.15 = {rand_fmt(vat)}\n"
        f"3. **Invoice Total (Inclusive)**: {rand_fmt(subtotal_excl)} + {rand_fmt(vat)} = \\mathbf{{{rand_fmt(inv_total)}}}$"
    )

    hints = make_hints(
        "Calculate the exclusive subtotal first, then add 15% VAT.",
        f"Subtotal is {rand_fmt(subtotal_excl)}. VAT is {rand_fmt(vat)}. Add them together.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=subtotal_excl)
    return finish("20_commercial_tax_invoice_arithmetic_verification", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 21–25: INPUT VAT VS OUTPUT VAT MECHANICS & ALLOWABLE DEDUCTIONS
# =====================================================================

def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Output VAT definition and liability to SARS."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    sales_excl = r.choice([60000, 80000, 100000, 140000])
    vat = int(sales_excl * 0.15)

    q_text = (
        f"During the current month, **{biz}** sells goods totaling **{rand_fmt(sales_excl)}** (excluding VAT). "
        f"The business collects **{rand_fmt(vat)}** in VAT from its customers. "
        f"What is the accounting classification and legal obligation of this **Output VAT**?"
    )

    options = [
        f"It is Output VAT and represents a Current Liability owed to SARS because the business collects it as a tax collection agent for the state.",
        f"It is Input VAT and represents Other Operating Income for the business to keep as commission.",
        f"It is Output VAT and is credited to the Sales account to increase gross profit.",
        f"It is an asset receivable from SARS to subsidize future business inventory purchases.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"It is Output VAT and represents a Current Liability owed to SARS because the business collects it as a tax collection agent for the state.")

    worked = (
        f"**Output VAT Accounting Principles**\n\n"
        f"- **Definition**: Output VAT is the VAT charged and collected by a registered vendor on taxable sales of goods and services.\n"
        f"- **Ownership**: The tax does **not** belong to the business; it belongs to the government.\n"
        f"- **Balance Sheet Position**: It creates a **Current Liability** in the VAT Control Account until settled with SARS."
    )

    hints = make_hints(
        "Does tax collected from customers belong to the business?",
        "No; it is Output VAT owed to SARS as a liability.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz, purchases_excl=sales_excl // 2, sales_excl=sales_excl)
    return finish("21_output_vat_definition_and_liability_to_sars", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Input VAT definition and claimable deductions."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    purch_excl = r.choice([40000, 50000, 60000, 80000])
    vat = int(purch_excl * 0.15)

    q_text = (
        f"**{biz}** pays **{rand_fmt(purch_excl + vat)}** (including {rand_fmt(vat)} VAT) to registered suppliers for trading stock and legitimate operational expenses. "
        f"How is this **Input VAT** treated in the business's accounting records?"
    )

    options = [
        f"It is Input VAT, which is debited to the VAT Control Account and claimed back as a deduction from SARS against the business's Output VAT liability.",
        f"It is added to the cost of trading stock as an operating expense to increase the cost of sales.",
        f"It is Output VAT that must be paid a second time to SARS at month-end.",
        f"It is forfeited as a government transaction fee and cannot be claimed.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"It is Input VAT, which is debited to the VAT Control Account and claimed back as a deduction from SARS against the business's Output VAT liability.")

    worked = (
        f"**Input VAT Accounting Treatment**\n\n"
        f"- **Definition**: Input VAT is the VAT paid by a registered vendor on goods and services acquired for business purposes.\n"
        f"- **General Ledger Posting**: Debited to the **VAT Control Account**.\n"
        f"- **Net Settlement**: It offsets (reduces) the Output VAT owed to SARS. If Input VAT exceeds Output VAT, SARS owes the business a refund."
    )

    hints = make_hints(
        "Is input VAT an expense or a claimable deduction from SARS?",
        "It is a claimable deduction debited to the VAT Control account.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz, purchases_excl=purch_excl, sales_excl=purch_excl * 2)
    return finish("22_input_vat_definition_and_claimable_deductions", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Classification of transactions as Output VAT, Input VAT, or No VAT."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    tx_type = pick(r, ["credit_sale", "cash_purchase", "bus_fare", "brown_bread_sale"])

    if tx_type == "credit_sale":
        desc = "Goods sold on credit to a customer for R23 000 (including VAT)"
        ans = "Output VAT (Credit to VAT Control)"
    elif tx_type == "cash_purchase":
        desc = "Trading inventory purchased for cash via EFT for R11 500 (including VAT)"
        ans = "Input VAT (Debit to VAT Control)"
    elif tx_type == "bus_fare":
        desc = "Payment of staff municipal bus commuter transport fares for R1 200"
        ans = "No VAT (Exempt supply - no input tax allowed)"
    else:
        desc = "Sale of 50 loaves of brown bread to retail customers for R850"
        ans = "No VAT (Zero-rated supply - 0% VAT charged)"

    q_text = (
        f"**{biz}** records various daily transactions. Classify the following transaction for VAT purposes:\n\n"
        f"**Transaction**: *{desc}*."
    )

    all_choices = [
        "Output VAT (Credit to VAT Control)",
        "Input VAT (Debit to VAT Control)",
        "No VAT (Exempt supply - no input tax allowed)",
        "No VAT (Zero-rated supply - 0% VAT charged)",
    ]
    options = all_choices[:]
    r.shuffle(options)
    ans_idx = options.index(ans)

    worked = (
        f"**Transaction VAT Classification**\n\n"
        f"- **Transaction**: {desc}\n"
        f"- **Correct Classification**: **{ans}**\n"
        f"- **Rules Summary**:\n"
        f"  - Sales of standard goods = Output VAT (Credit VAT Control).\n"
        f"  - Purchases of allowable stock/expenses = Input VAT (Debit VAT Control).\n"
        f"  - Public passenger transport / residential rent = Exempt (No VAT).\n"
        f"  - Basic foodstuffs (brown bread, fresh milk) = Zero-Rated (0% VAT)."
    )

    hints = make_hints(
        "Is this a sale, an allowable business purchase, or an exempt/zero-rated supply?",
        f"Review the classification rules for: {desc}.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz)
    return finish("23_transaction_classification_output_input_no_vat", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Non-allowable / prohibited Input VAT deductions: entertainment expenses."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    meal_cost = r.choice([2300, 3450, 4600, 5750])  # inclusive
    vat = int(meal_cost * 15 / 115)
    excl = meal_cost - vat

    q_text = (
        f"The senior partner at **{biz}** entertains important corporate clients at a restaurant, "
        f"paying **{rand_fmt(meal_cost)}** (inclusive of {rand_fmt(vat)} VAT) with the business debit card. "
        f"How must this transaction be recorded in the Cash Payments Journal according to SARS VAT regulations?"
    )

    options = [
        f"The entire amount of {rand_fmt(meal_cost)} must be debited to Entertainment Expense; no Input VAT may be claimed because entertainment is a prohibited deduction.",
        f"Entertainment Expense is debited for {rand_fmt(excl)} and VAT Control is debited for {rand_fmt(vat)} as claimable Input VAT.",
        f"VAT Control is credited for {rand_fmt(vat)} as Output VAT because clients enjoyed the food.",
        f"Only 50% of the VAT ({rand_fmt(vat // 2)}) may be claimed from SARS.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"The entire amount of {rand_fmt(meal_cost)} must be debited to Entertainment Expense; no Input VAT may be claimed because entertainment is a prohibited deduction.")

    worked = (
        f"**Prohibited Input VAT: Entertainment Expenses**\n\n"
        f"- **SARS Statutory Law (Section 17(2)(a) VAT Act)**: No Input VAT deduction is allowed on goods or services acquired for **entertainment** (food, beverages, hospitality, staff year-end parties, client lunches).\n"
        f"- **Accounting Treatment**: Since the VAT cannot be claimed back from SARS, the full gross inclusive amount (**{rand_fmt(meal_cost)}**) becomes the business operating expense."
    )

    hints = make_hints(
        "Does SARS allow businesses to claim input VAT on restaurant meals and entertainment?",
        "No; entertainment is strictly non-allowable, so the full amount is debited to the expense.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=excl)
    return finish("24_prohibited_input_vat_entertainment_expenses", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Non-allowable Input VAT deductions: passenger motor vehicles."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    car_cost = r.choice([230000, 345000, 460000])  # inclusive
    vat = int(car_cost * 15 / 115)
    excl = car_cost - vat

    q_text = (
        f"**{biz}** purchases a luxury passenger sedan for **{rand_fmt(car_cost)}** (including {rand_fmt(vat)} VAT) "
        f"to be used by the managing partner for general administrative travel. "
        f"According to South African VAT legislation, how much Input VAT may the business claim from SARS?"
    )

    options = [
        "R0 (Zero Input VAT can be claimed because passenger motor vehicles are specifically excluded as allowable deductions under Section 17(2)(c) of the VAT Act).",
        f"{rand_fmt(vat)} (The full 15% Input VAT can be claimed because the car is owned by the business).",
        f"{rand_fmt(vat // 2)} (Only 50% can be claimed to account for private usage).",
        f"{rand_fmt(int(vat * 0.15))} (A nominal 15% of the VAT amount can be claimed).",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("R0 (Zero Input VAT can be claimed because passenger motor vehicles are specifically excluded as allowable deductions under Section 17(2)(c) of the VAT Act).")

    worked = (
        f"**Prohibited Input VAT: Passenger Motor Vehicles**\n\n"
        f"- **SARS Rule**: Input VAT deduction is **denied** on the acquisition of any 'motor car' (passenger sedan, SUV, double-cab bakkie designed mainly for passenger carriage), even if used for business travel.\n"
        f"- **Exception**: Only businesses that operate car dealerships (for resale) or car hire/rental fleets may claim Input VAT on passenger cars.\n"
        f"- **Accounting Impact**: The full purchase price of **{rand_fmt(car_cost)}** is capitalized to the Vehicles asset account."
    )

    hints = make_hints(
        "Can a trading business claim input VAT when buying a passenger car?",
        "No; passenger motor vehicles are prohibited from input tax deductions.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz)
    return finish("25_prohibited_input_vat_passenger_motor_vehicles", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_definition_and_purpose_of_value_added_tax": arch_01,
    "02_standard_vat_rate_statutory_percentage": arch_02,
    "03_zero_rated_supplies_definition_and_input_tax_rights": arch_03,
    "04_identification_of_zero_rated_basic_foodstuffs": arch_04,
    "05_exempt_supplies_definition_and_input_tax_denial": arch_05,
    "06_identification_of_exempt_goods_and_services": arch_06,
    "07_identification_of_standard_rated_business_supplies": arch_07,
    "08_distinction_between_zero_rated_and_exempt_supplies": arch_08,
    "09_compulsory_vs_voluntary_vat_registration_thresholds": arch_09,
    "10_invoice_basis_vs_payments_basis_tax_periods": arch_10,
    "11_calculate_vat_amount_from_exclusive_price": arch_11,
    "12_calculate_inclusive_price_from_exclusive_price": arch_12,
    "13_calculate_vat_amount_from_inclusive_price": arch_13,
    "14_calculate_exclusive_price_from_inclusive_price": arch_14,
    "15_multi_line_transaction_vat_conversion_table": arch_15,
    "16_trade_discount_deduction_prior_to_vat_calculation": arch_16,
    "17_cash_settlement_discount_vat_treatment": arch_17,
    "18_rounding_off_to_nearest_cent_in_vat_calculations": arch_18,
    "19_reconstruction_of_exclusive_and_inclusive_from_vat": arch_19,
    "20_commercial_tax_invoice_arithmetic_verification": arch_20,
    "21_output_vat_definition_and_liability_to_sars": arch_21,
    "22_input_vat_definition_and_claimable_deductions": arch_22,
    "23_transaction_classification_output_input_no_vat": arch_23,
    "24_prohibited_input_vat_entertainment_expenses": arch_24,
    "25_prohibited_input_vat_passenger_motor_vehicles": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

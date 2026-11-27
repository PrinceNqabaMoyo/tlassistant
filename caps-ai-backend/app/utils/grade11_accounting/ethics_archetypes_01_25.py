"""Grade 11 Accounting: Ethics — Archetypes 01 to 25.

Covers:
- Fundamental Ethical Concepts, King IV & Business Principles (01–10)
- SAICA Professional Code of Conduct & Independence Threats (11–20)
- Financial Statement Manipulation & Fraud Part 1 (21–25)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Ethics.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.ethics_common import (
    PARTNERSHIP_BUSINESSES,
    build_fraud_triangle_svg,
    build_king_iv_governance_pillars_svg,
    build_saica_code_principles_wheel_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 01–10: FUNDAMENTAL ETHICAL CONCEPTS, KING IV & BUSINESS PRINCIPLES
# =====================================================================

def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Definition of business ethics and moral values in commercial environment."""
    r = random.Random(seed)
    biz, p1, p2, city = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"**{biz}** ({p1} & {p2}) operates a wholesale distributor in {city}. "
        f"The partners are developing an orientation programme for newly hired accounting staff. "
        f"Which statement best defines **business ethics** in the context of commercial accounting?"
    )

    options = [
        "Business ethics refers to the moral principles, standards of conduct, and values that guide decision-making and actions in the workplace, determining what is considered right, honest, and fair.",
        "Business ethics is the legal requirement to maximize partnership profits for the owners by any available financial means.",
        "Business ethics refers exclusively to paying municipal licensing rates before statutory deadlines.",
        "Business ethics is the set of marketing rules used to convince consumers to purchase surplus inventory.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Business ethics refers to the moral principles, standards of conduct, and values that guide decision-making and actions in the workplace, determining what is considered right, honest, and fair.")

    worked = (
        f"**Definition of Business Ethics**\n\n"
        f"- **Core Concept**: Ethics represents moral values (honesty, fairness, integrity, respect) applied to commercial operations.\n"
        f"- **Application**: It dictates how a business treats its employees, customers, competitors, suppliers, government bodies, and the community.\n"
        f"- **Key Standard**: Ethical conduct goes beyond merely avoiding illegal acts; it requires actively doing what is right and just."
    )

    hints = make_hints(
        "Does business ethics mean only obeying laws or doing what is morally right?",
        "Ethics focuses on moral values, honesty, and fair treatment in all commercial actions.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("01_definition_of_business_ethics_and_moral_values", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Legal compliance vs ethical responsibility: legal but unethical actions."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"During a period of national emergency and basic food shortages, **{biz}** dramatically increases the price of bottled water and canned food by 300%. "
        f"While there is no formal emergency price-control legislation enacted yet in their province, how should this action be evaluated from an accounting ethics standpoint?"
    )

    options = [
        "The action is technically legal due to the absence of statutory price caps, but highly unethical because it exploits vulnerable citizens during a humanitarian crisis (price gouging).",
        "The action is entirely ethical because supply-and-demand economics dictates that higher prices are always morally acceptable.",
        "The action is illegal and results in an automatic immediate cancellation of the business's VAT registration number by SARS.",
        "The action is ethical because the partners donate 1% of the excess profits to a social sports club.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("The action is technically legal due to the absence of statutory price caps, but highly unethical because it exploits vulnerable citizens during a humanitarian crisis (price gouging).")

    worked = (
        f"**Law vs Ethics Distinction**\n\n"
        f"- **Fundamental Invariant**: What is legal is not necessarily ethical.\n"
        f"- **Price Gouging**: Raising prices of vital survival goods during a crisis exploits distress. Even if no specific law is broken, it violates the King IV principle of **Fairness** and damages business goodwill.\n"
        f"- **Ethical Responsibility**: Businesses have a social duty not to exploit customer vulnerability."
    )

    hints = make_hints(
        "Can an action comply strictly with the written law but still be morally wrong?",
        "Yes; exploiting a disaster by price gouging may be technically legal without price caps, but it is deeply unethical.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("02_legal_compliance_vs_ethical_responsibility", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Purpose, development, and implementation of a Code of Ethics."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"**{biz}** is drafting a written **Code of Ethics (Code of Conduct)**. "
        f"Which approach ensures that the code is successfully implemented and embraced by the entire workforce?"
    )

    options = [
        "Involving both management and employees in setting up the code so that rules are understood as universal standards rather than top-down decrees, followed by regular training and disciplinary enforcement.",
        "Having the partners secretly write the rules without consulting staff and posting them on a private noticeboard.",
        "Making the ethical rules apply strictly to junior bookkeepers while exempting the senior partners and management.",
        "Purchasing a generic international template and locking it in the safe without conducting any staff workshops.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Involving both management and employees in setting up the code so that rules are understood as universal standards rather than top-down decrees, followed by regular training and disciplinary enforcement.")

    worked = (
        f"**Developing & Implementing a Code of Ethics**\n\n"
        f"- **Inclusivity Principle**: Both employees and employers must participate in establishing acceptable standards of conduct.\n"
        f"- **Universal Application**: Rules must apply equally across all organizational ranks—from senior partners to apprentices.\n"
        f"- **Communication**: Staff must receive comprehensive training on ethical dilemmas, accompanied by fair disciplinary procedures."
    )

    hints = make_hints(
        "Should ethical codes be drafted collaboratively or imposed only on junior workers?",
        "Collaborative development ensures employee buy-in and equal accountability across all levels.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("03_purpose_development_implementation_code_of_ethics", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: The 4 King IV core governance values."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"The **King IV Report on Corporate Governance** in South Africa identifies four fundamental ethical values "
        f"that underpin all successful enterprise governance. What are these four core values?"
    )

    options = [
        "Transparency, Accountability, Fairness, and Responsibility.",
        "Profitability, Liquidity, Solvency, and Gearing.",
        "Aggressiveness, Secrecy, Competitive dominance, and Cost-cutting.",
        "Dividends, Advertising, Market share, and Capital growth.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Transparency, Accountability, Fairness, and Responsibility.")

    worked = (
        f"**The 4 Core Values of King IV Governance**\n\n"
        f"1. **Transparency**: Operating openly with nothing to hide; truthful and clear disclosure.\n"
        f"2. **Accountability**: Taking full ownership of actions and being ready to justify decisions.\n"
        f"3. **Fairness**: Reasonable, objective, and unbiased treatment of all stakeholders.\n"
        f"4. **Responsibility**: Caring for the wider society, economy, and natural environment (Triple Bottom Line)."
    )

    hints = make_hints(
        "What are the four pillars of the King Code of Governance in South Africa?",
        "Recall the four foundational ethical values of King IV corporate governance.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("04_king_iv_four_core_governance_values", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Batho Pele ("People First") principles applied to commercial relations."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"The partners of **{biz}** decide to adopt the South African public service ethos of **Batho Pele ('People First')** "
        f"in their private commercial enterprise. Which action directly reflects the Batho Pele principle of **Service Standards and Redress**?"
    )

    options = [
        "Publishing clear delivery commitments and refund policies, offering an apology, and promptly replacing defective merchandise when a customer lodges a valid complaint.",
        "Refusing to communicate with customers who report damaged goods and charging an automatic cancellation fee.",
        "Increasing advertising spend while cutting customer support staff to maximize net profit.",
        "Requiring customers to sign legal non-disclosure agreements before entering the retail store.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Publishing clear delivery commitments and refund policies, offering an apology, and promptly replacing defective merchandise when a customer lodges a valid complaint.")

    worked = (
        f"**Batho Pele ('People First') in Business**\n\n"
        f"- **Origin**: South African governance framework emphasizing public service excellence.\n"
        f"- **Key Principles**: Consultation, Service Standards, Courtesy, Information, Openness/Transparency, Redress, and Value for Money.\n"
        f"- **Redress**: If promised standards are not met, the enterprise offers a sincere explanation, swift apology, and fair remedy."
    )

    hints = make_hints(
        "How does a business demonstrate redress and respect when a mistake happens?",
        "By acknowledging the mistake, offering an apology, and fixing the problem quickly.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("05_batho_pele_principles_customer_relations", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Stakeholder theory: balancing competing interests."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"Under modern accounting ethics and King IV, how does **Stakeholder Theory** differ from traditional **Shareholder Wealth Maximization**?"
    )

    options = [
        "Stakeholder theory requires the business to create sustainable value for all affected groups (employees, suppliers, customers, SARS, local community, and environment), rather than focusing solely on owner profits.",
        "Stakeholder theory states that only registered owners who hold equity shares have any legitimate rights or voice.",
        "Stakeholder theory mandates that 100% of annual net profit must be donated to trade unions.",
        "Stakeholder theory completely eliminates the need for financial statements and audits.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Stakeholder theory requires the business to create sustainable value for all affected groups (employees, suppliers, customers, SARS, local community, and environment), rather than focusing solely on owner profits.")

    worked = (
        f"**Stakeholder Theory (King IV)**\n\n"
        f"- **Traditional View**: The sole purpose of a business is to maximize short-term profit for the owners/shareholders.\n"
        f"- **King IV Stakeholder Inclusivity**: A company is an integral part of society. Long-term commercial success requires balancing the legitimate expectations of **all stakeholders**:\n"
        f"  - Employees (fair pay & safety)\n"
        f"  - Customers (quality & honest prices)\n"
        f"  - Suppliers (prompt payment)\n"
        f"  - Government / SARS (tax compliance)\n"
        f"  - Community & Environment (sustainability)."
    )

    hints = make_hints(
        "Who is considered a stakeholder of a business?",
        "Anyone affected by the business: workers, suppliers, customers, community, and owners.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("06_stakeholder_theory_balancing_competing_interests", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Ethical treatment of employees: fair wages and Employment Equity."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"**{biz}** employs 25 warehouse workers. Which workplace practice is considered **unethical and unlawful** under South African labor and ethical standards?"
    )

    options = [
        "Paying lower wages to employees performing equal work of equal value solely based on their gender or ethnic background (violating the Employment Equity Act).",
        "Providing personal protective equipment (PPE) and fire-safety training at company expense.",
        "Paying overtime rates in accordance with the Basic Conditions of Employment Act (BCEA).",
        "Offering voluntary financial literacy and retirement planning workshops during working hours.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Paying lower wages to employees performing equal work of equal value solely based on their gender or ethnic background (violating the Employment Equity Act).")

    worked = (
        f"**Ethical Treatment of Workers**\n\n"
        f"- **Equal Pay for Equal Work**: Section 6 of the Employment Equity Act (EEA) strictly prohibits unfair discrimination in remuneration based on race, gender, disability, or religion.\n"
        f"- **Ethical Invariant**: Exploitative wage disparities destroy employee morale, breach King IV **Fairness**, and invite severe legal penalties from the CCMA and Labour Court."
    )

    hints = make_hints(
        "Is paying different wages for identical work based on gender ethical or legal?",
        "No; wage discrimination is illegal under the Employment Equity Act and deeply unethical.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("07_ethical_treatment_of_employees_fair_wages", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Ethical pricing policies: collusive tendering and price-fixing."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"**{biz}** meets informally with three rival wholesale distributors at an off-site venue and secretly agrees "
        f"to fix retail prices and divide up municipal supply tenders among themselves. "
        f"What is this unethical and illegal commercial practice called under the Competition Act?"
    )

    options = [
        "Collusive tendering and cartel price-fixing (prohibited horizontal restrictive practice).",
        "Standard competitive trade benchmarking.",
        "Corporate Social Investment networking.",
        "Allowable market research and volume discounting.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Collusive tendering and cartel price-fixing (prohibited horizontal restrictive practice).")

    worked = (
        f"**Cartels and Collusive Tendering**\n\n"
        f"- **Definition**: Secret agreements between competitors to fix prices, divide markets, or rig government bids.\n"
        f"- **Legal Consequence**: Prohibited under Section 4 of the Competition Act; carries massive corporate fines (up to 10% of annual turnover) and criminal liability for executives.\n"
        f"- **Ethical Failure**: Violates King IV **Transparency** and **Fairness**, defrauding taxpayers and consumers."
    )

    hints = make_hints(
        "What do you call competitors secretly agreeing to fix prices or divide tenders?",
        "Collusive tendering and cartel price-fixing.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("08_ethical_pricing_policies_collusive_tendering", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Environmental responsibility: Triple Bottom Line (Profit, People, Planet)."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"In financial reporting, the **Triple Bottom Line (Integrated Reporting)** requires enterprises to evaluate their performance across three key dimensions. What are these three dimensions?"
    )

    options = [
        "Profit (Economic), People (Social), and Planet (Environmental).",
        "Sales, Cost of Sales, and Gross Profit.",
        "Assets, Owner's Equity, and Liabilities.",
        "Debit, Credit, and Trial Balance.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Profit (Economic), People (Social), and Planet (Environmental).")

    worked = (
        f"**Triple Bottom Line (3Ps: Profit, People, Planet)**\n\n"
        f"1. **Profit (Economic Prosperity)**: Generating viable, long-term commercial financial returns.\n"
        f"2. **People (Social Equity)**: Fair treatment of employees, customers, and community.\n"
        f"3. **Planet (Environmental Integrity)**: Responsible consumption, reducing waste, pollution prevention, and minimizing ecological footprints."
    )

    hints = make_hints(
        "What are the three P's of integrated sustainability reporting?",
        "Profit, People, and Planet.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("09_environmental_responsibility_triple_bottom_line", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Corporate Social Responsibility (CSR): community development."""
    r = random.Random(seed)
    biz, p1, p2, city = pick(r, PARTNERSHIP_BUSINESSES)
    csr_budget = r.choice([30000, 45000, 60000, 80000])

    q_text = (
        f"**{biz}** allocates **{rand_fmt(csr_budget)}** of its annual budget to support an after-school mathematics and accounting tutoring program in {city}. "
        f"Why is **Corporate Social Responsibility (CSR)** considered an essential component of ethical business practice?"
    )

    options = [
        "Because businesses operate within a community and have an ethical obligation to contribute to social upliftment, education, and sustainable economic well-being.",
        "Because SARS refunds 100% of all marketing expenses as cash grants.",
        "Because it allows the business to legally avoid paying salaries to its own permanent staff.",
        "Because CSR eliminates the need to maintain accounting records and general ledgers.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Because businesses operate within a community and have an ethical obligation to contribute to social upliftment, education, and sustainable economic well-being.")

    worked = (
        f"**Corporate Social Responsibility (CSR)**\n\n"
        f"- **Core Rationale**: A business cannot thrive in a failing community. Reinvesting in local education, healthcare, and infrastructure creates mutual prosperity.\n"
        f"- **Ethical Invariant**: True CSR is a genuine commitment to social development, not merely a superficial public relations exercise."
    )

    hints = make_hints(
        "Why do ethical businesses invest in their local communities?",
        "To contribute to social development, education, and long-term sustainable prosperity.",
        worked,
    )

    d_spec = build_king_iv_governance_pillars_svg(r, business_name=biz)
    return finish("10_corporate_social_responsibility_community_development", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 11–20: SAICA PROFESSIONAL CODE OF CONDUCT & INDEPENDENCE THREATS
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: SAICA Fundamental Principle: Integrity."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"Under the **SAICA Code of Professional Conduct**, what does the fundamental principle of **Integrity** require of professional accountants?"
    )

    options = [
        "To be straightforward and honest in all professional and business relationships, ensuring that they are not associated with materially false, misleading, or recklessly furnished information.",
        "To maximize tax deductions for clients regardless of whether legitimate supporting documentation exists.",
        "To obey all instructions given by business owners even if those instructions involve falsifying accounting journals.",
        "To maintain total silence during financial audits to protect senior management from legal scrutiny.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("To be straightforward and honest in all professional and business relationships, ensuring that they are not associated with materially false, misleading, or recklessly furnished information.")

    worked = (
        f"**SAICA Fundamental Principle: Integrity**\n\n"
        f"- **Standard**: An accountant must be straightforward, honest, and fair-dealing in all professional activities.\n"
        f"- **Duty to Disassociate**: If an accountant discovers that financial reports contain false, omitted, or misleading figures, they must take immediate steps to disassociate from those reports."
    )

    hints = make_hints(
        "What does integrity mean in the accounting profession?",
        "Being honest, straightforward, and refusing to be associated with false information.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("11_saica_fundamental_principle_integrity", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: SAICA Fundamental Principle: Objectivity."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"Which scenario describes a serious violation of the SAICA professional principle of **Objectivity**?"
    )

    options = [
        "An internal auditor approves an inflated asset valuation prepared by their spouse without independently verifying the market evidence, allowing personal bias and relationship influence to compromise professional judgment.",
        "An accountant insists on inspecting official monthly bank statements and cancelled cheques before recording interest income in the Cash Receipts Journal.",
        "A senior bookkeeper refuses to backdate a supplier credit invoice into the previous financial year despite pressure from the procurement manager.",
        "An external auditor attends an annual SAICA IFRS and tax update seminar to maintain technical professional competence and due care.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("An internal auditor approves an inflated asset valuation prepared by their spouse without independently verifying the market evidence, allowing personal bias and relationship influence to compromise professional judgment.")

    worked = (
        f"**SAICA Principle: Objectivity**\n\n"
        f"- **Rule**: Professional judgment must never be compromised by bias, conflict of interest, or undue influence of others.\n"
        f"- **Breach**: Allowing family ties, personal friendships, or financial dependencies to dictate accounting conclusions is a direct breach of objectivity."
    )

    hints = make_hints(
        "What compromises an accountant's objective judgment?",
        "Allowing personal relationships or financial bias to override factual evidence.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("12_saica_fundamental_principle_objectivity", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: SAICA Principle: Professional Competence and Due Care."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"An accountant agrees to audit the complex consolidated financial statements of a national corporate group despite having zero training in current IFRS standards or group accounting legislation. "
        f"Which SAICA ethical principle has been breached?"
    )

    options = [
        "Professional Competence and Due Care.",
        "Confidentiality.",
        "Public Relations Courtesy.",
        "Advertising and Marketing Etiquette.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Professional Competence and Due Care.")

    worked = (
        f"**Professional Competence and Due Care**\n\n"
        f"- **Requirement**: Accountants have a duty to maintain professional knowledge and skill at the level required to ensure clients receive competent service.\n"
        f"- **Due Care**: Requires acting diligently in accordance with technical and professional standards. Accepting work beyond one's expertise without qualified guidance is professional negligence."
    )

    hints = make_hints(
        "What principle requires accountants to maintain knowledge and only accept work they are qualified to perform?",
        "Match the scenario behaviour or pressure to the corresponding SAICA fundamental principle or independence threat.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("13_saica_principle_professional_competence_and_due_care", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: SAICA Principle: Confidentiality and legal disclosure exceptions."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"The senior bookkeeper at **{biz}** discusses confidential client pricing discounts and financial margins with friends during a weekend barbecue. "
        f"Which ethical principle was violated, and when is an accountant legally permitted to disclose confidential business information?"
    )

    options = [
        "Confidentiality was violated; disclosure is only permitted when specific authorization is granted by the client, or when required by a statutory legal duty (e.g. subpoena in court or reporting to the Financial Intelligence Centre).",
        "Integrity was violated; disclosure is permitted whenever friends ask out of curiosity.",
        "Confidentiality was violated; accountants may never disclose information to courts under any circumstances.",
        "Objectivity was violated; disclosure is permitted if the accountant charges an advice fee.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Confidentiality was violated; disclosure is only permitted when specific authorization is granted by the client, or when required by a statutory legal duty (e.g. subpoena in court or reporting to the Financial Intelligence Centre).")

    worked = (
        f"**SAICA Principle: Confidentiality**\n\n"
        f"- **Duty**: An accountant must respect the confidentiality of information acquired through professional relationships and must not use it for personal advantage.\n"
        f"- **Exceptions**: Disclosure is only lawful when:\n"
        f"  1. Authorized by the client or employer.\n"
        f"  2. Required by law (court subpoena, criminal investigation, FIC act).\n"
        f"  3. Professional duty to report (e.g. money laundering or terror financing)."
    )

    hints = make_hints(
        "When is breaking confidentiality permitted?",
        "Only when authorized by the client or required by law/court order.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("14_saica_principle_confidentiality_and_legal_exceptions", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: SAICA Principle: Professional Behaviour and discrediting the profession."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"An accountant publishes aggressive public advertisements falsely claiming that all rival accounting firms "
        f"in the province are incompetent and fraudulent. "
        f"Which SAICA ethical principle is directly breached by this conduct?"
    )

    options = [
        "Professional Behaviour.",
        "Confidentiality.",
        "Substance Over Form.",
        "Matching Principle.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Professional Behaviour.")

    worked = (
        f"**SAICA Principle: Professional Behaviour**\n\n"
        f"- **Standard**: An accountant must comply with relevant laws and regulations, avoiding any action that discredits or lowers public trust in the profession.\n"
        f"- **Commercial Marketing Rules**: Promotional activities must be honest and truthful, avoiding unsubstantiated claims or disparaging comparisons against fellow professionals."
    )

    hints = make_hints(
        "What principle prohibits making disparaging claims that bring the profession into disrepute?",
        "Match the scenario behaviour or pressure to the corresponding SAICA fundamental principle or independence threat.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("15_saica_principle_professional_behaviour", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Threat to Independence: Self-interest threat."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    bonus_offer = r.choice([50000, 75000, 100000])

    q_text = (
        f"An external auditor is offered a personal cash bonus of **{rand_fmt(bonus_offer)}** by partner **{p1}** "
        f"if the audit report issues a completely unqualified clean audit opinion without mentioning overdue supplier debts. "
        f"What category of threat to professional independence does this scenario represent?"
    )

    options = [
        "Self-interest threat.",
        "Self-review threat.",
        "Familiarity threat.",
        "Intimidation threat.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Self-interest threat.")

    worked = (
        f"**Self-Interest Threat**\n\n"
        f"- **Definition**: Occurs when an accountant or firm could benefit financially (or via other personal interests) from a particular accounting conclusion.\n"
        f"- **Examples**: Contingent audit fees, personal gifts, loan guarantees from clients, or direct ownership of shares in the audited firm."
    )

    hints = make_hints(
        "When an auditor is offered personal money to change a report, which threat applies?",
        "Self-interest threat (financial gain biasing judgment).",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("16_threat_to_independence_self_interest", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Threat to Independence: Self-review threat."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"An accounting consultant prepares the pre-adjustment trial balance and year-end depreciation calculations for **{biz}**. "
        f"The same consultant is then hired by the bank to conduct the official independent external audit of those exact calculations. "
        f"Which independence threat arises here?"
    )

    options = [
        "Self-review threat.",
        "Advocacy threat.",
        "Familiarity threat.",
        "Cartel threat.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Self-review threat.")

    worked = (
        f"**Self-Review Threat**\n\n"
        f"- **Definition**: Occurs when an accountant will not appropriately evaluate the results of a previous judgment made or service performed by themselves (or their firm).\n"
        f"- **Danger**: An auditor is unlikely to admit or identify errors in bookkeeping work that they personally prepared."
    )

    hints = make_hints(
        "What threat occurs when an auditor audits work they personally prepared?",
        "Match the scenario behaviour or pressure to the corresponding SAICA fundamental principle or independence threat.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("17_threat_to_independence_self_review", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Threat to Independence: Advocacy threat."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"An independent audit firm actively defends its commercial audit client in public court as their legal advocate, "
        f"lobbying investors to purchase shares in the business while simultaneously claiming to provide an objective external audit. "
        f"Which independence threat is created?"
    )

    options = [
        "Advocacy threat.",
        "Self-review threat.",
        "Familiarity threat.",
        "Whistleblower threat.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Advocacy threat.")

    worked = (
        f"**Advocacy Threat**\n\n"
        f"- **Definition**: Arises when an accountant promotes an employer's or client's commercial position to the point where objectivity is compromised.\n"
        f"- **Impact**: Acting as an advocate or commercial salesperson destroys the public perception of independent, unbiased auditing."
    )

    hints = make_hints(
        "What threat occurs when an auditor acts as a commercial promoter or legal defender for a client?",
        "Match the scenario behaviour or pressure to the corresponding SAICA fundamental principle or independence threat.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("18_threat_to_independence_advocacy", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Threat to Independence: Familiarity threat."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"The lead partner of an audit team has audited **{biz}** continuously for 18 consecutive years. "
        f"The auditor regularly spends holidays with the business partners and accepts their explanations without demanding documentary audit evidence. "
        f"Which independence threat is present?"
    )

    options = [
        "Familiarity threat.",
        "Self-review threat.",
        "Self-interest threat.",
        "Batho Pele threat.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Familiarity threat.")

    worked = (
        f"**Familiarity Threat**\n\n"
        f"- **Definition**: Occurs when an accountant becomes overly sympathetic to the interests of others because of a close personal friendship, family relationship, or long business association.\n"
        f"- **Governance Safeguard**: King IV and corporate law require mandatory audit partner rotation (e.g. every 5 years) to prevent familiarity threats."
    )

    hints = make_hints(
        "What threat develops when an auditor stays on the same client for too long and becomes close personal friends?",
        "Match the scenario behaviour or pressure to the corresponding SAICA fundamental principle or independence threat.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("19_threat_to_independence_familiarity", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Threat to Independence: Intimidation threat."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"Partner **{p1}** tells the newly hired junior bookkeeper: *'If you do not remove this bad debt write-off and inflate net profit as I ordered, I will fire you immediately and ensure no firm in this town ever hires you again.'* "
        f"What category of threat is the bookkeeper experiencing?"
    )

    options = [
        "Intimidation threat.",
        "Self-interest threat.",
        "Familiarity threat.",
        "Advocacy threat.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Intimidation threat.")

    worked = (
        f"**Intimidation Threat**\n\n"
        f"- **Definition**: Occurs when an accountant is deterred from acting objectively by threats, either actual or perceived, including threats of dismissal, demotion, litigation, or physical aggression.\n"
        f"- **Remedy**: Internal reporting to an independent audit committee/ombudsman, seeking legal advice, or reporting to professional bodies (SAICA)."
    )

    hints = make_hints(
        "When an employee is coerced with threats of dismissal to falsify accounts, which threat applies?",
        "Match the scenario behaviour or pressure to the corresponding SAICA fundamental principle or independence threat.",
        worked,
    )

    d_spec = build_saica_code_principles_wheel_svg(r, business_name=biz)
    return finish("20_threat_to_independence_intimidation", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 21–25: FINANCIAL STATEMENT MANIPULATION & FRAUD (PART 1)
# =====================================================================

def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Window-dressing: intentional year-end manipulations."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    loan_amt = r.choice([200000, 300000, 400000])

    q_text = (
        f"On 27 February (one day before year-end), partner **{p1}** deposits **{rand_fmt(loan_amt)}** of personal cash into the business bank account as 'Capital'. "
        f"On 2 March (two days into the new financial year), {p1} withdraws the exact same **{rand_fmt(loan_amt)}** as 'Drawings'. "
        f"What is this deceptive accounting manipulation termed, and why is it unethical?"
    )

    options = [
        "Window-dressing; it is unethical because it intentionally creates a false, temporary appearance of strong liquidity and cash health on the Balance Sheet date to mislead creditors and banks.",
        "Standard treasury management; it is completely ethical because partners have the right to deposit cash anytime.",
        "Capital expenditure optimization; it reduces the partnership's income tax liability.",
        "Periodic inventory adjustment.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Window-dressing; it is unethical because it intentionally creates a false, temporary appearance of strong liquidity and cash health on the Balance Sheet date to mislead creditors and banks.")

    worked = (
        f"**Window-Dressing Manipulation**\n\n"
        f"- **Mechanism**: Temporarily manipulating figures immediately before the balance sheet date and reversing them right after.\n"
        f"- **Purpose**: To falsely inflate current assets (Bank, Current ratio, Acid-test ratio) or deflate liabilities.\n"
        f"- **Ethical Breach**: Violates King IV **Transparency** and **Accountability**; constitutes intentional financial misrepresentation."
    )

    hints = make_hints(
        "What is the term for making balance sheet figures look artificially attractive at year-end?",
        "Window-dressing.",
        worked,
    )

    d_spec = build_fraud_triangle_svg(r, business_name=biz, pressure_desc="Bank loan renewal covenants", opportunity_desc="Unchecked partner capital deposits/drawings", rationalization_desc="'It is my own cash anyway'")
    return finish("21_window_dressing_financial_manipulation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Premature revenue recognition."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    sales_val = r.choice([150000, 220000, 300000])

    q_text = (
        f"On 28 February 20.8, **{biz}** issues an invoice and records Sales of **{rand_fmt(sales_val)}** for goods ordered by a customer. "
        f"However, the goods are still raw materials in the supplier's warehouse and will only be manufactured and delivered in April 20.8. "
        f"Why is this practice of **premature revenue recognition** an ethical and accounting violation?"
    )

    options = [
        "It violates the Realization / Matching principle; revenue may only be recognized when goods are delivered and risk/rewards of ownership have transferred to the buyer.",
        "It is acceptable provided the customer made an informal verbal telephone inquiry.",
        "It is acceptable because recording sales early reduces the business's bank overdraft.",
        "It is required by SARS under the payments basis of accounting.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("It violates the Realization / Matching principle; revenue may only be recognized when goods are delivered and risk/rewards of ownership have transferred to the buyer.")

    worked = (
        f"**Premature Revenue Recognition Fraud**\n\n"
        f"- **GAAP Realization Principle**: Revenue is recognized when earned—meaning goods are delivered, performance obligations satisfied, and risks/rewards transferred.\n"
        f"- **Fraudulent Intent**: Invoicing undelivered orders at year-end artificially inflates Revenue, Gross Profit, and Net Profit to hit executive bonuses or meet bank covenants."
    )

    hints = make_hints(
        "Can revenue be recognized before goods are physically delivered to the customer?",
        "No; revenue is only recognized when goods are delivered and risks transfer.",
        worked,
    )

    d_spec = build_fraud_triangle_svg(r, business_name=biz, pressure_desc="Need to show higher sales for bank loan", opportunity_desc="Invoicing without dispatch note verification", rationalization_desc="'The customer will buy them eventually'")
    return finish("22_premature_revenue_recognition_fraud", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Delaying expense recording: holding back supplier invoices."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    inv_val = r.choice([45000, 60000, 75000])

    q_text = (
        f"In February (the final month of the financial year), **{biz}** receives supplier invoices totaling **{rand_fmt(inv_val)}** for advertising and repairs. "
        f"Partner **{p1}** locks these invoices in a desk drawer and orders the bookkeeper not to record them until 15 March. "
        f"What is the consequence of this action on the financial statements?"
    )

    options = [
        "Operating expenses are understated and Net Profit for the year is artificially overstated by that amount, misleading stakeholders about the true operational profitability.",
        "Net Profit is unaffected because expenses are only valid after electronic payment clears.",
        "Current liabilities are overstated on the Balance Sheet.",
        "Sales Revenue is automatically doubled.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Operating expenses are understated and Net Profit for the year is artificially overstated by that amount, misleading stakeholders about the true operational profitability.")

    worked = (
        f"**Concealing Expenses Fraud**\n\n"
        f"- **Matching & Accrual Principle**: All expenses incurred to generate revenue in the 12-month period must be recorded, regardless of payment date.\n"
        f"- **Concealment**: Deliberately hiding {rand_fmt(inv_val)} in supplier invoices understates expenses and liabilities while overstating Net Profit.\n"
        f"- **Ethical Violation**: Blatant violation of King IV **Transparency** and **Accountability**."
    )

    hints = make_hints(
        "What happens to Net Profit if legitimate business expenses are hidden?",
        "Net Profit is artificially overstated because expenses are missing.",
        worked,
    )

    d_spec = build_fraud_triangle_svg(r, business_name=biz, pressure_desc="Pressure to avoid showing a trading loss", opportunity_desc="Lack of three-way matching of purchase orders", rationalization_desc="'We will pay them next month anyway'")
    return finish("23_delaying_expense_recording_overstating_profit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Overvaluing obsolete or damaged inventory."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cost_val = r.choice([80000, 100000, 120000])
    nrv_val = r.choice([15000, 20000, 25000])
    overvaluation = cost_val - nrv_val

    q_text = (
        f"**{biz}** holds obsolete, water-damaged stock originally costing **{rand_fmt(cost_val)}**. "
        f"The net realizable value (market scrap value) is only **{rand_fmt(nrv_val)}**. "
        f"The managing partner insists on valuing this stock at the full cost price of **{rand_fmt(cost_val)}** on the Balance Sheet. "
        f"Which GAAP accounting valuation rule and ethical principle are violated?"
    )

    options = [
        f"The rule of valuing inventory at Lower of Cost or Net Realizable Value (NRV); overstating stock by {rand_fmt(overvaluation)} conceals inventory losses and inflates Gross Profit.",
        "The Historical Cost rule requires assets to always be reported at cost regardless of physical destruction.",
        "The Prudence principle dictates that inventory should be valued at double its market selling price.",
        "The Going Concern assumption requires all damaged goods to be marked as cash in bank.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"The rule of valuing inventory at Lower of Cost or Net Realizable Value (NRV); overstating stock by {rand_fmt(overvaluation)} conceals inventory losses and inflates Gross Profit.")

    worked = (
        f"**Lower of Cost or Net Realizable Value (NRV) Invariant**\n\n"
        f"- **Rule**: Inventories must be measured at the **lower of cost and net realizable value**.\n"
        f"- **Write-Down Required**: ${rand_fmt(cost_val)} - {rand_fmt(nrv_val)} = \\mathbf{{{rand_fmt(overvaluation)}}}$\n"
        f"- **Ethical Consequence**: Failing to write down damaged inventory artificially inflates Closing Stock, lowers Cost of Sales, and inflates Gross Profit and Net Assets."
    )

    hints = make_hints(
        "Must damaged stock be written down to its realistic selling price?",
        f"Yes, under the Lower of Cost or NRV rule, stock must be written down by {rand_fmt(overvaluation)}.",
        worked,
    )

    d_spec = build_fraud_triangle_svg(r, business_name=biz, pressure_desc="Targeting high asset valuation for loan", opportunity_desc="Unsupervised year-end stock count", rationalization_desc="'We might still find someone to buy it'")
    return finish("24_overvaluing_obsolete_inventory_nrv_rule", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Under-declaring cash sales in CRJ: tax evasion vs tax avoidance."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    skimmed_cash = r.choice([50000, 80000, 120000])

    q_text = (
        f"Partner **{p1}** pockets **{rand_fmt(skimmed_cash)}** in cash from retail customer sales, omitting the register slips from the Cash Receipts Journal to avoid paying 15% VAT and partnership income tax. "
        f"What is the correct legal and ethical classification of this conduct?"
    )

    options = [
        "Tax Evasion (an illegal, fraudulent criminal offense punishable by statutory penalties and imprisonment).",
        "Tax Avoidance (a lawful, legitimate restructuring of business affairs within the letter of tax legislation).",
        "Permissible petty cash reconciliation.",
        "Exempt supply administration under the VAT Act.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Tax Evasion (an illegal, fraudulent criminal offense punishable by statutory penalties and imprisonment).")

    worked = (
        f"**Tax Evasion vs Tax Avoidance**\n\n"
        f"- **Tax Evasion (Illegal & Unethical)**: Deliberately misrepresenting, concealing, or failing to declare income (such as skimming cash sales) to pay less tax. It is a serious criminal offense under the Tax Administration Act.\n"
        f"- **Tax Avoidance (Legal)**: Organizing financial affairs using legitimate legal exemptions, rebates, and deductions provided in the legislation to minimize tax liability."
    )

    hints = make_hints(
        "Is hiding cash sales from tax authorities tax evasion or tax avoidance?",
        "Hiding sales is illegal Tax Evasion, which carries severe criminal penalties.",
        worked,
    )

    d_spec = build_fraud_triangle_svg(r, business_name=biz, pressure_desc="Greed and avoiding tax liabilities", opportunity_desc="Cash sales conducted without tills or receipts", rationalization_desc="'SARS wastes our taxes anyway'")
    return finish("25_underdeclaring_cash_sales_tax_evasion", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_definition_of_business_ethics_and_moral_values": arch_01,
    "02_legal_compliance_vs_ethical_responsibility": arch_02,
    "03_purpose_development_implementation_code_of_ethics": arch_03,
    "04_king_iv_four_core_governance_values": arch_04,
    "05_batho_pele_principles_customer_relations": arch_05,
    "06_stakeholder_theory_balancing_competing_interests": arch_06,
    "07_ethical_treatment_of_employees_fair_wages": arch_07,
    "08_ethical_pricing_policies_collusive_tendering": arch_08,
    "09_environmental_responsibility_triple_bottom_line": arch_09,
    "10_corporate_social_responsibility_community_development": arch_10,
    "11_saica_fundamental_principle_integrity": arch_11,
    "12_saica_fundamental_principle_objectivity": arch_12,
    "13_saica_principle_professional_competence_and_due_care": arch_13,
    "14_saica_principle_confidentiality_and_legal_exceptions": arch_14,
    "15_saica_principle_professional_behaviour": arch_15,
    "16_threat_to_independence_self_interest": arch_16,
    "17_threat_to_independence_self_review": arch_17,
    "18_threat_to_independence_advocacy": arch_18,
    "19_threat_to_independence_familiarity": arch_19,
    "20_threat_to_independence_intimidation": arch_20,
    "21_window_dressing_financial_manipulation": arch_21,
    "22_premature_revenue_recognition_fraud": arch_22,
    "23_delaying_expense_recording_overstating_profit": arch_23,
    "24_overvaluing_obsolete_inventory_nrv_rule": arch_24,
    "25_underdeclaring_cash_sales_tax_evasion": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

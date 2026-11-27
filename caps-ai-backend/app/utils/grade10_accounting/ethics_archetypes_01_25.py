"""Grade 10 Accounting: Ethics.
Archetypes 01 to 25.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 2/01. Ethics.md
(Via Afrika Grade 10 Accounting, Term 2 Topic 1, Pages 1-358).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.grade10_accounting.ethics_common import (
    build_ethical_dilemma_resolution_svg,
    build_ethics_framework_svg,
    build_ethics_scenario_context,
    build_triple_bottom_line_svg,
    build_whistleblowing_escalation_svg,
    format_rand,
)


def archetype_01_code_of_ethics_definition_and_scope(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} has grown from a small family operation into an active commercial enterprise employing 15 staff members. "
        f"The owner decides to document workplace standards in a formal policy manual.\n\n"
        f"Which statement correctly defines a **Code of Ethics** in South African business accounting?"
    )
    correct = (
        "A Code of Ethics is a written statement of the norms, values, and beliefs of a business that describes "
        "acceptable workplace behaviour and provides guidance on distinguishing right from wrong in operational situations."
    )
    distractors = [
        "A Code of Ethics is a confidential bank agreement specifying loan interest rates and mortgage collateral requirements.",
        "A Code of Ethics is a technical tax schedule submitted to SARS to calculate seasonal VAT refunds.",
        "A Code of Ethics is a list of disciplinary fines imposed exclusively on junior manual workers."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "01_code_of_ethics_definition_and_scope",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Component", "Core Content", "Operational Role"],
            "rows": [
                ["Norms & Beliefs", "Shared moral convictions and principles", "Sets the organizational moral compass"],
                ["Workplace Conduct", "Rules of acceptable vs unacceptable behaviour", "Clarifies behavioral expectations for all staff"],
                ["Decision Guidance", "Standards for resolving operational dilemmas", "Empowers employees to act with integrity"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines code of ethics as statement of norms, beliefs, and acceptable behaviour", "marks": 1},
            {"criterion": "Explains guidance in distinguishing right from wrong across the enterprise", "marks": 1}
        ],
        "hints": [
            "What document sets the moral boundaries for how employees and managers should act?",
            "It outlines acceptable workplace behavior and clarifies right from wrong.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["code_of_ethics_contract_confusion", "ethics_subordinate_only_myth"]
    }


def archetype_02_code_of_ethics_purpose_and_stakeholder_trust(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"During an annual strategic meeting at {biz}, an employee asks why a small enterprise needs to invest "
        f"time and resources in drafting and maintaining a formal Code of Ethics.\n\n"
        f"What is the primary commercial and organizational purpose of establishing a **Code of Ethics**?"
    )
    correct = (
        "It establishes common moral standards, protects stakeholders (employees, suppliers, and customers), "
        "fosters commercial trust, reduces financial misconduct, and enhances public reputation."
    )
    distractors = [
        "It guarantees that the enterprise will never be audited by the South African Revenue Service (SARS).",
        "It eliminates the need to pay wages to employees who make procedural accounting mistakes.",
        "It allows the business to bypass national environmental regulations and municipal zoning laws."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "02_code_of_ethics_purpose_and_stakeholder_trust",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Professionalism"),
        "table": {
            "columns": ["Stakeholder Group", "Ethical Expectation", "Business Benefit of Code"],
            "rows": [
                ["Customers", "Fair pricing, truthful advertising, quality goods", "Customer loyalty, repeat sales"],
                ["Suppliers", "Prompt payment on agreed terms, fair dealings", "Reliable credit terms, quality supply"],
                ["Employees", "Safe workplace, fair remuneration, dignity", "High morale, reduced staff turnover"],
                ["Community / Public", "Environmental respect, honest tax compliance", "Social license to operate, goodwill"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies purpose as setting standards and protecting stakeholder interests", "marks": 1},
            {"criterion": "Explains link between ethical culture, stakeholder trust, and commercial success", "marks": 1}
        ],
        "hints": [
            "Why do customers prefer to buy from a business known for honest dealings?",
            "An ethical code builds trust among customers, suppliers, and staff.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["ethics_tax_immunity_myth", "ethics_impractical_idealism_myth"]
    }


def archetype_03_core_universal_values_honesty_integrity_diversity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"According to the South African curriculum, most business codes of ethics are grounded in three universal "
        f"foundational values: **Honesty**, **Integrity**, and **Diversity**.\n\n"
        f"Which statement correctly explains how these three core values function together at {biz}?"
    )
    correct = (
        "**Honesty** ensures truthfulness in communications; **Integrity** ensures consistency between declared values and actions; "
        "and **Diversity** ensures fair, respectful inclusion of people of diverse backgrounds, cultures, and perspectives."
    )
    distractors = [
        "Honesty means paying low wages; Integrity means hiding cash receipts; Diversity means rotating suppliers weekly.",
        "The three values require all workers to belong to the same political party and speak only one language.",
        "Diversity applies exclusively to trading inventory, while Honesty and Integrity apply only to banks."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "03_core_universal_values_honesty_integrity_diversity",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Universal Core Value", "Definition", "Workplace Manifestation"],
            "rows": [
                ["Honesty", "Truthfulness and sincerity in speech and documentation", "No falsified invoices or deceptive claims"],
                ["Integrity", "Moral wholeness and adherence to ethical standards", "Doing the right thing even when unmonitored"],
                ["Diversity", "Respect for differences in culture, gender, and heritage", "Zero discrimination, equitable teamwork"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines Honesty as truthfulness and Integrity as adherence to moral principles", "marks": 1},
            {"criterion": "Explains Diversity as respectful, non-discriminatory inclusion in the workplace", "marks": 1}
        ],
        "hints": [
            "What does Honesty mean in financial reporting? Telling the truth.",
            "What does Diversity mean in a South African workforce? Respecting all backgrounds.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["diversity_inventory_myth", "integrity_synonym_confusion"]
    }


def archetype_04_joint_employer_employee_responsibility(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]

    question_text = (
        f"{owner} wants to implement a Code of Ethics for {biz}. Some supervisors believe {owner} should simply "
        f"write the rules and hand them to junior workers as non-negotiable instructions.\n\n"
        f"According to curriculum ethical conduct guidelines, why must both **employers and employees** be involved "
        f"in drafting and upholding the Code of Ethics?"
    )
    correct = (
        "Both parties must be involved so that subordinates understand that ethical rules apply equally to all organizational "
        "levels (not just to junior staff), fostering mutual ownership, credibility, and voluntary compliance."
    )
    distractors = [
        "Employees must draft the rules alone so that management carries zero responsibility for workplace accidents.",
        "Employers should not participate because commercial business owners are exempt from moral accountability under South African law.",
        "Joint consultation is required only when the business is facing bankruptcy or criminal indictment."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "04_joint_employer_employee_responsibility",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Professionalism"),
        "table": {
            "columns": ["Role", "Ethical Contribution", "Shared Outcome"],
            "rows": [
                ["Employer / Management", "Sets high moral tone, provides resources, models integrity", "Eliminates hypocrisy & double standards"],
                ["Employees / Staff", "Provides operational insights, raises frontline dilemmas", "Ensures practical, realistic guidelines"],
                ["Joint Participation", "Collective drafting, mutual sign-off, shared commitment", "High credibility & voluntary compliance"]
            ]
        },
        "marking_schema": [
            {"criterion": "Explains rules must apply equally to management and subordinates", "marks": 1},
            {"criterion": "Identifies mutual consultation as key to buy-in, credibility, and compliance", "marks": 1}
        ],
        "hints": [
            "If a boss tells employees not to steal, but the boss takes stock without paying, will workers respect the code?",
            "No, ethical rules must apply to everyone from the owner down.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["top_down_dictation_myth", "management_exemption_fallacy"]
    }


def archetype_05_disciplinary_procedures_and_consequences_for_violations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"A newly appointed administrative clerk at {biz} asks what happens if an employee intentionally breaches "
        f"the business Code of Ethics by falsifying a petty cash slip or accepting an unauthorized supplier gift.\n\n"
        f"What is the official role of **Discipline** and stated consequences within an effective workplace ethical code?"
    )
    correct = (
        "The Code of Ethics must clearly specify corrective and disciplinary procedures (verbal warnings, written warnings, "
        "hearings, and dismissal) so that consequences are predictable, fair, and consistently enforced without favouritism."
    )
    distractors = [
        "Unethical conduct carries no workplace consequences because ethics are purely voluntary personal opinions.",
        "Violators must immediately pay R50 000 in cash directly to the business owner without a hearing.",
        "Disciplinary actions are permitted only if the employee has worked at the business for over ten years."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "05_disciplinary_procedures_and_consequences_for_violations",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethical_dilemma_resolution_svg(seed, 4),
        "table": {
            "columns": ["Severity Level", "Misconduct Example", "Standard Disciplinary Step"],
            "rows": [
                ["Minor Infraction", "Arriving late, minor personal phone calls", "Counselling / Informal verbal warning"],
                ["Moderate Infraction", "Unauthorised absence, non-compliance with petty cash voucher", "Formal written warning on personnel file"],
                ["Gross Misconduct", "Theft, fraud, falsifying invoices, accepting bribes", "Formal disciplinary enquiry / Dismissal & legal reporting"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies clear disciplinary steps: warnings, hearings, and dismissal", "marks": 1},
            {"criterion": "Explains consistent, fair enforcement without bias or favouritism", "marks": 1}
        ],
        "hints": [
            "If a code of ethics has no penalties for breaking it, will people take it seriously?",
            "No, an effective code must clearly outline predictable consequences and disciplinary steps.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["ethics_without_enforcement_myth", "arbitrary_punishment_error"]
    }


def archetype_06_transparency_in_financial_reporting_and_operations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"The head of accounting at {biz} is training new staff on corporate values. The curriculum emphasizes "
        f"that **Transparency** is a cornerstone of ethical commercial practice.\n\n"
        f"Which statement correctly defines **Transparency** and its practical application in financial reporting?"
    )
    correct = (
        "Transparency means conducting business activities and publishing financial reports in a manner that makes "
        "it obvious the enterprise has **nothing to hide**, with full, clear, and truthful disclosure of all material facts."
    )
    distractors = [
        "Transparency means having clear glass windows in the retail showroom so customers can look inside.",
        "Transparency requires a business to share its confidential customer credit card numbers on social media.",
        "Transparency allows owners to disguise personal expenditures as operating costs provided receipts are kept."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "06_transparency_in_financial_reporting_and_operations",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Ethical Dimension", "Definition", "Practical Financial Accounting Example"],
            "rows": [
                ["Transparency", "Conduct demonstrating the business has nothing to hide", "Full disclosure of accounting policies & contingent liabilities"],
                ["Opacity (Unethical)", "Hiding financial details behind vague terminology", "Concealing loans or off-balance-sheet commitments"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines transparency as conducting business so it is clear there is nothing to hide", "marks": 1},
            {"criterion": "Connects transparency to full, truthful disclosure in financial statements", "marks": 1}
        ],
        "hints": [
            "What does it mean to be transparent? Having nothing to hide.",
            "In accounting, it means presenting all transactions clearly and honestly without deception.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["transparency_physical_glass_myth", "transparency_confidentiality_breach_error"]
    }


def archetype_07_accountability_taking_responsibility_and_justifying_actions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    manager = ctx["manager"]
    biz = ctx["business"]

    question_text = (
        f"{manager}, the branch manager at {biz}, made an authorized purchasing decision that resulted in a cash shortfall "
        f"due to unanticipated supplier shipping delays. In the management review, {manager} presents a complete factual explanation.\n\n"
        f"Which statement correctly defines **Accountability** in the context of accounting ethics?"
    )
    correct = (
        "Accountability means taking personal and institutional responsibility for one's actions, decisions, and communications, "
        "and being able to justify them with verifiable evidence to stakeholders."
    )
    distractors = [
        "Accountability means shifting blame to junior clerks whenever a financial decision leads to a loss.",
        "Accountability refers exclusively to counting the cash in the till at 17:00.",
        "Accountability means that managers are legally exempt from explaining their business choices to owners."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "07_accountability_taking_responsibility_and_justifying_actions",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Professionalism"),
        "table": {
            "columns": ["Concept", "Core Definition", "Workplace Demonstration"],
            "rows": [
                ["Accountability", "Accepting responsibility and justifying actions", "Owning financial decisions and submitting transparent audit trails"],
                ["Blame-Shifting (Unethical)", "Denying responsibility and targeting subordinates", "Falsifying records to conceal errors or misjudgments"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines accountability as taking responsibility for actions and decisions", "marks": 1},
            {"criterion": "Highlights requirement to justify decisions with evidence to stakeholders", "marks": 1}
        ],
        "hints": [
            "What does it mean to be accountable? You answer for what you do.",
            "It means taking responsibility and being ready to explain and justify your actions.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["accountability_cash_counting_myth", "blame_shifting_tendency"]
    }


def archetype_08_fairness_and_objective_unbiased_treatment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} has three commercial customers applying for a 30-day credit facility. The credit manager is related "
        f"to one of the applicants, but applies identical credit vetting criteria, financial checks, and credit limits to all three.\n\n"
        f"Which ethical principle is demonstrated by this conduct, and what does it demand?"
    )
    correct = (
        "**Fairness**. Fairness demands being reasonable, equitable, and just, evaluating every situation objectively "
        "without personal bias, favouritism, or preconceived prejudice."
    )
    distractors = [
        "Nepotism, which encourages granting special commercial favours to close family members.",
        "Materiality, which decrees that family loans should never be written down on paper.",
        "Historical cost, which requires charging family members the 1990 prices of inventory."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "08_fairness_and_objective_unbiased_treatment",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Objectivity"),
        "table": {
            "columns": ["Ethical Requirement", "Professional Meaning", "Workplace Example"],
            "rows": [
                ["Fairness", "Reasonable, equitable, just treatment without bias", "Uniform credit vetting applied to all applicants"],
                ["Favouritism (Unethical)", "Granting special privileges based on personal ties", "Waiving credit checks for personal acquaintances"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies the principle of Fairness", "marks": 1},
            {"criterion": "Explains objective judgment without bias, favouritism, or preconceived ideas", "marks": 1}
        ],
        "hints": [
            "What principle means treating everyone equally and without prejudice?",
            "It is Fairness—judging objectively without favouring friends or family.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["fairness_nepotism_confusion", "favouritism_normalization"]
    }


def archetype_09_professional_conduct_workplace_etiquette_and_respect(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    employee = ctx["employee"]
    biz = ctx["business"]

    question_text = (
        f"{employee} represents {biz} when meeting external auditors, tax authorities, and trade creditors. "
        f"The company policy manual stresses the requirement for **Professional Conduct**.\n\n"
        f"What does **Professional Conduct** entail for all personnel connected to a commercial business?"
    )
    correct = (
        "It entails conducting oneself courteously, politely, and respectfully in all business interactions, complying "
        "with relevant laws, and avoiding any behaviour that could bring discredit or negative reputational harm to the enterprise."
    )
    distractors = [
        "It entails wearing expensive designer corporate attire regardless of whether assigned accounting and audit tasks are completed.",
        "It means arguing aggressively with SARS tax auditors to prevent any statutory assessment of corporate income tax liability.",
        "It permits company employees to use abrasive or disrespectful language toward clients provided daily sales targets are achieved."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "09_professional_conduct_workplace_etiquette_and_respect",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Professionalism"),
        "table": {
            "columns": ["Behavioural Dimension", "Standard Expected", "Negative Consequence of Failure"],
            "rows": [
                ["Courtesy & Etiquette", "Polite, considerate, respectful engagement", "Alienated clients, damaged customer relationships"],
                ["Reputational Care", "Reflecting positively on the business at all times", "Loss of commercial goodwill, brand impairment"],
                ["Compliance", "Respecting statutory laws and professional norms", "Regulatory sanctions, legal litigation"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines professional conduct as courteous, respectful behavior in all interactions", "marks": 1},
            {"criterion": "Highlights compliance with laws and avoiding actions discrediting the business", "marks": 1}
        ],
        "hints": [
            "How should a business representative speak to customers, suppliers, and officials?",
            "With politeness, respect, and consideration, protecting the firm's reputation.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["professionalism_dress_code_only_myth", "rudeness_justified_by_results_error"]
    }


def archetype_10_technical_and_professional_standards_compliance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"The bookkeeper at {biz} is tasked with preparing year-end depreciation calculations, VAT returns, and financial statements. "
        f"The Code of Ethics mandates strict compliance with **Technical and Professional Standards**.\n\n"
        f"What does adherence to **Technical Standards** require from an accounting employee?"
    )
    correct = (
        "It requires having the requisite professional skills and executing all accounting duties in conformity with "
        "recognized accounting standards (GAAP/IFRS), regulatory authorities, and applicable South African commercial legislation."
    )
    distractors = [
        "It requires memorizing computer programming code in Python and C++ before entering any cash transactions.",
        "It requires inventing creative bookkeeping rules whenever standard methods result in a lower profit figure.",
        "It means following instructions from social media financial influencers rather than national legislation."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "10_technical_and_professional_standards_compliance",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Competence"),
        "table": {
            "columns": ["Regulatory Source", "Applicable Standards", "Accounting Obligation"],
            "rows": [
                ["Accounting Frameworks", "GAAP / IFRS for SMEs", "Standardised financial statement presentation"],
                ["Statutory Legislation", "Companies Act, Tax Administration Act, VAT Act", "Accurate legal compliance and filing"],
                ["Professional Bodies", "SAICA / SAIPA / IRBA standards", "Diligence, competence, ethical execution"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines technical standards as conforming to GAAP, legislation, and authorities", "marks": 1},
            {"criterion": "Highlights executing tasks diligently with required competence and integrity", "marks": 1}
        ],
        "hints": [
            "What rules govern how financial records must be prepared in South Africa?",
            "GAAP, statutory laws (VAT Act, Companies Act), and professional standards.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["technical_standards_it_coding_confusion", "creative_accounting_fallacy"]
    }


def archetype_11_integrity_principle_honesty_and_sincerity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    manager = ctx["manager"]
    biz = ctx["business"]

    question_text = (
        f"{manager} is offered an opportunity to record an inflated asset valuation that would disguise a trading loss "
        f"at {biz}. {manager} refuses, stating that professional accountants must uphold the principle of **Integrity**.\n\n"
        f"How does the SAICA / IESBA Code define the fundamental ethical principle of **Integrity**?"
    )
    correct = (
        "Integrity requires a professional to be straightforward, honest, sincere, and morally upright in all professional "
        "and business relationships, ensuring financial reports reflect economic reality without deceit."
    )
    distractors = [
        "Integrity means doing whatever the owner orders, even if it involves forging receipts.",
        "Integrity means calculating profits using complex algorithms to confuse commercial tax auditors.",
        "Integrity applies only when earning over R1 000 000 per year."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "11_integrity_principle_honesty_and_sincerity",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Integrity"),
        "table": {
            "columns": ["Ethical Principle", "IESBA / SAICA Definition", "Workplace Demonstration"],
            "rows": [
                ["Integrity", "Straightforwardness and honesty in all professional dealings", "Refusing to falsify records or sign misleading financial data"],
                ["Compromised Integrity", "Associating with false, misleading, or reckless statements", "Inflating asset figures to deceive lenders or tax authorities"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines integrity as straightforward, honest, and sincere conduct", "marks": 1},
            {"criterion": "Explains refusal to associate with misleading or fraudulent financial statements", "marks": 1}
        ],
        "hints": [
            "What does Integrity mean at its core? Honesty and moral uprightness.",
            "It means refusing to lie, deceive, or distort financial data.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["integrity_blind_obedience_myth", "integrity_negotiable_fallacy"]
    }


def archetype_12_objectivity_principle_resisting_undue_influence_and_bias(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    owner = ctx["owner"]
    employee = ctx["employee"]
    biz = ctx["business"]

    question_text = (
        f"{owner} pressures bookkeeper {employee} to ignore doubtful debts owed by a close family friend so that "
        f"net profit appears higher. {employee} refuses, citing the principle of **Objectivity**.\n\n"
        f"What does the fundamental ethical principle of **Objectivity** require an accountant to do?"
    )
    correct = (
        "Objectivity requires an accountant not to compromise professional judgment because of personal bias, "
        "conflict of interest, or the undue influence and pressure of others, making decisions based strictly on verifiable facts."
    )
    distractors = [
        "Objectivity requires an accountant to agree with whatever the business owner demands unconditionally.",
        "Objectivity means always deciding in favour of whichever party pays the largest cash tip.",
        "Objectivity requires eliminating all computers and calculating ledgers using wooden counting beads."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "12_objectivity_principle_resisting_undue_influence_and_bias",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Objectivity"),
        "table": {
            "columns": ["Threat to Objectivity", "Nature of Threat", "Safeguard Required"],
            "rows": [
                ["Undue Influence / Pressure", "Superior demands falsification to inflate profit", "Refuse pressure, document facts, escalate to audit committee"],
                ["Personal Bias", "Treating friends or family differently from others", "Apply objective, standardized credit vetting & bad debt criteria"],
                ["Conflict of Interest", "Personal financial gain tied to decision outcome", "Full disclosure and recusal from the evaluation process"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines objectivity as not compromising judgment due to bias, conflict, or pressure", "marks": 1},
            {"criterion": "Emphasizes making decisions based strictly on objective, verifiable facts", "marks": 1}
        ],
        "hints": [
            "What does it mean to be objective? You don't let emotions, relationships, or pressure distort the facts.",
            "You judge solely on verifiable data without favouritism.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["objectivity_blind_compliance_myth", "objectivity_hardware_confusion"]
    }


def archetype_13_professional_competence_and_due_care_diligent_service(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    employee = ctx["employee"]
    biz = ctx["business"]

    question_text = (
        f"{employee} is asked to handle specialized corporate taxation and complex foreign exchange reconciliations for {biz}, "
        f"topics in which {employee} has had zero training or qualification.\n\n"
        f"Under the ethical principle of **Professional Competence and Due Care**, what is {employee}'s ethical obligation?"
    )
    correct = (
        "Maintain professional knowledge and skill at the required level, act diligently in accordance with technical standards, "
        "and refrain from undertaking professional work they are not qualified to perform without expert guidance and training."
    )
    distractors = [
        "Guess the tax figures and submit them anyway because speed is more important than accuracy in accounting.",
        "Charge double the normal hourly fee to compensate for lack of knowledge.",
        "Refuse to work on any accounting task that involves numbers over R1 000."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "13_professional_competence_and_due_care_diligent_service",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Competence"),
        "table": {
            "columns": ["Component", "Meaning", "Professional Application"],
            "rows": [
                ["Attainment of Competence", "Acquiring required education and training", "Formal qualifications (SAICA, SAIPA, AAT)"],
                ["Maintenance of Competence", "Continuing professional development (CPD)", "Keeping up to date with new tax laws & IFRS changes"],
                ["Due Care", "Acting diligently, thoroughly, and timely", "Double-checking calculations and maintaining audit trails"]
            ]
        },
        "marking_schema": [
            {"criterion": "Explains duty to maintain ongoing knowledge and act diligently", "marks": 1},
            {"criterion": "Identifies obligation not to undertake unqualified work without expert guidance", "marks": 1}
        ],
        "hints": [
            "Should an accountant guess when they don't know the tax laws?",
            "No, they have an ethical duty of competence and due care: obtain advice or training.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["competence_guessing_acceptable_myth", "due_care_neglect_error"]
    }


def archetype_14_confidentiality_rule_client_privacy_and_prohibited_leaks(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    employee = ctx["employee"]
    biz = ctx["business"]

    question_text = (
        f"{employee}, a bookkeeper at {biz}, learns that the enterprise is negotiating a major supply contract. "
        f"At a weekend social gathering, a representative from a competing business asks {employee} for details about the contract bid.\n\n"
        f"Under the ethical principle of **Confidentiality**, how must {employee} respond?"
    )
    correct = (
        f"{employee} must strictly refuse to disclose any non-public commercial information, as confidentiality prohibits "
        "sharing proprietary or sensitive business data with unauthorized third parties without specific legal or business authorization."
    )
    distractors = [
        f"{employee} may sell the bidding details if the competitor pays in cash.",
        f"{employee} should disclose the information provided they ask the competitor not to tell anyone else.",
        f"{employee} is obligated to share the information because all business information is public knowledge in South Africa."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "14_confidentiality_rule_client_privacy_and_prohibited_leaks",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Confidentiality"),
        "table": {
            "columns": ["Information Type", "Ethical Status", "Risk of Unauthorized Disclosure"],
            "rows": [
                ["Commercial Tenders & Bids", "Strictly Confidential", "Rival undercuts pricing, contract lost"],
                ["Customer Credit Data", "Strictly Confidential (POPIA)", "Identity theft, legal penalties, privacy breach"],
                ["Published Annual Statements", "Public Information", "Lawfully available for stakeholder review"]
            ]
        },
        "marking_schema": [
            {"criterion": "States obligation to protect confidential, non-public commercial information", "marks": 1},
            {"criterion": "Explains prohibition against unauthorized disclosure to third parties or rivals", "marks": 1}
        ],
        "hints": [
            "Can an employee leak secret pricing or contract details to a rival firm?",
            "No, that violates the core principle of Confidentiality.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["confidentiality_social_exception_myth", "selling_data_normalization"]
    }


def archetype_15_boundaries_of_confidentiality_subpoenas_vs_whistleblowing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"While confidentiality is a core ethical pillar, an accountant discovers that confidentiality is not absolute. "
        f"In South African law, there are specific circumstances where disclosing confidential business information is legally permitted or mandatory.\n\n"
        f"Which situation represents a legitimate, lawful exception to the rule of **Confidentiality**?"
    )
    correct = (
        "When disclosure is compelled by a court of law (subpoena), required by statutory authorities (SARS under the Tax Administration Act), "
        "or protected under the Protected Disclosures Act to report criminal fraud."
    )
    distractors = [
        "When an employee wants to entertain friends by telling amusing stories about customer account balances.",
        "When a competitor offers to pay the employee's personal holiday expenses.",
        "Whenever an employee has a personal disagreement with their supervisor."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "15_boundaries_of_confidentiality_subpoenas_vs_whistleblowing",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_whistleblowing_escalation_svg(seed, 3),
        "table": {
            "columns": ["Circumstance", "Legal / Ethical Status", "Governing Statutory Framework"],
            "rows": [
                ["Court Subpoena", "Mandatory Legal Disclosure", "Criminal Procedure Act / High Court Rules"],
                ["Tax Audit Information Request", "Statutory Duty to Disclose", "Tax Administration Act 28 of 2011"],
                ["Reporting Serious Criminal Fraud", "Protected Whistleblowing Disclosure", "Protected Disclosures Act 26 of 2000"],
                ["Casual Gossip to Rivals", "Unlawful Breach of Confidentiality", "Disciplinary action, dismissal, civil damages"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies lawful disclosure compelled by court subpoenas or statutory bodies", "marks": 1},
            {"criterion": "Distinguishes legal duty/whistleblowing from unauthorized voluntary leaks", "marks": 1}
        ],
        "hints": [
            "Can an accountant refuse a subpoena from a judge by claiming confidentiality?",
            "No, a court order or statutory law (like SARS tax laws) overrides ordinary confidentiality.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["absolute_confidentiality_myth", "whistleblowing_illegal_leak_confusion"]
    }


def archetype_16_professional_behaviour_and_reputation_preservation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"The Code of Professional Conduct of SAICA and SAIPA requires all accountants to uphold **Professional Behaviour**.\n\n"
        f"What is the core expectation of the **Professional Behaviour** principle in daily commercial and accounting practice?"
    )
    correct = (
        "Complying with all relevant commercial and tax laws, avoiding any conduct that could discredit the accounting profession, "
        "and conducting advertising and public statements honestly without making exaggerated claims or disparaging rivals."
    )
    distractors = [
        "Ensuring that the business owner never pays any personal income tax or provisional corporate tax assessments to SARS.",
        "Refusing to communicate with or issue credit notes to any customer who questions a monthly billing discrepancy.",
        "Signing false unqualified external audit certificates in exchange for confidential corporate or political donations."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "16_professional_behaviour_and_reputation_preservation",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Professionalism"),
        "table": {
            "columns": ["Conduct Dimension", "Positive Standard", "Unacceptable Misconduct"],
            "rows": [
                ["Statutory Compliance", "Full compliance with Companies Act & tax legislation", "Participating in fraudulent evasion schemes"],
                ["Marketing & Promotion", "Truthful, dignified service descriptions", "Disparaging competitors or claiming unverified expertise"],
                ["Reputational Stewardship", "Conduct bringing honor to the profession", "Engaging in corrupt practices or public misconduct"]
            ]
        },
        "marking_schema": [
            {"criterion": "States compliance with relevant laws and avoiding actions discrediting the profession", "marks": 1},
            {"criterion": "Emphasizes honest, dignified public statements without exaggerated claims", "marks": 1}
        ],
        "hints": [
            "What does professional behavior mean for an accountant's reputation?",
            "It means obeying the law and never doing anything that brings shame or discredit to the profession.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["professionalism_marketing_exemption_myth", "reputation_irrelevant_fallacy"]
    }


def archetype_17_conflict_of_interest_undisclosed_supplier_affiliations(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    manager = ctx["manager"]
    supplier = ctx["supplier"]
    biz = ctx["business"]

    question_text = (
        f"{manager}, the procurement officer at {biz}, awards a multi-million Rand supply contract to {supplier}. "
        f"{manager} fails to disclose to the owner that {manager}'s spouse owns a 50% equity stake in {supplier}.\n\n"
        f"What serious ethical violation has occurred, and what should {manager} have done?"
    )
    correct = (
        f"This is an undisclosed **Conflict of Interest**. {manager} should have formally disclosed the personal interest "
        "to the owner and completely recused themselves from the tender evaluation and awarding process."
    )
    distractors = [
        f"This is lawful commercial synergy; {manager} should demand an extra commission from the business.",
        "There is no ethical violation because family businesses are encouraged to award contracts to relatives.",
        "This is an Error of Omission in the General Ledger that is corrected by debiting Creditors Control."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "17_conflict_of_interest_undisclosed_supplier_affiliations",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethical_dilemma_resolution_svg(seed, 2),
        "table": {
            "columns": ["Ethical Issue", "Self-Interest Threat", "Required Ethical Protocol"],
            "rows": [
                ["Undisclosed Supplier Affiliation", "Personal financial benefit overrides business interest", "Mandatory written declaration of interest to board/owner"],
                ["Procurement Decision", "Risk of awarding contract at inflated price or poor quality", "Immediate recusal from tender committee and decision"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies situation as an undisclosed Conflict of Interest", "marks": 1},
            {"criterion": "States requirement for full prior disclosure and recusal from the procurement decision", "marks": 1}
        ],
        "hints": [
            "Can a manager award contracts to their spouse's company without telling the boss?",
            "No, that is a severe Conflict of Interest.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["conflict_of_interest_denial", "nepotism_as_synergy_myth"]
    }


def archetype_18_gifts_hospitality_and_bribery_risk_thresholds(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    employee = ctx["employee"]
    supplier = ctx["supplier"]
    biz = ctx["business"]
    gift_val = rng.choice([25000, 35000, 50000])

    question_text = (
        f"{supplier} sends an all-expenses-paid luxury weekend holiday voucher worth {format_rand(gift_val)} directly "
        f"to {employee}, the purchasing clerk of {biz}, one week before annual vendor contracts are renewed.\n\n"
        f"Why must {employee} decline this gift according to professional ethical codes?"
    )
    correct = (
        f"The gift represents an improper inducement and potential bribe that creates a severe self-interest and familiarity "
        f"threat, compromising {employee}'s professional objectivity and independence in vendor selection."
    )
    distractors = [
        f"The gift is acceptable as long as {employee} shares the holiday photos on social media.",
        "The gift must be accepted because refusing a supplier gift is a criminal offence in South Africa.",
        f"The gift is permitted provided {employee} records the voucher in the Cash Receipts Journal as Fee Income."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "18_gifts_hospitality_and_bribery_risk_thresholds",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Objectivity"),
        "table": {
            "columns": ["Item Received", "Estimated Value", "Ethical Assessment", "Required Response"],
            "rows": [
                ["Promotional Calendar / Pen", "< R100", "Token promotional item with no influence", "Acceptable under standard gift policy"],
                [f"Luxury Holiday Voucher", format_rand(gift_val), "Significant inducement / Bribery threat", "Politely decline and log in company Gift Register"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies luxury gift as an improper inducement/bribe compromising objectivity", "marks": 1},
            {"criterion": "States duty to decline the gift and report it in the gift register", "marks": 1}
        ],
        "hints": [
            "Why would a supplier give an employee an expensive holiday right before contracts are renewed?",
            "To influence the purchasing decision in their favour (bribery/inducement).",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["gift_hospitality_bribery_confusion", "gift_register_ignorance"]
    }


def archetype_19_ethical_dilemma_identification_competing_loyalties(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    owner = ctx["owner"]
    employee = ctx["employee"]
    biz = ctx["business"]

    question_text = (
        f"{employee} is instructed by {owner} to omit unbanked cash sales from the accounting records to reduce tax liability. "
        f"{employee} is torn between personal loyalty to the employer (fearing job loss) and the legal duty to report truth.\n\n"
        f"What is this situation called, and which duty must take priority?"
    )
    correct = (
        "An **Ethical Dilemma** involving competing loyalties. The duty to uphold the law, integrity, and truth "
        "must take precedence over personal loyalty or obedience to an employer's unlawful instructions."
    )
    distractors = [
        "A routine business negotiation; loyalty to the employer overrides national tax laws.",
        "An Error of Principle; the employee should simply adjust the depreciation rate to balance it.",
        "A civil labour dispute; the employee must immediately burn the cash register rolls."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "19_ethical_dilemma_identification_competing_loyalties",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethical_dilemma_resolution_svg(seed, 2),
        "table": {
            "columns": ["Competing Demand", "Underlying Motivation", "Ethical Priority"],
            "rows": [
                ["Loyalty to Employer", "Desire to protect job security and obey instructions", "Subordinate: Cannot justify illegal acts"],
                ["Duty to Truth & Law", "Adherence to Integrity, Tax Acts, and moral codes", "Primary: Must always take precedence"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies situation as an Ethical Dilemma with competing loyalties", "marks": 1},
            {"criterion": "Affirms that legal duty and integrity take priority over employer pressure", "marks": 1}
        ],
        "hints": [
            "When doing the right thing puts your job at risk, what do we call that moral conflict? An Ethical Dilemma.",
            "Can loyalty to a boss ever excuse committing tax fraud? No.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["loyalty_over_law_myth", "dilemma_invisibility_error"]
    }


def archetype_20_ethical_dilemma_resolution_framework_four_stages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"Professional accounting bodies recommend a structured decision-making model to resolve complex workplace ethical dilemmas.\n\n"
        f"What is the correct logical progression of stages in the **Ethical Dilemma Resolution Framework**?"
    )
    correct = (
        "1. Identify the relevant facts → 2. Identify the ethical principles involved → "
        "3. Evaluate possible alternative courses of action → 4. Implement the lawful, ethical decision and document reasons."
    )
    distractors = [
        "1. Implement whatever action makes the most cash → 2. Destroy evidence → 3. Blame others → 4. Resign.",
        "1. Ask competitors what to do → 2. Post the dilemma on social media → 3. Flip a coin → 4. Ignore consequences.",
        "1. Wait 12 months → 2. File a police report without facts → 3. Erase all ledgers → 4. Consult an astrologer."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "20_ethical_dilemma_resolution_framework_four_stages",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethical_dilemma_resolution_svg(seed, 1),
        "table": {
            "columns": ["Stage", "Phase Name", "Core Activity"],
            "rows": [
                ["Step 1", "Establish Facts", "Gather objective dates, documents, witnesses, and financial figures"],
                ["Step 2", "Identify Principles", "Assess impact on Integrity, Objectivity, Law, and Stakeholders"],
                ["Step 3", "Evaluate Alternatives", "Weigh outcomes, consult ethics guidelines and trusted senior mentors"],
                ["Step 4", "Take Action", "Execute the ethical course of action and record justification"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies 4 stages: Facts -> Principles -> Evaluate alternatives -> Implement action", "marks": 2}
        ],
        "hints": [
            "Before taking action, what must you establish first? The objective facts.",
            "Then identify which ethical principles are at stake, evaluate options, and take action.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["impulsive_action_error", "dilemma_stages_inversion"]
    }


def archetype_21_triple_bottom_line_three_ps_sustainable_management(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"In modern commercial practice, responsible management extends beyond short-term financial gains to embrace "
        f"the **Triple Bottom Line**, commonly referred to as the **3 P's**.\n\n"
        f"What do the **3 P's** stand for, and what is their combined objective for {biz}?"
    )
    correct = (
        "**People, Planet, and Profit**. Their objective is to ensure the business operates sustainably by treating "
        "human stakeholders ethically (People), protecting the environment (Planet), and earning ethical, sustainable returns (Profit)."
    )
    distractors = [
        "**Price, Promotion, and Product**. Their objective is to maximize aggressive advertising campaigns.",
        "**Petty cash, Purchases, and Payments**. Their objective is to eliminate electronic bank transfers.",
        "**Partnerships, Proprietors, and Pty Ltds**. Their objective is to merge all South African businesses."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "21_triple_bottom_line_three_ps_sustainable_management",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_triple_bottom_line_svg(seed, "People"),
        "table": {
            "columns": ["P Pillar", "Focus Area", "Core Ethical Commitment"],
            "rows": [
                ["People (Social)", "Employees, customers, community", "Fair wages, workplace safety, dignity, community development"],
                ["Planet (Environmental)", "Natural ecology, resources", "Zero illegal dumping, waste recycling, carbon reduction"],
                ["Profit (Economic)", "Financial performance", "Transparent, honest profit without fraud or exploitation"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies the 3 P's as People, Planet, and Profit", "marks": 1},
            {"criterion": "Explains sustainable management balancing social, environmental, and financial goals", "marks": 1}
        ],
        "hints": [
            "What are the 3 P's in sustainable management? People, Planet, Profit.",
            "Do they combine social welfare, environmental care, and financial health? Yes.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["marketing_4ps_confusion", "single_bottom_line_obsession"]
    }


def archetype_22_people_stakeholder_fair_wages_and_workplace_safety(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    owner = ctx["owner"]
    biz = ctx["business"]

    question_text = (
        f"{owner} reviews the **People** pillar of the 3 P's at {biz}. The business employs warehouse workers who "
        f"handle heavy inventory.\n\n"
        f"Which managerial practices demonstrate genuine commitment to the **People** dimension of responsible management?"
    )
    correct = (
        "Providing protective safety gear (PPE), complying with occupational health and safety laws, paying fair living wages "
        "on time, ensuring reasonable working hours, and respecting the human dignity of all staff."
    )
    distractors = [
        "Demanding 18-hour daily shifts without overtime pay to maximize net profit.",
        "Withholding staff wages whenever customer invoices are overdue.",
        "Requiring workers to buy their own emergency medical supplies after workplace injuries."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "22_people_stakeholder_fair_wages_and_workplace_safety",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_triple_bottom_line_svg(seed, "People"),
        "table": {
            "columns": ["Operational Domain", "Responsible Management Practice", "Unethical Exploitation"],
            "rows": [
                ["Remuneration", "Fair living wages, timely payment, legal overtime rates", "Underpaying statutory minimum wage, withholding pay"],
                ["Health & Safety", "Adequate safety gear, well-ventilated workplace, first aid", "Ignoring hazard warnings, forcing unsafe labor"],
                ["Human Dignity", "Fair dispute hearings, non-harassment, mutual respect", "Verbal abuse, arbitrary dismissal without cause"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies fair wages, reasonable hours, and occupational safety (PPE)", "marks": 1},
            {"criterion": "Highlights respecting human dignity and compliance with labor legislation", "marks": 1}
        ],
        "hints": [
            "How does an ethical manager treat the 'People' who work for them?",
            "With fair wages, safe working conditions, and respect for their dignity.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["people_pillar_lip_service_myth", "sweatshop_profit_justification"]
    }


def archetype_23_planet_environmental_stewardship_and_resource_care(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} generates plastic packaging waste and chemical wastewater during its daily operations. A supervisor "
        f"suggests secretly dumping untreated waste into a nearby storm drain at night to save commercial disposal costs.\n\n"
        f"How should management respond based on the **Planet** pillar of ethical accounting and responsible management?"
    )
    correct = (
        "Management must strictly reject illegal dumping; the **Planet** pillar requires businesses to care for natural resources, "
        "minimize waste, prevent toxic pollution, recycle materials, and comply with environmental legislation."
    )
    distractors = [
        "Management should approve dumping as long as no municipal inspectors are physically present.",
        "Management should dump the waste and record the saved fee as Fee Income in the Cash Receipts Journal.",
        "Management has zero responsibility for the environment because sole proprietors are immune from ecology laws."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "23_planet_environmental_stewardship_and_resource_care",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_triple_bottom_line_svg(seed, "Planet"),
        "table": {
            "columns": ["Environmental Action", "Ethical Assessment", "Legal Framework in RSA"],
            "rows": [
                ["Recycling & Certified Waste Disposal", "Complies with Planet pillar of 3 P's", "National Environmental Management Act (NEMA)"],
                ["Midnight Illegal Waste Dumping", "Severe criminal violation and ecological harm", "Hefty criminal fines, director liability, cleanup orders"]
            ]
        },
        "marking_schema": [
            {"criterion": "Rejects illegal dumping and affirms obligation to care for the environment", "marks": 1},
            {"criterion": "Connects Planet pillar to waste minimization, recycling, and statutory compliance", "marks": 1}
        ],
        "hints": [
            "Can a business dump toxic waste in a river to save money?",
            "No, that violates environmental laws and the Planet pillar.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["externalities_ignored_myth", "cost_cutting_over_ecology_error"]
    }


def archetype_24_profit_ethical_sustainable_return_without_exploitation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"During a local civil emergency, essential supplies become scarce in the community where {biz} operates. "
        f"The sales manager recommends multiplying the selling price of bottled water and baby food by 500% to maximize profit.\n\n"
        f"How does the concept of **Ethical Profit** in responsible management evaluate this pricing proposal?"
    )
    correct = (
        "Price gouging during an emergency is unethical exploitation; the **Profit** pillar demands earning honest, "
        "sustainable profits through fair value exchange, customer satisfaction, and legitimate competition—not extortion."
    )
    distractors = [
        "Price gouging is the ultimate goal of commercial accounting and should be celebrated.",
        "The proposal is ethical as long as the owner donates R100 to a local soccer team.",
        "Profit has no connection to ethics; any action that generates cash is automatically ethical."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "24_profit_ethical_sustainable_return_without_exploitation",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_triple_bottom_line_svg(seed, "Profit"),
        "table": {
            "columns": ["Profit Practice", "Ethical Character", "Long-Term Commercial Impact"],
            "rows": [
                ["Fair Competitive Pricing", "Ethical Profit", "Customer trust, sustainable growth, strong brand equity"],
                ["Emergency Price Gouging", "Unethical Exploitation", "Public boycott, Consumer Protection Act penalties, reputational ruin"]
            ]
        },
        "marking_schema": [
            {"criterion": "Condemns emergency price gouging as unethical exploitation", "marks": 1},
            {"criterion": "Defines ethical profit as sustainable returns earned through fair value and honest trade", "marks": 1}
        ],
        "hints": [
            "Is charging R500 for a R10 bottle of water during a flood ethical? No, that is price gouging.",
            "Ethical profit means making money honestly without exploiting human suffering.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["price_gouging_justified_myth", "profit_at_all_costs_fallacy"]
    }


def archetype_25_king_iv_corporate_governance_ethical_culture(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_ethics_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"In South African corporate and commercial practice, the **King IV Report on Corporate Governance** sets the "
        f"national benchmark for ethical business leadership.\n\n"
        f"According to King IV, what are the four primary governance outcomes that ethical management must achieve?"
    )
    correct = (
        "**Ethical culture, good performance, effective control, and legitimacy** (trust and credibility with stakeholders)."
    )
    distractors = [
        "Maximum tax evasion, monopoly power, elimination of labour unions, and secret offshore bank accounts.",
        "Unlimited dividend payouts, zero bookkeeping records, minimum staff wages, and continuous litigation.",
        "Daily cash counts, mandatory uniform colors, quarterly price increases, and elimination of credit customers."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "25_king_iv_corporate_governance_ethical_culture",
        "term": 2,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ethics_framework_svg(seed, "Professionalism"),
        "table": {
            "columns": ["King IV Governance Outcome", "Core Definition", "Practical Application in Business"],
            "rows": [
                ["1. Ethical Culture", "Tone at the top, shared integrity, accountability", "Living Code of Ethics, ethical leadership"],
                ["2. Good Performance", "Sustainable value creation over time", "Achieving the 3 P's (People, Planet, Profit)"],
                ["3. Effective Control", "Robust internal controls and risk management", "Internal audits, segregation of duties"],
                ["4. Legitimacy", "Building stakeholder trust and societal approval", "Transparent financial reporting, legal compliance"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies the four King IV outcomes: Ethical culture, good performance, effective control, legitimacy", "marks": 2}
        ],
        "hints": [
            "What four outcomes does the King IV code demand from leaders?",
            "Ethical culture, good performance, effective control, and legitimacy.",
            "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."
        ],
        "misconception_tags": ["king_iv_monopoly_myth", "governance_outcomes_confusion"]
    }

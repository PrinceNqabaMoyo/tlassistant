"""Grade 12 Business Studies - Term 1 - Topic 7: Ethics and professionalism.
Archetypes 26 to 50: Unprofessional Workplace Practices, King IV Operations, Comparative Analyses, and Master Audit.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- Dynamic seed variance in diagram specs
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Dict

from .ethics_and_professionalism_common import (
    ETHICS_SCENARIOS,
    build_king_iv_governance_quadrant_svg,
    build_ethics_vs_professionalism_venn_svg,
    build_unethical_practices_remediation_matrix_svg,
    make_6pillar_question,
)


def generate_archetype_26(seed: int) -> Dict[str, Any]:
    """26_unprofessional_practice_sexual_harassment_meaning"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"A production manager at {scen['name']} repeatedly makes sexually suggestive comments to a newly recruited technician "
        f"and intimates that passing the probation period depends on accepting a personal dinner invitation. "
        f"How is this conduct defined in South African labour and professional standards?"
    )
    options = [
        "Sexual harassment; specifically 'quid pro quo' harassment involving unwelcome sexual attention tied to employment benefits",
        "A standard, acceptable method for senior managers to assess subordinate social adaptability",
        "An innovative informal team building exercise sanctioned under the Basic Conditions of Employment Act",
        "An ethical business marketing initiative designed to improve factory production output",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=4)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-26-{seed % 1000:03d}",
        "caption": "Unprofessional Practice: Sexual Harassment & Quid Pro Quo Coercion",
    }

    return make_6pillar_question(
        subskill_id="26_unprofessional_practice_sexual_harassment_meaning",
        title="Unprofessional Practices: The Meaning of Sexual Harassment",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Sexual harassment involves unwanted, unwelcome conduct of a sexual nature that causes discomfort, humiliation, "
            "and interferes with work. When conditioned on job benefits (probation, promotion), it is illegal 'quid pro quo' harassment."
        ),
        hints=[
            "What is unwelcome attention of a sexual nature exchanged for job security or promotion called?",
            "Think of 'quid pro quo' (something for something) sexual harassment.",
            "Unwelcome sexual advances tied to employment advantages constitutes sexual harassment.",
        ],
        marking_schema=[
            {"point": "Identify conduct as sexual harassment (quid pro quo)", "marks": 1},
            {"point": "Explain violation of personal dignity and hostile working environment creation", "marks": 1},
        ],
        misconception_tags=["harassment_dismissal_as_harmless_flirting", "power_abuse_normalization"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_27(seed: int) -> Dict[str, Any]:
    """27_unprofessional_practice_sexual_harassment_challenges"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"How does tolerated sexual harassment pose severe operational, human, and legal CHALLENGES to an enterprise "
        f"like {scen['name']}?"
    )
    options = [
        "Causes severe psychological trauma, increases sick absenteeism, leads to the resignation of skilled staff, and exposes the firm to CCMA lawsuits",
        "Increases workforce productivity and eliminates all operational overheads",
        "Secures tax rebates from the South African Revenue Service",
        "Protects the enterprise from external competitor market penetration",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=4)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-27-{seed % 1000:03d}",
        "caption": "Challenges of Workplace Harassment: Staff Attrition & Legal Liability",
    }

    return make_6pillar_question(
        subskill_id="27_unprofessional_practice_sexual_harassment_challenges",
        title="Challenges Posed by Sexual Harassment to Workplace Operations",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Sexual harassment causes emotional trauma, lowered staff morale, elevated absenteeism, high employee turnover (losing skilled staff), "
            "and exposes the business to substantial legal liabilities, compensation awards, and brand damage."
        ),
        hints=[
            "What happens to employee wellbeing and corporate liability when harassment goes unchecked?",
            "Look for trauma, absenteeism, high turnover, and CCMA/court lawsuits.",
            "Psychological trauma, absenteeism, staff turnover, and CCMA liabilities challenge the business.",
        ],
        marking_schema=[
            {"point": "Highlight emotional trauma, absenteeism, and loss of skilled personnel", "marks": 1},
            {"point": "Cite legal liability and compensation claims under the Employment Equity Act and CCMA", "marks": 1},
        ],
        misconception_tags=["harassment_as_private_matter", "underestimating_workplace_trauma"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_28(seed: int) -> Dict[str, Any]:
    """28_unprofessional_practice_sexual_harassment_remedies"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"What decisive organizational policy should {scen['name']} enforce to DEAL WITH SEXUAL HARASSMENT "
        f"and create a safe, dignified working environment?"
    )
    options = [
        "Implement a clear anti-harassment policy, provide safe reporting channels, conduct fair internal disciplinary hearings, and report criminal acts to SAPS",
        "Advise victims to endure harassment silently to maintain team harmony and protect senior managers",
        "Retrench employees who file formal harassment grievances to eliminate controversy",
        "Prohibit female employees from entering managerial office corridors without male chaperones",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=4)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-28-{seed % 1000:03d}",
        "caption": "Remediation Strategy: Anti-Harassment Governance & SAPS Escalation",
    }

    return make_6pillar_question(
        subskill_id="28_unprofessional_practice_sexual_harassment_remedies",
        title="Dealing with Sexual Harassment: Disciplinary Protocols & Legal Escalation",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Dealing with harassment requires a formal policy, educating staff, providing confidential grievance mechanisms, "
            "conducting objective disciplinary investigations, supporting victims, and reporting serious criminal offenses to the SAPS."
        ),
        hints=[
            "How does an ethical organization eradicate workplace harassment?",
            "Look for anti-harassment policies, fair investigations, victim protection, and police referral.",
            "Enforcing clear policies, disciplinary hearings, and reporting criminal acts to SAPS resolves harassment.",
        ],
        marking_schema=[
            {"point": "Recommend adopting formal anti-harassment policy and grievance procedures", "marks": 1},
            {"point": "Ensure thorough investigation and referral of criminal acts to SAPS", "marks": 1},
        ],
        misconception_tags=["victim_blaming_in_management", "sweeping_harassment_under_the_rug"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_29(seed: int) -> Dict[str, Any]:
    """29_unprofessional_practice_unauthorized_funds_meaning"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"A branch manager at {scen['name']} uses the company credit card to purchase luxury family holiday tickets "
        f"and registers company fuel cards to personal private vehicles. How is this conduct classified?"
    )
    options = [
        "Unauthorised use of workplace funds and business resources, constituting unprofessional conduct and financial fraud",
        "Lawful utilization of executive fringe benefits under standard South African tax allowances",
        "An intensive product development growth strategy",
        "An authorized backward vertical integration initiative",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=5)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-29-{seed % 1000:03d}",
        "caption": "Unprofessional Practice: Unauthorised Misuse of Funds & Assets",
    }

    return make_6pillar_question(
        subskill_id="29_unprofessional_practice_unauthorized_funds_meaning",
        title="Unprofessional Practices: Unauthorised Use of Workplace Funds & Resources",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Unauthorised use of workplace funds and resources occurs when employees use company finances, assets, equipment, "
            "or vehicles for personal gain without approval, amounting to breach of trust and financial fraud."
        ),
        hints=[
            "What is it called when an employee spends company funds on private personal items without authorization?",
            "Using company money or assets for private use without permission is unauthorised use of funds/resources.",
            "Using company credit cards or assets for personal expenses is unauthorised use of funds.",
        ],
        marking_schema=[
            {"point": "Classify conduct as unauthorised use of workplace funds and resources", "marks": 1},
            {"point": "Explain breach of fiduciary trust and fraudulent misappropriation of company assets", "marks": 1},
        ],
        misconception_tags=["perk_entitlement_delusion", "petty_theft_normalization"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_30(seed: int) -> Dict[str, Any]:
    """30_unprofessional_practice_unauthorized_funds_challenges"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"What commercial and financial CHALLENGES does {scen['name']} face when employees engage in unauthorized "
        f"use of business funds, vehicles, and equipment?"
    )
    options = [
        "Fraud increases operational overheads, reduces profit margins, impairs competitive pricing, and alarms external investors",
        "It increases the enterprise's credit rating with commercial banking institutions",
        "It eliminates all need for conducting internal or external financial audits",
        "It automatically qualifies the company for national export development grants",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=5)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-30-{seed % 1000:03d}",
        "caption": "Challenges of Asset Misuse: Inflated Overheads & Investor Distrust",
    }

    return make_6pillar_question(
        subskill_id="30_unprofessional_practice_unauthorized_funds_challenges",
        title="Challenges Posed by Unauthorised Use of Business Resources",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Unauthorized use of funds and assets inflates operational costs, drains cash flow, forces price increases, "
            "reduces competitiveness, and destroys investor confidence due to perceived weak internal controls."
        ),
        hints=[
            "How does internal theft and asset misuse impact the bottom line?",
            "Consider higher overheads, eroded profits, and loss of investor trust.",
            "Inflated overheads, reduced profits, and investor distrust result from resource misuse.",
        ],
        marking_schema=[
            {"point": "Explain how fraud and asset misuse inflate operational overheads", "marks": 1},
            {"point": "Highlight damage to corporate competitiveness and loss of investor confidence", "marks": 1},
        ],
        misconception_tags=["victimless_corporate_waste_myth", "underestimating_cumulative_fraud"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_31(seed: int) -> Dict[str, Any]:
    """31_unprofessional_practice_unauthorized_funds_remedies"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"How should {scen['name']} DEAL WITH UNAUTHORISED USE OF WORKPLACE FUNDS and protect company assets "
        f"from fraudulent exploitation?"
    )
    options = [
        "Conduct regular surprise audits, limit signing authorities, implement fraud prevention policies, and establish anonymous whistleblowing hotlines",
        "Grant all junior staff unrestricted access to the corporate treasury vault",
        "Abolish financial ledgers and rely solely on informal personal trust between managers",
        "Encourage staff to take whatever company assets they need to avoid formal salary reviews",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=5)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-31-{seed % 1000:03d}",
        "caption": "Remediation Strategy: Internal Audits & Financial Control Protocols",
    }

    return make_6pillar_question(
        subskill_id="31_unprofessional_practice_unauthorized_funds_remedies",
        title="Dealing with Unauthorised Use of Funds: Internal Controls & Audit Oversight",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses deal with unauthorized use of funds by conducting regular audits, identifying vulnerability areas, "
            "limiting financial signing powers, implementing fraud prevention policies, and establishing anonymous reporting channels."
        ),
        hints=[
            "How does an enterprise safeguard its bank accounts and physical assets?",
            "Look for internal audits, segregation of duties, limited signing authority, and whistleblowing systems.",
            "Surprise audits, limiting signing authority, and fraud reporting systems prevent asset misuse.",
        ],
        marking_schema=[
            {"point": "Recommend regular internal and external audits to identify fraud risk areas", "marks": 1},
            {"point": "Enforce strict financial signing limits and confidential reporting hotlines", "marks": 1},
        ],
        misconception_tags=["lax_financial_controls_habit", "trust_substituting_for_controls"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_32(seed: int) -> Dict[str, Any]:
    """32_unprofessional_practice_abuse_of_work_time_meaning"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Several administrative officers at {scen['name']} spend three hours daily browsing social media, making personal "
        f"phone calls, and running private side businesses during paid working hours. What unprofessional practice does this describe?"
    )
    options = [
        "Abuse of work time (engaging in non-work personal activities during paid contractual working hours)",
        "Unfair advertising under the Advertising Standards Authority",
        "Concentric diversification into multi-channel digital communications",
        "A lawful exercise of trade union collective bargaining rights",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=5)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-32-{seed % 1000:03d}",
        "caption": "Unprofessional Practice: Abuse of Work Time & Slacking",
    }

    return make_6pillar_question(
        subskill_id="32_unprofessional_practice_abuse_of_work_time_meaning",
        title="Unprofessional Practices: The Meaning of Abuse of Work Time",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Abuse of work time involves utilizing paid company working hours for personal, non-work-related activities—such as "
            "extended lunch breaks, personal phone calls, surfing the internet, or running private side businesses."
        ),
        hints=[
            "What is it called when employees do personal tasks on company time?",
            "Using working hours for non-work activities is abuse of work time.",
            "Browsing social media and running personal errands during work hours is abuse of work time.",
        ],
        marking_schema=[
            {"point": "Identify practice as abuse of work time", "marks": 1},
            {"point": "Explain conduct as engaging in personal, non-work activities during contractual hours", "marks": 1},
        ],
        misconception_tags=["cyberloafing_normalization", "time_theft_trivialization"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_33(seed: int) -> Dict[str, Any]:
    """33_unprofessional_practice_abuse_of_work_time_challenges"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Why does widespread abuse of work time pose a grave threat to the profitability and client service "
        f"of {scen['name']}?"
    )
    options = [
        "Decreases operational productivity, causes missed client delivery deadlines, damages corporate reputation, and reduces overall business profits",
        "Guarantees that the company will receive prompt payment from all municipal clients",
        "Eliminates all operational machinery maintenance costs",
        "Automatically improves employee morale and eliminates all workplace conflicts",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=5)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-33-{seed % 1000:03d}",
        "caption": "Challenges of Work Time Abuse: Productivity Collapse & Lost Profit",
    }

    return make_6pillar_question(
        subskill_id="33_unprofessional_practice_abuse_of_work_time_challenges",
        title="Challenges Posed by Abuse of Work Time to Enterprises",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Abuse of work time erodes productivity, delays production schedules, causes missed customer deadlines, "
            "destroys service delivery standards, and directly shrinks enterprise profitability ('time is money')."
        ),
        hints=[
            "How does lost employee working time impact customer orders and company profits?",
            "Consider missed deadlines, lower output, unhappy customers, and lost profit.",
            "Lower productivity, missed deadlines, and shrinking profits challenge the firm.",
        ],
        marking_schema=[
            {"point": "Explain loss of operational productivity and missed customer deadlines", "marks": 1},
            {"point": "Link time abuse directly to lost enterprise revenue and profitability", "marks": 1},
        ],
        misconception_tags=["slacking_as_harmless_downtime", "productivity_loss_denial"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_34(seed: int) -> Dict[str, Any]:
    """34_unprofessional_practice_abuse_of_work_time_remedies"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"What constructive managerial interventions should {scen['name']} introduce to DEAL WITH ABUSE OF WORK TIME "
        f"without creating an oppressive workplace climate?"
    )
    options = [
        "Include clear time-use rules in a signed code of conduct, monitor task completion milestones, and structure flexible hours for personal matters",
        "Install hidden audio bugs in employee restrooms and dismiss anyone who takes more than 2 minutes",
        "Lock employees inside the office building and confiscate all personal eyewear and watches",
        "Abolish all official lunch breaks and require workers to eat while operating moving industrial conveyors",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=5)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-34-{seed % 1000:03d}",
        "caption": "Remediation Strategy: Time Governance & Output Monitoring",
    }

    return make_6pillar_question(
        subskill_id="34_unprofessional_practice_abuse_of_work_time_remedies",
        title="Dealing with Abuse of Work Time: Output Monitoring & Flexible Scheduling",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Businesses deal with time abuse constructively by having a signed code of conduct, monitoring task completion milestones, "
            "fostering team responsibility, and structuring flexible working hours so employees can handle personal affairs."
        ),
        hints=[
            "How can management curb time-wasting constructively and fairly?",
            "Think of clear conduct codes, output-based monitoring, and flexible hours.",
            "Signed conduct codes, output tracking, and flexible hours curb work time abuse.",
        ],
        marking_schema=[
            {"point": "Recommend clear time-use rules embedded in signed code of conduct", "marks": 1},
            {"point": "Suggest output-based task monitoring and flexible working arrangements", "marks": 1},
        ],
        misconception_tags=["micromanagement_overreach", "punitive_surveillance_excess"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_35(seed: int) -> Dict[str, Any]:
    """35_king_code_application_agm_shareholder_rights"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"In applying King IV corporate governance during the planning of the Annual General Meeting (AGM) at {scen['name']}, "
        f"what is the board's legal and ethical responsibility toward shareholders?"
    )
    options = [
        "Issue timely meeting notices, disclose comprehensive voting rights, and present audited financial statements transparently",
        "Hold the AGM covertly at an undisclosed location to prevent minority shareholders from voting",
        "Withhold audited financial statements until shareholders approve executive bonus packages blindfolded",
        "Disqualify shareholders from voting unless they pledge perpetual loyalty to incumbent directors",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="transparency")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-35-{seed % 1000:03d}",
        "caption": "King IV Governance: Transparent AGMs & Shareholder Voting Rights",
    }

    return make_6pillar_question(
        subskill_id="35_king_code_application_agm_shareholder_rights",
        title="King IV Application: Annual General Meetings & Shareholder Rights",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Under King IV and corporate governance standards, boards must provide proper notice of AGMs, clearly explain "
            "shareholder voting rights, and present accurate, audited annual financial statements for transparent scrutiny."
        ),
        hints=[
            "What rights do shareholders possess regarding the Annual General Meeting (AGM)?",
            "Consider timely notice, clear voting instructions, and audited financial statements.",
            "Timely AGM notice, transparent voting rights, and audited financials uphold shareholder governance.",
        ],
        marking_schema=[
            {"point": "State board obligation to provide timely notice and explain voting rights", "marks": 1},
            {"point": "Ensure transparent presentation of audited financial statements at the AGM", "marks": 1},
        ],
        misconception_tags=["board_autocracy_over_shareholders", "shareholder_marginalization"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_36(seed: int) -> Dict[str, Any]:
    """36_king_code_application_integrated_reporting"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"What does King IV INTEGRATED REPORTING mandate regarding how {scen['name']} communicates "
        f"its operational and environmental performance to the public?"
    )
    options = [
        "Reporting transparently on both the positive achievements and negative social and environmental impacts of the business",
        "Publishing only glossy promotional photographs while omitting all carbon emission and pollution data",
        "Fabricating fictitious community projects to conceal toxic chemical spills",
        "Releasing financial reports in ancient foreign languages to prevent local community comprehension",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="responsibility")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-36-{seed % 1000:03d}",
        "caption": "King IV Integrated Reporting: Balancing Positive & Negative Impacts",
    }

    return make_6pillar_question(
        subskill_id="36_king_code_application_integrated_reporting",
        title="King IV Application: Integrated Reporting & Stakeholder Balance",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Integrated reporting under King IV requires companies to present a balanced view: disclosing both positive value created "
            "and negative environmental, social, or governance impacts, demonstrating genuine sustainability."
        ),
        hints=[
            "Can an integrated report contain only good news while hiding environmental pollution?",
            "King IV requires reporting on both positive and negative impacts honestly.",
            "Reporting both positive achievements and negative impacts fulfills integrated reporting.",
        ],
        marking_schema=[
            {"point": "State King IV mandate to disclose both positive and negative business impacts", "marks": 1},
            {"point": "Explain balanced communication on environmental, social, and financial performance", "marks": 1},
        ],
        misconception_tags=["one_sided_public_relations_reporting", "concealment_of_negative_impacts"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_37(seed: int) -> Dict[str, Any]:
    """37_code_of_conduct_formulation_implementation"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"To institutionalize ethical values at {scen['name']}, Managing Director {scen['managing_director']} formulates "
        f"a formal CODE OF CONDUCT. What is the fundamental purpose and implementation protocol for this document?"
    )
    options = [
        "Articulating expected standards of behaviour, training all employees on its contents, and requiring signed commitment from staff",
        "Drafting a secret document that is never shared with employees or trade union representatives",
        "Creating a document designed exclusively to shield senior executives from legal liability",
        "Replacing the South African Labour Relations Act with arbitrary corporate penalties",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_ethics_vs_professionalism_venn_svg(seed, highlight_zone="intersection")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-37-{seed % 1000:03d}",
        "caption": "Code of Conduct: Formal Standards & Staff Commitment",
    }

    return make_6pillar_question(
        subskill_id="37_code_of_conduct_formulation_implementation",
        title="Formulating & Implementing an Enterprise Code of Conduct",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "A code of conduct establishes explicit standards of acceptable behaviour in the enterprise. It must be communicated "
            "through regular staff training and signed by all employees so they are fully cognizant of ethical expectations."
        ),
        hints=[
            "What is a code of conduct and how is it made effective across the workforce?",
            "Look for setting clear standards, training employees, and securing signed employee commitment.",
            "Articulating behavioral standards, training staff, and requiring signatures implements the code.",
        ],
        marking_schema=[
            {"point": "Define code of conduct as document establishing acceptable behavioural standards", "marks": 1},
            {"point": "Explain implementation via staff training, communication, and signed acknowledgment", "marks": 1},
        ],
        misconception_tags=["passive_paper_policy_fallacy", "uncommunicated_rules_error"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_38(seed: int) -> Dict[str, Any]:
    """38_conflict_of_interest_disclosure_protocols"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"A procurement officer at {scen['name']} awards a major R5 million supply tender to a private company "
        f"wholly owned by their spouse without disclosing the relationship. How does this breach ethical business standards?"
    )
    options = [
        "It constitutes an undisclosed conflict of interest, corrupt bias, and a violation of tender procurement integrity",
        "It represents an exemplary demonstration of entrepreneurial initiative and family solidarity",
        "It is recognized as a lawful BBBEE enterprise and supplier development partnership",
        "It exemplifies horizontal integration across related commercial supply chains",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="transparency")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-38-{seed % 1000:03d}",
        "caption": "Conflict of Interest: Procurement Integrity & Nepotism Breaches",
    }

    return make_6pillar_question(
        subskill_id="38_conflict_of_interest_disclosure_protocols",
        title="Conflict of Interest: Procurement Transparency & Fiduciary Integrity",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "A conflict of interest arises when personal interests clash with fiduciary business duties. Awarding tenders to family "
            "without declaration is corrupt, biased, and breaches King IV transparency and procurement integrity."
        ),
        hints=[
            "Can an employee award tenders to their own family without disclosing the relationship?",
            "This is an undeclared conflict of interest and corrupt procurement practice.",
            "Undisclosed conflicts of interest breach tender integrity and fiduciary duty.",
        ],
        marking_schema=[
            {"point": "Identify practice as an undisclosed conflict of interest and breach of procurement integrity", "marks": 1},
            {"point": "Enforce mandatory declaration of private business interests and recusal from decisions", "marks": 1},
        ],
        misconception_tags=["nepotism_as_family_loyalty", "conflict_of_interest_denial"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_39(seed: int) -> Dict[str, Any]:
    """39_whistleblowing_protection_and_hotlines"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Under South African corporate governance and the Protected Disclosures Act, why should {scen['name']} "
        f"establish an independent, anonymous WHISTLEBLOWING HOTLINE?"
    )
    options = [
        "To enable employees to report fraud, corruption, and safety violations safely without fear of occupational victimization",
        "To broadcast workers' private conversations over the company public address system",
        "To encourage employees to spy on each other's religious and political opinions",
        "To replace the South African Police Service in investigating criminal bank robberies",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="accountability")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-39-{seed % 1000:03d}",
        "caption": "Governance Safeguards: Anonymous Whistleblower Protection Hotlines",
    }

    return make_6pillar_question(
        subskill_id="39_whistleblowing_protection_and_hotlines",
        title="Whistleblower Protection: Establishing Anonymous Reporting Channels",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Whistleblowing channels (independent hotlines) allow workers to report corruption, theft, and safety breaches "
            "confidentially. Under the Protected Disclosures Act, whistleblowers must be protected from retaliation or dismissal."
        ),
        hints=[
            "Why do workers often stay silent about corruption they see at work?",
            "Fear of victimisation or losing their job.",
            "Anonymous hotlines protect workers from victimisation when reporting corruption.",
        ],
        marking_schema=[
            {"point": "Explain purpose of anonymous whistleblowing hotlines in uncovering fraud", "marks": 1},
            {"point": "Cite legal protection against occupational victimization under the Protected Disclosures Act", "marks": 1},
        ],
        misconception_tags=["whistleblower_stigmatization", "victimization_of_reporters"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_40(seed: int) -> Dict[str, Any]:
    """40_supply_chain_ethics_and_fair_procurement"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Which procurement protocol at {scen['name']} exemplifies ethical supply chain governance "
        f"and eliminates tender bribery?"
    )
    options = [
        "Competitive multi-vendor bidding, independent tender adjudication committees, strict anti-kickback policies, and transparent scoring",
        "Awarding tenders exclusively to suppliers who offer secret offshore cash kickbacks to directors",
        "Demanding that prospective suppliers pay non-refundable cash bribes to secure an interview",
        "Cancelling supplier contracts arbitrarily whenever a personal friend establishes a rival business",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="fairness")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-40-{seed % 1000:03d}",
        "caption": "Ethical Procurement: Multi-Vendor Bidding & Anti-Bribery Controls",
    }

    return make_6pillar_question(
        subskill_id="40_supply_chain_ethics_and_fair_procurement",
        title="Supply Chain Ethics: Fair Procurement & Anti-Bribery Controls",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Ethical supply chain governance mandates competitive bidding, independent tender committees, published scoring criteria, "
            "and strict anti-bribery policies to prevent kickbacks, favoritism, and corruption."
        ),
        hints=[
            "How does an ethical enterprise conduct tender procurement?",
            "Look for multi-vendor bidding, independent committees, and zero kickbacks.",
            "Competitive bidding, independent adjudication, and anti-kickback rules ensure ethical procurement.",
        ],
        marking_schema=[
            {"point": "Identify competitive multi-vendor bidding and independent adjudication as ethical procurement", "marks": 1},
            {"point": "Enforce strict zero-tolerance policies against kickbacks, bribery, and tender favoritism", "marks": 1},
        ],
        misconception_tags=["kickbacks_as_standard_commission", "tender_cronyism_acceptance"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_41(seed: int) -> Dict[str, Any]:
    """41_fair_labour_practices_and_bcea_compliance"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"How does adhering to the Basic Conditions of Employment Act (BCEA) regarding fair wages, overtime remuneration, "
        f"and regulated working hours demonstrate ethical business practice at {scen['name']}?"
    )
    options = [
        "It protects worker dignity, prevents economic exploitation, upholds human rights, and fosters sustainable labour productivity",
        "It represents an unnecessary expense that wise executive directors must circumvent using cash labor",
        "It guarantees that workers will voluntarily waive their statutory annual leave entitlements",
        "It permits the enterprise to ignore occupational health and safety requirements",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="fairness")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-41-{seed % 1000:03d}",
        "caption": "Fair Labour Standards: BCEA Wage Compliance & Worker Dignity",
    }

    return make_6pillar_question(
        subskill_id="41_fair_labour_practices_and_bcea_compliance",
        title="Fair Labour Standards: BCEA Compliance as an Ethical Imperative",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Adhering to the BCEA is both a legal duty and an ethical imperative. Paying fair living wages, compensating overtime "
            "properly, and limiting excessive hours protects worker dignity, health, and prevents human exploitation."
        ),
        hints=[
            "Why is paying fair wages and complying with BCEA working hours considered ethical?",
            "It respects human dignity and prevents the exploitation of workers.",
            "BCEA compliance protects worker dignity, prevents exploitation, and upholds ethical standards.",
        ],
        marking_schema=[
            {"point": "Explain BCEA compliance as an ethical responsibility to protect worker dignity", "marks": 1},
            {"point": "Highlight prevention of economic exploitation through fair wages and overtime pay", "marks": 1},
        ],
        misconception_tags=["labour_exploitation_as_cost_leadership", "minimum_conditions_optionality"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_42(seed: int) -> Dict[str, Any]:
    """42_corporate_governance_internal_audit_committees"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"What is the strategic governance function of an independent AUDIT COMMITTEE on the board of directors "
        f"of {scen['name']} under the King IV Code?"
    )
    options = [
        "Providing independent oversight of financial reporting, monitoring internal risk controls, and ensuring external auditor independence",
        "Approving executive lavish personal entertainment expenses without inspecting receipts",
        "Disciplining factory operators who report workplace health and safety defects",
        "Authoring misleading public relations advertisements to boost retail sales",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="accountability")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-42-{seed % 1000:03d}",
        "caption": "Corporate Governance: Role of the Independent Audit Committee",
    }

    return make_6pillar_question(
        subskill_id="42_corporate_governance_internal_audit_committees",
        title="Corporate Governance: Independent Audit Committee Oversight",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "An independent audit committee provides vital oversight: reviewing financial statements, assessing internal controls, "
            "overseeing risk management, and ensuring both internal and external auditors remain objective and independent."
        ),
        hints=[
            "What does a board audit committee do to protect shareholders and stakeholders?",
            "It provides independent oversight of financial integrity, risk, and audit independence.",
            "Independent financial oversight, risk review, and audit integrity define the audit committee's role.",
        ],
        marking_schema=[
            {"point": "Explain role of independent audit committee in overseeing financial reporting", "marks": 1},
            {"point": "Highlight monitoring of internal controls, risk management, and auditor independence", "marks": 1},
        ],
        misconception_tags=["audit_committee_as_management_puppet", "internal_control_redundancy"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_43(seed: int) -> Dict[str, Any]:
    """43_comparative_analysis_tax_avoidance_vs_tax_evasion"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Which statement correctly contrasts TAX AVOIDANCE with TAX EVASION under South African commercial law?"
    )
    options = [
        "Tax avoidance is the lawful planning of financial affairs within statutory tax allowances; tax evasion is the illegal, deliberate non-declaration and falsification of tax liability to SARS",
        "Tax avoidance is a criminal offense punishable by imprisonment; tax evasion is fully encouraged by SARS",
        "Tax avoidance involves bribing revenue inspectors; tax evasion involves claiming legitimate wear-and-tear depreciation",
        "Tax avoidance applies only to natural persons; tax evasion applies only to agricultural cooperatives",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=3)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-43-{seed % 1000:03d}",
        "caption": "Comparative Analysis: Lawful Tax Avoidance vs Criminal Tax Evasion",
    }

    return make_6pillar_question(
        subskill_id="43_comparative_analysis_tax_avoidance_vs_tax_evasion",
        title="Comparative Analysis: Tax Avoidance vs Illegal Tax Evasion",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Tax avoidance uses legitimate statutory provisions, deductions, and exemptions within the law to minimize tax liability. "
            "Tax evasion is the illegal, fraudulent deliberate concealment or under-declaration of income to SARS, which is a crime."
        ),
        hints=[
            "One is legal financial planning; the other is illegal criminal fraud.",
            "Avoidance uses legal loopholes and allowances; evasion breaks the law by lying to SARS.",
            "Avoidance is lawful tax planning; evasion is illegal, deliberate non-declaration.",
        ],
        marking_schema=[
            {"point": "Distinguish tax avoidance as lawful utilization of statutory tax deductions", "marks": 1},
            {"point": "Distinguish tax evasion as illegal, deliberate non-payment and fraudulent under-declaration", "marks": 1},
        ],
        misconception_tags=["tax_avoidance_as_criminal_act", "evasion_avoidance_interchangeability"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_44(seed: int) -> Dict[str, Any]:
    """44_comparative_analysis_ethical_breach_vs_professional_lapse"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"An enterprise engages in price-fixing cartels while an employee arrives 45 minutes late and wearing dirty clothes. "
        f"Which statement correctly classifies these two incidents?"
    )
    options = [
        "Price-fixing is an unethical business practice (moral violation by the firm); employee lateness and poor dress is an unprofessional practice (conduct lapse by the employee)",
        "Price-fixing is an unprofessional employee lapse; employee lateness is an international war crime",
        "Both incidents are lawful growth strategies recognized under King IV corporate governance",
        "Both incidents represent forward vertical integration strategies down the supply chain",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_ethics_vs_professionalism_venn_svg(seed, highlight_zone="intersection")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-44-{seed % 1000:03d}",
        "caption": "Comparative Analysis: Ethical Business Breach vs Professional Employee Lapse",
    }

    return make_6pillar_question(
        subskill_id="44_comparative_analysis_ethical_breach_vs_professional_lapse",
        title="Comparative Analysis: Corporate Ethical Breaches vs Individual Professional Lapses",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Unethical practices (such as price-fixing, unfair advertising, tax evasion) involve the actions and moral decisions of the business. "
            "Unprofessional practices (such as lateness, sloppy appearance, rude language) involve the conduct of individual employees."
        ),
        hints=[
            "Remember who performs each action: business decisions = ethics; employee behaviour = professionalism.",
            "Price-fixing is done by the firm (unethical); lateness is done by an individual (unprofessional).",
            "Price-fixing is an unethical business action; lateness is an unprofessional employee lapse.",
        ],
        marking_schema=[
            {"point": "Classify price-fixing as an unethical business practice by the enterprise", "marks": 1},
            {"point": "Classify lateness and poor dress as unprofessional employee behaviour", "marks": 1},
        ],
        misconception_tags=["blurring_business_and_employee_agency", "severity_misclassification"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_45(seed: int) -> Dict[str, Any]:
    """45_comparative_analysis_unfair_pricing_vs_rural_price_gouging"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"How does DECEPTIVE PRICING IN ADVERTISING differ from RURAL PRICE GOUGING in Business Studies?"
    )
    options = [
        "Deceptive pricing in advertising misrepresents promotional discounts to mislead consumers; rural price gouging exploits captive geographical consumers who lack alternative shopping options",
        "Deceptive pricing applies only in rural areas; rural price gouging applies exclusively in international airports",
        "Deceptive pricing is fully legal under the Consumer Protection Act; rural price gouging is rewarded with tax rebates",
        "Both terms refer to the legal payment of employee overtime under the BCEA",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=2)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-45-{seed % 1000:03d}",
        "caption": "Comparative Analysis: Deceptive Advertising vs Rural Monopoly Gouging",
    }

    return make_6pillar_question(
        subskill_id="45_comparative_analysis_unfair_pricing_vs_rural_price_gouging",
        title="Comparative Analysis: Deceptive Pricing vs Rural Market Price Gouging",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Deceptive advertising pricing misleads buyers through fake discounts or hidden fees. Rural price gouging exploits "
            "geographical isolation and lack of competition to charge exorbitant markups to captive, vulnerable communities."
        ),
        hints=[
            "One is a marketing trick regarding discounts; the other exploits geographic isolation and monopoly power.",
            "Deceptive pricing misrepresents prices; rural gouging inflates prices on captive communities.",
            "Deceptive pricing misrepresents discounts; rural gouging exploits isolated consumers without options.",
        ],
        marking_schema=[
            {"point": "Define deceptive advertising pricing as misrepresenting discounts and terms", "marks": 1},
            {"point": "Define rural price gouging as exploiting geographic isolation and captive consumer lack of options", "marks": 1},
        ],
        misconception_tags=["conflating_promotional_tricks_with_monopoly_gouging", "rural_isolation_denial"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_46(seed: int) -> Dict[str, Any]:
    """46_comparative_analysis_fraudulent_funds_vs_time_abuse"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"In assessing unprofessional employee conduct, what distinguishes UNAUTHORIZED USE OF WORKPLACE FUNDS "
        f"from ABUSE OF WORK TIME?"
    )
    options = [
        "Unauthorized use of funds involves misappropriating physical or financial enterprise assets; abuse of work time involves wasting contractual paid operational hours on non-work personal activities",
        "Unauthorized use of funds is rewarded by shareholders; abuse of work time is punished by the High Court",
        "Unauthorized use of funds applies only to blue-collar workers; abuse of work time applies only to external suppliers",
        "Both practices represent forward vertical integration into retail distribution chains",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=5)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-46-{seed % 1000:03d}",
        "caption": "Comparative Analysis: Asset Misappropriation vs Time Theft",
    }

    return make_6pillar_question(
        subskill_id="46_comparative_analysis_fraudulent_funds_vs_time_abuse",
        title="Comparative Analysis: Asset Misappropriation vs Work Time Theft",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Unauthorized use of funds involves direct misuse or theft of tangible company financial assets or property. "
            "Abuse of work time involves wasting intangible paid labour hours on personal distractions, lowering productive output."
        ),
        hints=[
            "One steals money or physical assets; the other wastes paid company time.",
            "Misusing funds = money/property; time abuse = personal activities during working hours.",
            "Misusing funds misappropriates tangible assets; time abuse wastes paid contractual hours.",
        ],
        marking_schema=[
            {"point": "Differentiate unauthorized funds as misappropriation of financial/physical assets", "marks": 1},
            {"point": "Differentiate abuse of work time as squandering paid working hours on non-work pursuits", "marks": 1},
        ],
        misconception_tags=["time_not_recognized_as_economic_resource", "tangible_intangible_confusion"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Analyzing",
    )


def generate_archetype_47(seed: int) -> Dict[str, Any]:
    """47_fraud_prevention_culture_and_collective_responsibility"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"Why does effective fraud prevention at {scen['name']} require a culture of COLLECTIVE RESPONSIBILITY "
        f"across all levels of employment?"
    )
    options = [
        "Because internal controls rely on every employee actively upholding ethics, reporting irregularities, and safeguarding company resources",
        "Because executive directors should never be held accountable for accounting deficits",
        "Because it allows management to deduct inventory shrinkage costs directly from junior workers' wages",
        "Because it eliminates the need for maintaining accounting ledgers or paying statutory taxes",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed, highlight_pillar="accountability")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-47-{seed % 1000:03d}",
        "caption": "Organizational Culture: Collective Responsibility in Fraud Prevention",
    }

    return make_6pillar_question(
        subskill_id="47_fraud_prevention_culture_and_collective_responsibility",
        title="Fraud Prevention: Fostering Collective Workplace Responsibility",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Fraud prevention succeeds only when it is a collective responsibility: employees at all levels must be educated on fraud, "
            "understand reporting systems, and embrace shared stewardship over enterprise resources."
        ),
        hints=[
            "Can internal controls stop fraud if employees ignore suspicious behavior?",
            "Collective vigilance across all employees creates an effective anti-fraud culture.",
            "Shared ethical stewardship and active reporting make fraud prevention a collective responsibility.",
        ],
        marking_schema=[
            {"point": "State that fraud prevention is a collective responsibility of management and workers", "marks": 1},
            {"point": "Explain how shared vigilance and reporting systems protect organizational assets", "marks": 1},
        ],
        misconception_tags=["fraud_as_security_department_problem_only", "bystander_apathy_in_theft"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Understanding",
    )


def generate_archetype_48(seed: int) -> Dict[str, Any]:
    """48_advertising_standards_authority_asa_complaints"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"A direct industry competitor runs deceptive billboard advertisements claiming that {scen['name']}'s products "
        f"are toxic and uncertified. How should management lawfully and ethically address this unfair advertising?"
    )
    options = [
        "Lodge a formal substantiated complaint with the Advertising Standards Authority (ASA) and demand an immediate retraction order",
        "Publish retaliatory fabricated claims attacking the private personal lives of competitor executives",
        "Send masked operatives to vandalize and destroy the competitor's billboard installations",
        "Bribe retail store managers to secretly poison the competitor's packaged goods on supermarket shelves",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_unethical_practices_remediation_matrix_svg(seed, highlight_row=1)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-48-{seed % 1000:03d}",
        "caption": "Statutory Recourse: Lodging Formal ASA Advertising Complaints",
    }

    return make_6pillar_question(
        subskill_id="48_advertising_standards_authority_asa_complaints",
        title="Regulatory Remedies: Lodging Formal ASA Advertising Complaints",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "When competitors engage in unfair or disparaging advertising, the ethical and legal recourse is reporting the matter "
            "to the Advertising Standards Authority (ASA), which investigates and issues binding withdrawal or correction orders."
        ),
        hints=[
            "What self-regulatory advertising body in South Africa adjudicates unfair advertising disputes?",
            "Report the deceptive advertisement to the Advertising Standards Authority (ASA).",
            "Lodging a formal complaint with the ASA provides lawful, ethical dispute resolution.",
        ],
        marking_schema=[
            {"point": "Recommend reporting unfair advertising to the Advertising Standards Authority (ASA)", "marks": 1},
            {"point": "Uphold lawful regulatory dispute mechanisms rather than vigilante retaliation", "marks": 1},
        ],
        misconception_tags=["retaliatory_unethical_advertising", "ignoring_asa_recourse"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Applying",
    )


def generate_archetype_49(seed: int) -> Dict[str, Any]:
    """49_reputational_crisis_management_ethical_transparency"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"A defective manufacturing batch at {scen['name']} causes minor equipment damage for three industrial clients. "
        f"Which crisis response reflects ethical business practice and restores public trust?"
    )
    options = [
        "Promptly acknowledging the defect, issuing an immediate public recall, reimbursing affected clients, and rectifying the engineering flaw",
        "Denying all knowledge of the product line, blaming clients for user error, and destroying production logbooks",
        "Threatening affected clients with defamation lawsuits if they disclose the defects publicly",
        "Closing the factory permanently and fleeing the jurisdiction under assumed aliases",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_ethics_vs_professionalism_venn_svg(seed, highlight_zone="ethics")
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-49-{seed % 1000:03d}",
        "caption": "Ethical Crisis Management: Truthful Disclosure & Public Recall",
    }

    return make_6pillar_question(
        subskill_id="49_reputational_crisis_management_ethical_transparency",
        title="Ethical Crisis Management: Transparency, Accountability & Redress",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "Ethical crisis management requires telling the truth, taking accountability, conducting product recalls, "
            "reimbursing damaged consumers, and transparently fixing the root causes to rebuild enduring trust."
        ),
        hints=[
            "How does an ethical company handle an accidental product failure?",
            "Look for transparency: acknowledging the error, issuing recalls, and compensating affected clients.",
            "Prompt acknowledgment, product recalls, customer reimbursement, and technical fixes rebuild trust.",
        ],
        marking_schema=[
            {"point": "Recommend truthful communication and proactive product recall during crisis", "marks": 1},
            {"point": "Provide consumer redress, compensation, and transparent engineering rectification", "marks": 1},
        ],
        misconception_tags=["crisis_coverup_instinct", "denial_of_corporate_culpability"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Evaluating",
    )


def generate_archetype_50(seed: int) -> Dict[str, Any]:
    """50_master_ethics_professionalism_corporate_governance_audit"""
    rng = random.Random(seed)
    scen = rng.choice(ETHICS_SCENARIOS)
    
    question_text = (
        f"An independent corporate governance referee conducts a comprehensive audit of {scen['name']} in {scen['location']}. "
        f"Which integrated governance framework reflects full mastery of ethics, professionalism, and King IV corporate governance in Grade 12 Business Studies?"
    )
    options = [
        "Applying King IV principles (transparency, accountability, responsibility, fairness), eliminating unethical practices (unfair ads, rural gouging, tax evasion), and rooting out unprofessional conduct (harassment, asset theft, time abuse) via signed codes and audit controls",
        "Allowing senior line managers to override all statutory labour laws in exchange for meeting quarterly production targets",
        "Relying solely on glossy corporate social media marketing while operating without audited financial statements",
        "Permitting employees to borrow company funds and vehicles for private use as informal performance bonuses",
    ]
    indices = list(range(4))
    rng.shuffle(indices)
    shuffled_options = [options[i] for i in indices]
    new_correct_idx = indices.index(0)

    svg = build_king_iv_governance_quadrant_svg(seed)
    diagram_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "reference_id": f"FIG-ETH-50-{seed % 1000:03d}",
        "caption": "Master Synthesis: King IV Governance, Business Ethics & Professional Standards",
    }

    return make_6pillar_question(
        subskill_id="50_master_ethics_professionalism_corporate_governance_audit",
        title="Master Synthesis: Integrating King IV Governance, Ethics & Professionalism",
        question_text=question_text,
        options=shuffled_options,
        correct_idx=new_correct_idx,
        explanation=(
            "True mastery harmonizes all three pillars: operationalizing King IV principles (transparency, accountability, responsibility, fairness), "
            "proactively eliminating unethical business practices (unfair advertising, rural price gouging, tax evasion), "
            "and rooting out unprofessional employee misconduct (harassment, unauthorized asset use, time abuse) via signed codes and independent controls."
        ),
        hints=[
            "Synthesize all core units: King IV principles, business ethics, and workplace professionalism.",
            "Look for the comprehensive, multi-pillar framework addressing corporate governance, business ethics, and employee standards.",
            "Mastery integrates King IV governance, elimination of unethical practices, and professional workplace standards.",
        ],
        marking_schema=[
            {"point": "Synthesize King IV governance principles (transparency, accountability, responsibility, fairness)", "marks": 1},
            {"point": "Integrate elimination of unethical practices and enforcement of professional workplace standards", "marks": 1},
        ],
        misconception_tags=["siloed_governance_fallacy", "ethics_as_mere_public_relations"],
        diagram_spec=diagram_spec,
        blooms_taxonomy="Creating",
    )


# ---------------------------------------------------------------------------
# Registry Map for 26-50
# ---------------------------------------------------------------------------

BUILDERS_26_50 = {
    "26_unprofessional_practice_sexual_harassment_meaning": generate_archetype_26,
    "27_unprofessional_practice_sexual_harassment_challenges": generate_archetype_27,
    "28_unprofessional_practice_sexual_harassment_remedies": generate_archetype_28,
    "29_unprofessional_practice_unauthorized_funds_meaning": generate_archetype_29,
    "30_unprofessional_practice_unauthorized_funds_challenges": generate_archetype_30,
    "31_unprofessional_practice_unauthorized_funds_remedies": generate_archetype_31,
    "32_unprofessional_practice_abuse_of_work_time_meaning": generate_archetype_32,
    "33_unprofessional_practice_abuse_of_work_time_challenges": generate_archetype_33,
    "34_unprofessional_practice_abuse_of_work_time_remedies": generate_archetype_34,
    "35_king_code_application_agm_shareholder_rights": generate_archetype_35,
    "36_king_code_application_integrated_reporting": generate_archetype_36,
    "37_code_of_conduct_formulation_implementation": generate_archetype_37,
    "38_conflict_of_interest_disclosure_protocols": generate_archetype_38,
    "39_whistleblowing_protection_and_hotlines": generate_archetype_39,
    "40_supply_chain_ethics_and_fair_procurement": generate_archetype_40,
    "41_fair_labour_practices_and_bcea_compliance": generate_archetype_41,
    "42_corporate_governance_internal_audit_committees": generate_archetype_42,
    "43_comparative_analysis_tax_avoidance_vs_tax_evasion": generate_archetype_43,
    "44_comparative_analysis_ethical_breach_vs_professional_lapse": generate_archetype_44,
    "45_comparative_analysis_unfair_pricing_vs_rural_price_gouging": generate_archetype_45,
    "46_comparative_analysis_fraudulent_funds_vs_time_abuse": generate_archetype_46,
    "47_fraud_prevention_culture_and_collective_responsibility": generate_archetype_47,
    "48_advertising_standards_authority_asa_complaints": generate_archetype_48,
    "49_reputational_crisis_management_ethical_transparency": generate_archetype_49,
    "50_master_ethics_professionalism_corporate_governance_audit": generate_archetype_50,
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())

"""Grade 10 Business Studies - Term 2 - Topic 7: Social responsibility.
Archetypes 26 through 50.

Strictly adhering to:
- 6-Pillar Generator Contract
- Subskills 26–50: Health, Gambling, IP/Piracy, Counterfeiting, Labour, Violence/GBV, Crime, Environment, and Comprehensive Audit
- Dynamic seed-varied vector 2D SVGs
- Zero diagram description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict

from app.utils.grade10_business_studies.term_2.social_responsibility_common import (
    build_community_development_matrix_svg,
    build_csr_stakeholder_pyramid_svg,
    build_sustainable_initiatives_flow_svg,
    make_csr_question,
    pick_csr_enterprise,
)


# ---------------------------------------------------------------------------
# Archetypes 26–50
# ---------------------------------------------------------------------------

def build_subskill_26(seed: int) -> Dict[str, Any]:
    """26_hivaids_initiative_arv_treatment_support: Supporting and funding ARV treatment (ART) and nutrition."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "26_hivaids_initiative_arv_treatment_support"

    prompt = (
        f"{ent['name']} partners with local public health clinics to support the rollout of antiretroviral treatment (ART) "
        "and nutritional food supplements for HIV-positive staff. What operational and social benefit does this initiative achieve?"
    )

    options = [
        "It preserves employee immune health, reduces chronic absenteeism, extends productive working life, and sustains household family income.",
        "It transfers company executive management authority to external pharmaceutical manufacturers.",
        "It legally compels all retail competitors in the province to permanently shut down.",
        "It eliminates enterprise corporate income tax liabilities under the Companies Act.",
    ]
    correct_index = 0

    explanation = (
        "Providing access to ART and nutritional assistance keeps HIV-positive employees healthy and productive, "
        "dramatically reducing workplace illness, absenteeism, and premature mortality while supporting community well-being."
    )
    marking_points = [
        "Explains that ART access preserves health and sustains active productive employment (1 mark).",
        "Connects wellness support to reduced absenteeism, lower mortality, and preserved household livelihood (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="HEALTHCARE")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="art_treatment_support_impact",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_27(seed: int) -> Dict[str, Any]:
    """27_hivaids_initiative_community_health_partnerships: Partnering with community health NGOs (e.g. Treatment Action Campaign)."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "27_hivaids_initiative_community_health_partnerships"

    prompt = (
        f"In its surrounding community, {ent['name']} donates funds and logistical support to civil society health initiatives like the Treatment Action Campaign (TAC). "
        "How do corporate partnerships with health advocacy NGOs advance social responsibility?"
    )

    options = [
        "They amplify grassroots healthcare access, expand community-wide prevention campaigns, and extend medical support beyond the factory gates to affected families.",
        "They allow the business to prescribe experimental unapproved medications to the general public.",
        "They legally exempt the enterprise from paying municipal rates and taxes.",
        "They give company supervisors authority to inspect citizen private medical files.",
    ]
    correct_index = 0

    explanation = (
        "Partnering with established health NGOs like TAC leverages grassroots community networks to deliver health education, "
        "advocate for treatment access, and support home-based care for vulnerable families affected by HIV/AIDS."
    )
    marking_points = [
        "Explains corporate funding of specialized health NGOs to scale community reach (1 mark).",
        "Identifies community benefits: widespread education, treatment advocacy, and family home-based care (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="HEALTHCARE")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="ngo_health_partnership_value",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_28(seed: int) -> Dict[str, Any]:
    """28_gambling_initiative_workplace_awareness_prevention: Awareness sessions on problem gambling and debt traps."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "28_gambling_initiative_workplace_awareness_prevention"

    prompt = (
        f"Following incidents where staff lost entire month-end salaries to illegal gambling, {ent['name']} hosts workplace awareness sessions. "
        "What is the primary objective of problem gambling awareness initiatives in the workplace?"
    )

    options = [
        "To educate employees on the psychological and financial dangers of gambling addiction, preventing personal insolvency, severe debt, and depression.",
        "To organize internal company-sponsored poker tournaments during working hours.",
        "To deduct gambling bets directly from employee monthly salary slips without consent.",
        "To teach staff how to bypass age restrictions in licensed casino establishments.",
    ]
    correct_index = 0

    explanation = (
        "Problem gambling leads to personal bankruptcy, family breakdown, workplace theft, and severe depression. "
        "Workplace awareness educates employees on the destructive debt cycle of addiction and encourages early intervention."
    )
    marking_points = [
        "Explains risks: addiction, personal bankruptcy, domestic distress, workplace theft (1 mark).",
        "Identifies educational awareness as a preventative barrier against catastrophic gambling debt (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="gambling_prevention_objective",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_29(seed: int) -> Dict[str, Any]:
    """29_gambling_initiative_financial_literacy_education: Workplace financial planning, budgeting, debt management."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "29_gambling_initiative_financial_literacy_education"

    prompt = (
        f"{ent['name']} arranges free financial literacy workshops for employees, teaching household budgeting, saving habits, and debt avoidance. "
        "How does financial literacy education support corporate social responsibility?"
    )

    options = [
        "It empowers workers to manage household incomes wisely, build emergency savings, avoid reckless loan sharks (mashonisas), and reduce financial stress.",
        "It instructs employees to invest their entire pension funds into unregistered high-risk pyramid schemes.",
        "It enables the employer to eliminate basic monthly wages and pay staff exclusively in lottery tickets.",
        "It replaces the statutory National Credit Act regulations across commercial banking institutions.",
    ]
    correct_index = 0

    explanation = (
        "Financial literacy equips workers with essential budgeting and debt management competencies. This protects families "
        "from predatory lending, reduces severe debt-induced stress, and improves workplace focus and emotional well-being."
    )
    marking_points = [
        "Identifies practical money management, budgeting, and savings skills (1 mark).",
        "Explains reduction of financial stress, avoidance of predatory lenders, and enhanced household stability (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="EDUCATION")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="financial_literacy_csr_benefit",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_30(seed: int) -> Dict[str, Any]:
    """30_gambling_initiative_rehabilitation_referrals: Referring addicted employees to Gamblers Anonymous / National Council."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "30_gambling_initiative_rehabilitation_referrals"

    prompt = (
        f"An employee at {ent['name']} confesses to compulsive gambling addiction. Under CAPS Section 2, what constructive "
        "socially responsible action should management take?"
    )

    options = [
        "Provide confidential HR support and refer the employee to professional rehabilitation bodies like Gamblers Anonymous or the National Responsible Gambling Programme.",
        "Immediately terminate the employee's contract without a disciplinary hearing and withhold all accrued wages.",
        "Publish the employee's financial debts on the company intranet as a public deterrent.",
        "Lend the employee R50 000 from the company petty cash box to place more casino bets.",
    ]
    correct_index = 0

    explanation = (
        "Socially responsible employers treat compulsive gambling as a serious behavioral disorder. Management provides confidential "
        "support and refers the employee to accredited support organizations (Gamblers Anonymous, National Council on Problem Gambling)."
    )
    marking_points = [
        "Recommends compassionate, confidential HR counseling and structured professional referral (1 mark).",
        "Identifies Gamblers Anonymous and the National Responsible Gambling Programme as accredited support bodies (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="gambling_rehabilitation_referral",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_31(seed: int) -> Dict[str, Any]:
    """31_piracy_initiative_ip_rights_copyright_protection: Intellectual property awareness, registering copyrights and patents."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "31_piracy_initiative_ip_rights_copyright_protection"

    prompt = (
        f"{ent['name']} invents an innovative solar irrigation control system. How does registering intellectual property (IP) "
        "rights like patents and copyrights protect business innovation against piracy?"
    )

    options = [
        "It grants statutory legal ownership and exclusive rights, allowing the enterprise to take legal action and obtain court injunctions against unauthorized reproduction.",
        "It automatically prevents foreign competitors from manufacturing any type of agricultural product forever.",
        "It exempts the enterprise from paying municipal rates and taxes.",
        "It forces consumers to purchase software exclusively using cash payments.",
    ]
    correct_index = 0

    explanation = (
        "Intellectual property registration (patents, copyrights, trademarks) establishes lawful ownership. It gives creators legal "
        "standing to sue pirates, confiscate unauthorized copies, and protect the commercial returns of their R&D investments."
    )
    marking_points = [
        "Explains that statutory IP registration grants exclusive legal ownership rights (1 mark).",
        "Identifies legal recourse: court injunctions, damages claims, and anti-piracy enforcement (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="LEGAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="ip_protection_anti_piracy",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_32(seed: int) -> Dict[str, Any]:
    """32_piracy_initiative_digital_rights_software_keys: Unique software keys, tamper-proof code, and watermarking."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "32_piracy_initiative_digital_rights_software_keys"

    prompt = (
        f"A software company developing commercial apps for {ent['name']} embeds digital product keys and tamper-proof source watermarks. "
        "Under CAPS Section 2, how do software product keys and watermarks counteract digital piracy?"
    )

    options = [
        "Product keys verify original software licensing, while embedded source watermarks prove legal ownership and prevent unauthorized reverse engineering.",
        "They permanently disable the customer's personal computer whenever an update is installed.",
        "They allow software developers to spy on confidential client banking PIN codes.",
        "They replace the need for businesses to purchase computer hardware equipment.",
    ]
    correct_index = 0

    explanation = (
        "CAPS Section 2 explicitly highlights technical anti-piracy controls: product keys verify original licensing, "
        "tamper-proof coding resists reverse engineering, and embedded digital watermarks prove ownership in court when copied."
    )
    marking_points = [
        "Explains product keys certify legitimate original software copies (1 mark).",
        "Identifies tamper-proofing and embedded digital watermarks as proof of ownership resisting reverse engineering (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="LEGAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="software_keys_watermark_protection",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_33(seed: int) -> Dict[str, Any]:
    """33_counterfeiting_initiative_trademark_enforcement: Trademark registration and aggressive legal enforcement."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "33_counterfeiting_initiative_trademark_enforcement"

    prompt = (
        f"Unscrupulous street bootleggers manufacture cheap, counterfeit imitation copies of {ent['name']}'s registered brand. "
        "Following the example of major sportswear manufacturers like Nike, what legal initiative should the business take?"
    )

    options = [
        "Register distinctive brand trademarks internationally and prosecute illicit bootleggers for trademark infringement under the Counterfeit Goods Act.",
        "Purchase 50% of the bootleg inventory to sell at a premium in official company retail stores.",
        "Permanently shut down all manufacturing operations and abandon brand trademarks.",
        "Physically attack street market vendors using private factory security guards.",
    ]
    correct_index = 0

    explanation = (
        "Enterprises must register distinctive trademarks (logos, brand names, product contours) with CIPC and international registries. "
        "This establishes clear legal protection, enabling law enforcement to seize counterfeit goods and prosecute offenders under the Counterfeit Goods Act."
    )
    marking_points = [
        "Recommends statutory trademark and patent registration locally and internationally (1 mark).",
        "Identifies criminal prosecution and civil asset seizure under the Counterfeit Goods Act (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="LEGAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="trademark_counterfeit_enforcement",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_34(seed: int) -> Dict[str, Any]:
    """34_counterfeiting_initiative_security_authentication_devices: Optical holograms, biometric markers, smart cards."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "34_counterfeiting_initiative_security_authentication_devices"

    prompt = (
        f"{ent['name']} introduces security packaging featuring tamper-evident optical holograms, QR verification codes, and biometric inks. "
        "How do physical authentication technologies protect consumers and brand integrity?"
    )

    options = [
        "They make genuine products easy to verify and prohibitively difficult or costly for counterfeiters to duplicate, protecting consumers from hazardous fakes.",
        "They automatically double the retail selling price of consumer products every six months.",
        "They allow the manufacturer to avoid printing statutory expiration dates on food containers.",
        "They legally compel consumers to return all empty packaging containers to the factory within 24 hours.",
    ]
    correct_index = 0

    explanation = (
        "Physical authentication devices (holographic seals, micro-text, specialized inks, verification QR codes) allow retailers "
        "and shoppers to authenticate genuine goods instantly, deterring counterfeiters from replicating complex security packaging."
    )
    marking_points = [
        "Identifies optical holograms, QR codes, and specialized inks as tamper-evident authentication devices (1 mark).",
        "Explains consumer protection against substandard, dangerous counterfeit imitations (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="authentication_devices_anti_counterfeit",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_35(seed: int) -> Dict[str, Any]:
    """35_counterfeiting_initiative_online_market_monitoring: Web-crawling monitoring software and reporting hotlines (CGCSA)."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "35_counterfeiting_initiative_online_market_monitoring"

    prompt = (
        f"To detect illicit online sellers, {ent['name']} deploys web-monitoring crawlers and advertises the Consumer Goods Council (CGCSA) reporting hotline. "
        "How does continuous market monitoring combat illicit trade in South Africa?"
    )

    options = [
        "It identifies unauthorized digital storefronts, facilitates swift takedown notices, and empowers consumers to report fake goods to law enforcement hotlines.",
        "It intercepts private consumer email communications and deletes personal social media accounts.",
        "It allows the enterprise to access competitor bank accounts without judicial authorization.",
        "It forces municipal zoning councils to revoke all private residential building permits.",
    ]
    correct_index = 0

    explanation = (
        "Online crawlers track unauthorised listings across e-commerce and social platforms, triggering takedown notices. "
        "Public hotlines (like reportillicit@cgcsa.co.za) empower vigilant consumers to report counterfeit syndicates directly to regulators."
    )
    marking_points = [
        "Explains web-crawling software detecting unauthorized online vendors and triggering takedowns (1 mark).",
        "Identifies consumer reporting hotlines (e.g. CGCSA) enabling rapid law enforcement action (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="LEGAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="online_monitoring_hotline_cgcsa",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_36(seed: int) -> Dict[str, Any]:
    """36_strikes_initiative_proactive_labour_relations: Fostering trust-based labour relations, communication, and bargaining."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "36_strikes_initiative_proactive_labour_relations"

    prompt = (
        f"Following the progressive approach of Toyota South Africa Motors, {ent['name']} establishes monthly joint consultation forums with trade union shop stewards. "
        "How does proactive labour relationship management reduce the risk of destructive strikes?"
    )

    options = [
        "It fosters transparent communication, resolves workplace grievances before they escalate, builds mutual trust, and establishes fair wage agreements peacefully.",
        "It gives management the right to lock workers in factory rooms until they renounce trade union membership.",
        "It legally prohibits workers from ever joining a registered trade union in South Africa.",
        "It enables employers to deduct 50% of employee salaries to fund executive overseas holidays.",
    ]
    correct_index = 0

    explanation = (
        "Proactive labour relations focus on constructive dialogue, respect for collective bargaining, and transparent financial sharing. "
        "Resolving disputes early at the plant level prevents costly industrial action and protects enterprise productivity."
    )
    marking_points = [
        "Explains proactive dialogue, transparency, and trust with trade union representatives (1 mark).",
        "Identifies early workplace dispute resolution preventing disruptive, protracted strikes (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="proactive_labour_relations",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_37(seed: int) -> Dict[str, Any]:
    """37_strikes_initiative_fair_dispute_resolution: Speedy internal grievance procedures and CCMA mediation."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "37_strikes_initiative_fair_dispute_resolution"

    prompt = (
        f"When wage negotiations deadlock at {ent['name']}, the parties refer the dispute to the Commission for Conciliation, Mediation and Arbitration (CCMA). "
        "How does utilizing statutory dispute resolution mechanisms demonstrate social responsibility?"
    )

    options = [
        "It provides a peaceful, independent legal forum for conciliation, preventing violent picket lines, protecting property, and achieving fair settlement.",
        "It grants the employer unilateral authority to dismiss striking employees without notice.",
        "It forces the South African Police Service to arrest all trade union negotiation delegates.",
        "It automatically deducts all dispute costs from consumer retail bank accounts.",
    ]
    correct_index = 0

    explanation = (
        "Engaging with statutory mediation bodies like the CCMA demonstrates respect for the rule of law and labour rights. "
        "Independent conciliation helps parties reach fair compromises, avoiding violent industrial unrest and economic disruption."
    )
    marking_points = [
        "Identifies CCMA conciliation and mediation as peaceful statutory dispute mechanisms (1 mark).",
        "Explains prevention of strike violence and protection of worker rights and enterprise assets (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="LEGAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="ccma_peaceful_dispute_resolution",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_38(seed: int) -> Dict[str, Any]:
    """38_violence_initiative_employee_assistance_programmes: Confidential Employee Assistance Programmes (EAP)."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "38_violence_initiative_employee_assistance_programmes"

    prompt = (
        f"{ent['name']} introduces a confidential Employee Assistance Programme (EAP) providing free trauma counseling and mental health support. "
        "Under CAPS Section 2, how does an EAP help workers affected by community and domestic violence?"
    )

    options = [
        "It provides professional, confidential psychological counseling, trauma debriefing, and legal guidance, helping affected staff recover emotional stability.",
        "It requires traumatized employees to surrender 50% of their monthly salaries to private counseling agencies.",
        "It automatically files public divorce proceedings in local newspapers without the employee's consent.",
        "It legally prohibits employees from reporting violent crimes to the South African Police Service.",
    ]
    correct_index = 0

    explanation = (
        "An Employee Assistance Programme (EAP) offers free, confidential psychological support, trauma debriefing, "
        "and crisis counseling for employees suffering from domestic violence, crime trauma, or personal distress, restoring wellness and productivity."
    )
    marking_points = [
        "Defines EAP as confidential workplace counseling and psychological trauma support (1 mark).",
        "Explains assistance for victims of domestic and community violence in restoring emotional stability (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="HEALTHCARE")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="eap_counseling_support",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_39(seed: int) -> Dict[str, Any]:
    """39_violence_initiative_gbv_advocacy_powa_partnership: Partnering with women's rights NGOs (e.g. POWA) and funding shelters."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "39_violence_initiative_gbv_advocacy_powa_partnership"

    prompt = (
        f"Following the corporate example of Joko donating R1 per pack to POWA (People Opposing Women Abuse), {ent['name']} donates a portion of retail sales to local GBV shelters. "
        "How does corporate partnership with organisations like POWA address gender-based violence (GBV)?"
    )

    options = [
        "It funds safe crisis shelters, legal advocacy, and counseling services for survivors, while raising public consumer awareness to break the culture of silence around domestic abuse.",
        "It allows the enterprise to unlawfully confiscate domestic properties of suspected offenders without police involvement.",
        "It gives the company authority to dissolve marriages without civil court proceedings.",
        "It legally compels female employees to work unpaid weekend shifts.",
    ]
    correct_index = 0

    explanation = (
        "Partnering with established GBV advocacy groups like POWA provides vital funding for emergency safe houses, "
        "legal representation, and psychological healing, while mobilizing national brand campaigns to eradicate violence against women."
    )
    marking_points = [
        "Identifies funding for crisis shelters, counseling, and legal support for GBV survivors (1 mark).",
        "Explains corporate advocacy raising public awareness to end domestic abuse and silence (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="HEALTHCARE")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="gbv_powa_partnership_advocacy",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_40(seed: int) -> Dict[str, Any]:
    """40_violence_initiative_workplace_harassment_policies: Anti-harassment codes of conduct, safe whistleblowing channels."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "40_violence_initiative_workplace_harassment_policies"

    prompt = (
        f"{ent['name']} institutes a strict zero-tolerance code of conduct against workplace sexual harassment and bullying, backed by an anonymous whistleblowing hotline. "
        "Why is an enforceable anti-harassment policy a cornerstone of internal social responsibility?"
    )

    options = [
        "It protects employee physical and emotional safety, eliminates intimidation and abuse of power, and guarantees fair, confidential investigations without fear of retaliation.",
        "It permits senior executives to harass junior trainees as an initiation ritual.",
        "It allows supervisors to terminate employee contracts without conducting a formal inquiry.",
        "It replaces the statutory Labour Relations Act across all South African industrial workplaces.",
    ]
    correct_index = 0

    explanation = (
        "Zero-tolerance harassment policies backed by anonymous reporting ensure a psychologically safe working environment. "
        "They protect vulnerable staff from sexual exploitation and bullying, upholding human dignity and constitutional workplace rights."
    )
    marking_points = [
        "Identifies zero-tolerance policy against bullying, harassment, and abuse of power (1 mark).",
        "Explains anonymous whistleblowing channels protecting victims against victimisation and retaliation (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ETHICAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="harassment_policy_workplace_safety",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_41(seed: int) -> Dict[str, Any]:
    """41_crime_initiative_community_policing_forums: Actively supporting and participating in local CPFs."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "41_crime_initiative_community_policing_forums"

    prompt = (
        f"{ent['name']} donates radio equipment, patrol uniforms, and fuel allowances to the local Community Policing Forum (CPF) in {ent['city']}. "
        "How does supporting Community Policing Forums contribute to community safety and business sustainability?"
    )

    options = [
        "It strengthens collaboration between residents, business, and SAPS, improving neighborhood patrols, crime intelligence, and local commercial safety.",
        "It gives private company security guards the legal authority to act as High Court judges.",
        "It legally prohibits residents from walking on municipal public sidewalks after sunset.",
        "It allows the enterprise to seize private residential motor vehicles without a magistrate's warrant.",
    ]
    correct_index = 0

    explanation = (
        "CPFs foster constructive partnership between local businesses, community residents, and the South African Police Service (SAPS). "
        "Corporate sponsorship of radios and fuel bolsters voluntary patrols, deters criminal activity, and creates a secure trading environment."
    )
    marking_points = [
        "Explains partnership between business, community residents, and police service (SAPS) (1 mark).",
        "Identifies enhanced surveillance, communication, and crime deterrence creating a safer trading environment (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="COMMUNITY")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="cpf_community_safety_csr",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_42(seed: int) -> Dict[str, Any]:
    """42_crime_initiative_private_public_security_partnerships: Coordinating in-house security teams with SAPS."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "42_crime_initiative_private_public_security_partnerships"

    prompt = (
        f"Following the successful model of major retail groups like Shoprite, {ent['name']} shares its high-definition CCTV feeds and in-house security intelligence with SAPS. "
        "What is the strategic value of private-public security cooperation in addressing urban crime?"
    )

    options = [
        "It combines private technology and investigative capabilities with statutory police arrest powers, disrupting organized criminal syndicates effectively.",
        "It replaces the South African judicial court system with private corporate arbitration panels.",
        "It allows the enterprise to lawfully evade all municipal commercial property rates.",
        "It gives in-house security guards diplomatic immunity from all South African laws.",
    ]
    correct_index = 0

    explanation = (
        "Private-public security partnerships leverage private enterprise technology (surveillance cameras, forensic intelligence) "
        "to assist police, resulting in faster apprehending of armed robbers, syndicated shoplifters, and transit hijackers."
    )
    marking_points = [
        "Identifies sharing of private CCTV surveillance and forensic intelligence with police (1 mark).",
        "Explains effective deterrence and apprehension of syndicated commercial crime (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="LEGAL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="public_private_security_synergy",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_43(seed: int) -> Dict[str, Any]:
    """43_crime_initiative_youth_recreation_sports_sponsorship: Sponsoring youth sports leagues and arts to deter crime."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "43_crime_initiative_youth_recreation_sports_sponsorship"

    prompt = (
        f"{ent['name']} funds local weekend soccer and netball leagues, providing sports kits, coaching clinics, and prize bursaries for township youth. "
        "Under CAPS Section 2, why is sponsoring youth sports an effective socio-economic crime prevention initiative?"
    )

    options = [
        "It channels youth energy positively, builds self-discipline and teamwork, and keeps adolescents away from street gangs, drugs, and criminal activity.",
        "It allows the enterprise to recruit young children for hazardous industrial factory work.",
        "It permanently exempts the enterprise from paying statutory skills development levies to SETAs.",
        "It forces sports participants to purchase only the enterprise's products for the rest of their lives.",
    ]
    correct_index = 0

    explanation = (
        "Youth recreation and sports sponsorship offer constructive alternatives to idle street life, fostering self-esteem, "
        "mentorship, and healthy lifestyle habits that steer vulnerable adolescents away from substance abuse, gang recruitment, and crime."
    )
    marking_points = [
        "Explains positive engagement of youth in structured recreation, sports, and arts (1 mark).",
        "Identifies preventative diversion away from street gangs, drug abuse, and juvenile delinquency (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="COMMUNITY")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="youth_sports_crime_diversion",
        diagram_spec=diag,
        difficulty="easy",
        bloom_level="Understanding",
    )


def build_subskill_44(seed: int) -> Dict[str, Any]:
    """44_environmental_initiative_clean_renewable_energy: Transitioning operations to solar PV and energy efficiency."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "44_environmental_initiative_clean_renewable_energy"

    prompt = (
        f"{ent['name']} retrofits all factory lighting with industrial LEDs and installs a 500 kW rooftop solar photovoltaic system. "
        "How does investing in clean renewable energy fulfill environmental social responsibility while benefiting the business?"
    )

    options = [
        "It slashes operational greenhouse gas emissions, protects the business against national load shedding, and achieves long-term electricity cost savings.",
        "It legally prohibits the municipal government from supplying tap water to neighboring residential suburbs.",
        "It forces local competitors to dismantle their solar power panels immediately.",
        "It eliminates all employee wage requirements under the Basic Conditions of Employment Act.",
    ]
    correct_index = 0

    explanation = (
        "Renewable energy investments yield dual social and commercial dividends: mitigating carbon emissions and climate change, "
        "while insulating the enterprise from grid power blackouts and escalating municipal electricity tariffs."
    )
    marking_points = [
        "Identifies carbon emissions reduction and environmental conservation (1 mark).",
        "Explains operational resilience against load shedding and long-term energy cost efficiency (1 mark).",
    ]

    diag = build_sustainable_initiatives_flow_svg(seed, initiative_type="SOLAR")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="renewable_energy_csr_dual_benefit",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Applying",
    )


def build_subskill_45(seed: int) -> Dict[str, Any]:
    """45_environmental_initiative_water_conservation_stewardship: Water-recycling, rainwater harvesting, drought resilience."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "45_environmental_initiative_water_conservation_stewardship"

    prompt = (
        f"Operating in a water-scarce province, {ent['name']} installs rainwater harvesting tanks and an on-site closed-loop wastewater purification system. "
        "What is the significance of responsible water stewardship as a corporate social responsibility initiative?"
    )

    options = [
        "It conserves scarce freshwater municipal resources for local residents, prevents toxic industrial runoff into public rivers, and ensures drought resilience.",
        "It gives the company the right to sell contaminated water to local public schools.",
        "It allows the enterprise to completely ignore all South African environmental statutory laws.",
        "It enables the enterprise to confiscate natural community rivers for private industrial use.",
    ]
    correct_index = 0

    explanation = (
        "South Africa is a water-stressed country. Installing water recycling systems conserves precious municipal drinking supplies "
        "for citizens, eliminates industrial river pollution, and ensures enterprise operations remain resilient during severe droughts."
    )
    marking_points = [
        "Explains conservation of scarce freshwater resources in drought-prone South Africa (1 mark).",
        "Identifies elimination of toxic runoff and preservation of public water safety (1 mark).",
    ]

    diag = build_sustainable_initiatives_flow_svg(seed, initiative_type="WATER")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="water_stewardship_csr_priority",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_46(seed: int) -> Dict[str, Any]:
    """46_evaluating_csr_impact_measuring_outcomes: Measuring CSR success: quantitative KPIs vs qualitative community impact."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "46_evaluating_csr_impact_measuring_outcomes"

    prompt = (
        f"At the conclusion of its annual CSR cycle, {ent['name']} evaluates project outcomes. "
        "Why is systematic impact evaluation essential when reviewing corporate social investment programmes?"
    )

    options = [
        "It measures whether community projects achieved tangible, sustainable outcomes (e.g. improved student pass rates, reduced disease) rather than simply measuring money spent.",
        "It is conducted purely to generate promotional photographs for corporate social media accounts.",
        "It allows the enterprise to demand that community members return all received charitable donations.",
        "It enables company accountants to alter statutory corporate tax submissions retroactively.",
    ]
    correct_index = 0

    explanation = (
        "Rigorous CSR evaluation focuses on real impact: did the project sustainably lift people out of poverty or improve community health? "
        "Measuring tangible outcomes ensures accountability and guides future resource allocation toward high-impact programmes."
    )
    marking_points = [
        "Distinguishes measuring real developmental impact and outcomes from merely counting money spent (1 mark).",
        "Ensures accountability, transparency, and continuous improvement in social investment programmes (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="PHILANTHROPIC")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="csr_impact_measurement_vs_spend",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Evaluating",
    )


def build_subskill_47(seed: int) -> Dict[str, Any]:
    """47_evaluating_csr_unintended_consequences: Avoiding dependency syndrome and ensuring community self-reliance."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "47_evaluating_csr_unintended_consequences"

    prompt = (
        f"Development specialists advise {ent['name']} to structure its community projects to promote self-reliance. "
        "What risk does a poorly designed, paternalistic corporate charity programme create in a community?"
    )

    options = [
        "It can foster a dependency syndrome where community members rely indefinitely on corporate handouts rather than developing sustainable local livelihood skills.",
        "It immediately causes all municipal police officers to resign from service.",
        "It forces community members to pay mandatory income tax to the private enterprise.",
        "It legally compels local schools to adopt international university curricula.",
    ]
    correct_index = 0

    explanation = (
        "Pure handouts without skills training or community ownership can create a 'dependency syndrome', where communities "
        "become passively reliant on corporate charity. Effective CSI empowers communities with self-sustaining skills and enterprise."
    )
    marking_points = [
        "Identifies the danger of dependency syndrome created by uncoordinated corporate handouts (1 mark).",
        "Advocates for sustainable capacity-building, skills transfer, and community self-reliance (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="COMMUNITY")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="dependency_syndrome_risk",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analysing",
    )


def build_subskill_48(seed: int) -> Dict[str, Any]:
    """48_csr_budgeting_sustainable_funding_models: Dedicated CSI trusts and sustainable percentage allocations."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "48_csr_budgeting_sustainable_funding_models"

    prompt = (
        f"To ensure uninterrupted multi-year community projects, {ent['name']} establishes a dedicated CSI Foundation funded by 1,5% of Net Profit After Tax (NPAT). "
        "What is the advantage of formalizing a dedicated percentage-based CSI funding model?"
    )

    options = [
        "It provides predictable, ring-fenced financial resources that insulate multi-year developmental projects against sudden annual budgeting cuts.",
        "It completely drains all working capital, forcing the business into immediate judicial liquidation.",
        "It allows company directors to avoid submitting audited financial statements to SARS.",
        "It legally prohibits shareholders from ever receiving dividend returns on their equity capital.",
    ]
    correct_index = 0

    explanation = (
        "Formalizing a dedicated CSI percentage allocation (e.g. 1% to 2% of NPAT) ensures predictable, sustained funding "
        "for multi-year community initiatives (like bursaries and clinics), protecting them from ad-hoc budget reductions."
    )
    marking_points = [
        "Identifies ring-fenced, predictable multi-year financial funding for social projects (1 mark).",
        "Protects vital community development programmes from ad-hoc operational budget cuts (1 mark).",
    ]

    diag = build_sustainable_initiatives_flow_svg(seed, initiative_type="FUNDING")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="csi_dedicated_budgeting_model",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Understanding",
    )


def build_subskill_49(seed: int) -> Dict[str, Any]:
    """49_csr_partnership_tripartite_collaboration: Tripartite development partnerships: Business, Government, and Civil Society (NGOs)."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "49_csr_partnership_tripartite_collaboration"

    prompt = (
        f"To build an advanced community technical training centre, {ent['name']} partners with the Department of Higher Education and an accredited NGO. "
        "What is the strategic strength of TRIPARTITE partnerships in solving complex socio-economic challenges?"
    )

    options = [
        "They combine private corporate capital and management efficiency with state infrastructure accreditation and NGO grassroots community reach for maximum scale.",
        "They eliminate the need for technical instructors and allow students to self-certify their own engineering degrees.",
        "They legally transfer all municipal legislative powers directly to the corporate CEO.",
        "They force all local private businesses to merge into a single state-owned monopoly.",
    ]
    correct_index = 0

    explanation = (
        "Tripartite partnerships (Business + Government + NGOs) combine complementary strengths: corporate funding and project management, "
        "government statutory accreditation and policy alignment, and NGO grassroots trust and community mobilization."
    )
    marking_points = [
        "Explains combining corporate capital, government policy/accreditation, and NGO grassroots reach (1 mark).",
        "Identifies maximum development impact and sustainability through collaborative synergy (1 mark).",
    ]

    diag = build_community_development_matrix_svg(seed, focus_pillar="EDUCATION")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="tripartite_partnership_synergy",
        diagram_spec=diag,
        difficulty="medium",
        bloom_level="Analysing",
    )


def build_subskill_50(seed: int) -> Dict[str, Any]:
    """50_social_responsibility_comprehensive_case_audit: Master comprehensive case audit of an enterprise's integrated CSR portfolio."""
    rng = random.Random(seed)
    ent = pick_csr_enterprise(rng)
    subskill_id = "50_social_responsibility_comprehensive_case_audit"

    prompt = (
        f"{ent['name']} undergoes a comprehensive social responsibility audit. Its CSR portfolio includes: "
        "mobile soup kitchens (poverty), workplace ARV clinics (HIV/AIDS), solar factory retrofitting (environment), "
        "and bursaries with SME incubation (unemployment). Referring to the CSR framework, how should stakeholders evaluate this portfolio?"
    )

    options = [
        "As an exemplary integrated Triple Bottom Line model that balances economic viability with meaningful social empowerment, health preservation, and environmental stewardship.",
        "As an irresponsible waste of company resources that violates South African company law.",
        "As a superficial public relations stunt that should be replaced with direct cash payouts to shareholders.",
        "As an unlawful attempt by a private company to usurp the constitutional authority of Parliament.",
    ]
    correct_index = 0

    explanation = (
        "A holistic CSR portfolio addresses diverse socio-economic challenges across the Triple Bottom Line: fulfilling humanitarian relief "
        "(soup kitchens), investing in human capital (bursaries, SMEs), preserving health (ARVs), and protecting the planet (solar)."
    )
    marking_points = [
        "Evaluates the portfolio as a holistic, balanced Triple Bottom Line model (People, Planet, Profit) (1 mark).",
        "Recognises sustainable impact across poverty alleviation, public health, skills development, and clean energy (1 mark).",
    ]

    diag = build_csr_stakeholder_pyramid_svg(seed, highlight_tier="ALL")
    return make_csr_question(
        subskill_id=subskill_id,
        seed=seed,
        prompt=prompt,
        options=options,
        correct_index=correct_index,
        explanation=explanation,
        marking_points=marking_points,
        misconception_tag="comprehensive_csr_audit_synthesis",
        diagram_spec=diag,
        difficulty="hard",
        bloom_level="Evaluating",
    )


# Master registry mapping for Archetypes 26–50
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_hivaids_initiative_arv_treatment_support": build_subskill_26,
    "27_hivaids_initiative_community_health_partnerships": build_subskill_27,
    "28_gambling_initiative_workplace_awareness_prevention": build_subskill_28,
    "29_gambling_initiative_financial_literacy_education": build_subskill_29,
    "30_gambling_initiative_rehabilitation_referrals": build_subskill_30,
    "31_piracy_initiative_ip_rights_copyright_protection": build_subskill_31,
    "32_piracy_initiative_digital_rights_software_keys": build_subskill_32,
    "33_counterfeiting_initiative_trademark_enforcement": build_subskill_33,
    "34_counterfeiting_initiative_security_authentication_devices": build_subskill_34,
    "35_counterfeiting_initiative_online_market_monitoring": build_subskill_35,
    "36_strikes_initiative_proactive_labour_relations": build_subskill_36,
    "37_strikes_initiative_fair_dispute_resolution": build_subskill_37,
    "38_violence_initiative_employee_assistance_programmes": build_subskill_38,
    "39_violence_initiative_gbv_advocacy_powa_partnership": build_subskill_39,
    "40_violence_initiative_workplace_harassment_policies": build_subskill_40,
    "41_crime_initiative_community_policing_forums": build_subskill_41,
    "42_crime_initiative_private_public_security_partnerships": build_subskill_42,
    "43_crime_initiative_youth_recreation_sports_sponsorship": build_subskill_43,
    "44_environmental_initiative_clean_renewable_energy": build_subskill_44,
    "45_environmental_initiative_water_conservation_stewardship": build_subskill_45,
    "46_evaluating_csr_impact_measuring_outcomes": build_subskill_46,
    "47_evaluating_csr_unintended_consequences": build_subskill_47,
    "48_csr_budgeting_sustainable_funding_models": build_subskill_48,
    "49_csr_partnership_tripartite_collaboration": build_subskill_49,
    "50_social_responsibility_comprehensive_case_audit": build_subskill_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

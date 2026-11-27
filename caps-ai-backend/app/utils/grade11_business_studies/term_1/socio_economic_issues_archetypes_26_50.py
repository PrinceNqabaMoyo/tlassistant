"""Grade 11 Business Studies - Term 1 - Topic 4: Contemporary socio economic factors & businesses.
Archetypes 26 to 50: Solutions to Piracy (Copyright, Patents, Trademarks) and
Industrial Relations (LRA No. 66 of 1995, Strikes, Go-Slows, Lockouts, Trade Unions, CCMA, NEDLAC).

Strictly compliant with:
- 6-Pillar Generator Contract
- 25 distinct semantic snake_case subskills (zero _subskill_N shims)
- Dynamic seed variation (random.Random(seed))
- VECTOR_2D_OR_GRAPH diagram specs
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .socio_economic_issues_common import (
    SA_SOCIO_ECONOMIC_SCENARIOS,
    build_industrial_relations_escalation_flowchart_svg,
    build_ip_protection_spectrum_svg,
    build_socio_economic_impact_radar_svg,
    make_socio_question,
)

# ---------------------------------------------------------------------------
# Archetype Builders 26 to 50
# ---------------------------------------------------------------------------

def q26_copyright_duration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_ip_protection_spectrum_svg(seed, highlight="copyright")
    
    prompt = (
        "An author produces a bestselling educational textbook in South Africa. "
        "What is the standard duration of copyright protection, and what legal remedy exists if someone replicates it unlawfully?"
    )
    options = [
        "Protection lasts for the author's lifetime plus 50 years after death, and the copyright holder can claim damages and obtain court injunctions.",
        "Protection strictly expires 24 months after initial commercial publication.",
        "Copyright only remains valid if the author pays monthly licensing royalties to SARS.",
        "Protection lasts forever with zero legal remedies against unlawful replication.",
    ]
    correct_idx = 0
    expl = "Under South African copyright law, literary and artistic works are generally protected for the author's lifetime plus 50 years from the end of the year in which the author dies. Infringement enables civil damages and interdicts."
    points = [
        "Duration: Author's lifetime plus 50 years after death.",
        "Remedies: Copyright holders can take civil legal action to claim damages and halt piracy.",
    ]
    return make_socio_question(
        "26_copyright_duration_and_infringement_remedies",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_copyright_expires_after_two_years",
        diagram_spec=diag,
    )


def q27_patent_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_ip_protection_spectrum_svg(seed, highlight="patent")
    
    prompt = (
        f"An engineering team at {sc['company']} created a novel, energy-efficient mechanical filtration valve. "
        "Which legal protection must they apply for to prevent rival manufacturers from making or selling this invention?"
    )
    options = [
        "A patent, which grants the inventor an exclusive statutory right to prohibit others from making, using, or selling the invention.",
        "A copyright, which automatically applies only to vocal musical performances.",
        "A workplace forum agreement registered with the Department of Employment and Labour.",
        "An unwritten gentleman's agreement concluded during an informal golf match.",
    ]
    correct_idx = 0
    expl = "A patent is an exclusive legal right granted by government to the creator of a new, inventive, and industrially applicable product or process, preventing competitors from commercializing it without a licence."
    points = [
        "Patent grants exclusive statutory rights to an inventor.",
        "Prohibits unauthorized third parties from manufacturing or selling the patented invention.",
    ]
    return make_socio_question(
        "27_patent_definition_and_novel_invention",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_patent_with_unregistered_informal_agreements",
        diagram_spec=diag,
    )


def q28_patent_duration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_ip_protection_spectrum_svg(seed, highlight="patent")
    
    prompt = (
        "under standard South African principles Business Studies curriculum, what is the maximum duration for which a patent is granted by the government?"
    )
    options = [
        "A limited period of up to twenty (20) years, subject to payment of annual renewal fees.",
        "A perpetual period that lasts indefinitely without expiration.",
        "Strictly twelve (12) calendar months from the filing date.",
        "Exactly ninety-nine (99) years from the founder's date of birth.",
    ]
    correct_idx = 0
    expl = "In South Africa, patents are granted for a limited term of 20 years from the filing date, after which the technical invention enters the public domain for anyone to manufacture."
    points = [
        "Patent duration is limited to 20 years by government statute.",
        "After 20 years, the invention enters the public domain.",
    ]
    return make_socio_question(
        "28_patent_duration_twenty_years_limitation",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_patent_duration_with_perpetual_trademark_protection",
        diagram_spec=diag,
    )


def q29_trademark_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_ip_protection_spectrum_svg(seed, highlight="trademark")
    
    prompt = (
        f"{sc['company']} designed a distinctive geometric emblem paired with a unique brand name for its products. "
        "Which intellectual property instrument protects this unique brand symbol against commercial imitation?"
    )
    options = [
        "A trademark, which is a legally registered sign, symbol, name, or character that uniquely identifies and distinguishes a brand.",
        "A collective bargaining certificate issued by the CCMA.",
        "A municipal health clearance permit issued by the local council.",
        "An employment contract signed under the Basic Conditions of Employment Act.",
    ]
    correct_idx = 0
    expl = "A trademark is a registered sign, word, emblem, or device that distinguishes the goods or services of one business from those of others, protecting brand identity and goodwill against deceptive counterfeiting."
    points = [
        "Trademark protects unique signs, characters, words, or brand symbols.",
        "Enables consumers to readily identify the authentic business and its products.",
    ]
    return make_socio_question(
        "29_trademark_definition_and_brand_symbols",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_trademark_with_health_permits_or_labour_certificates",
        diagram_spec=diag,
    )


def q30_trademark_renewal(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_ip_protection_spectrum_svg(seed, highlight="trademark")
    
    prompt = (
        "How long does trademark protection remain valid in South Africa, and what statutory condition must the owner fulfill?"
    )
    options = [
        "Trademarks can remain protected indefinitely (forever), provided they are formally renewed every ten (10) years by paying the renewal fee.",
        "Trademarks automatically lapse permanently after exactly 20 years like patents.",
        "Trademarks expire after five years and can never be legally renewed.",
        "Trademarks are valid only as long as the founder remains the executive CEO.",
    ]
    correct_idx = 0
    expl = "Unlike patents, registered trademarks can last indefinitely forever, on the condition that the owner files for renewal every 10 years and pays the prescribed statutory maintenance fee."
    points = [
        "Protected indefinitely provided they are renewed every 10 years.",
        "Requires payment of prescribed ten-year statutory renewal fees to remain in force.",
    ]
    return make_socio_question(
        "30_trademark_renewal_ten_years_indefinite",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_trademarks_expire_permanently_after_ten_or_twenty_years",
        diagram_spec=diag,
    )


def q31_comparative_ip(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_ip_protection_spectrum_svg(seed)
    
    prompt = (
        "Consider three business assets: (1) An original musical theme song, (2) A newly engineered solar battery engine, (3) A distinctive corporate swoosh logo. "
        "Which combination of intellectual property protections applies correctly to items 1, 2, and 3 in sequence?"
    )
    options = [
        "(1) Copyright, (2) Patent, (3) Trademark.",
        "(1) Patent, (2) Trademark, (3) Copyright.",
        "(1) Trademark, (2) Copyright, (3) Patent.",
        "(1) Trade Union, (2) Lockout, (3) Strike.",
    ]
    correct_idx = 0
    expl = "Musical and creative compositions are protected by Copyright; novel technological inventions are protected by Patents; distinctive brand names and visual logos are protected by Trademarks."
    points = [
        "1. Creative/artistic work = Copyright.",
        "2. Mechanical/technological invention = Patent.",
        "3. Brand symbol/logo = Trademark.",
    ]
    return make_socio_question(
        "31_comparative_ip_solutions_selection",
        seed, prompt, options, correct_idx, expl, points,
        "mismatches_copyright_patents_and_trademarks",
        diagram_spec=diag,
    )


def q32_anti_piracy_strategies(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_ip_protection_spectrum_svg(seed)
    
    prompt = (
        f"{sc['company']} wants to combat the proliferation of illicit pirate copies of its products in {sc['city']}. "
        "Which proactive operational and legal strategies should businesses adopt to combat piracy effectively?"
    )
    options = [
        "Registering IP rights (copyright, patents, trademarks), using digital encryption watermarks, educating the public, and pursuing legal litigation.",
        "Lowering product safety standards to zero to reduce selling prices below illicit street vendors.",
        "Physically burning down informal street markets without court warrants.",
        "Bribing judicial magistrates to jail competitor business owners without trial.",
    ]
    correct_idx = 0
    expl = "Combating piracy requires a multifaceted approach: formal IP registration, digital anti-tamper encryption/holograms, public awareness campaigns on piracy impacts, and civil/criminal legal enforcement."
    points = [
        "Formal registration and enforcement of IP protections (patents, copyright, trademarks).",
        "Deploying digital watermarks, security holograms, and public awareness campaigns.",
    ]
    return make_socio_question(
        "32_anti_piracy_operational_and_legal_strategies",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_anti_piracy_with_vigilante_or_unlawful_retaliation",
        diagram_spec=diag,
    )


def q33_industrial_relations_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="workplace")
    
    prompt = (
        "In Business Studies, what does the term 'industrial relations' specifically encompass?"
    )
    options = [
        "The relationship between employers, employee trade unions, and state labour institutions governing working conditions and workplace rights.",
        "The technological engineering connections between automated factory assembly robots.",
        "The diplomatic foreign trade treaties signed between sovereign national governments.",
        "The customer service interactions between retail supermarket cashiers and grocery shoppers.",
    ]
    correct_idx = 0
    expl = "Industrial relations describes the formal and informal relationships between management (employers) and workers (often represented by trade unions) within industry, governed by labour laws."
    points = [
        "Relations between management and workers in the industry.",
        "Encompasses union-employer interactions, collective bargaining, and workplace disputes.",
    ]
    return make_socio_question(
        "33_industrial_relations_definition_and_parties",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_industrial_relations_with_robotics_or_diplomatic_treaties",
        diagram_spec=diag,
    )


def q34_lra_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="ccma")
    
    prompt = (
        "South African labour dynamics are governed by the Labour Relations Act (LRA) (No. 66 of 1995). "
        "What is the primary overarching purpose of the Labour Relations Act?"
    )
    options = [
        "To provide a framework for governing relations between employers and employees, promote collective bargaining, and advance fair labour practices.",
        "To force all private businesses to convert into state-owned parastatal entities.",
        "To prohibit workers from ever participating in peaceful, protected strike actions.",
        "To determine the price of gold and platinum bullion on international mining exchanges.",
    ]
    correct_idx = 0
    expl = "The LRA provides a legal structure to advance economic development, social justice, and labour peace by promoting collective bargaining, workplace forums, fair labour practices, and dispute resolution."
    points = [
        "Governs relations between employers, employees, and trade unions.",
        "Promotes collective bargaining, workplace forums, and fair labour dispute mechanisms.",
    ]
    return make_socio_question(
        "34_labour_relations_act_purpose_and_governance",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_lra_bans_all_collective_worker_actions",
        diagram_spec=diag,
    )


def q35_lra_collective_bargaining(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="workplace")
    
    prompt = (
        "How does the Labour Relations Act (LRA) specifically promote collective bargaining in South African workplaces?"
    )
    options = [
        "By providing organizational rights to representative trade unions and establishing bargaining councils for industry-wide negotiations.",
        "By allowing employers to fire any worker who attempts to form or join a trade union.",
        "By mandating that government ministers unilaterally set weekly wages for all private companies.",
        "By prohibiting trade union shop stewards from entering commercial factory grounds.",
    ]
    correct_idx = 0
    expl = "The LRA promotes collective bargaining by establishing legal recognition of trade unions, granting organisational rights (e.g. access, deduction of dues), and facilitating bargaining councils."
    points = [
        "Establishes statutory framework for collective bargaining councils.",
        "Grants organisational rights to representative employee unions.",
    ]
    return make_socio_question(
        "35_lra_collective_bargaining_framework",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_employers_can_lawfully_fire_union_members",
        diagram_spec=diag,
    )


def q36_strikes_protected_vs_unprotected(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="action")
    
    prompt = (
        f"Workers at {sc['company']} consider downing tools. "
        "What legal protection is granted to employees participating in a 'protected' strike under the Labour Relations Act?"
    )
    options = [
        "Employees cannot be dismissed for participating in the strike, and the employer cannot claim civil breach of contract damages.",
        "Employees are entitled to receive double their normal hourly wage while refusing to work.",
        "Employees are permitted to physically destroy company factory machinery without prosecution.",
        "The employer is forced to immediately appoint striking workers to the board of directors.",
    ]
    correct_idx = 0
    expl = "In a protected strike (one complying with Section 64 of the LRA), employees cannot be dismissed for striking, and participation does not constitute a delict or breach of contract. However, the 'no work, no pay' principle applies."
    points = [
        "Employees cannot be dismissed for striking (dismissal is automatically unfair).",
        "Immunity from civil damages claims for breach of employment contract.",
    ]
    return make_socio_question(
        "36_strikes_protected_vs_unprotected_criteria",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_protected_strikes_guarantee_double_wages_or_violence_immunity",
        diagram_spec=diag,
    )


def q37_strike_notice_compliance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="interest")
    
    prompt = (
        "Under Section 64 of the LRA, what mandatory procedural steps must a trade union complete before commencing a lawful, protected strike in the private sector?"
    )
    options = [
        "Refer the dispute to the CCMA/Bargaining Council, wait for conciliation to fail (or 30 days to elapse), and give at least 48 hours written notice to the employer.",
        "Simply walk out of the factory immediately without giving any advance warning to management.",
        "Publish an advertisement in a national newspaper 6 months before stopping work.",
        "Obtain written permission signed unanimously by all competitor company executives.",
    ]
    correct_idx = 0
    expl = "To be protected, the dispute must be referred to the CCMA or bargaining council; a 30-day conciliation period must lapse or deadlock certificate be issued; and the union must serve at least 48 hours written notice of the strike."
    points = [
        "Refer dispute to CCMA or relevant Bargaining Council for 30-day conciliation.",
        "Issue certificate of unresolved dispute and serve at least 48 hours written notice.",
    ]
    return make_socio_question(
        "37_strike_notice_and_section_64_compliance",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_unions_can_strike_without_ccma_referral_or_notice",
        diagram_spec=diag,
    )


def q38_go_slows(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="labour")
    
    prompt = (
        f"Rather than walking off the site, workers at {sc['company']} report for duty but deliberately operate at one-third of normal speed. "
        "What is a 'go-slow' in industrial relations, and in which sectors is it frequently observed?"
    )
    options = [
        "A form of industrial action where employees deliberately delay work progress to reduce productivity, often used where full strikes are legally restricted (essential services).",
        "A company wellness programme promoting mindful meditation during working hours.",
        "A mandatory speed limit enforced on forklifts operating in warehouse corridors.",
        "A formal training seminar designed to teach junior staff how to operate machinery.",
    ]
    correct_idx = 0
    expl = "A go-slow is an industrial action where employees deliberately reduce their work pace and output to apply pressure on the employer, often utilized where full strikes are banned or in essential services."
    points = [
        "Deliberate slowing down or delaying of work progress by workers.",
        "Aims to reduce productivity and pressure management without staging a full walkout.",
    ]
    return make_socio_question(
        "38_go_slows_deliberate_delay_and_essential_services",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_go_slow_with_forklift_speed_limits_or_wellness",
        diagram_spec=diag,
    )


def q39_lockout_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="action")
    
    prompt = (
        f"During deadlocked wage talks at {sc['company']}, executive management bars striking employees from entering factory gates. "
        "What is a 'lockout' in terms of the Labour Relations Act?"
    )
    options = [
        "An action by the employer preventing employees from entering the workplace to protect company property and compel workers to accept management proposals.",
        "An act of vandalism where striking workers weld factory gates shut.",
        "The permanent revocation of a company's commercial trading licence by CIPC.",
        "A police curfew imposed on suburban streets during municipal load reduction.",
    ]
    correct_idx = 0
    expl = "A lockout is an employer's legal recourse under the LRA to exclude workers from the workplace to protect assets, ensure the safety of non-striking staff, and compel acceptance of employer demands."
    points = [
        "Action taken by an employer excluding employees from the workplace premises.",
        "Used to protect equipment, prevent sabotage, and pressure unions into agreement.",
    ]
    return make_socio_question(
        "39_lockout_definition_and_employer_protection",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_lockout_with_vandalism_or_police_curfews",
        diagram_spec=diag,
    )


def q40_lockout_notice(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="action")
    
    prompt = (
        "When an employer intends to implement a lawful lockout under the Labour Relations Act, what advance statutory notice must be given?"
    )
    options = [
        "Employees and their trade union must be notified at least 48 hours in advance, in writing, of the intention to lock out.",
        "Zero notice is required; the gates may be padlocked at any time without warning.",
        "A verbal announcement made over the cafeteria intercom 10 minutes prior.",
        "Written notification submitted to the United Nations Security Council 30 days prior.",
    ]
    correct_idx = 0
    expl = "Under Section 64 of the LRA, employers must provide at least 48 hours written notice to the trade union or employees before commencing a lawful lockout."
    points = [
        "Requires at least 48 hours written notice before implementing the lockout.",
        "Notice must be delivered directly to the trade union or employees.",
    ]
    return make_socio_question(
        "40_lockout_procedural_forty_eight_hours_notice",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_employers_can_lockout_without_advance_written_notice",
        diagram_spec=diag,
    )


def q41_trade_union_definition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="labour")
    
    prompt = (
        "In South Africa, millions of workers contribute monthly membership subscriptions to employee associations. "
        "Which statement defines a 'trade union' under standard South African principles?"
    )
    options = [
        "An association formed by workers to represent, negotiate, and protect their rights and working conditions in the workplace.",
        "A private commercial bank established to issue vehicle loans to executive directors.",
        "A government department responsible for collecting personal income taxes.",
        "An association of corporate shareholders seeking to maximize annual dividend yields.",
    ]
    correct_idx = 0
    expl = "A trade union is an organized association of workers formed to protect and promote their common interests, negotiate remuneration and working conditions, and defend against unfair labour practices."
    points = [
        "Worker organisation formed to protect employee rights and improve conditions.",
        "Funded by membership dues to advocate for fair wages and safe workplaces.",
    ]
    return make_socio_question(
        "41_trade_union_definition_and_worker_representation",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_trade_union_with_commercial_banks_or_tax_authorities",
        diagram_spec=diag,
    )


def q42_shop_stewards(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="labour")
    
    prompt = (
        "Who represents unionized workers on the factory floor during day-to-day workplace grievances, and how are they appointed?"
    )
    options = [
        "Shop stewards, who are elected by fellow trade union members in the workplace to represent them in grievance and disciplinary procedures.",
        "Executive board directors appointed by the Chief Executive Officer.",
        "External private security guards hired on hourly contracts.",
        "Auditors assigned by the South African Revenue Service (SARS).",
    ]
    correct_idx = 0
    expl = "Shop stewards are workplace trade union representatives elected by employee members from among their colleagues to handle grievances, represent members at hearings, and monitor employer compliance with agreements."
    points = [
        "Shop stewards are democratically elected by trade union members.",
        "Represent fellow workers in disciplinary hearings, grievances, and safety panels.",
    ]
    return make_socio_question(
        "42_trade_union_shop_stewards_election_and_duties",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_shop_stewards_with_executive_directors_or_sars_auditors",
        diagram_spec=diag,
    )


def q43_union_role_poverty_jobs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="labour")
    
    prompt = (
        "Beyond individual enterprise grievances, what broader socio-economic roles do trade unions play in the South African economy?"
    )
    options = [
        "Advocating for the working class, fighting reckless retrenchments, campaigning for job creation, and demanding reasonable living wages.",
        "Eliminating all private property rights and closing down commercial banks.",
        "Prohibiting foreign businesses from investing capital in the manufacturing sector.",
        "Setting uniform prices for international airline tickets and petroleum imports.",
    ]
    correct_idx = 0
    expl = "Trade unions participate in national socio-economic policy discussions, advocating for poverty reduction, living wages, sustainable job creation, and resisting arbitrary mass retrenchments."
    points = [
        "Advocates for national poverty reduction and fair living wages.",
        "Challenges unjustified retrenchments and campaigns for sustainable job creation.",
    ]
    return make_socio_question(
        "43_trade_union_role_poverty_wages_job_creation",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_unions_exist_to_eliminate_all_private_property",
        diagram_spec=diag,
    )


def q44_union_functions_protection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="labour")
    
    prompt = (
        f"A worker at {sc['company']} was dismissed without a disciplinary hearing. "
        "Which core function does the trade union perform to assist this employee?"
    )
    options = [
        "Representing the employee in dispute resolution, challenging unfair dismissals, and providing legal support at the CCMA or Labour Court.",
        "Instructing the employee to break into the factory head office after midnight.",
        "Issuing an immediate commercial liquidation order against the entire company.",
        "Arranging for the employee to receive tax exemption certificates from the municipality.",
    ]
    correct_idx = 0
    expl = "Trade unions protect members against unfair labour practices, provide representation at hearings, and take legal action on their behalf before dispute resolution bodies such as the CCMA."
    points = [
        "Defends workers against unfair dismissals and unfair labour practices.",
        "Provides legal representation at disciplinary hearings, CCMA, and Labour Court.",
    ]
    return make_socio_question(
        "44_trade_union_functions_unfair_dismissals_disputes",
        seed, prompt, options, correct_idx, expl, points,
        "suggests_criminal_burglary_as_a_trade_union_function",
        diagram_spec=diag,
    )


def q45_workplace_forums(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="workplace")
    
    prompt = (
        "In a workplace employing more than 100 workers, employees establish an internal committee to meet regularly with management. "
        "What is a 'workplace forum' under the Labour Relations Act, and what is its role?"
    )
    options = [
        "An employee committee designed to promote worker participation, consultation, and joint decision-making on operational matters (excluding wages).",
        "A political rally organized to campaign for municipal election candidates.",
        "A court tribunal that has the legal power to sentence convicted criminals to prison.",
        "An auction room where redundant company office desks and chairs are sold.",
    ]
    correct_idx = 0
    expl = "A workplace forum is an employee-management committee established under the LRA to foster joint decision-making, consultation on restructuring, health and safety, and operational efficiency (wages are reserved for collective bargaining)."
    points = [
        "Employee committee established to foster workplace democracy and consultation.",
        "Focuses on joint decision-making regarding restructuring, safety, and training.",
    ]
    return make_socio_question(
        "45_workplace_forums_structure_and_joint_decisions",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_workplace_forums_with_political_rallies_or_court_tribunals",
        diagram_spec=diag,
    )


def q46_ccma_functions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="ccma")
    
    prompt = (
        "An unresolved workplace wage dispute is referred to an independent statutory body established by the LRA. "
        "What does 'CCMA' stand for, and what are its primary statutory functions in labour disputes?"
    )
    options = [
        "Commission for Conciliation, Mediation and Arbitration; it resolves labour disputes impartially through conciliation, mediation, and binding arbitration.",
        "Central Council for Mining Assets; it evaluates mineral export licenses.",
        "Chamber of Commerce and Marketing Alliances; it coordinates trade fairs.",
        "Corporate Committee for Monetary Assets; it prints South African banknotes.",
    ]
    correct_idx = 0
    expl = "The CCMA is an independent dispute resolution body that facilitates conciliation and mediation between disputing employers and workers, issuing arbitration awards when disputes remain unresolved."
    points = [
        "Commission for Conciliation, Mediation and Arbitration (CCMA).",
        "Impartially facilitates dispute resolution through conciliation, mediation, and arbitration.",
    ]
    return make_socio_question(
        "46_ccma_conciliation_mediation_and_arbitration",
        seed, prompt, options, correct_idx, expl, points,
        "incorrectly_expands_ccma_acronym_and_statutory_role",
        diagram_spec=diag,
    )


def q47_labour_court_roles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_industrial_relations_escalation_flowchart_svg(seed, highlight="rights")
    
    prompt = (
        "When a dispute involves the interpretation of employment legislation, unfair retrenchments, or urgent strike interdicts, which judicial body adjudicates?"
    )
    options = [
        "The Labour Court and Labour Appeal Court, which have statutory jurisdiction equivalent to the High Court over labour law matters.",
        "The Small Claims Court, which resolves consumer furniture purchase complaints.",
        "The Traditional Tribal Council, which manages rural communal livestock grazing.",
        "The Competition Commission, which reviews retail supermarket pricing mergers.",
    ]
    correct_idx = 0
    expl = "The Labour Court and Labour Appeal Court are specialized judicial bodies established under the LRA with High Court status to adjudicate rights disputes, interdict unlawful strikes, and interpret labour law."
    points = [
        "Specialized Labour Court and Labour Appeal Court established under LRA.",
        "Adjudicates legal rights disputes, unfair dismissals, and grants urgent strike interdicts.",
    ]
    return make_socio_question(
        "47_labour_court_and_appeal_court_adjudication",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_labour_court_with_small_claims_or_traditional_councils",
        diagram_spec=diag,
    )


def q48_nedlac_social_dialogue(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diag = build_socio_economic_impact_radar_svg(seed)
    
    prompt = (
        "At a national level, organised business, labour federations, and government convene at NEDLAC. "
        "What is the statutory role of the National Economic Development and Labour Council (NEDLAC) in South Africa?"
    )
    options = [
        "To provide a social dialogue forum where organised business, labour, community, and government negotiate economic, labour, and development policies.",
        "To enforce criminal arrest warrants against unlicensed street vendors.",
        "To issue commercial bank credit cards to corporate executive directors.",
        "To manage day-to-day operations of municipal water treatment plants.",
    ]
    correct_idx = 0
    expl = "NEDLAC brings together government, organized business, organized labour, and community representatives to negotiate economic policies, draft labour legislation, and build consensus on social challenges."
    points = [
        "Tripartite forum uniting government, organised business, organised labour, and communities.",
        "Negotiates national economic, labour, and social development policies.",
    ]
    return make_socio_question(
        "48_nedlac_tripartite_policy_formulation",
        seed, prompt, options, correct_idx, expl, points,
        "confuses_nedlac_with_criminal_police_enforcement",
        diagram_spec=diag,
    )


def q49_csi_wellness_support(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_socio_economic_impact_radar_svg(seed, highlight="skills")
    
    prompt = (
        f"{sc['company']} establishes workplace wellness clinics offering free HIV/AIDS testing, mental health counselling, and adult literacy classes. "
        "How do proactive corporate wellness and education initiatives assist businesses in mitigating broader socio-economic challenges?"
    )
    options = [
        "They reduce employee absenteeism, improve workforce productivity, lower turnover, and uplift the broader community sustainably.",
        "They legally permit the enterprise to pay staff below the statutory minimum wage rate.",
        "They permanently exempt the business from complying with the Basic Conditions of Employment Act.",
        "They guarantee that enterprise competitors will immediately declare bankruptcy.",
    ]
    correct_idx = 0
    expl = "Workplace wellness and adult literacy programs directly combat illiteracy, disease, and stress. Healthy, literate employees are more productive, suffer fewer sick days, and build positive community ties."
    points = [
        "Reduces absenteeism and enhances employee physical and mental well-being.",
        "Improves factory productivity and strengthens community goodwill sustainably.",
    ]
    return make_socio_question(
        "49_csi_workplace_wellness_and_socio_economic_support",
        seed, prompt, options, correct_idx, expl, points,
        "assumes_wellness_programs_exempt_firms_from_minimum_wage_laws",
        diagram_spec=diag,
    )


def q50_master_case_evaluation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(SA_SOCIO_ECONOMIC_SCENARIOS)
    diag = build_industrial_relations_escalation_flowchart_svg(seed)
    
    prompt = (
        f"At {sc['company']} in {sc['city']}, management faces {sc['issue']}, while employees consider {sc['labour_action']}. "
        "To safeguard the business's long-term sustainability while complying with South African law, which integrated response should management take?"
    )
    options = [
        "Enforce registered intellectual property rights against infringers, engage in transparent CCMA conciliation with the union, and invest in worker skills development.",
        "Hire armed private mercenaries to assault striking workers and burn down competing manufacturing facilities.",
        "Shut down all operations immediately and surrender all corporate bank assets to trade union officials.",
        "Ignore all labour laws and dismiss 100% of the workforce without notice or severance pay.",
    ]
    correct_idx = 0
    expl = "A sustainable, lawful response integrates rigorous IP protection (patents, copyright, trademarks), constructive collective bargaining via statutory dispute resolution channels (CCMA), and skills development."
    points = [
        "Enforce intellectual property protections legally to protect commercial revenue.",
        "Engage in structured dispute resolution via CCMA and invest in human capital.",
    ]
    return make_socio_question(
        "50_master_industrial_relations_and_socio_economic_case",
        seed, prompt, options, correct_idx, expl, points,
        "advocates_unlawful_violence_or_abrupt_capitulation_over_statutory_due_process",
        diagram_spec=diag,
    )


# ---------------------------------------------------------------------------
# Registry Export for Archetypes 26-50
# ---------------------------------------------------------------------------

BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_copyright_duration_and_infringement_remedies": q26_copyright_duration,
    "27_patent_definition_and_novel_invention": q27_patent_definition,
    "28_patent_duration_twenty_years_limitation": q28_patent_duration,
    "29_trademark_definition_and_brand_symbols": q29_trademark_definition,
    "30_trademark_renewal_ten_years_indefinite": q30_trademark_renewal,
    "31_comparative_ip_solutions_selection": q31_comparative_ip,
    "32_anti_piracy_operational_and_legal_strategies": q32_anti_piracy_strategies,
    "33_industrial_relations_definition_and_parties": q33_industrial_relations_definition,
    "34_labour_relations_act_purpose_and_governance": q34_lra_purpose,
    "35_lra_collective_bargaining_framework": q35_lra_collective_bargaining,
    "36_strikes_protected_vs_unprotected_criteria": q36_strikes_protected_vs_unprotected,
    "37_strike_notice_and_section_64_compliance": q37_strike_notice_compliance,
    "38_go_slows_deliberate_delay_and_essential_services": q38_go_slows,
    "39_lockout_definition_and_employer_protection": q39_lockout_definition,
    "40_lockout_procedural_forty_eight_hours_notice": q40_lockout_notice,
    "41_trade_union_definition_and_worker_representation": q41_trade_union_definition,
    "42_trade_union_shop_stewards_election_and_duties": q42_shop_stewards,
    "43_trade_union_role_poverty_wages_job_creation": q43_union_role_poverty_jobs,
    "44_trade_union_functions_unfair_dismissals_disputes": q44_union_functions_protection,
    "45_workplace_forums_structure_and_joint_decisions": q45_workplace_forums,
    "46_ccma_conciliation_mediation_and_arbitration": q46_ccma_functions,
    "47_labour_court_and_appeal_court_adjudication": q47_labour_court_roles,
    "48_nedlac_tripartite_policy_formulation": q48_nedlac_social_dialogue,
    "49_csi_workplace_wellness_and_socio_economic_support": q49_csi_wellness_support,
    "50_master_industrial_relations_and_socio_economic_case": q50_master_case_evaluation,
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())

"""Grade 10 Business Studies - Term 2 - Topic 19: Entrepreneurial qualities.
Archetypes 26 to 50.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 4/06. Entrepreneurial qualities.md
- CAPS Term 2 Business Studies Curriculum Requirements

Strict Standards:
- Subskills 26-50 with semantic IDs
- Zero synthetic shims
- Zero diagram description leaks
- 6-pillar generator contract
- File size strictly < 1500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict

from .entrepreneurial_qualities_common import (
    build_economic_multiplier_ripple_svg,
    build_entrepreneur_vs_intrapreneur_matrix_svg,
    build_entrepreneurial_traits_radar_svg,
    make_entrepreneur_question,
    pick_entrepreneur_profile,
)


def generate_archetype_26(seed: int) -> Dict[str, Any]:
    """26_distinction_entrepreneur_vs_intrapreneur_risk_profile: Entrepreneur vs Intrapreneur - Risk profile."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "26_distinction_entrepreneur_vs_intrapreneur_risk_profile"

    prompt = (
        f"In Business Studies, a key distinction is drawn between an entrepreneur like {profile['name']} "
        "and an 'intrapreneur' working inside a large corporation. What is the fundamental difference regarding PERSONAL FINANCIAL RISK?"
    )
    options = [
        "An entrepreneur bears 100% personal financial risk of business failure; an intrapreneur innovates inside an existing company without risking personal capital.",
        "An intrapreneur bears personal financial losses, while the entrepreneur receives a guaranteed monthly government salary.",
        "Both roles carry zero financial risk under South African commercial law.",
        "An intrapreneur must surrender all personal residential property to the employer upon taking up the position.",
    ]
    expl = "Entrepreneurs invest their own funds and assume direct financial loss if the venture fails. Intrapreneurs innovate using corporate capital, shielded from personal bankruptcy."
    schema = [
        "Differentiate personal financial risk profiles of entrepreneurs vs intrapreneurs",
        "Explain how intrapreneurs utilize corporate resources without personal capital liability",
    ]
    diag = build_entrepreneur_vs_intrapreneur_matrix_svg(seed, "ENTREPRENEUR")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_intrapreneur_risk_difference", diag, "medium", "Understanding")


def generate_archetype_27(seed: int) -> Dict[str, Any]:
    """27_distinction_entrepreneur_vs_intrapreneur_resource_ownership: Entrepreneur vs Intrapreneur - Resource ownership and rewards."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "27_distinction_entrepreneur_vs_intrapreneur_resource_ownership"

    prompt = (
        "How do the REWARD STRUCTURE and RESOURCE OWNERSHIP differ between an entrepreneur and an intrapreneur?"
    )
    options = [
        "The entrepreneur owns the enterprise assets and claims all residual net profits; the intrapreneur utilizes company assets and is rewarded through salaries, bonuses, and career promotions.",
        "The intrapreneur takes ownership of all company patents and keeps all retail sales revenue.",
        "The entrepreneur is paid an hourly minimum wage by the Department of Labour.",
        "There is no difference: both own equal shares in the Johannesburg Stock Exchange.",
    ]
    expl = "Entrepreneurs retain equity ownership and claim residual profits. Intrapreneurs do not own the venture assets; they receive contractual compensation (salary, bonus, incentives)."
    schema = [
        "Contrast reward structures: net profit equity vs salary and corporate bonuses",
        "Clarify ownership of assets in entrepreneurial vs intrapreneurial ventures",
    ]
    diag = build_entrepreneur_vs_intrapreneur_matrix_svg(seed, "INTRAPRENEUR")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_intrapreneur_rewards", diag, "medium", "Understanding")


def generate_archetype_28(seed: int) -> Dict[str, Any]:
    """28_intrapreneurship_corporate_innovation_benefits: Benefits of fostering intrapreneurship inside corporations."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "28_intrapreneurship_corporate_innovation_benefits"

    prompt = (
        "Why do leading South African corporations actively cultivate 'intrapreneurship' among their existing workforce?"
    )
    options = [
        "It fosters internal innovation, accelerates new product development, keeps the company competitive, and prevents talented employees from leaving to start rival firms.",
        "It eliminates the need for the company to comply with the Basic Conditions of Employment Act.",
        "It allows the corporation to stop paying dividends to institutional shareholders.",
        "It replaces the need for keeping financial accounting records.",
    ]
    expl = "Encouraging intrapreneurship drives internal innovation, develops new revenue streams, enhances agility, and retains creative employees within the corporate ecosystem."
    schema = [
        "Explain commercial advantages of fostering internal corporate intrapreneurship",
        "Link intrapreneurship to employee retention and continuous innovation",
    ]
    diag = build_entrepreneur_vs_intrapreneur_matrix_svg(seed, "INTRAPRENEUR")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_intrapreneurship_benefits", diag, "easy", "Understanding")


def generate_archetype_29(seed: int) -> Dict[str, Any]:
    """29_entrepreneurial_skills_strategic_planning: Core entrepreneurial skills - Strategic planning."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "29_entrepreneurial_skills_strategic_planning"

    prompt = (
        f"In developing '{profile['venture']}', {profile['name']} crafted a 5-year strategic roadmap, "
        "identified competitive threats, and set measurable milestones for entering new provincial markets. "
        "Which essential entrepreneurial skill is being demonstrated?"
    )
    options = [
        "Strategic planning and long-term vision formulation.",
        "Impulsive day-to-day reactionary firefighting.",
        "Short-term petty cash administration.",
        "Passive compliance with competitor pricing.",
    ]
    expl = "Strategic planning involves mapping long-term vision into actionable goals, evaluating environmental risks, and aligning organizational resources to achieve competitive advantage."
    schema = [
        "Identify strategic planning as a fundamental entrepreneurial capability",
        "Distinguish strategic foresight from short-term ad-hoc decision-making",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "LEADERSHIP")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_strategic_planning_skill", diag, "easy", "Understanding")


def generate_archetype_30(seed: int) -> Dict[str, Any]:
    """30_entrepreneurial_skills_financial_acumen: Core entrepreneurial skills - Financial acumen and cash control."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "30_entrepreneurial_skills_financial_acumen"

    prompt = (
        f"Why is sound financial management acumen (understanding cash flow, break-even thresholds, and unit costs) "
        f"indispensable for {profile['name']} when growing '{profile['venture']}'?"
    )
    options = [
        "Because lack of financial control and cash flow mismanagement are the leading causes of startup failure, even for businesses with great products.",
        "Because financial statements are only examined when a business enters liquidation.",
        "Because commercial banks automatically pay all operating expenses for new businesses.",
        "Because private company founders are legally barred from calculating unit margins.",
    ]
    expl = "Financial acumen is crucial because cash flow insolvency is the primary cause of small business failure. Entrepreneurs must understand margins, break-even, and working capital."
    schema = [
        "Explain importance of financial acumen and cash flow control in entrepreneurship",
        "Identify financial mismanagement as a primary cause of small venture failure",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "RISK")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_financial_acumen_importance", diag, "medium", "Understanding")


def generate_archetype_31(seed: int) -> Dict[str, Any]:
    """31_entrepreneurial_skills_technical_and_production_competence: Technical and operational competence."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "31_entrepreneurial_skills_technical_and_production_competence"

    prompt = (
        f"In operating within {profile['industry']}, how does having deep technical and operational knowledge "
        f"empower {profile['name']} as an entrepreneur?"
    )
    options = [
        "It enables the founder to evaluate equipment quality, oversee manufacturing standards, and troubleshoot operational bottlenecks accurately.",
        "It eliminates the need to recruit any specialized technicians or machine operators.",
        "It exempts the business from national occupational health and safety inspections.",
        "It ensures that competitors cannot sell similar products legally.",
    ]
    expl = "Technical and operational skills allow the entrepreneur to understand product design, maintain quality standards, choose appropriate machinery, and guide workers effectively."
    schema = [
        "Demonstrate role of technical and production competence in operational oversight",
        "Link technical understanding to quality control and efficiency improvements",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "FLEXIBILITY")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_technical_competence", diag, "medium", "Applying")


def generate_archetype_32(seed: int) -> Dict[str, Any]:
    """32_entrepreneurial_skills_marketing_and_negotiation: Marketing, negotiation, and closing commercial deals."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "32_entrepreneurial_skills_marketing_and_negotiation"

    prompt = (
        f"When negotiating wholesale terms with major national supermarkets, {profile['name']} successfully secured prime eye-level shelf space "
        "and negotiated 30-day payment terms while defending product profit margins. Which entrepreneurial skill set was exercised?"
    )
    options = [
        "Persuasive marketing, commercial negotiation, and deal-closing skills.",
        "Passive acceptance of unfavourable retail distribution terms.",
        "Aggressive litigation in the Constitutional Court.",
        "Threatening to disclose confidential competitor trade secrets.",
    ]
    expl = "Entrepreneurs rely on marketing and negotiation skills to secure favourable contracts, establish distribution channels, and protect profitability when dealing with powerful buyers."
    schema = [
        "Identify commercial negotiation and marketing skills in securing retail contracts",
        "Demonstrate persuasive communication in business transactions",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "AMBITION")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_negotiation_skills", diag, "easy", "Applying")


def generate_archetype_33(seed: int) -> Dict[str, Any]:
    """33_entrepreneurial_skills_human_relations_and_networking: Human relations, networking, and social capital."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "33_entrepreneurial_skills_human_relations_and_networking"

    prompt = (
        f"Throughout the growth of '{profile['venture']}', the founder built active relationships with industry mentors, "
        "banking executives, raw material farmers, and community leaders. How does professional networking create competitive advantages for an entrepreneur?"
    )
    options = [
        "It builds valuable social capital, surfaces new commercial opportunities, facilitates funding, and establishes collaborative partnerships.",
        "It allows the business to form illegal price-fixing cartels to manipulate wholesale prices.",
        "It replaces the need to pay for delivered goods and services.",
        "It guarantees that the enterprise is exempt from South African labour laws.",
    ]
    expl = "Networking builds social capital and trust networks that unlock funding opportunities, partnerships, customer referrals, and expert mentorship."
    schema = [
        "Explain role of professional networking and social capital in venture growth",
        "Distinguish ethical networking from anti-competitive collusion",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "LEADERSHIP")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_networking_value", diag, "medium", "Understanding")


def generate_archetype_34(seed: int) -> Dict[str, Any]:
    """34_role_in_economy_job_creation_and_unemployment: Role in economy - Direct and indirect job creation."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "34_role_in_economy_job_creation_and_unemployment"

    prompt = (
        f"'{profile['venture']}' began with 2 workers and currently employs 85 full-time staff in {profile['city']}, "
        "while supporting dozens of local agricultural suppliers. How does this growth directly benefit the South African macro-economy?"
    )
    options = [
        "It creates sustainable employment, reduces youth unemployment rates, and provides household income that alleviates poverty.",
        "It eliminates the need for commercial banks to operate branches in the province.",
        "It transfers all provincial tax authority to the private enterprise.",
        "It allows the national government to cancel all public health programmes.",
    ]
    expl = "Entrepreneurs are the primary engine of job creation in South Africa, providing wages, skill training, and livelihood security that combat unemployment and poverty."
    schema = [
        "Identify job creation as a fundamental macro-economic contribution of entrepreneurship",
        "Link employment growth to poverty reduction and household income expansion",
    ]
    diag = build_economic_multiplier_ripple_svg(seed, "JOB")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_job_creation_role", diag, "easy", "Understanding")


def generate_archetype_35(seed: int) -> Dict[str, Any]:
    """35_role_in_economy_gdp_growth_and_wealth_generation: Role in economy - GDP growth and wealth creation."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "35_role_in_economy_gdp_growth_and_wealth_generation"

    prompt = (
        "How does the successful establishment of new entrepreneurial ventures contribute directly to South Africa's Gross Domestic Product (GDP)?"
    )
    options = [
        "By transforming raw materials into valuable finished goods and services, expanding total national economic output and generating new wealth.",
        "By artificially increasing the physical number of banknotes printed by the central bank.",
        "By restricting consumer spending exclusively to imported foreign goods.",
        "By replacing commercial manufacturing with informal bartering systems.",
    ]
    expl = "GDP measures total monetary value of finished goods and services. Entrepreneurs combine factors of production to produce goods, directly expanding GDP output and wealth."
    schema = [
        "Explain contribution of entrepreneurial output to Gross Domestic Product (GDP)",
        "Define wealth creation through value-adding production and transformation",
    ]
    diag = build_economic_multiplier_ripple_svg(seed, "GDP")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_gdp_contribution", diag, "medium", "Understanding")


def generate_archetype_36(seed: int) -> Dict[str, Any]:
    """36_role_in_economy_fostering_innovation_and_competition: Fostering innovation, modern technology, and healthy competition."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "36_role_in_economy_fostering_innovation_and_competition"

    prompt = (
        f"When innovative startups enter {profile['industry']}, established monopoly corporations are compelled to improve customer service, "
        "adopt cleaner technology, and lower inflated prices. What broader economic benefit does entrepreneurship provide here?"
    )
    options = [
        "It stimulates healthy market competition, prevents monopolistic exploitation, and drives technological modernization across the economy.",
        "It forces all established businesses into immediate liquidation.",
        "It guarantees that all goods are distributed for free by the state.",
        "It eliminates consumer choice by forcing everyone to buy from one startup.",
    ]
    expl = "Entrepreneurial entry challenges sluggish incumbents, driving competitive pricing, service improvements, and technological modernization that benefit consumers."
    schema = [
        "Explain how entrepreneurship stimulates competition and curbs monopolistic pricing",
        "Identify innovation and technological modernization as broader economic gains",
    ]
    diag = build_economic_multiplier_ripple_svg(seed, "VENTURE")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_competition_and_innovation", diag, "medium", "Analyzing")


def generate_archetype_37(seed: int) -> Dict[str, Any]:
    """37_role_in_economy_local_community_empowerment: Community empowerment and local multiplier effect."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "37_role_in_economy_local_community_empowerment"

    prompt = (
        f"'{profile['venture']}' sources 80% of its raw supplies from local smallholders in {profile['city']}, "
        "funds a community computer laboratory, and trains local school-leavers. What is this positive socio-economic phenomenon called?"
    )
    options = [
        "The local economic multiplier effect and corporate community empowerment.",
        "Unlawful diversion of company assets to non-shareholders.",
        "Compulsory nationalization mandated by municipal bylaws.",
        "Anticompetitive market distortion under the Competition Act.",
    ]
    expl = "Local sourcing and community development generate a multiplier effect: money circulates locally, stimulating secondary small businesses and raising community living standards."
    schema = [
        "Identify community empowerment and local economic multiplier effect",
        "Demonstrate positive secondary impacts of local sourcing and skill development",
    ]
    diag = build_economic_multiplier_ripple_svg(seed, "SPEND")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_community_multiplier_effect", diag, "easy", "Understanding")


def generate_archetype_38(seed: int) -> Dict[str, Any]:
    """38_role_in_economy_infrastructure_and_tax_contributions: Contributing to tax revenue and public infrastructure."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "38_role_in_economy_infrastructure_and_tax_contributions"

    prompt = (
        f"As '{profile['venture']}' expands, it pays corporate income tax, remits VAT, and collects PAYE from its workforce for SARS. "
        "How do these entrepreneurial tax contributions support national development in South Africa?"
    )
    options = [
        "They generate fiscal revenue used by the state to fund public schools, hospitals, roads, water infrastructure, and social grants.",
        "They are placed into secret private bank accounts of municipal city managers.",
        "They exempt private companies from obeying national environmental regulations.",
        "They are returned to the business as unrestricted luxury travel allowances.",
    ]
    expl = "Commercial enterprises fund state expenditure through corporate taxes, VAT, and employee payroll taxes, financing hospitals, roads, schools, and social security."
    schema = [
        "Explain role of entrepreneurial tax revenues in financing public infrastructure and services",
        "Link formal business compliance to sovereign state fiscal capacity",
    ]
    diag = build_economic_multiplier_ripple_svg(seed, "TAX")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_tax_contribution_role", diag, "easy", "Understanding")


def generate_archetype_39(seed: int) -> Dict[str, Any]:
    """39_case_study_basetsana_kumalo_media_venture: CAPS Case Study - Basetsana Kumalo's media enterprise."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "39_case_study_basetsana_kumalo_media_venture"

    prompt = (
        "In the CAPS Business Studies case study on Basetsana Kumalo, she transitioned from selling sandwiches at weekend soccer matches "
        "to pitching SABC executive Zwelake Sisulu to produce 'Top Billing' independently under her own production company. "
        "Which TWO entrepreneurial qualities are most vividly highlighted by this pivotal career move?"
    )
    options = [
        "Ambition to reach high goals and calculated risk-taking in pursuing an independent production contract.",
        "Risk aversion and fear of leaving state television employment.",
        "Complacency with temporary beauty pageant titles.",
        "Reluctance to take responsibility for business operations.",
    ]
    expl = "Kumalo's bold proposal to take over production independently exhibited ambitious long-term vision combined with calculated risk-taking to establish an enduring enterprise."
    schema = [
        "Analyze Basetsana Kumalo CAPS case study regarding ambition and calculated risk-taking",
        "Identify qualities that enable entrepreneurs to transition from small beginnings to major enterprises",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "AMBITION")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_kumalo_case_analysis", diag, "medium", "Analyzing")


def generate_archetype_40(seed: int) -> Dict[str, Any]:
    """40_case_study_herman_mashaba_black_like_me: South African Case Study - Herman Mashaba (Black Like Me)."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "40_case_study_herman_mashaba_black_like_me"

    prompt = (
        "In 1985, Herman Mashaba resigned from a secure sales job during apartheid restrictions to start 'Black Like Me Hair Cosmetics', "
        "investing borrowed capital. When an arson fire gutted the factory in 1993, he rebuilt operations within weeks. "
        "Which primary quality ensured the survival of the enterprise following the factory fire?"
    )
    options = [
        "Unshakeable perseverance and willpower to overcome catastrophic obstacles.",
        "Giving up immediately and declaring bankruptcy.",
        "Blaming employees and discontinuing hair care production.",
        "Refusing to take calculated commercial risks.",
    ]
    expl = "Rebuilding a destroyed factory demonstrates extraordinary perseverance, willpower to overcome obstacles, and commitment to the business vision."
    schema = [
        "Evaluate Herman Mashaba case study demonstrating perseverance and resilience",
        "Connect post-crisis recovery to entrepreneurial willpower and commitment",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "PERSEVERANCE")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_mashaba_case_analysis", diag, "medium", "Analyzing")


def generate_archetype_41(seed: int) -> Dict[str, Any]:
    """41_case_study_dr_judy_dlamini_medical_and_retail: South African Case Study - Dr. Judy Dlamini (Mbekani Group)."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "41_case_study_dr_judy_dlamini_medical_and_retail"

    prompt = (
        "Dr. Judy Dlamini practiced as a medical doctor before completing a business degree (MBA) and founding the Mbekani Group, "
        "expanding into occupational health clinics, medical equipment logistics, and luxury fashion retail. "
        "Which entrepreneurial quality is most prominently demonstrated by her career evolution?"
    )
    options = [
        "Continuous learning, updating knowledge, and building management leadership skills across diverse commercial sectors.",
        "Inability to focus on a single career path due to poor self-discipline.",
        "Refusal to adapt to modern business principles.",
        "Dependence on government welfare programmes for venture survival.",
    ]
    expl = "Dr. Dlamini exemplifies continuous learning, professional development, and versatile management leadership, combining clinical insight with commercial strategy."
    schema = [
        "Analyze Dr. Judy Dlamini case study regarding continuous learning and management acumen",
        "Illustrate cross-sector entrepreneurial diversification and lifelong education",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "LEADERSHIP")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_dlamini_case_analysis", diag, "medium", "Analyzing")


def generate_archetype_42(seed: int) -> Dict[str, Any]:
    """42_case_study_evaluating_entrepreneurial_weaknesses: Evaluating entrepreneurial weaknesses in case scenarios."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "42_case_study_evaluating_entrepreneurial_weaknesses"

    prompt = (
        f"A scenario describes an entrepreneur who has brilliant creative ideas, but refuses to keep accounting records, "
        "arrives late for client meetings, shouts at employees, and quits projects whenever an obstacle arises. "
        "Which critical entrepreneurial qualities are DEFICIENT in this individual?"
    )
    options = [
        "Management skills, professional commitment, perseverance, and emotional self-control.",
        "Ambition and creative imagination.",
        "Desire for self-employment.",
        "Ability to spot commercial opportunities.",
    ]
    expl = "Ideas alone do not create success. Without management discipline, emotional resilience, perseverance, and dedication, ventures quickly collapse."
    schema = [
        "Critically evaluate deficiencies in entrepreneurial qualities from a case scenario",
        "Differentiate ideation capability from operational and emotional discipline",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "COMMITMENT")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_evaluating_entrepreneurial_weaknesses", diag, "medium", "Evaluating")


def generate_archetype_43(seed: int) -> Dict[str, Any]:
    """43_case_study_remediating_poor_risk_management: Remediation - Correcting reckless risk-taking."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "43_case_study_remediating_poor_risk_management"

    prompt = (
        f"An aspiring entrepreneur gambled R200,000 on imported stock without checking whether local consumers wanted the product, "
        "resulting in total financial loss. What recommendation should a business mentor provide to instill CALCULATED risk-taking?"
    )
    options = [
        "Conduct thorough market research, analyze break-even thresholds, test small sample batches first, and maintain financial contingency reserves.",
        "Double the next investment immediately using high-interest payday loans to recoup losses.",
        "Give up entrepreneurship forever because risk-taking cannot be learned.",
        "Conceal the financial loss from SARS and change the company name.",
    ]
    expl = "Calculated risk-taking requires pre-testing, rigorous feasibility research, break-even analysis, and maintaining contingency reserves to absorb unforeseen hiccups."
    schema = [
        "Formulate corrective recommendations to transition from reckless speculation to calculated risk-taking",
        "Apply feasibility testing and contingency reserves to entrepreneurial risk management",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "RISK")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_remediating_risk_behaviour", diag, "medium", "Evaluating")


def generate_archetype_44(seed: int) -> Dict[str, Any]:
    """44_case_study_remediating_lack_of_perseverance: Remediation - Overcoming lack of perseverance."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "44_case_study_remediating_lack_of_perseverance"

    prompt = (
        "A young entrepreneur shut down a bakery venture after two weeks because three customers complained about overcooked bread. "
        "How can this entrepreneur develop the essential quality of PERSEVERANCE?"
    )
    options = [
        "Adopt a growth mindset, treat customer feedback as valuable diagnostic data to refine recipes, and persist through early startup learning curves.",
        "Sue the three customers for defamation of business character in the High Court.",
        "Switch immediately to diamond mining where customers never complain about baking.",
        "Refuse to sell bread to anyone who expresses an opinion.",
    ]
    expl = "Developing perseverance involves seeing feedback as constructive input to correct mistakes, recognizing that startup success requires overcoming early difficulties."
    schema = [
        "Recommend strategies to foster entrepreneurial perseverance and resilience",
        "Reframe customer criticism as valuable input for continuous product improvement",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "PERSEVERANCE")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_developing_perseverance", diag, "medium", "Evaluating")


def generate_archetype_45(seed: int) -> Dict[str, Any]:
    """45_case_study_remediating_authoritarian_leadership: Remediation - Improving leadership and team delegation."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "45_case_study_remediating_authoritarian_leadership"

    prompt = (
        f"A business founder is exhausted working 18 hours daily because they refuse to delegate any decisions, "
        "insult staff who make minor errors, and experience 60% annual employee turnover. What leadership reform is urgent?"
    )
    options = [
        "Transition to participative leadership: empower qualified staff through delegation, listen to team insights, and establish a supportive culture that reduces turnover.",
        "Install hidden CCTV cameras in employee bathrooms to increase supervisory pressure.",
        "Fire all remaining employees and operate the entire factory with zero workers.",
        "Increase working hours to 22 hours per day without sleep.",
    ]
    expl = "Effective leadership requires empowering teams through delegation, active listening, and constructive coaching, preventing founder burnout and retaining skilled staff."
    schema = [
        "Identify flaws of autocratic micromanagement in entrepreneurial ventures",
        "Propose participative leadership, delegation, and supportive team culture as corrective measures",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "LEADERSHIP")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_remediating_leadership_style", diag, "hard", "Evaluating")


def generate_archetype_46(seed: int) -> Dict[str, Any]:
    """46_self_assessment_personal_entrepreneurial_audit: Self-assessment - Conducting a personal entrepreneurial audit."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "46_self_assessment_personal_entrepreneurial_audit"

    prompt = (
        "Before investing life savings into a commercial startup, why should an aspiring entrepreneur conduct an honest "
        "SELF-ASSESSMENT of their personal qualities and skills?"
    )
    options = [
        "To objectively identify personal strengths, acknowledge skill gaps, and determine whether they have the resilience, commitment, and capabilities required for business ownership.",
        "To satisfy a municipal legal requirement that only individuals with 100% perfect scores may register a business.",
        "To prove that they will never need to hire outside specialists or managers.",
        "To guarantee that commercial banks will waive all loan interest payments.",
    ]
    expl = "Personal self-assessment allows prospective entrepreneurs to evaluate their temperament, identify blind spots, and arrange training or partnerships to complement weaknesses."
    schema = [
        "Explain purpose of personal entrepreneurial self-assessment prior to venture launch",
        "Identify role of self-awareness in mitigating personal risk and forming balanced teams",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "RESPONSIBILITY")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_self_assessment_purpose", diag, "medium", "Understanding")


def generate_archetype_47(seed: int) -> Dict[str, Any]:
    """47_self_assessment_swot_of_personal_qualities: Applying personal SWOT analysis to entrepreneurial development."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "47_self_assessment_swot_of_personal_qualities"

    prompt = (
        "When performing a PERSONAL SWOT analysis to assess entrepreneurial readiness, "
        "which of the following represents a PERSONAL INTERNAL WEAKNESS that an individual can address through education?"
    )
    options = [
        "Lack of formal financial bookkeeping skills and difficulty interpreting cash flow statements.",
        "A sudden economic recession curbing consumer disposable income in South Africa.",
        "Strict statutory environmental regulations enacted by Parliament.",
        "An unexpected municipal power blackout disrupting the neighbourhood.",
    ]
    expl = "Personal strengths and weaknesses are internal and controllable attributes (e.g. accounting knowledge, negotiation skills). Macro recessions and blackouts are external threats."
    schema = [
        "Distinguish internal personal weaknesses from external macro-environmental threats",
        "Apply SWOT methodology to individual entrepreneurial skill development",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "ADAPT")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_personal_swot_internal_external", diag, "medium", "Applying")


def generate_archetype_48(seed: int) -> Dict[str, Any]:
    """48_overcoming_fear_of_failure_and_mindset_shift: Overcoming fear of failure and developing an entrepreneurial mindset."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "48_overcoming_fear_of_failure_and_mindset_shift"

    prompt = (
        "Many prospective South African entrepreneurs never launch their business ideas because of an intense FEAR OF FAILURE. "
        "What fundamental mindset shift enables successful entrepreneurs to overcome this psychological barrier?"
    )
    options = [
        "Viewing failure not as a shameful permanent defeat, but as an essential learning experience that provides data to improve future decisions.",
        "Believing that failure will lead to immediate criminal prosecution by the government.",
        "Ignoring all business risks and blindly hoping that everything will turn out perfectly.",
        "Waiting until all economic, political, and social uncertainty has permanently disappeared.",
    ]
    expl = "Entrepreneurs reframe failure as feedback: a temporary learning hurdle that builds wisdom, rather than a catastrophic personal verdict."
    schema = [
        "Explain psychological reframing of failure as constructive feedback in entrepreneurship",
        "Identify mindset shifts necessary to overcome risk aversion and fear of startup failure",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "WILLPOWER")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_fear_of_failure_mindset", diag, "medium", "Understanding")


def generate_archetype_49(seed: int) -> Dict[str, Any]:
    """49_ethical_entrepreneurship_and_corporate_citizenship: Ethical entrepreneurship and responsible citizenship."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "49_ethical_entrepreneurship_and_corporate_citizenship"

    prompt = (
        f"In leading '{profile['venture']}', {profile['name']} insists on paying living wages above the minimum threshold, "
        "using recyclable packaging, and refusing corrupt kickbacks to secure municipal contracts. "
        "Which dimension of modern entrepreneurship is exemplified here?"
    )
    options = [
        "Ethical entrepreneurship, social responsibility, and corporate citizenship.",
        "Wasting corporate capital on unnecessary moral posturing.",
        "Incompetent business management that guarantees bankruptcy.",
        "Compliance with the South African Criminal Procedure Act only.",
    ]
    expl = "Modern entrepreneurship demands ethical integrity: fair labour practices, environmental stewardship, and zero tolerance for corruption build enduring brand trust."
    schema = [
        "Define ethical entrepreneurship and corporate citizenship",
        "Link ethical leadership to long-term commercial reputation and stakeholder trust",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "COMMITMENT")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_ethical_entrepreneurship", diag, "easy", "Understanding")


def generate_archetype_50(seed: int) -> Dict[str, Any]:
    """50_master_entrepreneurial_profile_synthesis: Master synthesis - Holistic evaluation of the complete entrepreneurial profile."""
    rng = random.Random(seed)
    profile = pick_entrepreneur_profile(rng)
    subskill_id = "50_master_entrepreneurial_profile_synthesis"

    prompt = (
        f"An evaluation of {profile['name']}'s journey with '{profile['venture']}' reveals: "
        "the ability to pivot during market downturns (Flexibility), independent vision (Autonomy), "
        "measured capital investment (Calculated Risk), tenacity after initial rejections (Perseverance), "
        "inspirational team guidance (Leadership), high physical stamina (Energy), and uncompromising quality standards (Commitment). "
        "What overall conclusion can be drawn regarding this individual's entrepreneurial profile?"
    )
    options = [
        'The individual exhibits a comprehensive, well-calibrated entrepreneurial profile fulfilling all National Curriculum Standards for sustainable business success.',
        "The individual is a reckless gambler who will inevitably face commercial bankruptcy.",
        "The individual should immediately close the private company and seek corporate employment.",
        "The profile is defective because true entrepreneurs only need luck rather than personal qualities.",
    ]
    expl = "A complete entrepreneurial profile balances strategic flexibility, calculated risk-taking, perseverance, leadership, energy, and commitment, creating enterprise resilience."
    schema = [
        "Synthesize all core entrepreneurial qualities to evaluate commercial profile completeness",
        "Assess how combined behavioural qualities create enterprise resilience and long-term success",
    ]
    diag = build_entrepreneurial_traits_radar_svg(seed, "RISK")
    return make_entrepreneur_question(subskill_id, seed, prompt, options, 0, expl, schema, "misconception_master_entrepreneurial_synthesis", diag, "hard", "Evaluating")


# ---------------------------------------------------------------------------
# Mapping of Subskills 26 to 50
# ---------------------------------------------------------------------------
BUILDERS_26_50 = {
    "26_distinction_entrepreneur_vs_intrapreneur_risk_profile": generate_archetype_26,
    "27_distinction_entrepreneur_vs_intrapreneur_resource_ownership": generate_archetype_27,
    "28_intrapreneurship_corporate_innovation_benefits": generate_archetype_28,
    "29_entrepreneurial_skills_strategic_planning": generate_archetype_29,
    "30_entrepreneurial_skills_financial_acumen": generate_archetype_30,
    "31_entrepreneurial_skills_technical_and_production_competence": generate_archetype_31,
    "32_entrepreneurial_skills_marketing_and_negotiation": generate_archetype_32,
    "33_entrepreneurial_skills_human_relations_and_networking": generate_archetype_33,
    "34_role_in_economy_job_creation_and_unemployment": generate_archetype_34,
    "35_role_in_economy_gdp_growth_and_wealth_generation": generate_archetype_35,
    "36_role_in_economy_fostering_innovation_and_competition": generate_archetype_36,
    "37_role_in_economy_local_community_empowerment": generate_archetype_37,
    "38_role_in_economy_infrastructure_and_tax_contributions": generate_archetype_38,
    "39_case_study_basetsana_kumalo_media_venture": generate_archetype_39,
    "40_case_study_herman_mashaba_black_like_me": generate_archetype_40,
    "41_case_study_dr_judy_dlamini_medical_and_retail": generate_archetype_41,
    "42_case_study_evaluating_entrepreneurial_weaknesses": generate_archetype_42,
    "43_case_study_remediating_poor_risk_management": generate_archetype_43,
    "44_case_study_remediating_lack_of_perseverance": generate_archetype_44,
    "45_case_study_remediating_authoritarian_leadership": generate_archetype_45,
    "46_self_assessment_personal_entrepreneurial_audit": generate_archetype_46,
    "47_self_assessment_swot_of_personal_qualities": generate_archetype_47,
    "48_overcoming_fear_of_failure_and_mindset_shift": generate_archetype_48,
    "49_ethical_entrepreneurship_and_corporate_citizenship": generate_archetype_49,
    "50_master_entrepreneurial_profile_synthesis": generate_archetype_50,
}

SUBSKILLS_26_50 = list(BUILDERS_26_50.keys())

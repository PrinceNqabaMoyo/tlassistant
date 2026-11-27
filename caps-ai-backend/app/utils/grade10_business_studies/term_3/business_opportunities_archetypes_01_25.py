"""Grade 10 Business Studies Term 2/3 Topic 9: Business Opportunities & Related Factors.
Archetype Builders 01 to 25.

Focus areas:
- Business Opportunity Definition & Unmet Needs
- Needs vs Wants Distinction
- Ideation & Brainstorming
- Market Research Process & Purpose
- Research Instruments (Questionnaires, Interviews, Observation, Focus Groups, Experiments)
- Research Ethics, Protocol, Informed Consent, and POPIA Compliance
- Internal vs External Market Research Sources
- Primary vs Secondary Data Collection
- Target Market Segmentation (Demographic, Geographic, Psychographic)
- Competitor Benchmarking and Customer Buyer Personas

Compliant with:
- 6-pillar contract
- Zero diagram leaks
- Dynamic seed entropy
- File size < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_business_studies.term_3.business_opportunities_common import (
    OPPORTUNITY_VENTURES,
    build_market_research_funnel_svg,
    make_6pillar_question,
)


def _b01_def_business_opportunity(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    definitions = [
        ("A viable idea for an enterprise that fulfills an identified consumer need or desire and can generate sustained commercial profit", True),
        ("A mandatory annual tax assessment issued to registered companies by the national revenue service", False),
        ("An internal administrative procedure used to calculate monthly factory staff overtime pay", False),
        ("A routine delivery receipt signed when raw materials arrive at a commercial loading dock", False),
    ]
    correct = [d[0] for d in definitions if d[1]][0]
    opts = rng.sample([d[0] for d in definitions], 4)

    prompt = (
        f"Entrepreneur {v['entrepreneur']} in {v['location']} is assessing market potential for {v['product']}. "
        "Which statement most accurately defines the concept of a business opportunity in entrepreneurship?"
    )
    explanation = (
        "A business opportunity is an attractive, viable idea to provide goods or services that satisfy an unmet customer "
        "need or desire, offering real potential to generate a sustainable commercial profit."
    )
    svg = build_market_research_funnel_svg("Unmet Needs", "Market Gap Analysis", seed=seed)
    hints = [
        "Focus on satisfying customer needs while generating a sustainable financial return.",
        "Think of converting an idea into a viable commercial enterprise.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="01_def_business_opportunity",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["business_opportunity_definition", "idea_vs_opportunity"],
    )


def _b02_distinction_needs_vs_wants(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    distinctions = [
        ("Needs are fundamental survival essentials like nutritious food, water, and shelter, whereas wants are discretionary desires for comfort, status, and luxury", True),
        ("Needs represent luxury designer apparel, whereas wants represent staple food items like maize meal", False),
        ("There is zero economic difference between needs and desires; both terms are legally identical", False),
        ("Needs only exist in commercial corporate enterprises, whereas wants only exist in rural villages", False),
    ]
    correct = [d[0] for d in distinctions if d[1]][0]
    opts = rng.sample([d[0] for d in distinctions], 4)

    prompt = (
        f"In planning the marketing approach for {v['name']}, {v['entrepreneur']} analyzes consumer purchasing motivation. "
        "What is the crucial economic distinction between consumer needs and consumer desires (wants)?"
    )
    explanation = (
        "Needs are fundamental requirements essential for human survival and wellbeing (food, shelter, clean water, healthcare), "
        "whereas desires or wants are non-essential aspirations for luxury, convenience, entertainment, or social status."
    )
    svg = build_market_research_funnel_svg("Unmet Needs", "Needs vs Wants", seed=seed)
    hints = [
        "Contrast biological survival requirements with lifestyle aspirations.",
        "Recall examples: clean water (need) versus designer sneakers (want).",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="02_distinction_needs_vs_wants",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["needs_vs_wants", "consumer_motivation_hierarchy"],
    )


def _b03_assessing_unmet_customer_needs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    methods = [
        ("Listening to recurring consumer complaints about current products, observing daily lifestyle frustrations, and surveying service delays", True),
        ("Assuming that existing market competitors have already perfected all possible consumer products", False),
        ("Relying exclusively on personal intuition without consulting any prospective end-users", False),
        ("Mandating that consumers purchase products regardless of personal preferences", False),
    ]
    correct = [m[0] for m in methods if m[1]][0]
    opts = rng.sample([m[0] for m in methods], 4)

    prompt = (
        f"{v['entrepreneur']} seeks to uncover gaps in the market for {v['product']} across {v['location']}. "
        "Which practical method should an entrepreneur use to accurately identify unmet consumer needs and frustrations?"
    )
    explanation = (
        "Unmet needs are best identified by analyzing consumer complaints, observing daily pain points, conducting user surveys, "
        "and spotting service shortcomings that established competitors fail to address."
    )
    svg = build_market_research_funnel_svg("Unmet Needs", "Customer Feedback", seed=seed)
    hints = [
        "Think about where market opportunities come from: consumer frustrations and complaints.",
        "Consider empirical customer listening versus guesswork.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="03_assessing_unmet_customer_needs",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["unmet_need_discovery", "pain_point_analysis"],
    )


def _b04_generating_business_ideas_brainstorming(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    rules = [
        ("Encouraging rapid generation of diverse ideas without immediate criticism or judgment, building upon peer suggestions", True),
        ("Immediately criticizing and discarding any suggestion that sounds unconventional or new", False),
        ("Allowing only the senior executive to propose ideas while junior members remain silent", False),
        ("Selecting the first idea mentioned and ending the ideation session within two minutes", False),
    ]
    correct = [r[0] for r in rules if r[1]][0]
    opts = rng.sample([r[0] for r in rules], 4)

    prompt = (
        f"The startup team at {v['name']} organizes a creative brainstorming session to identify new service extensions. "
        "What is the foundational rule for conducting an effective, high-yield idea generation brainstorming workshop?"
    )
    explanation = (
        "Brainstorming relies on deferred judgment: all ideas are welcomed and recorded without criticism during the initial phase, "
        "encouraging free-flowing creativity and allowing participants to combine and build upon ideas."
    )
    svg = build_market_research_funnel_svg("Unmet Needs", "Brainstorming Ideation", seed=seed)
    hints = [
        "Recall the golden rule of brainstorming: withhold criticism during idea generation.",
        "Focus on quantity of ideas and psychological safety.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="04_generating_business_ideas_brainstorming",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["brainstorming_protocols", "deferred_judgment_ideation"],
    )


def _b05_concept_market_research_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    purposes = [
        ("Systematically gathering and analyzing data about target customers, competitors, and market trends to minimize risk in business decisions", True),
        ("Creating legal contracts that bind employees to permanent lifetime company service", False),
        ("Calculating the exact physical weight of heavy manufacturing production equipment", False),
        ("Publishing marketing advertisements in national newspapers before developing the product", False),
    ]
    correct = [p[0] for p in purposes if p[1]][0]
    opts = rng.sample([p[0] for p in purposes], 4)

    prompt = (
        f"Before committing capital to {v['name']}, {v['entrepreneur']} initiates a structured market study. "
        "What is the primary strategic purpose of conducting comprehensive market research before launching a new venture?"
    )
    explanation = (
        "Market research systematically gathers, records, and analyzes data regarding consumer demand, preferences, and competitors, "
        "enabling entrepreneurs to make evidence-based decisions and significantly reduce the financial risk of venture failure."
    )
    svg = build_market_research_funnel_svg("Research Tools", "Strategic Market Research", seed=seed)
    hints = [
        "Think of risk reduction and evidence-based commercial decision making.",
        "Consider learning about customer preferences and competitor actions before spending capital.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="05_concept_market_research_purpose",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["market_research_purpose", "risk_mitigation_data"],
    )


def _b06_market_research_process_steps(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    sequences = [
        ("Define research objective -> Develop research plan -> Collect data -> Analyze findings -> Present report -> Take strategic decision", True),
        ("Launch product -> Spend marketing budget -> Collect data -> Define research objective -> Fire employees", False),
        ("Take strategic decision -> Print flyers -> Analyze findings -> Define research objective -> Hire advisors", False),
        ("Collect data -> Launch product -> Develop research plan -> Register trademark -> Close down business", False),
    ]
    correct = [s[0] for s in sequences if s[1]][0]
    opts = rng.sample([s[0] for s in sequences], 4)

    prompt = (
        f"In structuring the market feasibility project for {v['name']}, the management team outlines a research workflow. "
        "Which sequence correctly outlines the logical steps in the formal market research process?"
    )
    explanation = (
        "The market research process begins with defining the specific problem or objective, formulating a research plan, "
        "collecting relevant data, analyzing the results, compiling a clear findings report, and making informed strategic decisions."
    )
    svg = build_market_research_funnel_svg("Research Tools", "6-Step Process Sequence", seed=seed)
    hints = [
        "First step is always defining what you want to learn or solve.",
        "Data collection must precede analysis, which precedes the final business decision.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="06_market_research_process_steps",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["research_process_order", "methodological_steps"],
    )


def _b07_research_instrument_questionnaire_design(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    principles = [
        ("Using clear and unambiguous wording, keeping it concise, explaining the purpose, and arranging questions from simple to specific", True),
        ("Using complex technical jargon, making it 20 pages long, and demanding sensitive banking PIN codes", False),
        ("Formulating biased questions that pressure respondents into agreeing with the interviewer's opinions", False),
        ("Leaving out any explanation of who is conducting the research or how responses will be used", False),
    ]
    correct = [p[0] for p in principles if p[1]][0]
    opts = rng.sample([p[0] for p in principles], 4)

    prompt = (
        f"{v['entrepreneur']} is drafting a customer survey questionnaire for {v['name']}. "
        "Which design principle is essential for producing a professional, reliable, and high-response research questionnaire?"
    )
    explanation = (
        "An effective questionnaire uses simple, objective, and unambiguous language, remains concise to avoid respondent fatigue, "
        "transparently introduces the study, and sequences questions logically from general to specific."
    )
    svg = build_market_research_funnel_svg("Research Tools", "Questionnaire Design", seed=seed)
    hints = [
        "Think of clarity, neutrality, brevity, and respect for respondent time.",
        "Avoid confusing jargon or coercive leading questions.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="07_research_instrument_questionnaire_design",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["questionnaire_design_best_practice", "survey_clarity_neutrality"],
    )


def _b08_questionnaire_open_vs_closed_questions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    distinctions = [
        ("Closed questions provide predetermined answer choices (e.g., multiple choice or scales) for easy statistical tabulation, while open questions allow free-text opinions", True),
        ("Closed questions are only asked to corporate lawyers, while open questions are asked to factory workers", False),
        ("Closed questions take hours to answer, whereas open questions can only be answered with a single digit", False),
        ("Closed questions are strictly illegal under South African consumer research legislation", False),
    ]
    correct = [d[0] for d in distinctions if d[1]][0]
    opts = rng.sample([d[0] for d in distinctions], 4)

    prompt = (
        f"In reviewing survey formats for {v['name']}, the research team compares question types. "
        "What is the key difference between closed-ended questions and open-ended questions in consumer research?"
    )
    explanation = (
        "Closed questions offer fixed options (Yes/No, multiple-choice, rating scales) that produce quantitative data easy to count and compare; "
        "open questions invite respondents to express detailed personal opinions in their own words, yielding qualitative depth."
    )
    svg = build_market_research_funnel_svg("Research Tools", "Open vs Closed Questions", seed=seed)
    hints = [
        "Closed = fixed answer options (quantitative); Open = own words (qualitative).",
        "Consider how easily survey responses can be graphed or tabulated.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="08_questionnaire_open_vs_closed_questions",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["open_vs_closed_questions", "quantitative_vs_qualitative_prompts"],
    )


def _b09_research_instrument_interview_schedules(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    advantages = [
        ("Allows the researcher to probe nuanced customer perceptions, clarify confusing points, and observe non-verbal body language", True),
        ("Guarantees that 100,000 customers can be interviewed simultaneously at zero financial cost", False),
        ("Eliminates any possibility of interviewer bias or subjective influence", False),
        ("Requires zero preparation or structured questioning guides prior to meeting the subject", False),
    ]
    correct = [a[0] for a in advantages if a[1]][0]
    opts = rng.sample([a[0] for a in advantages], 4)

    prompt = (
        f"{v['entrepreneur']} decides to conduct in-person structured interviews with potential commercial buyers in {v['location']}. "
        "What is a primary advantage of using personal interviews and structured interview guides over anonymous postal surveys?"
    )
    explanation = (
        "Interviews allow the researcher to ask follow-up questions, clarify misunderstandings in real time, observe emotional reactions "
        "and body language, and obtain richer, deeper qualitative insights than impersonal written forms."
    )
    svg = build_market_research_funnel_svg("Research Tools", "Personal Interview Guides", seed=seed)
    hints = [
        "Consider the interactive nature of a face-to-face conversation.",
        "Notice the ability to probe deeper when an answer is interesting or unclear.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="09_research_instrument_interview_schedules",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["interview_methodology_pros", "qualitative_depth_interviews"],
    )


def _b10_research_instrument_direct_observation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    features = [
        ("Watching and recording actual customer behaviours, browsing patterns, and dwell times without interfering with their shopping", True),
        ("Forcing consumers to fill in paper forms before being allowed to exit a supermarket", False),
        ("Reading historical encyclopedias about ancient international trading routes", False),
        ("Sending promotional marketing text messages to randomly dialled mobile telephone numbers", False),
    ]
    correct = [f[0] for f in features if f[1]][0]
    opts = rng.sample([f[0] for f in features], 4)

    prompt = (
        f"To assess foot traffic and product interaction for {v['product']}, {v['entrepreneur']} visits retail hubs in {v['location']}. "
        "How is observational market research conducted, and what unique insight does it provide?"
    )
    explanation = (
        "Observational research involves silently watching and systematically logging natural consumer behaviour (footpaths, shelf reach, "
        "dwell time, items picked up) in real shopping environments without self-reporting bias."
    )
    svg = build_market_research_funnel_svg("Research Tools", "Direct Observation", seed=seed)
    hints = [
        "Think of watching natural behavior without asking questions.",
        "Notice that consumers behave naturally when not self-conscious about being quizzed.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="10_research_instrument_direct_observation",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["observational_research_technique", "natural_behaviour_logging"],
    )


def _b11_research_instrument_focus_groups(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    descriptions = [
        ("Convening a small, diverse group of 6 to 10 prospective consumers led by a trained facilitator to discuss reactions to a new concept", True),
        ("Auditing the internal accounting ledgers of a competitor using registered forensic accountants", False),
        ("Hosting an annual general meeting for corporate equity shareholders to declare dividends", False),
        ("Broadcasting a live sports match on commercial radio to increase public advertising awareness", False),
    ]
    correct = [d[0] for d in descriptions if d[1]][0]
    opts = rng.sample([d[0] for d in descriptions], 4)

    prompt = (
        f"{v['name']} prepares to test consumer enthusiasm for {v['product']}. "
        "Which statement most accurately describes a focus group research method and how it is organized?"
    )
    explanation = (
        "A focus group brings together a representative panel of 6 to 10 target consumers guided by a skilled facilitator "
        "to discuss perceptions, feelings, packaging, and preferences regarding a proposed product or business concept."
    )
    svg = build_market_research_funnel_svg("Research Tools", "Consumer Focus Groups", seed=seed)
    hints = [
        "Think of a small group discussion of target users guided by a moderator.",
        "Usually 6-10 people exchanging opinions about a new product or idea.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="11_research_instrument_focus_groups",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["focus_group_structure", "qualitative_moderation_dynamics"],
    )


def _b12_research_instrument_field_experimentation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    examples = [
        ("Releasing a limited batch of {v['product']} at two different price points in selected stores to measure actual sales response", True),
        ("Reviewing national population census data collected ten years ago by the national government", False),
        ("Guessing what price competitors will charge based on informal coffee conversations", False),
        ("Filing an immediate patent application before creating any physical working drawings", False),
    ]
    correct = [e[0] for e in examples if e[1]][0]
    opts = rng.sample([e[0] for e in examples], 4)

    prompt = (
        f"{v['entrepreneur']} wants to scientifically test consumer price sensitivity for {v['product']} in {v['location']}. "
        "Which action illustrates an authentic market experimentation or test-marketing technique?"
    )
    explanation = (
        "Market experimentation (test marketing) involves changing an independent variable (like price or packaging) in a real "
        "controlled market environment (such as test stores) to observe and measure the actual behavioural sales response."
    )
    svg = build_market_research_funnel_svg("Research Tools", "Field Test Marketing", seed=seed)
    hints = [
        "Look for testing real consumer buying behavior in a limited pilot market.",
        "Notice testing different variables (like price) to measure actual sales.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="12_research_instrument_field_experimentation",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["test_marketing_experiments", "variable_testing_pricing"],
    )


def _b13_research_protocol_consent_transparency(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    protocols = [
        ("Clearly explaining the study purpose, identifying the researcher, and obtaining voluntary informed consent before asking questions", True),
        ("Misleading participants into believing the survey is a compulsory government census investigation", False),
        ("Filming respondents using hidden cameras in private homes without their knowledge or permission", False),
        ("Refusing to tell participants who is sponsoring the market research or why data is collected", False),
    ]
    correct = [p[0] for p in protocols if p[1]][0]
    opts = rng.sample([p[0] for p in protocols], 4)

    prompt = (
        f"When field interviewers for {v['name']} approach members of the public, which ethical protocol must they adhere to?"
    )
    explanation = (
        "Ethical research protocol dictates that researchers must introduce themselves, clearly explain the purpose of the study, "
        "and obtain voluntary informed consent from participants without deception or coercion."
    )
    svg = build_market_research_funnel_svg("Data & Ethics", "Informed Consent Protocol", seed=seed)
    hints = [
        "Focus on transparency, honesty, and voluntary participation.",
        "Remember that participants must know why they are being questioned and must agree voluntarily.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="13_research_protocol_consent_transparency",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["research_ethics_consent", "voluntary_participation_rule"],
    )


def _b14_research_protocol_confidentiality_privacy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    compliances = [
        ("Keeping respondent personal identities anonymous, storing survey data securely, and strictly complying with POPIA regulations", True),
        ("Selling participants' personal cell phone numbers and home addresses to third-party telemarketers", False),
        ("Publishing respondent full names and private income levels on public social media websites", False),
        ("Leaving completed survey forms containing identity numbers unattended on public transport benches", False),
    ]
    correct = [c[0] for c in compliances if c[1]][0]
    opts = rng.sample([c[0] for c in compliances], 4)

    prompt = (
        f"Data collected during market surveys for {v['name']} includes personal contact details. "
        "How must the enterprise handle this respondent data to comply with ethical standards and South African privacy laws (POPIA)?"
    )
    explanation = (
        "Under the Protection of Personal Information Act (POPIA) and research ethics, businesses must ensure strict confidentiality, "
        "anonymize results, secure databases from unauthorized access, and never sell personal information to third parties."
    )
    svg = build_market_research_funnel_svg("Data & Ethics", "POPIA Data Privacy", seed=seed)
    hints = [
        "Recall South Africa's POPIA legislation safeguarding personal data.",
        "Think of confidentiality, secure storage, and anonymity.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="14_research_protocol_confidentiality_privacy",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["popia_compliance_research", "data_confidentiality_ethics"],
    )


def _b15_research_protocol_avoiding_bias(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    neutralities = [
        ("Asking neutral, balanced questions that do not steer or pressure the respondent toward a predetermined answer", True),
        ("Asking: 'Don't you agree that our wonderful new product is vastly superior to all cheap competitors?'", False),
        ("Only surveying close personal friends and family members who promise to give flattering feedback", False),
        ("Ignoring and shredding all survey responses that express dissatisfaction or constructive criticism", False),
    ]
    correct = [n[0] for n in neutralities if n[1]][0]
    opts = rng.sample([n[0] for n in neutralities], 4)

    prompt = (
        f"In drafting survey questions for {v['name']}, {v['entrepreneur']} warns researchers against questionnaire bias. "
        "Which practice represents a correct, objective approach to eliminating bias in market research instruments?"
    )
    explanation = (
        "To avoid bias, questions must be neutral and balanced, avoiding leading language that nudges respondents to agree with the interviewer, "
        "ensuring that sample selection is representative and that negative feedback is captured honestly."
    )
    svg = build_market_research_funnel_svg("Data & Ethics", "Objective Neutrality", seed=seed)
    hints = [
        "Focus on avoiding 'leading questions' that suggest the desired answer.",
        "Consider why objectivity is necessary to uncover true market demand.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="15_research_protocol_avoiding_bias",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["research_bias_elimination", "leading_questions_avoidance"],
    )


def _b16_internal_market_research_sources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    sources = [
        ("Examining historical sales receipts, warranty claims, customer complaints logs, and stock movement records", True),
        ("Subscribing to international economic intelligence reports published by foreign central banks", False),
        ("Reading national business magazine articles about competing multinational corporations", False),
        ("Conducting telephone interviews with consumers living in neighbouring foreign countries", False),
    ]
    correct = [s[0] for s in sources if s[1]][0]
    opts = rng.sample([s[0] for s in sources], 4)

    prompt = (
        f"Before looking outside the firm, analysts at {v['name']} review internal data repositories. "
        "Which of the following represents an authentic source of internal market research data for an existing enterprise?"
    )
    explanation = (
        "Internal market research gathers data that already exists inside the business, such as past sales transaction slips, "
        "inventory turnover records, product return logs, customer complaints files, and sales team feedback."
    )
    svg = build_market_research_funnel_svg("Data & Ethics", "Internal Data Sources", seed=seed)
    hints = [
        "Internal means originating from within the company's own records.",
        "Think of sales receipts, customer return records, and complaint logs.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="16_internal_market_research_sources",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["internal_research_sources", "company_records_analysis"],
    )


def _b17_internal_research_financial_records(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    insights = [
        ("Reveals which product lines generate the highest gross profit margins and which suffer slow stock turnover or frequent losses", True),
        ("Predicts the exact political outcome of forthcoming national parliamentary elections", False),
        ("Guarantees that foreign exchange rates will remain static for the next five years", False),
        ("Eliminates all future employee income tax obligations automatically", False),
    ]
    correct = [i[0] for i in insights if i[1]][0]
    opts = rng.sample([i[0] for i in insights], 4)

    prompt = (
        f"The financial accountant at {v['name']} presents historical sales and cost records to management. "
        "What critical business insight does an entrepreneur gain from analyzing internal financial and sales records?"
    )
    explanation = (
        "Analyzing internal financial reports reveals product profitability, gross profit margins, revenue trends, and seasonal peaks, "
        "identifying which product lines generate sustainable returns and which drain working capital."
    )
    svg = build_market_research_funnel_svg("Data & Ethics", "Financial Records Analysis", seed=seed)
    hints = [
        "Think about what financial ledgers reveal about product lines.",
        "Consider profit margins, sales velocity, and loss-making items.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="17_internal_research_financial_records",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["financial_data_insights", "product_profitability_tracking"],
    )


def _b18_external_market_research_sources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    sources = [
        ("Statistics South Africa (Stats SA) demographic census data, competitor price lists, trade journals, and industry reports", True),
        ("The confidential payroll records of the enterprise's own internal production supervisors", False),
        ("A company's own internal daily attendance register stored in the factory manager's drawer", False),
        ("The private minutes of the startup's executive board meeting held last week", False),
    ]
    correct = [s[0] for s in sources if s[1]][0]
    opts = rng.sample([s[0] for s in sources], 4)

    prompt = (
        f"To understand the wider macro and market environment in {v['location']}, {v['entrepreneur']} seeks external data. "
        "Which of the following represents an authentic source of external market research data?"
    )
    explanation = (
        "External market research gathers data from sources outside the firm, including national statistical agencies (Stats SA), "
        "industry trade associations, competitor marketing materials, market research agency reports, and government gazettes."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "External Data Sources", seed=seed)
    hints = [
        "External means originating outside the business walls.",
        "Think of national census data, competitor pricing, and trade publications.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="18_external_market_research_sources",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["external_research_sources", "secondary_macro_data"],
    )


def _b19_internal_vs_external_research_comparison(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    comparisons = [
        ("Internal research is low-cost and readily available from company records, whereas external research provides broader market intelligence but may be costly to acquire", True),
        ("Internal research is strictly illegal under South African commercial law, whereas external research is free for all citizens", False),
        ("External research only covers factory machine maintenance, whereas internal research predicts global economic inflation", False),
        ("There is zero distinction; internal and external research always use identical data collection instruments", False),
    ]
    correct = [c[0] for c in comparisons if c[1]][0]
    opts = rng.sample([c[0] for c in comparisons], 4)

    prompt = (
        f"In allocating the research budget for {v['name']}, {v['entrepreneur']} compares internal and external research options. "
        "Which comparison accurately reflects the strategic trade-offs between internal and external market research?"
    )
    explanation = (
        "Internal research is inexpensive, rapid, and based on verified past company performance, but is inward-looking; "
        "external research provides vital macro insights on competitors and emerging consumer trends but requires more time and capital."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "Internal vs External Trade-Off", seed=seed)
    hints = [
        "Compare cost, availability, and scope of internal records versus broader market studies.",
        "Notice internal is cheap and quick; external gives wider market perspective.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="19_internal_vs_external_research_comparison",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["internal_vs_external_tradeoffs", "research_budget_allocation"],
    )


def _b20_primary_vs_secondary_data_collection(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    distinctions = [
        ("Primary data is original first-hand information collected directly for the specific research goal, while secondary data is existing information collected previously by others", True),
        ("Primary data is always obtained from old published textbooks, while secondary data is gathered from direct interviews", False),
        ("Primary data must be kept secret from management, while secondary data must be published in newspapers", False),
        ("Primary data is strictly free of charge, while secondary data requires paying royalties to the state president", False),
    ]
    correct = [d[0] for d in distinctions if d[1]][0]
    opts = rng.sample([d[0] for d in distinctions], 4)

    prompt = (
        f"{v['entrepreneur']} instructs field researchers for {v['name']} on data methodologies. "
        "What is the foundational difference between primary research data and secondary research data?"
    )
    explanation = (
        "Primary research gathers fresh, first-hand data tailored to the current investigation (surveys, interviews, experiments); "
        "secondary research analyzes data that has already been compiled, processed, and published by others (reports, census, articles)."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "Primary vs Secondary Data", seed=seed)
    hints = [
        "Primary = first-hand, new data collected by you for your specific problem.",
        "Secondary = second-hand, pre-existing data collected by someone else.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="20_primary_vs_secondary_data_collection",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["primary_vs_secondary_data", "data_origin_distinction"],
    )


def _b21_target_market_segmentation_demographics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    variables = [
        ("Dividing the consumer market by measurable population characteristics such as age, gender, income bracket, education level, and household size", True),
        ("Dividing consumers based exclusively on which sports team they supported ten years ago", False),
        ("Classifying customers according to the exact atmospheric weather temperature at their birth", False),
        ("Dividing the market based on the brand of factory machinery used by raw material suppliers", False),
    ]
    correct = [v[0] for v in variables if v[1]][0]
    opts = rng.sample([v[0] for v in variables], 4)

    prompt = (
        f"In segmenting prospective buyers for {v['product']}, marketing strategists at {v['name']} apply demographic criteria. "
        "Which variables define demographic market segmentation?"
    )
    explanation = (
        "Demographic segmentation categorizes consumers using quantifiable human population statistics such as age, gender, "
        "income level, occupation, education, marital status, and family life cycle."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "Demographic Segmentation", seed=seed)
    hints = [
        "Look for measurable population characteristics.",
        "Think of age, income, gender, education, and household size.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="21_target_market_segmentation_demographics",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["demographic_segmentation_variables", "population_metrics_marketing"],
    )


def _b22_target_market_segmentation_geographic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    criteria = [
        ("Tailoring product offerings and distribution based on physical location, such as provinces, urban vs rural nodes, climate zones, or neighbourhood radius", True),
        ("Segmenting consumers strictly according to their personal psychological introversion or extroversion scores", False),
        ("Classifying consumers based on whether they prefer electronic banking or paper banknotes", False),
        ("Segmenting suppliers based on whether they operate as sole traders or public companies", False),
    ]
    correct = [c[0] for c in criteria if c[1]][0]
    opts = rng.sample([c[0] for c in criteria], 4)

    prompt = (
        f"{v['name']} analyzes where its target customers live across {v['location']}. "
        "Which criteria form the basis of geographic market segmentation?"
    )
    explanation = (
        "Geographic segmentation divides markets according to geographical boundaries, including countries, provinces, cities, "
        "density (urban, suburban, rural), climate regions, and local trading zones."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "Geographic Segmentation", seed=seed)
    hints = [
        "Geographic relates to physical places, regions, and spatial boundaries.",
        "Think of cities, provinces, rural versus urban areas, and climate zones.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="22_target_market_segmentation_geographic",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["geographic_segmentation_criteria", "spatial_market_division"],
    )


def _b23_target_market_segmentation_psychographic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    factors = [
        ("Classifying consumers based on their personal values, lifestyle interests, social attitudes, opinions, and environmental consciousness", True),
        ("Classifying consumers based strictly on their physical body height and shoe size", False),
        ("Dividing customers according to the exact postal delivery code of their primary employer", False),
        ("Recording whether customers pay municipal council rates using cheque books or cash", False),
    ]
    correct = [f[0] for f in factors if f[1]][0]
    opts = rng.sample([f[0] for f in factors], 4)

    prompt = (
        f"To market {v['product']}, {v['name']} targets eco-conscious consumers who value sustainable living. "
        "Which market segmentation approach classifies buyers according to lifestyle preferences, values, and ethical attitudes?"
    )
    explanation = (
        "Psychographic segmentation divides consumers according to psychological traits, including values, moral beliefs, "
        "lifestyle choices, personality types, ethical attitudes, and personal hobbies or interests."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "Psychographic Segmentation", seed=seed)
    hints = [
        "Psychographics deals with consumer lifestyles, mindsets, values, and ethics.",
        "Notice the focus on eco-consciousness, beliefs, and attitudes.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="23_target_market_segmentation_psychographic",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["psychographic_segmentation_values", "lifestyle_interest_profiling"],
    )


def _b24_competitor_analysis_pricing_offerings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    analyses = [
        ("Benchmarking rival pricing, product features, delivery speed, and customer reviews to find competitive gaps the new venture can exploit", True),
        ("Conspiring with rivals to fix uniform high prices and divide regional market territories illegally", False),
        ("Ignoring all existing commercial competitors and assuming the venture will face zero competition", False),
        ("Attempting to physically sabotage competitor delivery vehicles during overnight hours", False),
    ]
    correct = [a[0] for a in analyses if a[1]][0]
    opts = rng.sample([a[0] for a in analyses], 4)

    prompt = (
        f"In preparing the venture launch for {v['name']}, {v['entrepreneur']} surveys rival businesses in {v['location']}. "
        "What is the objective of conducting a thorough competitor analysis, and how should findings be used ethically?"
    )
    explanation = (
        "Competitor analysis systematically evaluates rivals' product quality, pricing strategies, strengths, and service weaknesses, "
        "allowing an entrepreneur to differentiate their offering and carve out a competitive advantage without anti-competitive collusion."
    )
    svg = build_market_research_funnel_svg("SWOT & Market", "Competitor Benchmarking", seed=seed)
    hints = [
        "Focus on evaluating rival pricing, strengths, and weaknesses to find market gaps.",
        "Avoid anti-competitive collusion or illegal sabotage distractors.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="24_competitor_analysis_pricing_offerings",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["competitor_analysis_scope", "ethical_market_benchmarking"],
    )


def _b25_customer_profiling_buyer_personas(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    v = rng.choice(OPPORTUNITY_VENTURES)
    definitions = [
        ("A semi-fictional, research-grounded profile representing an ideal target customer, detailing their goals, challenges, and buying habits", True),
        ("An official criminal identity sketch compiled by state police detectives investigating corporate fraud", False),
        ("A legal contract requiring a customer to buy 100 units of merchandise every calendar month", False),
        ("An automated credit report detailing an employee's personal mortgage repayment schedule", False),
    ]
    correct = [d[0] for d in definitions if d[1]][0]
    opts = rng.sample([d[0] for d in definitions], 4)

    prompt = (
        f"The creative director at {v['name']} constructs a detailed buyer persona for {v['product']}. "
        "Which statement most accurately defines a customer buyer persona in marketing and opportunity assessment?"
    )
    explanation = (
        "A buyer persona is a semi-fictional representation of an ideal customer based on empirical market research and real customer data, "
        "outlining their demographic profile, daily pain points, purchasing motivations, and communication channels."
    )
    svg = build_market_research_funnel_svg("Greenlight", "Buyer Persona Profiling", seed=seed)
    hints = [
        "A buyer persona is a realistic model of your ideal customer.",
        "Includes goals, lifestyle challenges, income, and purchasing habits.",
        "Eliminate options that confuse viable market-gap opportunities with unvalidated ideas or swap needs and wants.",
    ]
    return make_6pillar_question(
        subskill_id="25_customer_profiling_buyer_personas",
        question_text=prompt,
        options=opts,
        correct_answer=correct,
        explanation=explanation,
        diagram_svg=svg,
        hints=hints,
        misconception_tags=["buyer_persona_definition", "ideal_customer_archetype"],
    )


# ---------------------------------------------------------------------------
# Registry of Builders 01 to 25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_def_business_opportunity": _b01_def_business_opportunity,
    "02_distinction_needs_vs_wants": _b02_distinction_needs_vs_wants,
    "03_assessing_unmet_customer_needs": _b03_assessing_unmet_customer_needs,
    "04_generating_business_ideas_brainstorming": _b04_generating_business_ideas_brainstorming,
    "05_concept_market_research_purpose": _b05_concept_market_research_purpose,
    "06_market_research_process_steps": _b06_market_research_process_steps,
    "07_research_instrument_questionnaire_design": _b07_research_instrument_questionnaire_design,
    "08_questionnaire_open_vs_closed_questions": _b08_questionnaire_open_vs_closed_questions,
    "09_research_instrument_interview_schedules": _b09_research_instrument_interview_schedules,
    "10_research_instrument_direct_observation": _b10_research_instrument_direct_observation,
    "11_research_instrument_focus_groups": _b11_research_instrument_focus_groups,
    "12_research_instrument_field_experimentation": _b12_research_instrument_field_experimentation,
    "13_research_protocol_consent_transparency": _b13_research_protocol_consent_transparency,
    "14_research_protocol_confidentiality_privacy": _b14_research_protocol_confidentiality_privacy,
    "15_research_protocol_avoiding_bias": _b15_research_protocol_avoiding_bias,
    "16_internal_market_research_sources": _b16_internal_market_research_sources,
    "17_internal_research_financial_records": _b17_internal_research_financial_records,
    "18_external_market_research_sources": _b18_external_market_research_sources,
    "19_internal_vs_external_research_comparison": _b19_internal_vs_external_research_comparison,
    "20_primary_vs_secondary_data_collection": _b20_primary_vs_secondary_data_collection,
    "21_target_market_segmentation_demographics": _b21_target_market_segmentation_demographics,
    "22_target_market_segmentation_geographic": _b22_target_market_segmentation_geographic,
    "23_target_market_segmentation_psychographic": _b23_target_market_segmentation_psychographic,
    "24_competitor_analysis_pricing_offerings": _b24_competitor_analysis_pricing_offerings,
    "25_customer_profiling_buyer_personas": _b25_customer_profiling_buyer_personas,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

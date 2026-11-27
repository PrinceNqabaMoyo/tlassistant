"""Grade 11 Business Studies - Term 3 - Topic 14: Introduction to the human resources function.
Archetypes 01–25: Role of HR, recruitment procedure, job analysis, internal/external recruitment, selection, interviews, and contracts.

Strictly compliant with:
- 6-Pillar Generator Contract
- 25 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic execution via random.Random(seed)
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_business_studies.term_3.human_resources_function_common import (
    ENTERPRISE_HR_BANK,
    build_job_analysis_split_svg,
    build_recruitment_and_selection_funnel_svg,
    make_6pillar_question,
)


# ---------------------------------------------------------------------------
# Archetype Builders 01–25
# ---------------------------------------------------------------------------

def build_01_role_of_human_resources_function(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]
    hr_manager = sc["hr_manager"]

    prompt = (
        f"{hr_manager} oversees human capital management at {company}. "
        "Which statement BEST encapsulates the overall strategic role and operational purpose of the human resources function?"
    )
    correct = "Ensuring the business attracts, selects, develops, and retains suitably qualified employees while maintaining statutory labour compliance and productive workplace relations."
    distractors = [
        "Replacing the accounting department to calculate company tax liability and issue invoices to international suppliers.",
        "Exercising arbitrary authority to dismiss employees without following disciplinary codes or statutory procedures.",
        "Managing the factory electrical grid and procuring raw commodities exclusively from foreign markets.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="01_role_of_human_resources_function",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The HR function is responsible for workforce planning: identifying vacancies, recruiting, selecting, inducting, "
            "compensating, developing, and retaining competent personnel while upholding South African labour legislation."
        ),
        hints=[
            "Focus on the holistic management of people within the organization.",
            "Consider recruitment, selection, development, retention, and statutory compliance.",
            "HR manages human talent rather than accounting audits or electrical grids.",
        ],
        misconception_tags=["confuses_hr_with_finance_function", "assumes_hr_has_unilateral_dismissal_power"],
        svg_diagram=svg,
    )


def build_02_meaning_and_purpose_of_recruitment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]
    vacancy = sc["vacancy"]

    prompt = (
        f"{company} has identified a critical vacancy for a {vacancy}. "
        "Which statement correctly defines recruitment and states its core purpose?"
    )
    correct = "The process of identifying vacancies and attracting a pool of suitably qualified, experienced applicants from which the best candidate can be selected."
    distractors = [
        "The unilateral termination of employment contracts due to company restructuring or economic downturn.",
        "The automated transfer of monthly pension contributions to commercial investment funds.",
        "The process of inspecting finished products on the factory floor to ensure quality standards.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="02_meaning_and_purpose_of_recruitment",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Recruitment is the proactive process of discovering, attracting, and encouraging potential employees who possess "
            "the necessary skills, qualifications, and experience to apply for available vacancies."
        ),
        hints=[
            "Recruitment is about attracting candidates to apply for a job.",
            "It creates a pool of applicants before selection takes place.",
            "Do not confuse recruitment (attracting applicants) with retrenchment (dismissal).",
        ],
        misconception_tags=["confuses_recruitment_with_selection", "confuses_recruitment_with_retrenchment"],
        svg_diagram=svg,
    )


def build_03_recruitment_procedure_steps(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    hr_manager = sc["hr_manager"]
    company = sc["company"]

    prompt = (
        f"When initiating recruitment for a newly created post at {company}, which sequence of steps should {hr_manager} follow?"
    )
    correct = "Conduct job analysis (job description and job specification), determine recruitment source (internal vs external), prepare and publish the advertisement."
    distractors = [
        "Sign an employment contract, conduct exit interviews, and then write the job specification three months later.",
        "Appoint the first applicant immediately, skip job analysis, and publish the job advert after the appointment.",
        "Deduct PAYE taxes from all applicants before advertising the vacancy in national newspapers.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="03_recruitment_procedure_steps",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The recruitment procedure begins with job analysis to define the role and person needed (job description and specification), "
            "followed by choosing the recruitment source (internal/external), and drafting a clear, non-discriminatory advertisement."
        ),
        hints=[
            "Job analysis must come first to know what the job requires and who is needed.",
            "Deciding whether to recruit internally or externally precedes advertising.",
            "Contracts and appointments occur much later during selection and placement.",
        ],
        misconception_tags=["places_contract_before_job_analysis", "advertises_before_determining_job_requirements"],
        svg_diagram=svg,
    )


def build_04_job_analysis_concept_and_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"The human resources department at {company} conducts a comprehensive job analysis. "
        "What is the definition and strategic purpose of job analysis in human resource management?"
    )
    correct = "A systematic investigation to collect all relevant information about a job, yielding two distinct outcomes: a job description and a job specification."
    distractors = [
        "A disciplinary hearing held at the CCMA to arbitrate constructive dismissal disputes.",
        "An annual calculation of corporate income tax submitted to the South African Revenue Service.",
        "A physical stocktaking count of warehouse inventory conducted by external auditors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_job_analysis_split_svg(seed)
    return make_6pillar_question(
        subskill_id="04_job_analysis_concept_and_purpose",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Job analysis is the foundational study of a job's responsibilities, duties, work environment, and required competencies. "
            "It produces two core tools: the Job Description (the job itself) and the Job Specification (the ideal person)."
        ),
        hints=[
            "Job analysis is the umbrella process that generates job descriptions and job specifications.",
            "It breaks down the tasks, working environment, and required human attributes.",
            "It is a research process, not a disciplinary hearing or financial audit.",
        ],
        misconception_tags=["treats_job_analysis_as_routine_performance_review", "overlooks_dual_outcomes_of_job_analysis"],
        svg_diagram=svg,
    )


def build_05_job_description_key_components(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    vacancy = sc["vacancy"]

    prompt = (
        f"When drafting the Job Description for the post of {vacancy}, which specific elements MUST be included?"
    )
    correct = "Job title, department, summary of core duties, daily tasks, working conditions, reporting hierarchy, and machinery or tools used."
    distractors = [
        "Applicant's personal marital status, political affiliation, home address, and religious beliefs.",
        "The company's audited balance sheet for the past five consecutive financial years.",
        "The private telephone numbers and home addresses of all company shareholders.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_job_analysis_split_svg(seed)
    return make_6pillar_question(
        subskill_id="05_job_description_key_components",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A Job Description describes the role itself: job title, purpose, key responsibilities, working environment, "
            "supervisory relationships, and equipment used. It does not list the candidate's personal demographics."
        ),
        hints=[
            "Job Description focuses on the job duties, title, and working environment.",
            "It answers: What does the employee actually do every day?",
            "Personal qualifications belong to the job specification, while private data is irrelevant.",
        ],
        misconception_tags=["includes_discriminatory_personal_data", "confuses_job_description_with_financial_reports"],
        svg_diagram=svg,
    )


def build_06_job_specification_key_components(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    vacancy = sc["vacancy"]

    prompt = (
        f"When compiling the Job Specification for {vacancy}, which set of criteria should the HR manager specify?"
    )
    correct = "Minimum educational qualifications, professional certifications, years of relevant experience, specialized technical skills, and personal attributes."
    distractors = [
        "Detailed floor plan blueprints and warehouse roof structural dimensions.",
        "The historical dividend payout schedule of competing JSE-listed companies.",
        "The personal bank account balance and private motor vehicle registration of the CEO.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_job_analysis_split_svg(seed)
    return make_6pillar_question(
        subskill_id="06_job_specification_key_components",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "A Job Specification focuses on the person needed to perform the role: required degrees, trade certificates, "
            "practical industry experience, communication skills, physical capabilities, and relevant personal attributes."
        ),
        hints=[
            "Job Specification focuses on the person: qualifications, skills, and experience.",
            "It answers: Who is qualified and equipped to perform this job successfully?",
            "Do not confuse qualifications of the person with physical building blueprints.",
        ],
        misconception_tags=["confuses_candidate_qualifications_with_facility_specs", "inverts_person_vs_job_focus"],
        svg_diagram=svg,
    )


def build_07_distinguishing_job_description_vs_job_specification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"During an HR audit at {company}, the auditor checks whether managers understand the distinction between a job description and a job specification. "
        "Which statement correctly differentiates between these two core HR documents?"
    )
    correct = "A job description outlines the duties, responsibilities, and working conditions of the post, whereas a job specification describes the qualifications, skills, and experience required of the candidate."
    distractors = [
        "A job description details the candidate's university degrees, while a job specification lists the office furniture provided.",
        "A job description is exclusively used to calculate statutory PAYE deductions, while a job specification determines trade union fees.",
        "A job description applies only to external contractors, while a job specification applies only to executive directors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_job_analysis_split_svg(seed)
    return make_6pillar_question(
        subskill_id="07_distinguishing_job_description_vs_job_specification",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Job Description = The Job (tasks, duties, working conditions, reporting lines). "
            "Job Specification = The Person (education, experience, technical skills, personal capabilities)."
        ),
        hints=[
            "Remember the simple mnemonic: Description = Duties of the job; Specification = Skills of the person.",
            "Job Description describes what is to be done.",
            "Job Specification describes who is needed to do it.",
        ],
        misconception_tags=["inverts_job_description_and_job_specification", "confuses_documents_with_payroll_records"],
        svg_diagram=svg,
    )


def build_08_internal_recruitment_methods_and_sources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"{company} decides to utilize internal recruitment to fill an open supervisory post. "
        "Which of the following represents authentic internal recruitment methods?"
    )
    correct = "Internal company intranet postings, staff notice board advertisements, internal circular memos, promotions, and lateral staff transfers."
    distractors = [
        "Contracting an external recruitment headhunter agency and placing billboard ads along national highways.",
        "Broadcasting radio advertisements on national commercial stations during morning rush hour.",
        "Setting up a recruitment booth at a national university graduate career exhibition.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="08_internal_recruitment_methods_and_sources",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Internal recruitment targets current staff within the enterprise using internal communication channels such as "
            "the company intranet, staff notice boards, internal circulars, promotions, and departmental transfers."
        ),
        hints=[
            "Internal recruitment searches inside the current employee roster.",
            "Look for internal communication tools like notice boards, circulars, and intranets.",
            "External agencies, university career fairs, and radio spots are external sources.",
        ],
        misconception_tags=["confuses_internal_channels_with_external_agencies", "classifies_career_fairs_as_internal"],
        svg_diagram=svg,
    )


def build_09_internal_recruitment_advantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Why might {company} prioritize internal recruitment over external recruitment when filling a supervisory vacancy?"
    )
    correct = "It boosts employee morale, reduces recruitment and onboarding costs, shortens induction time, and utilizes known employee performance records."
    distractors = [
        "It guarantees that no employee will ever demand an annual salary increase in the future.",
        "It eliminates the need to comply with the Basic Conditions of Employment Act.",
        "It introduces fresh, completely unprecedented perspectives from rival industries.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="09_internal_recruitment_advantages",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Internal recruitment offers several key benefits: existing staff performance and reliability are already proven, "
            "promotional pathways motivate employees, onboarding is quicker and cheaper, and company culture is already understood."
        ),
        hints=[
            "Promoting existing employees provides clear career advancement, raising staff morale.",
            "It is faster and cheaper because current employees already know company operations.",
            "Bringing in outside perspectives is an external recruitment advantage, not internal.",
        ],
        misconception_tags=["confuses_internal_advantages_with_external_advantages", "assumes_internal_hiring_removes_statutory_duties"],
        svg_diagram=svg,
    )


def build_10_internal_recruitment_disadvantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"What is a significant potential disadvantage or limitation when {company} relies strictly on internal recruitment?"
    )
    correct = "It limits the applicant pool, prevents the injection of fresh ideas and innovative skills, and can foster resentment or jealousy among unsuccessful colleagues."
    distractors = [
        "It results in exorbitant agency placement fees and lengthy overseas background investigations.",
        "It requires all internal candidates to be retrenched before applying for the vacant post.",
        "It causes the immediate loss of all company intellectual property to external competitors.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="10_internal_recruitment_disadvantages",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Internal recruitment restricts talent to the existing staff pool, missing out on outside innovation. "
            "It also creates a new vacancy in the promoted person's previous post and can spark workplace friction among passed-over peers."
        ),
        hints=[
            "When you only promote from within, you miss out on new outside thinking and innovation.",
            "Colleagues who applied but were not chosen may feel bitter or demotivated.",
            "High agency placement fees relate to external agencies, not internal hiring.",
        ],
        misconception_tags=["attributes_external_agency_costs_to_internal_hiring", "overlooks_interpersonal_rivalry_risks"],
        svg_diagram=svg,
    )


def build_11_external_recruitment_methods_and_sources(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]
    vacancy = sc["vacancy"]

    prompt = (
        f"{company} seeks to attract top-tier external candidates for the post of {vacancy}. "
        "Which set of recruitment sources reflects effective external recruitment channels?"
    )
    correct = "Specialist recruitment agencies, professional online portals (LinkedIn/careers websites), print newspapers, trade journals, and university career fairs."
    distractors = [
        "Sending an internal WhatsApp message to existing factory shift supervisors only.",
        "Posting a paper memo on the internal staff cafeteria bulletin board.",
        "Promoting the senior apprentice directly without considering outside applicants.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="11_external_recruitment_methods_and_sources",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "External recruitment reaches outside the enterprise via recruitment agencies, digital career portals, "
            "national print media, professional association publications, and university campuses."
        ),
        hints=[
            "External recruitment looks beyond the company's existing workforce.",
            "Channels include employment agencies, online job boards, newspapers, and universities.",
            "Cafeteria notices and internal memos are internal methods.",
        ],
        misconception_tags=["confuses_external_sources_with_internal_memos", "classifies_intranet_as_external"],
        svg_diagram=svg,
    )


def build_12_external_recruitment_advantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"What is the primary operational advantage when {company} recruits externally for a specialized managerial position?"
    )
    correct = "It brings in new perspectives, cutting-edge industry skills, a wider pool of talent, and assists in meeting Employment Equity demographic targets."
    distractors = [
        "It eliminates all onboarding training costs because external candidates know the company's systems instantly.",
        "It prevents existing employees from ever feeling demotivated or passed over.",
        "It guarantees that the candidate will never resign or demand higher compensation.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="12_external_recruitment_advantages",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "External recruitment introduces fresh ideas, modern techniques, and scarce skills from other organizations. "
            "It also expands the candidate pool to advance employment equity targets and avoids internal factional bias."
        ),
        hints=[
            "Outside hires bring fresh perspectives and innovative practices learned elsewhere.",
            "A wider talent pool makes it easier to recruit designated groups under Employment Equity.",
            "External candidates actually require more onboarding, not less.",
        ],
        misconception_tags=["assumes_external_hires_require_zero_training", "overlooks_employment_equity_benefits"],
        svg_diagram=svg,
    )


def build_13_external_recruitment_disadvantages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Which factor represents a major disadvantage or risk when {company} recruits personnel from external sources?"
    )
    correct = "High advertising and agency costs, lengthy selection processes, extended induction periods, and the risk that the candidate may not fit the corporate culture."
    distractors = [
        "The inability to find any applicants with relevant South African work experience.",
        "Automatic disqualification from receiving national skills development grants.",
        "Immediate cancellation of all existing employee contracts of employment.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="13_external_recruitment_disadvantages",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "External recruitment is expensive (agency fees, advertising costs), time-consuming (vetting, interviewing), "
            "requires longer onboarding, and carries the risk that an external candidate might struggle with company culture."
        ),
        hints=[
            "External hiring involves significant expenses like agency commissions and job ads.",
            "It takes time to interview, verify backgrounds, and onboard newcomers.",
            "There is always a risk that a newcomer will clash with existing corporate culture.",
        ],
        misconception_tags=["ignores_financial_cost_of_external_recruitment", "underestimates_culture_fit_risks"],
        svg_diagram=svg,
    )


def build_14_selection_procedure_systematic_steps(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    hr_manager = sc["hr_manager"]
    company = sc["company"]

    prompt = (
        f"Following the closure of job applications at {company}, {hr_manager} manages the selection procedure. "
        "Which sequence correctly outlines the systematic steps of the selection procedure?"
    )
    correct = "Screening CVs -> shortlisting candidates -> conducting interviews -> verifying references & qualifications -> administering relevant tests -> making a formal employment offer."
    distractors = [
        "Signing the contract -> paying one month salary in advance -> screening CVs -> conducting interviews.",
        "Conducting interviews -> advertising the vacancy -> screening CVs -> retrenching the candidate.",
        "Filing criminal charges -> shortlisting all candidates -> offering jobs to all applicants without interviews.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="14_selection_procedure_systematic_steps",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The selection funnel proceeds systematically: screening CVs against the job specification, compiling a shortlist, "
            "interviewing, checking references and credentials, conducting permissible assessments, and offering employment."
        ),
        hints=[
            "Cross-check recruitment vs selection steps, BCEA/LRA/EEA compliance, and induction vs training purposes to rule out distractors.",
            "CV screening and shortlisting occur before interviews are scheduled.",
            "References and tests precede the final job offer.",
        ],
        misconception_tags=["inverts_interview_and_shortlisting_stages", "confuses_selection_steps_with_onboarding"],
        svg_diagram=svg,
    )


def build_15_screening_cvs_and_shortlisting_candidates(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]
    vacancy = sc["vacancy"]

    prompt = (
        f"{company} receives 150 curriculum vitae (CVs) for the post of {vacancy}. "
        "How should the selection committee conduct the CV screening and shortlisting stage fairly and effectively?"
    )
    correct = "Evaluate each CV against predetermined, objective criteria established in the job specification, selecting only applicants who meet the minimum requirements."
    distractors = [
        "Discard half the applications randomly without opening them to reduce the committee's workload.",
        "Shortlist only candidates who belong to the same sports club or extended family as the HR director.",
        "Rank applicants based on their handwriting style, personal astrological signs, or fashion photographs.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="15_screening_cvs_and_shortlisting_candidates",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "CV screening must be transparent and objective. Reviewers measure qualifications, skills, and experience against the "
            "predetermined job specification, producing a manageable shortlist of qualified candidates for interviews."
        ),
        hints=[
            "Shortlisting must be based on objective job requirements, not nepotism or arbitrary whim.",
            "The job specification provides the benchmark criteria.",
            "Arbitrary dismissal of CVs violates principles of fair labour practice.",
        ],
        misconception_tags=["condones_nepotism_and_arbitrary_filtering", "neglects_objective_shortlisting_criteria"],
        svg_diagram=svg,
    )


def build_16_reference_and_background_checks(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    hr_manager = sc["hr_manager"]
    company = sc["company"]

    prompt = (
        f"Why must {hr_manager} at {company} conduct thorough reference and qualification checks prior to making a final appointment?"
    )
    correct = "To verify the authenticity of educational degrees, confirm past employment track records and conduct, and prevent fraudulent misrepresentation."
    distractors = [
        "To secretly uncover the candidate's personal religious affiliations and medical prescriptions.",
        "To instruct previous employers to immediately blacklist the candidate from the South African economy.",
        "To avoid paying statutory Unemployment Insurance Fund contributions after appointment.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="16_reference_and_background_checks",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Reference and background checks verify the truthfulness of the candidate's CV: confirming genuine qualifications with institutions, "
            "checking past performance with referees, and validating integrity before formal appointment."
        ),
        hints=[
            "Resume fraud (fabricated qualifications) is a major risk in recruitment.",
            "Checking references validates work history, performance, and conduct.",
            "Checks must remain professional and compliant with privacy laws (POPIA).",
        ],
        misconception_tags=["treats_reference_checks_as_unlawful_surveillance", "underestimates_credential_fraud_risks"],
        svg_diagram=svg,
    )


def build_17_role_and_responsibilities_of_interviewer_before_interview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    hr_manager = sc["hr_manager"]

    prompt = (
        f"Prior to conducting panel interviews for a key position, what preparatory actions must {hr_manager} undertake?"
    )
    correct = "Book a quiet, private venue, review candidate CVs thoroughly, prepare standardized core questions aligned with the job specification, and brief panel members."
    distractors = [
        "Decide who will be appointed before conducting any interviews to save time during the session.",
        "Prepare offensive and humiliating personal questions to test if the candidate cries under pressure.",
        "Send the employment contract to all shortlisted candidates before the interviews take place.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="17_role_and_responsibilities_of_interviewer_before_interview",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Before the interview, the interviewer must arrange a private venue, review the job specification, "
            "familiarize themselves with each candidate's CV, prepare standardized competency questions, and align the scoring rubric."
        ),
        hints=[
            "Pre-interview preparation ensures fairness, structure, and professionalism.",
            "Standardized questions allow objective comparison between candidates.",
            "A comfortable, private room prevents interruptions.",
        ],
        misconception_tags=["assumes_interviews_can_be_unprepared_and_improvised", "predetermines_hiring_decisions"],
        svg_diagram=svg,
    )


def build_18_role_and_responsibilities_of_interviewer_during_interview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    hr_manager = sc["hr_manager"]

    prompt = (
        f"During the live interview session, which practice reflects the professional responsibilities of {hr_manager} as lead interviewer?"
    )
    correct = "Put the candidate at ease, ask clear job-related questions, listen actively without interrupting, take objective notes, and allow the candidate to ask questions."
    distractors = [
        "Monopolize the entire meeting by boasting about personal achievements while candidate sits silently.",
        "Ask intrusive questions about the candidate's family planning, marital status, and political views.",
        "Fall asleep behind the desk and refuse to provide information about the company or the job.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="18_role_and_responsibilities_of_interviewer_during_interview",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "During the interview, the interviewer welcomes the candidate, maintains a cordial environment, poses standardized job-related questions, "
            "listens attentively, records objective notes, and answers the candidate's inquiries about the role."
        ),
        hints=[
            "The interviewer should create an environment where the candidate can showcase their competence.",
            "Questions must stay strictly job-related to avoid unfair discrimination under the EEA.",
            "Candidates should be given time to speak and ask questions.",
        ],
        misconception_tags=["asks_discriminatory_personal_questions", "dominates_conversation_instead_of_listening"],
        svg_diagram=svg,
    )


def build_19_role_of_interviewee_during_interview(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"A job applicant is being interviewed for an operational post at {company}. "
        "Which conduct represents the role and best practice of the interviewee during an interview?"
    )
    correct = "Arrive promptly, greet the panel politely, maintain professional posture and eye contact, answer questions concisely with authentic examples, and ask relevant questions about the role."
    distractors = [
        "Interrupt the panel repeatedly, insult previous employers, and demand an immediate cash signing bonus.",
        "Refuse to answer any questions regarding technical qualifications or past industry experience.",
        "Answer mobile phone calls during the interview and browse social media apps while the panel speaks.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="19_role_of_interviewee_during_interview",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "An interviewee should arrive on time, dress professionally, maintain good posture and eye contact, listen carefully, "
            "provide honest and specific examples of competence, and demonstrate genuine interest by asking thoughtful questions."
        ),
        hints=[
            "Punctuality, professional etiquette, and clear communication are essential for interviewees.",
            "Providing concrete examples from past work demonstrates competence.",
            "Criticizing former employers or displaying poor manners hurts chances.",
        ],
        misconception_tags=["condones_unprofessional_interviewee_behaviour", "assumes_interviewees_should_not_ask_questions"],
        svg_diagram=svg,
    )


def build_20_purpose_and_administration_of_employment_tests(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]
    vacancy = sc["vacancy"]

    prompt = (
        f"{company} administers practical competency and psychometric tests when evaluating finalists for {vacancy}. "
        "What legal and professional standards must employment testing strictly satisfy in South Africa?"
    )
    correct = "Tests must be scientifically valid, reliable, fair, unbiased, and demonstrably related to the requirements of the job without cultural bias."
    distractors = [
        "Tests must be designed to automatically fail all candidates over the age of thirty.",
        "Tests can be completely random guessing games that bear no connection to the advertised post.",
        "Tests are prohibited under all circumstances by South African labour law regardless of the position.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="20_purpose_and_administration_of_employment_tests",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Under Section 8 of the Employment Equity Act, psychological and psychometric testing is only lawful if the test "
            "is scientifically valid, reliable, applied fairly to all employees, and not biased against any employee or group."
        ),
        hints=[
            "Testing must be valid, reliable, and fair under South African labour law.",
            "It must measure actual job requirements, not cultural or socio-economic background.",
            "Arbitrary or discriminatory tests violate the Employment Equity Act.",
        ],
        misconception_tags=["assumes_all_testing_is_illegal", "ignores_scientific_validity_requirements"],
        svg_diagram=svg,
    )


def build_21_employment_offer_and_appointment_letter(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    hr_manager = sc["hr_manager"]
    company = sc["company"]

    prompt = (
        f"Once the preferred candidate is selected, {hr_manager} issues an official letter of appointment. "
        "What is the legal and administrative significance of the formal employment offer?"
    )
    correct = "It formally offers the post to the successful applicant, outlining the core terms (salary, start date, probation, title) and requiring written acceptance to form a binding agreement."
    distractors = [
        "It cancels all South African labour protections and gives the employer the right to alter terms without notice.",
        "It forces the candidate to immediately forfeit all personal belongings and intellectual property to the employer.",
        "It represents an informal suggestion with zero legal effect on either party.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="21_employment_offer_and_appointment_letter",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "The appointment letter formally conveys the job offer, specifying key terms such as position, commencement date, "
            "remuneration, working hours, and conditions. Once accepted in writing, a legally binding employment relationship is established."
        ),
        hints=[
            "An offer of appointment becomes legally binding once accepted in writing.",
            "It outlines key employment terms: start date, salary, probation, and title.",
            "It initiates the formal contract of employment.",
        ],
        misconception_tags=["believes_offer_letters_have_no_legal_weight", "confuses_offer_letter_with_resignation"],
        svg_diagram=svg,
    )


def build_22_legal_requirements_of_employment_contract(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"When drawing up an employment contract at {company}, what fundamental legal requirement must management respect?"
    )
    correct = "The contract must be in writing, signed by both parties voluntarily, and its terms cannot be less favourable than the minimum standards set by the BCEA."
    distractors = [
        "The contract can legally waive all minimum wage and annual leave rights if the employee is desperate for work.",
        "The contract must be drafted in secret without the employee ever being permitted to read the clauses.",
        "The contract must require the employee to work 80 hours per week without any overtime remuneration.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="22_legal_requirements_of_employment_contract",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "An employment contract must be entered into voluntarily, signed by both parties, and comply with South African law. "
            "Under the BCEA, contract terms cannot fall below statutory minimum floors (working hours, leave, notice periods)."
        ),
        hints=[
            "Contracts cannot contract out of basic legal rights established in the BCEA.",
            "Both employer and employee must enter the agreement freely and sign it.",
            "Statutory minimum standards always take precedence over exploitative clauses.",
        ],
        misconception_tags=["believes_employers_can_contract_out_of_bcea", "assumes_unilateral_contracts_are_lawful"],
        svg_diagram=svg,
    )


def build_23_mandatory_aspects_of_employment_contract(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"Under Section 29 of the Basic Conditions of Employment Act, which particulars MUST be included in {company}'s employment contracts?"
    )
    correct = "Full names of employer and employee, job title, brief job description, workplace location, ordinary working hours, remuneration details, leave entitlements, and notice period."
    distractors = [
        "The names, ages, and medical records of all the employee's extended family members.",
        "A binding pledge never to join a registered trade union or participate in workplace dispute resolution.",
        "The exact market price of the company's shares on the Johannesburg Stock Exchange.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="23_mandatory_aspects_of_employment_contract",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Section 29 of the BCEA mandates written particulars of employment: employer/employee identity, job title, description, "
            "place of work, working hours, rate of pay and calculation method, deductions, leave provisions, and termination notice periods."
        ),
        hints=[
            "BCEA Section 29 lists the essential written particulars required in every employment contract.",
            "Items include job description, remuneration, working hours, leave, and termination notice.",
            "Clauses banning trade union membership are illegal in South Africa.",
        ],
        misconception_tags=["includes_unlawful_yellow_dog_anti_union_clauses", "omits_statutory_bcea_particulars"],
        svg_diagram=svg,
    )


def build_24_probationary_periods_and_performance_monitoring(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"A newly appointed employee at {company} is placed on a three-month probation period. "
        "What is the legitimate purpose of probation, and what duty does the employer have during this period?"
    )
    correct = "To assess the employee's work performance and suitability for the job, with the employer required to provide training, guidance, and reasonable opportunity to improve."
    distractors = [
        "To deny the employee any salary or remuneration during the first three months of employment.",
        "To dismiss the employee instantly without giving reasons, evaluation, or fair procedure.",
        "To force the employee to perform personal domestic chores for company executives.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="24_probationary_periods_and_performance_monitoring",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Probation allows the employer to evaluate whether an employee can perform the job to required standards. "
            "Under the LRA Code of Good Practice, the employer must provide proper training, guidance, and feedback before considering dismissal for poor performance."
        ),
        hints=[
            "Probation evaluates job suitability, but employees still enjoy labour protection under the LRA.",
            "Employers must provide constructive feedback, coaching, and a fair chance to meet standards.",
            "Probation is not an excuse for unpaid work or arbitrary dismissal.",
        ],
        misconception_tags=["assumes_probation_allows_arbitrary_firing", "believes_probationary_work_is_unpaid"],
        svg_diagram=svg,
    )


def build_25_analysis_and_remediation_of_employment_contracts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sc = rng.choice(ENTERPRISE_HR_BANK)
    company = sc["company"]

    prompt = (
        f"An employment contract issued by {company} states: 'The employee agrees to work 60 hours per week at normal pay and forfeits all annual leave for the first two years.' "
        "How should an HR compliance auditor critically evaluate and remediate this contract?"
    )
    correct = "The clause is unlawful; amend ordinary hours to a maximum of 45 hours per week with overtime pay, and restore statutory annual leave of at least 21 consecutive days per year."
    distractors = [
        "Approve the contract as fully compliant because employees have the right to waive all statutory protections.",
        "Remediate the contract by increasing working hours to 75 hours per week without breaks.",
        "Dismiss the employee immediately for questioning the legality of the company's contract templates.",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    svg = build_recruitment_and_selection_funnel_svg(seed)
    return make_6pillar_question(
        subskill_id="25_analysis_and_remediation_of_employment_contracts",
        question_text=prompt,
        options=options,
        correct_answer=correct,
        explanation=(
            "Under the BCEA, maximum ordinary working hours are 45 per week, and employees are entitled to at least 21 consecutive days of paid annual leave. "
            "Any clause attempting to reduce standards below this floor is legally invalid and must be corrected."
        ),
        hints=[
            "The BCEA sets a legal ceiling of 45 ordinary hours per week and a floor of 21 consecutive days of annual leave.",
            "Contracts cannot legally force employees to work beyond statutory limits without overtime pay.",
            "Unlawful clauses must be amended to meet or exceed BCEA minimums.",
        ],
        misconception_tags=["believes_contractual_waivers_override_bcea", "ignores_45_hour_weekly_limit"],
        svg_diagram=svg,
    )


# ---------------------------------------------------------------------------
# Dictionary of Archetype Builders 01–25
# ---------------------------------------------------------------------------

BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_role_of_human_resources_function": build_01_role_of_human_resources_function,
    "02_meaning_and_purpose_of_recruitment": build_02_meaning_and_purpose_of_recruitment,
    "03_recruitment_procedure_steps": build_03_recruitment_procedure_steps,
    "04_job_analysis_concept_and_purpose": build_04_job_analysis_concept_and_purpose,
    "05_job_description_key_components": build_05_job_description_key_components,
    "06_job_specification_key_components": build_06_job_specification_key_components,
    "07_distinguishing_job_description_vs_job_specification": build_07_distinguishing_job_description_vs_job_specification,
    "08_internal_recruitment_methods_and_sources": build_08_internal_recruitment_methods_and_sources,
    "09_internal_recruitment_advantages": build_09_internal_recruitment_advantages,
    "10_internal_recruitment_disadvantages": build_10_internal_recruitment_disadvantages,
    "11_external_recruitment_methods_and_sources": build_11_external_recruitment_methods_and_sources,
    "12_external_recruitment_advantages": build_12_external_recruitment_advantages,
    "13_external_recruitment_disadvantages": build_13_external_recruitment_disadvantages,
    "14_selection_procedure_systematic_steps": build_14_selection_procedure_systematic_steps,
    "15_screening_cvs_and_shortlisting_candidates": build_15_screening_cvs_and_shortlisting_candidates,
    "16_reference_and_background_checks": build_16_reference_and_background_checks,
    "17_role_and_responsibilities_of_interviewer_before_interview": build_17_role_and_responsibilities_of_interviewer_before_interview,
    "18_role_and_responsibilities_of_interviewer_during_interview": build_18_role_and_responsibilities_of_interviewer_during_interview,
    "19_role_of_interviewee_during_interview": build_19_role_of_interviewee_during_interview,
    "20_purpose_and_administration_of_employment_tests": build_20_purpose_and_administration_of_employment_tests,
    "21_employment_offer_and_appointment_letter": build_21_employment_offer_and_appointment_letter,
    "22_legal_requirements_of_employment_contract": build_22_legal_requirements_of_employment_contract,
    "23_mandatory_aspects_of_employment_contract": build_23_mandatory_aspects_of_employment_contract,
    "24_probationary_periods_and_performance_monitoring": build_24_probationary_periods_and_performance_monitoring,
    "25_analysis_and_remediation_of_employment_contracts": build_25_analysis_and_remediation_of_employment_contracts,
}

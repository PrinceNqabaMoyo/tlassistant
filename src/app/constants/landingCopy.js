// Centralized copy for the Fundile Personal Learning Management System landing page.
// Strictly adheres to South African National Curriculum Standards universal wording
// (zero examining-body acronyms) and POPIA Section 35 child-privacy standards.

export const HERO_COPY = {
  leadLine: 'Grade 7–12 personalized learning management system',
  titlePrefix: 'Excellence in',
  typingSubjects: [
    'Mathematics',
    'Physical Sciences',
    'Life Sciences',
    'Natural Sciences',
    'Mathematical Literacy',
    'Technical Mathematics',
    'Accounting',
    'Business Studies',
    'EMS',
    'every subject.',
  ],
  tagline: 'Use Fundile, become a top student.',
  summary:
    'Personalised learning. Unlimited practice. Step-by-step progression and weakness remediation.',
  primaryCta: '2-week free trial',
  secondaryCta: 'How it works ↓',
  pricingPillCta: 'Pricing',
  pricingAnchorLabel: 'Plans from R80/month',
  trialNote: 'No card required.',
  alignmentBadge: '100% Aligned with South African National Curriculum Standards',
};

export const PROOF_STRIP_METRICS = [
  {
    key: 'subjects',
    value: '9 Core Subjects',
    caption: 'Grades 7–12 National Syllabus',
    accentClass: 'text-[#061B3A]',
  },
  {
    key: 'topics',
    value: '476+ Topics',
    caption: 'Fresh exam variants every session',
    accentClass: 'text-[#061B3A]',
  },
  {
    key: 'verified',
    value: '100% Verified',
    caption: 'Deterministic marking · Zero AI guessing',
    accentClass: 'text-[#FF7A00]',
  },
  {
    key: 'data',
    value: '< 2 MB / Week',
    caption: 'Ultra-lean data · Phone & laptop ready',
    accentClass: 'text-[#061B3A]',
  },
];

export const EXPLORE_COPY = {
  title: 'Try Fundile now — no signup required',
  buttonText: 'Explore',
  gradeOptions: ['Grade 7', 'Grade 8', 'Grade 9', 'Grade 10', 'Grade 11', 'Grade 12'],
  subjectOptions: {
    'Grade 7': ['Economic and Management Sciences', 'Mathematics', 'Natural Sciences'],
    'Grade 8': ['Economic and Management Sciences', 'Mathematics', 'Natural Sciences'],
    'Grade 9': ['Economic and Management Sciences', 'Mathematics', 'Natural Sciences'],
    'Grade 10': [
      'Mathematics',
      'Accounting',
      'Business Studies',
      'Physical Sciences',
      'Life Sciences',
      'Mathematical Literacy',
      'Technical Mathematics',
    ],
    'Grade 11': [
      'Mathematics',
      'Accounting',
      'Business Studies',
      'Physical Sciences',
      'Life Sciences',
      'Mathematical Literacy',
      'Technical Mathematics',
    ],
    'Grade 12': [
      'Mathematics',
      'Accounting',
      'Business Studies',
      'Physical Sciences',
      'Life Sciences',
      'Mathematical Literacy',
      'Technical Mathematics',
    ],
  },
  selectGradePrompt: 'Select your grade',
  selectSubjectPrompt: 'Select a subject',
  selectTopicPrompt: 'Select a topic',
  questionLabel: 'Question {n} of 3',
  answerPlaceholder: 'Type your answer here...',
  submitAnswer: 'Submit answer',
  nextQuestion: 'Next question',
  feedbackTitle: 'Feedback',
  subscribePopup: {
    title: "You've used your 3 free Explore questions",
    body: 'Start your 2-week free trial for unlimited practice + a personal improvement plan based on your work.',
    cta: 'Start 2-week free trial',
    dismiss: 'Maybe later',
  },
};

export const HIDDEN_CURRICULUM = {
  eyebrow: 'Why a Personal Learning Management System',
  title: 'Most learners are surprised by the exam. They should not be.',
  body: 'Day-to-day classwork rarely looks like the final exam, generic chatbots hand out answers while inventing wrong calculations, and video streams burn through mobile data. Fundile builds independent exam mastery.',
  oldWayTitle: 'Generic AI Chatbots & Video Streams',
  oldWayPoints: [
    {
      lead: 'Hands the answer away:',
      detail: 'Solves homework for the learner without building real problem-solving skill.',
    },
    {
      lead: 'Calculation hallucinations:',
      detail: 'Generic chatbots regularly invent formulas, miscalculate VAT, and unbalance ledgers.',
    },
    {
      lead: 'Heavy mobile data costs:',
      detail: 'Streaming a single hour of video lessons consumes 450 MB+ of airtime.',
    },
  ],
  fundileWayTitle: 'Personal Learning Management System',
  fundileWayPoints: [
    {
      lead: 'Socratic guidance:',
      detail: 'Nudges you to discover the next step yourself and verifies every line of your working.',
    },
    {
      lead: '100% verified precision:',
      detail: 'Every mathematical step, science plate, and double-entry ledger is computed from verified ground truth.',
    },
    {
      lead: 'Ultra-lean data (< 2 MB/week):',
      detail: 'Crisp SimuLearn animations and offline-capable practice on any phone or computer.',
    },
  ],
};

export const HOW_IT_WORKS = {
  eyebrow: 'SimuLearn · Inside the Question Workspace',
  titleLead: 'Know where you stand. Fix where you slip.',
  titleHighlight: 'Walk into every exam ready.',
  subtitle:
    'Each subject runs inside its own self-contained workspace screen: read the prompt, enter your working, click Submit Answer, and see real part-mark verdicts, SimuLearn replays, or guided retries appended right below your answer.',
  steps: [
    {
      step: '01',
      title: 'Question Shown',
      body: 'Read an authentic exam-standard prompt with clear mark allocation in your native subject workspace.',
    },
    {
      step: '02',
      title: 'Type & Submit',
      body: 'Enter step-by-step working, ledger entries, or diagram labels and click Submit Answer.',
    },
    {
      step: '03',
      title: 'Guided Hint & Part Credit',
      body: 'Receive fair consequential marks for valid steps and a targeted Socratic hint without giving the answer away.',
    },
    {
      step: '04',
      title: 'Fix & Resubmit',
      body: 'Correct the exact slip directly inside your workspace and resubmit for verification.',
    },
    {
      step: '05',
      title: 'Verdict & Official Memo',
      body: 'Review full marks, side-by-side answer comparison, and the official step-by-step worked memorandum.',
    },
  ],
};

export const NATIONAL_CURRICULUM_ALIGNMENT = {
  eyebrow: '100% Aligned with South African National Curriculum Standards',
  title: 'The difference is not the curriculum — it is the preparation.',
  didYouKnow:
    'Did you know? Public, private, and independent schools across South Africa all rest on the same official national curriculum foundation.',
  intro:
    'Public, private, and independent schools across South Africa all rest on the same official national curriculum foundation. Fundile prepares learners in Grades 7–12 to excel at the highest level of examination depth.',
  cards: [
    {
      key: 'public',
      title: 'Public Schools',
      body: 'Complete term-by-term topic coverage with authentic exam question archetypes and official time pacing.',
    },
    {
      key: 'independent',
      title: 'Independent Schools',
      body: 'Higher-order multi-step synthesis and rigorous rubric standards benchmarked for top academic achievement.',
    },
    {
      key: 'home',
      title: 'Home Education',
      body: 'Structured personal pacing and diagnostic checkpoints so independent learners complete every term with certainty.',
    },
  ],
  flow: {
    foundation: {
      label: 'National Curriculum Standards',
      caption: 'The official South African national curriculum statements across Grades 7–12.',
    },
    bodies: [
      { label: 'Public Schools', caption: 'National state curriculum examinations' },
      { label: 'Independent Schools', caption: 'Private & independent school examinations' },
      { label: 'Home Education', caption: 'Independent & distance assessment bodies' },
    ],
    outcome: {
      label: 'Senior Certificate Readiness',
      caption: 'Quality-assured Grade 7–12 preparation benchmarked for university entry.',
    },
  },
  table: {
    columns: ['Public Schools', 'Independent Schools', 'Distance & Home Education'],
    rows: [
      {
        label: 'Curriculum Standard',
        values: [
          'South African National Curriculum',
          'South African National Curriculum',
          'South African National Curriculum',
        ],
      },
      {
        label: 'Qualification',
        values: [
          'National Senior Certificate',
          'National Senior Certificate',
          'National Senior Certificate',
        ],
      },
      {
        label: 'Quality Assurance',
        values: ['National Quality Standard', 'National Quality Standard', 'National Quality Standard'],
      },
      {
        label: 'Assessment Style',
        values: [
          'Standardized national examination format',
          'Higher-order cognitive & application emphasis',
          'Flexible, continuous & independent assessment',
        ],
      },
    ],
  },
  disclaimer:
    'Fundile is an independent educational platform aligned with the official South African National Curriculum Statements. All examination board names and trademarks belong to their respective owners.',
};

export const INTERNAL_CONSISTENCY = {
  title: 'Internally consistent, always.',
  body: 'Every question and its answer are generated from the same underlying logic, so they are always internally consistent. If you ever spot a discrepancy, tell us — we will fix it.',
  cta: 'Report a discrepancy',
  ctaHref: 'mailto:info@fundile.com?subject=Question%20discrepancy%20report',
};

export const TEACHERS_LINK = {
  text: 'Fundile for teachers, tutors, and schools is live.',
  cta: 'Explore School & Teacher Cockpit',
  href: '#audiences',
};

export const PRICING_COPY = {
  eyebrow: 'Simple & Transparent Pricing',
  titleLead: 'Every subject. One personal LMS.',
  titleHighlight: 'Less than one tutoring hour.',
  anchor:
    'Private tutoring costs R150–R350 per hour for a single subject. Start Fundile with a 2-week free trial—no card required.',
  trial: {
    duration: '2 weeks',
    cardRequired: false,
    cancelAnytime: true,
    includes: 'All 9 core subjects across Grades 7–12 included',
  },
  tiers: [
    {
      key: 'monthly',
      name: 'Monthly Pass',
      badge: 'Flexible',
      price: 'R80',
      cadence: '/ month',
      summary: 'Month-to-month access across every subject. Cancel anytime.',
      features: [
        'All 9 core subjects across Grades 7–12',
        'Diagnostic, scaffold, practice & timed exam modes',
        'Step-by-step method marking & 3-tier Socratic hints',
        'Ultra-lean data (< 2 MB per week) & offline study packs',
      ],
      cta: 'Start 2-week free trial',
      directCta: 'Choose Monthly Pass',
      featured: false,
    },
    {
      key: 'term',
      name: 'Term Pass (3 Months)',
      badge: 'R50 / mo',
      ribbon: 'Most popular · Save R90',
      price: 'R150',
      cadence: '/ term',
      summary: 'Aligned with South African school term test and exam cycles.',
      features: [
        'Everything in Monthly Pass',
        'Post-exam diagnostic autopsies & 5-minute Focus Fixes',
        'SimuLearn step-by-step worked solution replays',
        'In-app Parent Academic Pulse & teacher notices',
      ],
      cta: 'Start 2-week free trial',
      directCta: 'Choose Term Pass',
      featured: true,
    },
    {
      key: 'annual',
      name: 'Annual Pass (12 Months)',
      badge: 'Save R460',
      price: 'R500',
      cadence: '/ year',
      summary: 'About R42/month · Complete 4-term academic year coverage.',
      features: [
        'All 4 school terms covered',
        'Mid-year & final exam countdown revision packs',
        'Printable exam papers & full worked marking memos',
        'Multi-child household guardian portal included',
      ],
      cta: 'Start 2-week free trial',
      directCta: 'Choose Annual Pass',
      featured: false,
    },
  ],
  schools: {
    badge: 'Schools & SGBs',
    title: 'Institutional & Departmental Volume Licensing',
    body: 'Equip entire grades with Teacher Cockpits, 3-click test & memo authoring, class misconception heatmaps, cross-class syllabus pacing dashboards, in-app parent broadcasts, and 1-click official CSV mark ledger exports.',
    cta: 'Inquire for Schools →',
    href: 'mailto:info@fundile.com?subject=School%20Institutional%20Licensing%20Inquiry',
  },
};

export const FAQ = {
  eyebrow: 'Questions',
  title: 'Straight answers.',
  items: [
    {
      q: "How does Fundile align with my child's school exams (public, independent, or homeschool)?",
      a: 'All public, private, independent, and home-education schools in South Africa share the same official South African National Curriculum foundation. Fundile is 100% aligned with these national academic standards across Grades 7–12, preparing learners for both standard and higher-order multi-step examination depth.',
    },
    {
      q: 'Which grades and subjects are included in the R80 / R150 / R500 pass?',
      a: 'Every single pass unlocks all 9 core subjects across Grades 7–12: Mathematics, Physical Sciences, Life Sciences, Natural Sciences, Accounting, Business Studies, Economic & Management Sciences (EMS), Mathematical Literacy, and Technical Mathematics.',
    },
    {
      q: 'Can a learner start independently now and link to their school classroom later?',
      a: "Yes. Individual learners and parents can subscribe directly and start immediately. If their school later joins Fundile, their existing account links seamlessly to their teacher's classroom using a school passkey without losing any mastery history.",
    },
    {
      q: 'How much mobile data does Fundile use compared to video lessons?',
      a: 'Fundile uses lightweight vector SimuLearn animations, offline-cached study packs, and deterministic exercises instead of heavy video streams—keeping weekly usage under 2 MB compared to 450 MB+ for a single hour of online video.',
    },
    {
      q: "Is my child's personal information safe under POPIA?",
      a: 'Yes. Fundile strictly enforces Protection of Personal Information Act (POPIA) Section 35 child data privacy standards, including POPIA-protected in-app parent academic pulses with zero external phone-number sharing. We never sell student data or show third-party advertisements.',
    },
  ],
};

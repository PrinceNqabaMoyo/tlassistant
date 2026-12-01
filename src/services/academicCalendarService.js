import { doc, getDoc, setDoc, serverTimestamp } from 'firebase/firestore';

export const ACADEMIC_CALENDAR_STORAGE_KEY = 'fundile_academic_calendar_v1';
export const ACADEMIC_CALENDAR_EVENT = 'fundile:academic-calendar-updated';

export const DEFAULT_ACADEMIC_CALENDAR_2027 = {
  academicYear: 2027,
  term1Start: '2027-01-11',
  term1End: '2027-03-19',
  term1ExamStart: '', // Blank = auto 14 days before term1End (last 2 weeks of Term 1)
  term2Start: '2027-04-06',
  term2End: '2027-06-25',
  term2ExamStart: '2027-05-24', // June Senior Supplemental & Mid-Year Exam window
  term3Start: '2027-07-20',
  term3End: '2027-09-22',
  term3ExamStart: '', // Blank = auto 14 days before term3End (last 2 weeks of Term 3)
  term4Start: '2027-10-05',
  term4End: '2027-12-10',
  term4ExamStart: '2027-10-25', // Gr 12 Final & Year-End Exam window
  nextYearTerm1Start: '2028-01-12',
};

const ISO_DATE_RE = /^\d{4}-\d{2}-\d{2}$/;

function parseSastStart(isoDate) {
  if (!isoDate || !ISO_DATE_RE.test(isoDate)) return null;
  const d = new Date(`${isoDate}T07:30:00+02:00`);
  return Number.isNaN(d.getTime()) ? null : d;
}

function parseSastEnd(isoDate) {
  if (!isoDate || !ISO_DATE_RE.test(isoDate)) return null;
  const d = new Date(`${isoDate}T17:00:00+02:00`);
  return Number.isNaN(d.getTime()) ? null : d;
}

function subtractDaysIso(isoDate, days) {
  const base = parseSastStart(isoDate);
  if (!base) return null;
  const shifted = new Date(base.getTime() - days * 86400000);
  const y = shifted.getUTCFullYear();
  const m = String(shifted.getUTCMonth() + 1).padStart(2, '0');
  const day = String(shifted.getUTCDate()).padStart(2, '0');
  return `${y}-${m}-${day}`;
}

export function formatShortSaDate(isoDate) {
  const d = parseSastStart(isoDate);
  if (!d) return '';
  return d.toLocaleDateString('en-ZA', {
    day: 'numeric',
    month: 'short',
    timeZone: 'Africa/Johannesburg',
  });
}

export function sanitizeAcademicCalendar(raw = {}) {
  const merged = { ...DEFAULT_ACADEMIC_CALENDAR_2027 };
  if (!raw || typeof raw !== 'object') return merged;

  if (Number.isFinite(Number(raw.academicYear))) {
    merged.academicYear = Number(raw.academicYear);
  }
  const dateKeys = [
    'term1Start',
    'term1End',
    'term2Start',
    'term2End',
    'term3Start',
    'term3End',
    'term4Start',
    'term4End',
    'nextYearTerm1Start',
  ];
  dateKeys.forEach((k) => {
    if (typeof raw[k] === 'string' && ISO_DATE_RE.test(raw[k].trim())) {
      merged[k] = raw[k].trim();
    }
  });

  const optionalExamKeys = ['term1ExamStart', 'term2ExamStart', 'term3ExamStart', 'term4ExamStart'];
  optionalExamKeys.forEach((k) => {
    if (typeof raw[k] === 'string') {
      const val = raw[k].trim();
      merged[k] = val === '' || ISO_DATE_RE.test(val) ? val : merged[k];
    }
  });

  return merged;
}

export function getCachedAcademicCalendar() {
  if (typeof window === 'undefined') return { ...DEFAULT_ACADEMIC_CALENDAR_2027 };
  try {
    const raw = window.localStorage.getItem(ACADEMIC_CALENDAR_STORAGE_KEY);
    if (!raw) return { ...DEFAULT_ACADEMIC_CALENDAR_2027 };
    return sanitizeAcademicCalendar(JSON.parse(raw));
  } catch {
    return { ...DEFAULT_ACADEMIC_CALENDAR_2027 };
  }
}

export function cacheAcademicCalendar(config) {
  const clean = sanitizeAcademicCalendar(config);
  if (typeof window !== 'undefined') {
    try {
      window.localStorage.setItem(ACADEMIC_CALENDAR_STORAGE_KEY, JSON.stringify(clean));
      window.dispatchEvent(new CustomEvent(ACADEMIC_CALENDAR_EVENT, { detail: clean }));
    } catch {
      // Ignore storage quota errors
    }
  }
  return clean;
}

export async function fetchAcademicCalendar(db) {
  const fallback = getCachedAcademicCalendar();
  if (!db) return fallback;
  try {
    const ref = doc(db, 'platform_config', 'academic_calendar');
    const snap = await getDoc(ref);
    if (snap.exists()) {
      return cacheAcademicCalendar(snap.data());
    }
    return fallback;
  } catch {
    return fallback;
  }
}

export async function saveAcademicCalendar(db, config, currentUser) {
  const clean = sanitizeAcademicCalendar(config);
  cacheAcademicCalendar(clean);
  if (!db) {
    throw new Error('Database connection unavailable.');
  }
  const ref = doc(db, 'platform_config', 'academic_calendar');
  await setDoc(
    ref,
    {
      ...clean,
      updatedAt: serverTimestamp(),
      updatedByEmail: currentUser?.email || 'owner',
    },
    { merge: true }
  );
  return clean;
}

function computeCountdownParts(targetDate, nowMs) {
  const diffMs = Math.max(0, targetDate.getTime() - nowMs);
  const totalHours = Math.floor(diffMs / 3600000);
  const days = Math.floor(totalHours / 24);
  const hours = totalHours % 24;
  if (days >= 2) {
    return {
      headline: `${days} Days`,
      compact: `${days}d ${hours}h`,
      days,
      hours,
    };
  }
  if (days === 1) {
    return {
      headline: `1d ${hours}h`,
      compact: `1d ${hours}h`,
      days,
      hours,
    };
  }
  const mins = Math.max(1, Math.floor((diffMs % 3600000) / 60000));
  return {
    headline: hours > 0 ? `${hours}h ${mins}m` : `${mins} Mins`,
    compact: hours > 0 ? `${hours}h ${mins}m` : `${mins}m`,
    days: 0,
    hours,
  };
}

/**
 * Deterministic South African Academic Milestone Resolver
 * - School closed -> counts down to next Term opening
 * - Term 1 & Term 3 active -> counts down to final 2 weeks exam window (or custom override)
 * - Term 2 active -> counts down to June Senior Supplemental & Mid-Year Exams
 * - Term 4 active -> counts down to Gr 12 Final & Year-End Exams
 * Strictly adheres to Rule 2b (zero examining-body acronyms in UI labels).
 */
export function resolveAcademicCountdown(rawConfig, nowInput = new Date()) {
  const cfg = sanitizeAcademicCalendar(rawConfig);
  const nowMs = nowInput instanceof Date ? nowInput.getTime() : Number(nowInput) || Date.now();

  const t1ExamIso = cfg.term1ExamStart || subtractDaysIso(cfg.term1End, 14);
  const t2ExamIso = cfg.term2ExamStart || subtractDaysIso(cfg.term2End, 21);
  const t3ExamIso = cfg.term3ExamStart || subtractDaysIso(cfg.term3End, 14);
  const t4ExamIso = cfg.term4ExamStart || subtractDaysIso(cfg.term4End, 35);

  const milestones = [
    {
      phase: 'pre_term1',
      check: (ms) => ms < parseSastStart(cfg.term1Start).getTime(),
      target: parseSastStart(cfg.term1Start),
      label: `Term 1 ${cfg.academicYear}`,
      caption: `Opens ${formatShortSaDate(cfg.term1Start)} · Term 1`,
      isExamLive: false,
    },
    {
      phase: 'term1_countdown_exams',
      check: (ms) => ms < parseSastStart(t1ExamIso).getTime(),
      target: parseSastStart(t1ExamIso),
      label: 'Term 1 Exams',
      caption: `Term 1 Exams · ${formatShortSaDate(t1ExamIso)}`,
      isExamLive: false,
    },
    {
      phase: 'term1_exams_live',
      check: (ms) => ms <= parseSastEnd(cfg.term1End).getTime(),
      target: parseSastEnd(cfg.term1End),
      label: 'Exams Live',
      caption: `Term 1 Exam Window (Ends ${formatShortSaDate(cfg.term1End)})`,
      isExamLive: true,
    },
    {
      phase: 'autumn_break',
      check: (ms) => ms < parseSastStart(cfg.term2Start).getTime(),
      target: parseSastStart(cfg.term2Start),
      label: 'Term 2 Opens',
      caption: `Reopens ${formatShortSaDate(cfg.term2Start)} · Term 2`,
      isExamLive: false,
    },
    {
      phase: 'term2_countdown_june_exams',
      check: (ms) => ms < parseSastStart(t2ExamIso).getTime(),
      target: parseSastStart(t2ExamIso),
      label: 'June Exams',
      caption: `June Supplemental & Mid-Year · ${formatShortSaDate(t2ExamIso)}`,
      isExamLive: false,
    },
    {
      phase: 'term2_exams_live',
      check: (ms) => ms <= parseSastEnd(cfg.term2End).getTime(),
      target: parseSastEnd(cfg.term2End),
      label: 'June Exams Live',
      caption: `June Exam Window (Ends ${formatShortSaDate(cfg.term2End)})`,
      isExamLive: true,
    },
    {
      phase: 'winter_break',
      check: (ms) => ms < parseSastStart(cfg.term3Start).getTime(),
      target: parseSastStart(cfg.term3Start),
      label: 'Term 3 Opens',
      caption: `Reopens ${formatShortSaDate(cfg.term3Start)} · Term 3`,
      isExamLive: false,
    },
    {
      phase: 'term3_countdown_exams',
      check: (ms) => ms < parseSastStart(t3ExamIso).getTime(),
      target: parseSastStart(t3ExamIso),
      label: 'Trial & Term 3 Exams',
      caption: `Exam Window · ${formatShortSaDate(t3ExamIso)}`,
      isExamLive: false,
    },
    {
      phase: 'term3_exams_live',
      check: (ms) => ms <= parseSastEnd(cfg.term3End).getTime(),
      target: parseSastEnd(cfg.term3End),
      label: 'Trials Live',
      caption: `Term 3 Exam Window (Ends ${formatShortSaDate(cfg.term3End)})`,
      isExamLive: true,
    },
    {
      phase: 'spring_break',
      check: (ms) => ms < parseSastStart(cfg.term4Start).getTime(),
      target: parseSastStart(cfg.term4Start),
      label: 'Term 4 Opens',
      caption: `Reopens ${formatShortSaDate(cfg.term4Start)} · Term 4`,
      isExamLive: false,
    },
    {
      phase: 'term4_countdown_finals',
      check: (ms) => ms < parseSastStart(t4ExamIso).getTime(),
      target: parseSastStart(t4ExamIso),
      label: 'Gr 12 Final Exams',
      caption: `Gr 12 Final & Year-End · ${formatShortSaDate(t4ExamIso)}`,
      isExamLive: false,
    },
    {
      phase: 'term4_finals_live',
      check: (ms) => ms <= parseSastEnd(cfg.term4End).getTime(),
      target: parseSastEnd(cfg.term4End),
      label: 'Finals Live',
      caption: `Gr 12 & Year-End Finals (To ${formatShortSaDate(cfg.term4End)})`,
      isExamLive: true,
    },
  ];

  for (let i = 0; i < milestones.length; i += 1) {
    const m = milestones[i];
    if (m.target && m.check(nowMs)) {
      if (m.isExamLive) {
        return {
          phase: m.phase,
          value: m.label,
          caption: m.caption,
          isExamLive: true,
        };
      }
      const parts = computeCountdownParts(m.target, nowMs);
      return {
        phase: m.phase,
        value: parts.headline,
        compactValue: parts.compact,
        targetLabel: m.label,
        caption: m.caption,
        isExamLive: false,
      };
    }
  }

  const nextStart = parseSastStart(cfg.nextYearTerm1Start) || parseSastStart(`${cfg.academicYear + 1}-01-12`);
  const parts = computeCountdownParts(nextStart, nowMs);
  return {
    phase: 'next_year_reopen',
    value: parts.headline,
    compactValue: parts.compact,
    targetLabel: `Term 1 ${cfg.academicYear + 1}`,
    caption: `Opens ${formatShortSaDate(cfg.nextYearTerm1Start)} · Term 1`,
    isExamLive: false,
  };
}

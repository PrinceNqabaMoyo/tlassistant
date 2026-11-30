import { getAuth } from 'firebase/auth';
import {
  collection,
  addDoc,
  getDocs,
  doc,
  updateDoc,
  query,
  orderBy,
  limit,
  serverTimestamp,
} from 'firebase/firestore';
import { db } from '../firebase-config';

const PENDING_ISSUES_STORAGE_KEY = 'fundile_pending_issue_reports';
const LOCAL_ISSUES_CACHE_KEY = 'fundile_local_issue_reports_cache';
const APP_VERSION = '0.9.49';

export const QUESTION_ISSUE_CATEGORIES = [
  {
    id: 'diagram_glitch',
    label: 'Diagram or visual issue',
    description: 'Missing figure, overlapping label, or unclear pin.',
  },
  {
    id: 'answer_or_memo_error',
    label: 'Answer or memo seems wrong',
    description: 'Correct working marked wrong or step memo mismatch.',
  },
  {
    id: 'question_typo_or_unclear',
    label: 'Question wording or typo',
    description: 'Unclear instruction, missing unit, or formatting slip.',
  },
  {
    id: 'input_or_grading_bug',
    label: 'Input box or keypad issue',
    description: 'Unable to type symbols, ledger values, or submit.',
  },
];

function readJsonArray(key) {
  if (typeof window === 'undefined') return [];
  try {
    const raw = window.localStorage.getItem(key);
    const parsed = raw ? JSON.parse(raw) : [];
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function writeJsonArray(key, list) {
  if (typeof window === 'undefined') return;
  try {
    window.localStorage.setItem(key, JSON.stringify(list.slice(0, 200)));
  } catch {
    // Ignore storage quota errors cleanly
  }
}

function summarizeSubmittedAnswer(lastSubmittedAnswer) {
  if (lastSubmittedAnswer === null || lastSubmittedAnswer === undefined) return '';
  if (typeof lastSubmittedAnswer === 'string' || typeof lastSubmittedAnswer === 'number') {
    return String(lastSubmittedAnswer).trim().slice(0, 180);
  }
  if (typeof lastSubmittedAnswer === 'object') {
    try {
      const clone = { ...lastSubmittedAnswer };
      delete clone.hint_telemetry;
      return JSON.stringify(clone).slice(0, 180);
    } catch {
      return '';
    }
  }
  return '';
}

const CANONICAL_SUBJECT_LABELS = {
  mathematics: 'Mathematics',
  maths: 'Mathematics',
  accounting: 'Accounting',
  business_studies: 'Business Studies',
  'business studies': 'Business Studies',
  physical_sciences: 'Physical Sciences',
  'physical sciences': 'Physical Sciences',
  physics: 'Physical Sciences',
  life_sciences: 'Life Sciences',
  'life sciences': 'Life Sciences',
  natural_sciences: 'Natural Sciences',
  'natural sciences': 'Natural Sciences',
  mathematical_literacy: 'Mathematical Literacy',
  'mathematical literacy': 'Mathematical Literacy',
  mathlit: 'Mathematical Literacy',
  technical_mathematics: 'Technical Mathematics',
  'technical mathematics': 'Technical Mathematics',
  ems: 'Economic and Management Sciences',
  'economic and management sciences': 'Economic and Management Sciences',
};

export function normalizeCanonicalSubject(raw) {
  const str = String(raw || 'Mathematics').trim();
  const key = str.toLowerCase().replace(/\s+/g, ' ');
  const keyUnderscore = str.toLowerCase().replace(/\s+/g, '_');
  return CANONICAL_SUBJECT_LABELS[key] || CANONICAL_SUBJECT_LABELS[keyUnderscore] || str;
}

export function extractQuestionCoordinates(question = {}, context = {}) {
  const rawPrompt =
    question?.prompt ||
    question?.question ||
    question?.question_text ||
    question?.instruction ||
    question?.prompt_latex ||
    '';
  const diagSpec = question?.diagram_spec || question?.diagram || question?.diagram_meta || null;
  const numericSeed =
    typeof question?.seed === 'number' && Number.isFinite(question.seed)
      ? question.seed
      : Number.isFinite(Number(question?.seed)) && question?.seed !== null && question?.seed !== ''
      ? Number(question.seed)
      : Number.isFinite(Number(context?.seed))
      ? Number(context.seed)
      : null;

  const rawSubject =
    typeof context?.subject === 'string'
      ? context.subject
      : context?.subject?.name || question?.subject || 'Mathematics';

  return {
    grade: String(question?.grade || context?.grade || '10'),
    subject: normalizeCanonicalSubject(rawSubject),
    topic: String(context?.topic || question?.topic || 'General'),
    generatorKey: String(question?.generator_key || question?.generatorKey || context?.topic || ''),
    subskill: String(question?.subskill || question?.archetype || question?.subskill_id || 'mixed'),
    seed: numericSeed,
    questionId: String(question?.id || question?.question_id || ''),
    modality: String(context?.modality || question?.modality || 'math'),
    progressionMode: String(context?.progressionMode || 'practice'),
    diagramKind: String(diagSpec?.kind || (diagSpec?.image_type ? 'bio_plate' : '') || ''),
    diagramImageType: String(diagSpec?.image_type || diagSpec?.master || ''),
    promptExcerpt: String(rawPrompt).replace(/\s+/g, ' ').trim().slice(0, 320),
  };
}

export async function submitQuestionIssueReport({
  question,
  grade,
  subject,
  topic,
  progressionMode,
  modality,
  lastSubmittedAnswer = null,
  result = null,
  category = 'answer_or_memo_error',
  note = '',
  currentUser = null,
}) {
  const coords = extractQuestionCoordinates(question, {
    grade,
    subject,
    topic,
    progressionMode,
    modality,
  });

  const validCategory = QUESTION_ISSUE_CATEGORIES.some((c) => c.id === category)
    ? category
    : 'answer_or_memo_error';
  const sanitizedNote = String(note || '').trim().slice(0, 280);

  const authUser = (() => {
    try {
      return getAuth()?.currentUser || null;
    } catch {
      return null;
    }
  })();

  const clientReportId = `qir_${Date.now()}_${Math.random().toString(36).slice(2, 8)}`;
  const nowIso = new Date().toISOString();

  const earnedMarks =
    typeof result?.earned_marks === 'number'
      ? result.earned_marks
      : typeof result?.score === 'number'
      ? result.score
      : null;
  const maxMarks =
    typeof result?.max_marks === 'number'
      ? result.max_marks
      : typeof result?.total === 'number'
      ? result.total
      : typeof question?.marks === 'number'
      ? question.marks
      : null;

  const basePayload = {
    clientReportId,
    status: 'open',
    category: validCategory,
    note: sanitizedNote,
    ...coords,
    submittedSummary: summarizeSubmittedAnswer(lastSubmittedAnswer),
    earnedMarks,
    maxMarks,
    reporterUid: authUser?.uid || currentUser?.uid || 'offline_local_user',
    reporterRole: String(currentUser?.role || 'student'),
    appVersion: APP_VERSION,
    createdAtIso: nowIso,
  };

  // Always record in local cache for instant offline & local verification visibility
  const cached = readJsonArray(LOCAL_ISSUES_CACHE_KEY);
  writeJsonArray(LOCAL_ISSUES_CACHE_KEY, [basePayload, ...cached]);

  const isOnline = typeof navigator !== 'undefined' ? navigator.onLine : true;
  if (isOnline && authUser?.uid && db) {
    try {
      const docRef = await addDoc(collection(db, 'question_issue_reports'), {
        ...basePayload,
        reporterUid: authUser.uid,
        createdAt: serverTimestamp(),
      });
      const updatedCache = readJsonArray(LOCAL_ISSUES_CACHE_KEY).map((item) =>
        item.clientReportId === clientReportId
          ? { ...item, firestoreDocId: docRef.id, synced: true }
          : item
      );
      writeJsonArray(LOCAL_ISSUES_CACHE_KEY, updatedCache);
      return {
        ok: true,
        synced: true,
        queuedOffline: false,
        firestoreDocId: docRef.id,
        report: { ...basePayload, firestoreDocId: docRef.id, synced: true },
      };
    } catch (err) {
      console.warn('[QuestionIssueService] Live Firestore write deferred to offline queue:', err?.message || err);
    }
  }

  // Queue for automatic background flush when online + authenticated
  const pending = readJsonArray(PENDING_ISSUES_STORAGE_KEY);
  writeJsonArray(PENDING_ISSUES_STORAGE_KEY, [basePayload, ...pending]);
  return {
    ok: true,
    synced: false,
    queuedOffline: true,
    report: { ...basePayload, synced: false },
  };
}

export async function flushOfflineIssueReports(dbInstance = db) {
  const isOnline = typeof navigator !== 'undefined' ? navigator.onLine : true;
  if (!isOnline || !dbInstance) return { synced: 0, remaining: 0 };

  let authUid = null;
  try {
    authUid = getAuth()?.currentUser?.uid || null;
  } catch {
    authUid = null;
  }
  if (!authUid) {
    return { synced: 0, remaining: readJsonArray(PENDING_ISSUES_STORAGE_KEY).length };
  }

  const pending = readJsonArray(PENDING_ISSUES_STORAGE_KEY);
  if (pending.length === 0) return { synced: 0, remaining: 0 };

  const stillPending = [];
  let syncedCount = 0;

  for (const item of pending) {
    try {
      const docRef = await addDoc(collection(dbInstance, 'question_issue_reports'), {
        ...item,
        reporterUid: authUid,
        createdAt: serverTimestamp(),
      });
      syncedCount += 1;
      const updatedCache = readJsonArray(LOCAL_ISSUES_CACHE_KEY).map((c) =>
        c.clientReportId === item.clientReportId
          ? { ...c, firestoreDocId: docRef.id, synced: true }
          : c
      );
      writeJsonArray(LOCAL_ISSUES_CACHE_KEY, updatedCache);
    } catch {
      stillPending.push(item);
    }
  }

  writeJsonArray(PENDING_ISSUES_STORAGE_KEY, stillPending);
  return { synced: syncedCount, remaining: stillPending.length };
}

export async function listQuestionIssueReports(dbInstance = db) {
  const localItems = readJsonArray(LOCAL_ISSUES_CACHE_KEY);
  const byKey = new Map();

  for (const loc of localItems) {
    const key = loc.clientReportId || loc.firestoreDocId || `${loc.subject}:${loc.seed}:${loc.createdAtIso}`;
    byKey.set(key, { ...loc });
  }

  let authUid = null;
  try {
    authUid = getAuth()?.currentUser?.uid || null;
  } catch {
    authUid = null;
  }

  if (dbInstance && authUid && (typeof navigator === 'undefined' || navigator.onLine)) {
    try {
      const q = query(
        collection(dbInstance, 'question_issue_reports'),
        orderBy('createdAtIso', 'desc'),
        limit(100)
      );
      const snap = await getDocs(q);
      snap.forEach((d) => {
        const data = d.data();
        const key = data.clientReportId || d.id;
        byKey.set(key, {
          ...data,
          firestoreDocId: d.id,
          synced: true,
        });
      });
    } catch (err) {
      console.warn('[QuestionIssueService] Falling back to local issue cache:', err?.message || err);
    }
  }

  return Array.from(byKey.values()).sort((a, b) =>
    String(b.createdAtIso || '').localeCompare(String(a.createdAtIso || ''))
  );
}

export async function updateQuestionIssueStatus(dbInstance = db, report, { status, resolutionNote = '' }) {
  const updatedIso = new Date().toISOString();
  const updatedCache = readJsonArray(LOCAL_ISSUES_CACHE_KEY).map((item) => {
    const matches =
      (report?.clientReportId && item.clientReportId === report.clientReportId) ||
      (report?.firestoreDocId && item.firestoreDocId === report.firestoreDocId);
    return matches
      ? { ...item, status, resolutionNote, updatedAtIso: updatedIso }
      : item;
  });
  writeJsonArray(LOCAL_ISSUES_CACHE_KEY, updatedCache);

  let authUid = null;
  try {
    authUid = getAuth()?.currentUser?.uid || null;
  } catch {
    authUid = null;
  }

  if (dbInstance && authUid && report?.firestoreDocId) {
    await updateDoc(doc(dbInstance, 'question_issue_reports', report.firestoreDocId), {
      status,
      resolutionNote: String(resolutionNote || '').slice(0, 280),
      updatedAtIso: updatedIso,
      resolvedByUid: authUid,
    });
  }

  return { ok: true, status, updatedAtIso: updatedIso };
}

/**
 * parentPulseService.js
 *
 * POPIA Section 35 Compliant In-App Parent Messaging & Academic Pulse Service.
 * Replaces external WhatsApp dependencies with structured, template-governed
 * in-app Academic Pulses, Teacher Notices, School Broadcasts, and 1-Tap
 * Parent Acknowledgement & Encouragement receipts.
 */

import {
  collection,
  doc,
  getDocs,
  setDoc,
  updateDoc,
  query,
  orderBy,
  limit,
  serverTimestamp,
} from 'firebase/firestore';
import { getAuth } from 'firebase/auth';

const PARENT_INBOX_KEY_PREFIX = 'fundile_parent_inbox_v1_';
const GLOBAL_NOTICES_KEY = 'fundile_structured_parent_notices_v1';
const DISPATCHED_TASKS_KEY = 'fundile_dispatched_class_tasks_v1';

export const PULSE_TEMPLATES = [
  {
    id: 'mastery_commendation',
    category: 'Mastery Commendation',
    badgeClass: 'bg-emerald-50 text-emerald-700 border-emerald-200',
    titleTemplate: '{subject}: Strong Mastery Progress',
    summaryTemplate:
      '{studentName} demonstrated consistent accuracy in {topic} this week. Tap below to send a quick encouragement badge to their study desk.',
  },
  {
    id: 'assessment_notice',
    category: 'Assessment Notice',
    badgeClass: 'bg-blue-50 text-[#13519C] border-blue-200',
    titleTemplate: 'Upcoming {subject} Controlled Assessment',
    summaryTemplate:
      'Class {className} has a scheduled {subject} assessment on {topic}. A 10-minute practice checkpoint is ready in {studentName}\'s Personal LMS.',
  },
  {
    id: 'homework_reminder',
    category: 'Focus Fix Assigned',
    badgeClass: 'bg-amber-50 text-amber-800 border-amber-200',
    titleTemplate: '5-Minute {subject} Focus Fix Ready',
    summaryTemplate:
      'A short targeted {subject} practice set on {topic} has been queued to strengthen step-by-step method accuracy before Friday.',
  },
  {
    id: 'school_broadcast',
    category: 'School Academic Notice',
    badgeClass: 'bg-indigo-50 text-indigo-700 border-indigo-200',
    titleTemplate: 'Term Academic Pacing & Revision Schedule',
    summaryTemplate:
      '{schoolName}: Term syllabus pacing is on track across {gradeLabel}. Official practice papers and step-by-step memorandums are unlocked for home revision.',
  },
];

function safeReadJson(key, fallback) {
  if (typeof window === 'undefined' || !window.localStorage) return fallback;
  try {
    const raw = window.localStorage.getItem(key);
    return raw ? JSON.parse(raw) : fallback;
  } catch {
    return fallback;
  }
}

function safeWriteJson(key, value) {
  if (typeof window === 'undefined' || !window.localStorage) return;
  try {
    window.localStorage.setItem(key, JSON.stringify(value));
  } catch {
    // Ignore storage quota errors
  }
}

export function buildSeedInboxForLearner(learner = {}) {
  const name = learner.name || 'Phindile Mncube';
  const firstName = name.split(' ')[0] || 'Learner';
  const grade = learner.grade || 'Grade 10 FET';
  const school = learner.school || 'Westville High School';
  const topMastered = learner.masteredTopics?.[0]?.name || 'Quadratic Equations & Ledger Balancing';
  const topScore = learner.masteredTopics?.[0]?.score || 88;
  const repaired = learner.repairedMisconceptions?.[0];

  return [
    {
      id: `pulse-weekly-${learner.id || 'default'}`,
      type: 'weekly_pulse',
      category: 'Weekly Academic Pulse',
      senderName: 'Fundile Personal LMS',
      senderRole: 'Automated Sunday 18:00 Pulse',
      studentId: learner.id || 'phindile',
      studentName: name,
      studentGrade: grade,
      title: `Weekly Academic Summary • ${name}`,
      body: `Completed ${learner.questionsCompleted || 42} exam-standard questions (${learner.accuracyRate || 84}% accuracy) across ${learner.focusTime || '3h 30m'} of focused practice. Top mastery: ${topMastered} (${topScore}%).`,
      repairedHighlight: repaired
        ? `${repaired.topic}: ${repaired.resolution}`
        : 'All attempted foundational steps verified on first or second attempt.',
      coachingPrompt:
        learner.coachingTips?.[0]?.prompt ||
        `Ask ${firstName} which step-by-step method clicked best during this week's practice!`,
      createdAtIso: new Date(Date.now() - 3600 * 1000 * 5).toISOString(),
      timestampLabel: 'Sunday 18:00',
      isRead: false,
      acknowledged: false,
      encouragementReaction: null,
    },
    {
      id: `notice-teacher-${learner.id || 'default'}`,
      type: 'assessment_notice',
      category: 'Teacher Notice',
      senderName: 'Mr. N. Sithole',
      senderRole: 'Subject Educator',
      studentId: learner.id || 'phindile',
      studentName: name,
      studentGrade: grade,
      title: 'Friday Controlled Checkpoint • Step-by-Step Method Marks',
      body: `A 15-minute revision set is available on ${firstName}'s Desk ahead of Friday's controlled class checkpoint. Method marks [M] and consequential accuracy [CA] will be graded.`,
      repairedHighlight: null,
      coachingPrompt: `Encourage ${firstName} to complete one 10-minute practice round on Thursday evening.`,
      createdAtIso: new Date(Date.now() - 3600 * 1000 * 22).toISOString(),
      timestampLabel: 'Yesterday 15:30',
      isRead: false,
      acknowledged: false,
      encouragementReaction: null,
    },
    {
      id: `notice-school-${learner.id || 'default'}`,
      type: 'school_broadcast',
      category: 'School Notice',
      senderName: school,
      senderRole: 'Academic Administration',
      studentId: learner.id || 'phindile',
      studentName: name,
      studentGrade: grade,
      title: `${school} • Term Syllabus Pacing Update`,
      body: `${grade} classes have covered 82% of scheduled Term 1 topics. Downloaded Offline Study Packs remain active for uninterrupted revision without mobile data.`,
      repairedHighlight: null,
      coachingPrompt: null,
      createdAtIso: new Date(Date.now() - 3600 * 1000 * 48).toISOString(),
      timestampLabel: '2 days ago',
      isRead: true,
      acknowledged: true,
      encouragementReaction: 'Seen & Encouraged',
    },
  ];
}

/**
 * Synchronously returns local + dispatched + seed inbox items so ParentDashboard
 * mounts immediately with zero empty-state flicker, even before async Firestore sync.
 */
export function getLocalParentInboxMessages(parentId, activeLearner) {
  const storageKey = `${PARENT_INBOX_KEY_PREFIX}${parentId || 'default'}`;
  const savedMap = safeReadJson(storageKey, {});
  const globalNotices = safeReadJson(GLOBAL_NOTICES_KEY, []);
  const seedItems = buildSeedInboxForLearner(activeLearner);

  const learnerGradeNum = String(activeLearner?.grade || '10').replace(/\D/g, '') || '10';
  const matchingBroadcasts = globalNotices.filter((n) => {
    if (!n.targetGrade || n.targetGrade === 'all') return true;
    return String(n.targetGrade) === learnerGradeNum;
  });

  const combined = [...matchingBroadcasts, ...seedItems];
  const deduped = [];
  const seen = new Set();

  for (const item of combined) {
    if (!item?.id || seen.has(item.id)) continue;
    seen.add(item.id);
    const ackOverride = savedMap[item.id] || {};
    deduped.push({
      ...item,
      ...ackOverride,
    });
  }

  return deduped;
}

/**
 * Loads structured parent inbox items for a guardian + selected child,
 * merging local acknowledgements, teacher/school dispatches, and Firestore `parent_inbox`.
 */
export async function getParentInboxMessages(db, parentId, activeLearner) {
  const storageKey = `${PARENT_INBOX_KEY_PREFIX}${parentId || 'default'}`;
  const savedMap = safeReadJson(storageKey, {});
  const localItems = getLocalParentInboxMessages(parentId, activeLearner);

  const remoteItems = [];
  let authedUid = null;
  try {
    authedUid = getAuth()?.currentUser?.uid || null;
  } catch {
    authedUid = null;
  }

  if (
    db &&
    parentId &&
    authedUid &&
    authedUid === parentId &&
    typeof navigator !== 'undefined' &&
    navigator.onLine !== false
  ) {
    try {
      const q = query(
        collection(db, 'users', parentId, 'parent_inbox'),
        orderBy('createdAt', 'desc'),
        limit(25)
      );
      const snap = await getDocs(q);
      snap.forEach((docSnap) => {
        remoteItems.push({ id: docSnap.id, ...docSnap.data() });
      });
    } catch {
      // Offline or unprovisioned collection: rely on local + seed feed
    }
  }

  if (remoteItems.length === 0) {
    return localItems;
  }

  const combined = [...remoteItems, ...localItems];
  const deduped = [];
  const seen = new Set();

  for (const item of combined) {
    if (!item?.id || seen.has(item.id)) continue;
    seen.add(item.id);
    const ackOverride = savedMap[item.id] || {};
    deduped.push({
      ...item,
      ...ackOverride,
    });
  }

  return deduped;
}

/**
 * Records a 1-tap parent acknowledgement & positive encouragement receipt.
 */
export async function acknowledgeParentMessage(
  db,
  parentId,
  messageId,
  encouragementReaction = 'Seen & Encouraged'
) {
  const storageKey = `${PARENT_INBOX_KEY_PREFIX}${parentId || 'default'}`;
  const savedMap = safeReadJson(storageKey, {});
  const nowIso = new Date().toISOString();

  savedMap[messageId] = {
    isRead: true,
    readAt: nowIso,
    acknowledged: true,
    acknowledgedAt: nowIso,
    encouragementReaction,
  };
  safeWriteJson(storageKey, savedMap);

  // Increment receipt count on global teacher/school notices if matching
  const globalNotices = safeReadJson(GLOBAL_NOTICES_KEY, []);
  const updatedGlobal = globalNotices.map((n) =>
    n.id === messageId
      ? { ...n, acknowledgedCount: (n.acknowledgedCount || 0) + 1, isRead: true, acknowledged: true }
      : n
  );
  safeWriteJson(GLOBAL_NOTICES_KEY, updatedGlobal);

  let authedUid = null;
  try {
    authedUid = getAuth()?.currentUser?.uid || null;
  } catch {
    authedUid = null;
  }

  if (
    db &&
    parentId &&
    authedUid &&
    authedUid === parentId &&
    typeof navigator !== 'undefined' &&
    navigator.onLine !== false
  ) {
    try {
      await updateDoc(doc(db, 'users', parentId, 'parent_inbox', messageId), {
        isRead: true,
        readAt: serverTimestamp(),
        acknowledged: true,
        acknowledgedAt: serverTimestamp(),
        encouragementReaction,
      });
    } catch {
      // Queued locally when offline or seed item
    }
  }

  return savedMap[messageId];
}

/**
 * Dispatches a structured POPIA-safe Teacher Notice to linked guardians of a class or learner.
 */
export async function dispatchTeacherParentNotice(db, {
  teacherId,
  teacherName,
  className,
  subject,
  grade,
  topic,
  studentId = null,
  studentName = null,
  templateId = 'mastery_commendation',
  recipientCount = 24,
}) {
  const tpl = PULSE_TEMPLATES.find((t) => t.id === templateId) || PULSE_TEMPLATES[0];
  const displayStudent = studentName || `Grade ${grade || 10} Learner`;
  const title = tpl.titleTemplate
    .replace('{subject}', subject || 'Mathematics')
    .replace('{studentName}', displayStudent);
  const body = tpl.summaryTemplate
    .replace(/\{studentName\}/g, displayStudent)
    .replace(/\{subject\}/g, subject || 'Mathematics')
    .replace(/\{className\}/g, className || `Grade ${grade || 10}`)
    .replace(/\{topic\}/g, topic || 'Core Term Concepts');

  const noticeRecord = {
    id: `tnotice_${Date.now()}`,
    type: templateId,
    category: `Teacher • ${tpl.category}`,
    senderId: teacherId || 'teacher_portal',
    senderName: teacherName || 'Subject Educator',
    senderRole: `${subject || 'Subject'} Educator`,
    targetGrade: grade ? String(grade).replace(/\D/g, '') : 'all',
    studentId: studentId || 'class_cohort',
    studentName: studentName || className || 'Class Cohort',
    title,
    body,
    timestampLabel: 'Just now',
    createdAtIso: new Date().toISOString(),
    deliveredCount: studentName ? 1 : recipientCount,
    acknowledgedCount: 0,
    isRead: false,
    acknowledged: false,
  };

  const existing = safeReadJson(GLOBAL_NOTICES_KEY, []);
  safeWriteJson(GLOBAL_NOTICES_KEY, [noticeRecord, ...existing].slice(0, 40));

  // If a specific student has verified Firestore guardians and caller is authenticated, deliver to each guardian's parent_inbox
  let authedTeacherUid = null;
  try {
    authedTeacherUid = getAuth()?.currentUser?.uid || null;
  } catch {
    authedTeacherUid = null;
  }
  if (db && studentId && authedTeacherUid && typeof navigator !== 'undefined' && navigator.onLine !== false) {
    try {
      const guardiansSnap = await getDocs(collection(db, 'users', studentId, 'guardians'));
      await Promise.all(
        guardiansSnap.docs.map((gDoc) =>
          setDoc(doc(db, 'users', gDoc.id, 'parent_inbox', noticeRecord.id), {
            ...noticeRecord,
            studentId,
            createdAt: serverTimestamp(),
          }, { merge: true })
        )
      );
    } catch {
      // Safe fallback to local structured feed
    }
  }

  return noticeRecord;
}

/**
 * Dispatches a School-Wide Structured Parent Broadcast from School Admin / Principal.
 */
export async function dispatchSchoolParentBroadcast(db, {
  senderId,
  senderName,
  schoolId = 'sch_westville_high',
  schoolName = 'Westville High School',
  targetGrade = 'all',
  category = 'School Academic Notice',
  title,
  body,
  recipientGuardians = 310,
}) {
  const record = {
    id: `sbroadcast_${Date.now()}`,
    type: 'school_broadcast',
    category,
    senderId: senderId || 'school_admin',
    senderName: senderName || `${schoolName} Principal`,
    senderRole: 'School Administration',
    schoolId,
    schoolName,
    targetGrade,
    title: title || `${schoolName} • Term Academic Update`,
    body:
      body ||
      `Structured academic pacing and assessment readiness update for ${
        targetGrade === 'all' ? 'Grades 7–12' : `Grade ${targetGrade}`
      } households.`,
    timestampLabel: 'Just now',
    createdAtIso: new Date().toISOString(),
    deliveredCount: recipientGuardians,
    acknowledgedCount: 0,
    isRead: false,
    acknowledged: false,
  };

  const existing = safeReadJson(GLOBAL_NOTICES_KEY, []);
  safeWriteJson(GLOBAL_NOTICES_KEY, [record, ...existing].slice(0, 40));

  let authedAdminUid = null;
  try {
    authedAdminUid = getAuth()?.currentUser?.uid || null;
  } catch {
    authedAdminUid = null;
  }
  if (db && schoolId && authedAdminUid && typeof navigator !== 'undefined' && navigator.onLine !== false) {
    try {
      await setDoc(
        doc(db, 'schools', schoolId, 'announcements', record.id),
        {
          ...record,
          createdAt: serverTimestamp(),
        },
        { merge: true }
      );
    } catch {
      // Offline / rule fallback
    }
  }

  return record;
}

export function getDispatchedNoticesHistory() {
  return safeReadJson(GLOBAL_NOTICES_KEY, []);
}

/**
 * Role-Decoupled Class Task / Drill Queue (Rule 0d-3: Educator/Admin components
 * never import studentStore directly).
 */
export function queueDispatchedRemedialTask(taskPayload) {
  const list = safeReadJson(DISPATCHED_TASKS_KEY, []);
  const entry = {
    id: `task_${Date.now()}`,
    ...taskPayload,
    createdAt: new Date().toISOString(),
  };
  safeWriteJson(DISPATCHED_TASKS_KEY, [entry, ...list].slice(0, 50));
  return entry;
}

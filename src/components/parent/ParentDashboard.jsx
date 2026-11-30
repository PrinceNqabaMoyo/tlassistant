import React, { useState, useEffect, useCallback } from 'react';
import {
  UserPlus,
  Clock,
  CheckCircle2,
  Sparkles,
  Smartphone,
  TrendingUp,
  Zap,
  ShieldCheck,
  Copy,
  Check,
  X,
  Info,
  CreditCard,
  FileText,
  Lightbulb,
  Target,
  Flame,
  ArrowUpRight,
  BarChart3,
  Bell,
} from 'lucide-react';
import MasteryDial from '../student/MasteryDial';
import InAppPaymentModal from '../subscription/InAppPaymentModal';
import { redeemLinkCode } from '../../services/familyLinkService';
import {
  getLocalParentInboxMessages,
  getParentInboxMessages,
  acknowledgeParentMessage,
} from '../../services/parentPulseService';
import { INITIAL_LEARNERS, KHUMALO_LESEDI_LEARNER } from './parentDemoLearners';
import ParentPulseInbox from './ParentPulseInbox';
import { AddChildModal, TaxInvoiceModal } from './ParentModals';
import { isDemoOrTestPersona } from '../../utils/isDemoOrTestPersona';

/**
 * ParentDashboard Component — Unified Daylight Executive Cockpit
 * Strictly <2,000 lines (Rule 4), Role-State Decoupled (Rule 0d-3: zero unlinked studentStore reads),
 * and powered by POPIA-safe In-App Parent Messaging & Academic Pulses (zero WhatsApp dependencies).
 */
export default function ParentDashboard({
  currentUser = null,
  db = null,
  initialLearnerId = 'phindile',
  parentName = 'Mrs. Zanele Mncube',
  className = '',
  onLaunchLearnerWorkspace = null,
}) {
  const effectiveParentName = currentUser?.name || currentUser?.displayName || parentName;
  const parentId = currentUser?.uid || currentUser?.id || 'parent_default';
  const effectiveParentEmail = currentUser?.email || 'guardian@fundile.co.za';

  const isKhumaloParent = Boolean(effectiveParentName && effectiveParentName.includes('Khumalo'));
  const useDemoLearners = isDemoOrTestPersona(currentUser);

  const [learners, setLearners] = useState(() => {
    if (!useDemoLearners) {
      return {};
    }
    if (isKhumaloParent) {
      return {
        lesedi: KHUMALO_LESEDI_LEARNER,
        ...INITIAL_LEARNERS,
      };
    }
    return INITIAL_LEARNERS;
  });

  const [selectedLearnerId, setSelectedLearnerId] = useState(() => {
    if (!useDemoLearners) return '';
    if (isKhumaloParent) return 'lesedi';
    return INITIAL_LEARNERS[initialLearnerId] ? initialLearnerId : 'phindile';
  });

  // Hydrate explicitly linked family learners for this authenticated parent UID
  useEffect(() => {
    try {
      const parentLearnersKey = `fundile_parent_linked_learners_${parentId}`;
      const savedLearners = JSON.parse(localStorage.getItem(parentLearnersKey) || '[]');
      if (Array.isArray(savedLearners) && savedLearners.length > 0) {
        setLearners((prev) => {
          const next = { ...prev };
          savedLearners.forEach((s) => {
            const rawName = s.studentName || s.name || 'Learner';
            const id = (s.studentId || s.id || rawName).toLowerCase().replace(/\s+/g, '_');
            if (id && !next[id]) {
              next[id] = {
                ...INITIAL_LEARNERS.phindile,
                ...s,
                id,
                name: rawName,
                grade: s.studentGrade || s.grade || 'Grade 10 FET',
                school: s.studentSchool || s.school || 'High School',
                avatar: rawName
                  .split(' ')
                  .map((p) => p[0])
                  .join('')
                  .toUpperCase()
                  .slice(0, 2),
              };
            }
          });
          return next;
        });

        const firstSaved = savedLearners[0];
        const firstId = (
          firstSaved.studentId ||
          firstSaved.id ||
          firstSaved.studentName ||
          firstSaved.name ||
          ''
        )
          .toLowerCase()
          .replace(/\s+/g, '_');
        if (firstId) {
          setSelectedLearnerId(firstId);
        }
      }
    } catch (e) {
      console.warn('Could not hydrate parent linked learners:', e);
    }
  }, [parentId]);

  const activeLearner =
    learners[selectedLearnerId] || learners.lesedi || learners.phindile || Object.values(learners)[0] || null;

  // In-App Parent Academic Inbox State (synchronously seeded on frame 0 so zero empty-inbox flash)
  const [inboxMessages, setInboxMessages] = useState(() =>
    activeLearner ? getLocalParentInboxMessages(parentId, activeLearner) : []
  );
  const [activeSection, setActiveSection] = useState('overview'); // 'overview' | 'inbox' | 'billing'
  const [isAddChildModalOpen, setIsAddChildModalOpen] = useState(false);
  const [addChildMode, setAddChildMode] = useState('direct');
  const [isInvoiceModalOpen, setIsInvoiceModalOpen] = useState(false);
  const [copiedTipId, setCopiedTipId] = useState(null);
  const [copiedPulseText, setCopiedPulseText] = useState(false);
  const [pulseToastMessage, setPulseToastMessage] = useState('');
  const [isPaymentModalOpen, setIsPaymentModalOpen] = useState(false);
  const [paymentPlan, setPaymentPlan] = useState(null);
  const [isSubmittingChild, setIsSubmittingChild] = useState(false);

  const [householdBilling, setHouseholdBilling] = useState({
    planName: 'Fundile Term Pass (Household)',
    cycle: 'Term Pass (R150 / term • Save R90)',
    price: 150,
    method: 'Verified EFT / Card',
    renewalDate: 'End of School Term',
    status: 'Active • All 9 Subjects Included',
  });

  const [addChildForm, setAddChildForm] = useState({
    name: '',
    grade: 'Grade 10 FET',
    school: '',
    linkCode: '',
  });
  const [addChildError, setAddChildError] = useState('');

  const refreshInbox = useCallback(async () => {
    if (!activeLearner) {
      setInboxMessages([]);
      return;
    }
    setInboxMessages(getLocalParentInboxMessages(parentId, activeLearner));
    const items = await getParentInboxMessages(db, parentId, activeLearner);
    setInboxMessages(items);
  }, [db, parentId, activeLearner]);

  useEffect(() => {
    refreshInbox();
  }, [refreshInbox]);

  const showToast = (msg) => {
    setPulseToastMessage(msg);
    setTimeout(() => setPulseToastMessage(''), 4200);
  };

  const handleAcknowledgeInboxMessage = async (messageId) => {
    await acknowledgeParentMessage(db, parentId, messageId, 'Seen & Encouraged');
    setInboxMessages((prev) =>
      prev.map((m) =>
        m.id === messageId
          ? { ...m, isRead: true, acknowledged: true, encouragementReaction: 'Seen & Encouraged' }
          : m
      )
    );
    showToast(`✓ Encouragement & read receipt sent for ${activeLearner.name.split(' ')[0]}!`);
  };

  const handlePaymentSuccess = (result) => {
    setIsPaymentModalOpen(false);
    const updatedMethod =
      result.method === 'manual_eft_pop'
        ? `Manual EFT (${result.reference || 'POP Submitted'})`
        : result.method === 'school_voucher'
        ? `School License (${result.voucher})`
        : 'Verified Instant EFT / Card';

    setHouseholdBilling((prev) => ({
      ...prev,
      method: updatedMethod,
      status: `Active (${(result.tier || 'standard').toUpperCase()} Tier)`,
    }));
    showToast('💳 Subscription & household pass updated!');
  };

  const handleCopyTip = (tipId, text) => {
    navigator.clipboard?.writeText(text);
    setCopiedTipId(tipId);
    setTimeout(() => setCopiedTipId(null), 2500);
  };

  const handleCopyPulse = () => {
    const summaryText =
      `FUNDILE IN-APP ACADEMIC PULSE\n` +
      `Learner: ${activeLearner.name} (${activeLearner.grade})\n` +
      `Focus Time: ${activeLearner.focusTime} (${activeLearner.streakDays}-day streak)\n` +
      `Questions Solved: ${activeLearner.questionsCompleted} (${activeLearner.accuracyRate}% accuracy)\n` +
      `Data Used: ${activeLearner.dataUsedMB} MB (< 2 MB/week)`;
    navigator.clipboard?.writeText(summaryText);
    setCopiedPulseText(true);
    setTimeout(() => setCopiedPulseText(false), 2500);
  };

  const handleAddChildSubmit = async (e) => {
    e.preventDefault();
    setAddChildError('');

    if (addChildMode === 'direct') {
      const finalName = addChildForm.name.trim();
      if (!finalName) {
        setAddChildError("Please enter your child's full name.");
        return;
      }
      setIsSubmittingChild(true);
      try {
        const finalGrade = addChildForm.grade;
        const finalSchool = addChildForm.school.trim() || 'Secondary School';
        const newId =
          finalName.toLowerCase().replace(/[^a-z0-9]/g, '-').slice(0, 15) +
          '-' +
          Math.floor(Math.random() * 899 + 100);
        const initials =
          finalName
            .split(' ')
            .map((p) => p[0])
            .join('')
            .toUpperCase()
            .slice(0, 2) || 'ST';
        const numericGrade = Number(String(finalGrade).replace(/\D/g, '')) || 10;

        const newLearnerObj = {
          id: newId,
          name: finalName,
          grade: finalGrade,
          gradeNumeric: numericGrade,
          school: finalSchool,
          avatar: initials,
          linkCode: `DIR-${Math.random().toString(36).substring(2, 6).toUpperCase()}`,
          isDirectHosted: true,
          focusTime: '0m',
          focusTimeMinutes: 0,
          questionsCompleted: 0,
          accuracyRate: 0,
          streakDays: 1,
          ungameableXP: 0,
          dataUsedMB: 0.1,
          videoEquivalentMB: 450,
          savedRands: 80,
          masteredTopics: [],
          repairedMisconceptions: [],
          coachingTips: [
            {
              id: `tip-${newId}-1`,
              icon: '🚀',
              category: 'Welcome to Fundile',
              badgeColor: 'bg-emerald-50 text-emerald-700 border-emerald-200',
              prompt: `Click "Launch ${finalName.split(' ')[0]}'s Workspace" to start their diagnostic baseline!`,
              rationale: 'Calibrates starting mastery with zero pressure.',
            },
          ],
          subjects: [
            {
              id: `${newId}-subj1`,
              name: numericGrade <= 9 ? 'Economic & Management Sciences' : 'Accounting',
              code: numericGrade <= 9 ? 'EMS' : 'ACC',
              formativeMastery: 0,
              evaluativeScore: 0,
              level: 'Diagnostic Needed',
              rating: 'Starting Baseline',
              recentTopics: ['Diagnostic Baseline'],
              streak: 'New',
              needsRefresh: false,
            },
            {
              id: `${newId}-subj2`,
              name: 'Mathematics',
              code: 'MTH',
              formativeMastery: 0,
              evaluativeScore: 0,
              level: 'Diagnostic Needed',
              rating: 'Starting Baseline',
              recentTopics: ['Diagnostic Baseline'],
              streak: 'New',
              needsRefresh: false,
            },
          ],
        };

        setLearners((prev) => ({ ...prev, [newId]: newLearnerObj }));
        setSelectedLearnerId(newId);
        setAddChildForm({ name: '', grade: 'Grade 10 FET', school: '', linkCode: '' });
        setIsAddChildModalOpen(false);
        showToast(`🎒 Profile created for ${finalName}! Click "Launch Workspace" to start learning.`);
      } catch (err) {
        setAddChildError(err.message || 'Failed to create child profile.');
      } finally {
        setIsSubmittingChild(false);
      }
      return;
    }

    const rawInputCode = addChildForm.linkCode.trim();
    if (!rawInputCode) {
      setAddChildError("Please enter the temporary 6-character link passcode from your child's device.");
      return;
    }

    setIsSubmittingChild(true);
    try {
      const parentUser = currentUser || {
        uid: parentId,
        name: effectiveParentName,
        email: effectiveParentEmail,
      };
      const result = await redeemLinkCode(db, rawInputCode, parentUser);
      const studentData = result?.student;
      const finalName = (studentData?.name || addChildForm.name || 'Linked Learner').trim();
      const finalGrade = studentData?.grade || addChildForm.grade;
      const finalSchool = studentData?.school || addChildForm.school.trim() || 'Secondary School';
      const newId = studentData?.id || finalName.toLowerCase().replace(/\s+/g, '-').slice(0, 15);
      const initials =
        finalName
          .split(' ')
          .map((p) => p[0])
          .join('')
          .toUpperCase()
          .slice(0, 2) || 'ST';

      const linkedObj = {
        ...INITIAL_LEARNERS.phindile,
        id: newId,
        name: finalName,
        grade: finalGrade,
        school: finalSchool,
        avatar: initials,
        linkCode: rawInputCode.toUpperCase(),
      };

      setLearners((prev) => ({ ...prev, [newId]: linkedObj }));
      setSelectedLearnerId(newId);
      setAddChildForm({ name: '', grade: 'Grade 10 FET', school: '', linkCode: '' });
      setIsAddChildModalOpen(false);
      showToast(`🎉 ${finalName} linked to your Guardian Cockpit via POPIA one-time passcode!`);
    } catch (err) {
      setAddChildError(err.message || 'Failed to link learner. Verify the 15-minute code is active.');
    } finally {
      setIsSubmittingChild(false);
    }
  };

  const totalMBUsed = Object.values(learners)
    .reduce((sum, l) => sum + (l.dataUsedMB || 0), 0)
    .toFixed(1);
  const totalSavedRands = Object.values(learners).reduce((sum, l) => sum + (l.savedRands || 0), 0);
  const unreadInboxCount = inboxMessages.filter((m) => !m.acknowledged).length;

  return (
    <div className={`min-h-screen bg-[#F8FAFC] text-slate-900 font-sans pb-16 w-full max-w-full overflow-x-hidden ${className}`}>
      {pulseToastMessage && (
        <div className="fixed top-5 right-5 z-50 max-w-md bg-[#13519C] text-white px-5 py-3.5 rounded-2xl shadow-xl border border-blue-400/30 flex items-center gap-3 animate-in fade-in">
          <CheckCircle2 className="w-5 h-5 text-emerald-300 shrink-0" />
          <span className="text-sm font-medium leading-snug">{pulseToastMessage}</span>
          <button
            type="button"
            onClick={() => setPulseToastMessage('')}
            className="text-white/70 hover:text-white ml-auto"
            aria-label="Close notification"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      )}

      {/* ── UNIFIED DAYLIGHT EXECUTIVE GUARDIAN HEADER ── */}
      <header className="bg-white border-b border-slate-200/90 sticky top-0 z-30 shadow-2xs">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
          <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
            <div className="flex items-center gap-3.5">
              <div className="w-11 h-11 rounded-2xl bg-[#13519C] flex items-center justify-center text-white font-bold text-lg shadow-xs shrink-0">
                <span style={{ fontFamily: "'Afacad', sans-serif" }}>F</span>
              </div>
              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <h1
                    style={{ fontFamily: "'Afacad', sans-serif" }}
                    className="text-xl sm:text-2xl font-bold tracking-tight text-slate-900"
                  >
                    Parent &amp; Guardian Bridge
                  </h1>
                  <span className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full text-xs font-semibold bg-emerald-50 text-emerald-700 border border-emerald-200">
                    <ShieldCheck className="w-3.5 h-3.5" />
                    Verified Guardian Feed
                  </span>
                </div>
                <p className="text-xs sm:text-sm text-slate-500 font-medium">
                  {effectiveParentName} • In-App Academic Inbox Active • POPIA Sec 35 Protected
                </p>
              </div>
            </div>

            <div className="flex items-center gap-2 sm:gap-2.5 flex-wrap">
              <button
                type="button"
                data-testid="btn-parent-open-inbox"
                onClick={() => setActiveSection(activeSection === 'inbox' ? 'overview' : 'inbox')}
                className={`inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl border text-xs font-bold transition cursor-pointer ${
                  activeSection === 'inbox'
                    ? 'bg-[#13519C] text-white border-[#13519C]'
                    : 'bg-white hover:bg-slate-50 text-slate-700 border-slate-200'
                }`}
              >
                <Bell className="w-3.5 h-3.5 text-[#FF9100]" />
                <span>Parent Inbox</span>
                {unreadInboxCount > 0 && (
                  <span className="px-1.5 py-0.2 rounded-full text-[10px] font-mono bg-[#FF9100] text-white">
                    {unreadInboxCount}
                  </span>
                )}
              </button>

              <button
                type="button"
                onClick={() => setIsInvoiceModalOpen(true)}
                className="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 hover:bg-slate-100 text-xs font-semibold text-slate-700 transition cursor-pointer"
              >
                <CreditCard className="w-3.5 h-3.5 text-[#13519C]" />
                <span>Passes &amp; Invoices</span>
              </button>

              <button
                type="button"
                onClick={() => setIsAddChildModalOpen(true)}
                data-testid="btn-add-child-modal"
                className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-[#13519C] hover:bg-[#0f3e77] text-white text-xs font-semibold shadow-xs transition cursor-pointer"
              >
                <UserPlus className="w-3.5 h-3.5" />
                <span>Add Child</span>
              </button>
            </div>
          </div>
        </div>
      </header>

      {/* ── MAIN COCKPIT BODY ── */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-6 space-y-6">
        {!activeLearner ? (
          <section
            data-testid="parent-empty-onboarding-state"
            className="bg-white border border-slate-200/90 rounded-2xl p-8 sm:p-12 shadow-xs text-center max-w-2xl mx-auto space-y-4"
          >
            <div className="w-12 h-12 rounded-2xl bg-blue-50 border border-blue-100 text-[#13519C] flex items-center justify-center mx-auto">
              <UserPlus className="w-6 h-6" />
            </div>
            <div className="space-y-1.5">
              <h2
                style={{ fontFamily: "'Afacad', sans-serif" }}
                className="text-2xl font-bold text-slate-900"
              >
                Welcome to Your Guardian Portal
              </h2>
              <p className="text-sm text-slate-500 max-w-md mx-auto">
                No learners are linked to this account yet. Add a hosted learner profile for shared-device learning or enter your child&apos;s 6-digit linking code.
              </p>
            </div>
            <div className="flex flex-wrap items-center justify-center gap-3 pt-2">
              <button
                type="button"
                data-testid="btn-empty-add-child"
                onClick={() => {
                  setAddChildMode('direct');
                  setIsAddChildModalOpen(true);
                }}
                className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-[#13519C] hover:bg-[#0f3e77] text-white text-xs font-semibold transition cursor-pointer shadow-xs"
              >
                <UserPlus className="w-4 h-4" />
                <span>Add or Link Learner</span>
              </button>
            </div>
          </section>
        ) : (
          <>
        {/* 1. HOUSEHOLD CHILD SWITCHER & 1-CLICK WORKSPACE LAUNCH */}
        <section className="bg-white border border-slate-200/90 rounded-2xl p-4 sm:p-5 shadow-xs">
          <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
            <div className="flex flex-col sm:flex-row items-stretch sm:items-center gap-2">
              <span className="text-xs font-bold uppercase tracking-wider text-slate-500 sm:mr-2">
                Household Learners:
              </span>
              <div className="flex flex-wrap items-center gap-2">
                {Object.values(learners).map((learner) => {
                  const isSelected = learner.id === selectedLearnerId;
                  return (
                    <button
                      key={learner.id}
                      type="button"
                      data-testid={`tab-child-${learner.id}`}
                      onClick={() => setSelectedLearnerId(learner.id)}
                      className={`inline-flex items-center gap-2.5 px-4 py-2 rounded-xl text-sm font-semibold transition cursor-pointer border ${
                        isSelected
                          ? 'bg-[#13519C] text-white border-[#13519C] shadow-xs'
                          : 'bg-slate-50 hover:bg-slate-100 text-slate-700 border-slate-200'
                      }`}
                    >
                      <span
                        className={`w-6 h-6 rounded-lg text-xs font-bold flex items-center justify-center ${
                          isSelected ? 'bg-white text-[#13519C]' : 'bg-slate-200 text-slate-700'
                        }`}
                      >
                        {learner.avatar}
                      </span>
                      <span>{learner.name}</span>
                      <span
                        className={`text-xs px-2 py-0.5 rounded-full font-normal ${
                          isSelected ? 'bg-white/20 text-white' : 'bg-slate-200/70 text-slate-600'
                        }`}
                      >
                        {learner.grade}
                      </span>
                    </button>
                  );
                })}

                <button
                  type="button"
                  onClick={() => setIsAddChildModalOpen(true)}
                  className="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl border border-dashed border-slate-300 hover:border-[#13519C] text-xs font-semibold text-slate-500 hover:text-[#13519C] transition cursor-pointer"
                >
                  <UserPlus className="w-3.5 h-3.5" />
                  <span>Link Learner</span>
                </button>
              </div>
            </div>

            <div className="flex items-center gap-3 shrink-0 flex-wrap">
              <button
                type="button"
                data-testid="btn-launch-learner-workspace"
                onClick={() => {
                  if (onLaunchLearnerWorkspace) {
                    onLaunchLearnerWorkspace(activeLearner);
                  } else {
                    showToast(`Launching ${activeLearner.name}'s Personal LMS workspace...`);
                  }
                }}
                className="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-[#FF9100] hover:brightness-95 text-white text-xs font-bold shadow-xs transition cursor-pointer active:scale-95"
              >
                <span>Launch {activeLearner.name.split(' ')[0]}&apos;s Workspace</span>
                <ArrowUpRight className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>
        </section>

        {/* 2. EXECUTIVE KPI VITALS STRIP */}
        <section className="grid grid-cols-2 lg:grid-cols-4 gap-4">
          <div className="bg-white border border-slate-200/90 rounded-2xl p-4 shadow-xs">
            <div className="flex items-center justify-between text-slate-500 mb-1">
              <span className="text-xs font-semibold uppercase tracking-wider">Weekly Focus Time</span>
              <Clock className="w-4 h-4 text-[#13519C]" />
            </div>
            <div className="text-2xl font-bold font-mono text-slate-900 tracking-tight">
              {activeLearner.focusTime}
            </div>
            <p className="text-xs text-emerald-600 font-medium mt-1 flex items-center gap-1">
              <TrendingUp className="w-3 h-3" />
              <span>Consistent daily practice</span>
            </p>
          </div>

          <div className="bg-white border border-slate-200/90 rounded-2xl p-4 shadow-xs">
            <div className="flex items-center justify-between text-slate-500 mb-1">
              <span className="text-xs font-semibold uppercase tracking-wider">Questions &amp; Accuracy</span>
              <Target className="w-4 h-4 text-emerald-600" />
            </div>
            <div className="text-2xl font-bold font-mono text-slate-900 tracking-tight">
              {activeLearner.questionsCompleted}{' '}
              <span className="text-sm font-normal text-slate-400">solved</span>
            </div>
            <p className="text-xs text-emerald-600 font-medium mt-1 flex items-center gap-1">
              <CheckCircle2 className="w-3 h-3" />
              <span>{activeLearner.accuracyRate}% verified step accuracy</span>
            </p>
          </div>

          <div className="bg-white border border-slate-200/90 rounded-2xl p-4 shadow-xs">
            <div className="flex items-center justify-between text-slate-500 mb-1">
              <span className="text-xs font-semibold uppercase tracking-wider">Consistency Streak</span>
              <Flame className="w-4 h-4 text-[#FF9100]" />
            </div>
            <div className="text-2xl font-bold font-mono text-slate-900 tracking-tight">
              {activeLearner.streakDays}{' '}
              <span className="text-sm font-normal text-slate-400">days</span>
            </div>
            <p className="text-xs text-amber-700 font-medium mt-1">
              Mastery XP: {(activeLearner.ungameableXP || 0).toLocaleString()}
            </p>
          </div>

          <div className="bg-white border border-slate-200/90 rounded-2xl p-4 shadow-xs">
            <div className="flex items-center justify-between text-slate-500 mb-1">
              <span className="text-xs font-semibold uppercase tracking-wider">Parent Inbox</span>
              <Bell className="w-4 h-4 text-[#13519C]" />
            </div>
            <div className="text-2xl font-bold font-mono text-[#13519C] tracking-tight">
              {inboxMessages.length}{' '}
              <span className="text-sm font-normal text-slate-400">pulses</span>
            </div>
            <p className="text-xs text-slate-500 font-medium mt-1">
              Only <strong className="font-mono text-slate-700">{activeLearner.dataUsedMB} MB</strong> data used
            </p>
          </div>
        </section>

        {/* 3. IN-APP PARENT ACADEMIC INBOX + DATA EFFICIENCY SIDE-BY-SIDE */}
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
          <div className="lg:col-span-8">
            <ParentPulseInbox
              messages={inboxMessages}
              activeLearner={activeLearner}
              onAcknowledgeMessage={handleAcknowledgeInboxMessage}
              onCopySummary={handleCopyPulse}
              copiedPulseText={copiedPulseText}
            />
          </div>

          {/* Right 4 Cols: Ultra-Lean Data & Offline Readiness Card */}
          <section className="lg:col-span-4 bg-white border border-slate-200/90 rounded-2xl shadow-xs p-5 space-y-4">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 rounded-xl bg-blue-50 text-[#13519C] border border-blue-200 flex items-center justify-center shrink-0">
                <Zap className="w-5 h-5" />
              </div>
              <div>
                <h2
                  style={{ fontFamily: "'Afacad', sans-serif" }}
                  className="text-lg font-bold text-slate-900"
                >
                  Offline &amp; Mobile Data Meter
                </h2>
                <p className="text-xs text-slate-500">&lt; 2 MB per week vs 450 MB video lessons</p>
              </div>
            </div>

            <div className="p-4 rounded-2xl bg-gradient-to-br from-[#13519C] to-[#0B3470] text-white">
              <span className="text-[11px] uppercase tracking-wider font-semibold text-blue-200">
                Monthly Household Data Saved
              </span>
              <div className="text-3xl font-bold font-mono mt-1">R{totalSavedRands}</div>
              <p className="text-xs text-blue-100 mt-1.5 leading-relaxed">
                Installed Fundile apps open offline automatically and cache 30-day question packs locally ({totalMBUsed} MB total across household).
              </p>
            </div>

            <div className="space-y-2.5 p-3.5 bg-[#F8FAFC] rounded-xl border border-slate-200 text-xs">
              <div>
                <div className="flex justify-between font-semibold mb-1">
                  <span className="text-[#13519C]">Fundile Personal LMS</span>
                  <span className="font-mono text-emerald-700 font-bold">{activeLearner.dataUsedMB} MB</span>
                </div>
                <div className="h-2 rounded-full bg-slate-200 overflow-hidden">
                  <div className="h-full rounded-full bg-emerald-500" style={{ width: '3%' }} />
                </div>
              </div>
              <div>
                <div className="flex justify-between font-semibold mb-1 text-slate-500">
                  <span className="flex items-center gap-1">
                    <Smartphone className="w-3.5 h-3.5" /> 1 hr Video Stream
                  </span>
                  <span className="font-mono">{activeLearner.videoEquivalentMB} MB</span>
                </div>
                <div className="h-2 rounded-full bg-slate-200 overflow-hidden">
                  <div className="h-full rounded-full bg-slate-400 w-full" />
                </div>
              </div>
            </div>
          </section>
        </div>

        {/* 4. SUBJECT MASTERY OVERVIEW */}
        <section className="bg-white border border-slate-200/90 rounded-2xl shadow-xs p-5 sm:p-6 space-y-4">
          <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-100 pb-4">
            <div className="flex items-center gap-2.5">
              <div className="w-9 h-9 rounded-xl bg-blue-50 text-[#13519C] border border-blue-200 flex items-center justify-center">
                <BarChart3 className="w-4 h-4" />
              </div>
              <div>
                <h2
                  style={{ fontFamily: "'Afacad', sans-serif" }}
                  className="text-xl font-bold text-slate-900"
                >
                  Subject Mastery Overview • {activeLearner.name}
                </h2>
                <p className="text-xs text-slate-500">
                  100% Aligned with South African National Curriculum Standards
                </p>
              </div>
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            {(activeLearner.subjects || []).map((sub) => (
              <div
                key={sub.id}
                className="bg-[#F8FAFC] border border-slate-200 rounded-2xl p-4 flex flex-col justify-between"
              >
                <div>
                  <div className="flex items-center justify-between mb-2">
                    <div>
                      <h3 className="font-bold text-slate-900 text-sm">{sub.name}</h3>
                      <span className="text-[11px] font-mono text-slate-400">{sub.code}</span>
                    </div>
                    <span className="px-2 py-0.5 rounded-full text-[11px] font-bold bg-white border border-slate-200 text-slate-700">
                      {sub.level}
                    </span>
                  </div>
                  <div className="py-2">
                    <MasteryDial
                      formativeMastery={sub.formativeMastery}
                      evaluativeScore={sub.evaluativeScore}
                      size={128}
                      strokeWidth={8}
                      variant="light"
                      isRefreshRecommended={sub.needsRefresh}
                    />
                  </div>
                </div>
                <div className="pt-2 border-t border-slate-200/70 text-[11px] text-slate-600">
                  <div className="font-semibold text-slate-800 truncate">
                    {sub.recentTopics?.[0] || 'Diagnostic Baseline'}
                  </div>
                </div>
              </div>
            ))}
          </div>
        </section>

        {/* 5. DINNER-TABLE COACHING PROMPTS */}
        <section className="bg-white border border-slate-200/90 rounded-2xl shadow-xs p-5 sm:p-6 space-y-4">
          <div className="flex items-center justify-between gap-3 border-b border-slate-100 pb-3">
            <div className="flex items-center gap-2.5">
              <Lightbulb className="w-5 h-5 text-[#FF9100]" />
              <h2
                style={{ fontFamily: "'Afacad', sans-serif" }}
                className="text-xl font-bold text-slate-900"
              >
                Positive Coaching Starters
              </h2>
            </div>
            <span className="hidden sm:inline-flex items-center gap-1 text-xs text-slate-500">
              <Info className="w-3.5 h-3.5 text-[#13519C]" />
              Zero-nagging encouragement
            </span>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {(activeLearner.coachingTips || []).map((tip) => {
              const isCopied = copiedTipId === tip.id;
              return (
                <div
                  key={tip.id}
                  className="bg-[#F8FAFC] border border-slate-200 rounded-2xl p-4 flex flex-col justify-between"
                >
                  <div className="space-y-2">
                    <div className="flex items-center justify-between">
                      <span className="text-lg">{tip.icon}</span>
                      <span className={`text-[11px] font-bold px-2 py-0.5 rounded-full border ${tip.badgeColor}`}>
                        {tip.category}
                      </span>
                    </div>
                    <p className="text-xs sm:text-sm font-semibold text-slate-900 leading-snug">
                      &quot;{tip.prompt}&quot;
                    </p>
                    <p className="text-xs text-slate-500">{tip.rationale}</p>
                  </div>
                  <div className="mt-3 pt-2.5 border-t border-slate-200/60 flex items-center justify-between">
                    <button
                      type="button"
                      onClick={() => handleCopyTip(tip.id, tip.prompt)}
                      className="inline-flex items-center gap-1 text-xs font-semibold text-[#13519C] hover:underline cursor-pointer"
                    >
                      {isCopied ? <Check className="w-3.5 h-3.5 text-emerald-600" /> : <Copy className="w-3.5 h-3.5" />}
                      <span>{isCopied ? 'Copied!' : 'Copy prompt'}</span>
                    </button>
                  </div>
                </div>
              );
            })}
          </div>
        </section>

        {/* 6. HOUSEHOLD PASSES & BILLING (R80 / R150 / R500) */}
        <section className="bg-white border border-slate-200/90 rounded-2xl shadow-xs p-5 sm:p-6 space-y-4">
          <div className="flex flex-col lg:flex-row lg:items-center justify-between gap-4">
            <div className="flex items-center gap-3.5">
              <div className="w-11 h-11 rounded-2xl bg-[#13519C]/10 text-[#13519C] border border-[#13519C]/20 flex items-center justify-center shrink-0">
                <CreditCard className="w-5 h-5" />
              </div>
              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <h2
                    style={{ fontFamily: "'Afacad', sans-serif" }}
                    className="text-lg sm:text-xl font-bold text-slate-900"
                  >
                    Fundile Household Pass &amp; Billing
                  </h2>
                  <span className="px-2.5 py-0.5 rounded-full text-xs font-bold bg-emerald-50 text-emerald-700 border border-emerald-200">
                    {householdBilling.status}
                  </span>
                </div>
                <p className="text-xs sm:text-sm text-slate-500">
                  Transparent passes across all 9 subjects: <strong>R80 / month</strong> · <strong>R150 / term</strong> · <strong>R500 / year</strong>
                </p>
              </div>
            </div>

            <div className="flex items-center gap-2.5 flex-wrap">
              <button
                type="button"
                onClick={() => setIsInvoiceModalOpen(true)}
                className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-slate-50 hover:bg-slate-100 border border-slate-200 text-xs font-semibold text-slate-700 transition cursor-pointer"
              >
                <FileText className="w-3.5 h-3.5 text-[#13519C]" />
                <span>Tax Invoice</span>
              </button>

              <button
                type="button"
                onClick={() => {
                  setPaymentPlan({
                    tier: 'standard',
                    name: 'Fundile Term Pass (3 Months)',
                    price: 150,
                    billingCycle: 'term',
                  });
                  setIsPaymentModalOpen(true);
                }}
                className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-[#13519C] hover:bg-[#0f3e77] text-white text-xs font-bold transition cursor-pointer shadow-2xs"
              >
                <span>Manage Pass (R80 / R150 / R500)</span>
                <ArrowUpRight className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>
        </section>
          </>
        )}
      </main>

      <AddChildModal
        isOpen={isAddChildModalOpen}
        onClose={() => setIsAddChildModalOpen(false)}
        addChildMode={addChildMode}
        setAddChildMode={setAddChildMode}
        addChildForm={addChildForm}
        setAddChildForm={setAddChildForm}
        addChildError={addChildError}
        setAddChildError={setAddChildError}
        isSubmittingChild={isSubmittingChild}
        onSubmit={handleAddChildSubmit}
      />

      <TaxInvoiceModal
        isOpen={isInvoiceModalOpen}
        onClose={() => setIsInvoiceModalOpen(false)}
        parentName={effectiveParentName}
        parentEmail={effectiveParentEmail}
        learnersList={Object.values(learners)}
        onDownloadToast={showToast}
      />

      <InAppPaymentModal
        isOpen={isPaymentModalOpen}
        onClose={() => setIsPaymentModalOpen(false)}
        plan={paymentPlan}
        onSuccess={handlePaymentSuccess}
      />
    </div>
  );
}

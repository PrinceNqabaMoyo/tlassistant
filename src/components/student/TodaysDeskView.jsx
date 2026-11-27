import React, { useState, useEffect, useRef } from 'react';
import studentStore from '../../services/studentStore';
import { 
  ArrowRight, 
  Lightbulb, 
  CheckCircle2, 
  Clock, 
  BookOpen, 
  Calculator,
  Briefcase,
  FlaskConical,
  Dna,
  Compass,
  BarChart3,
  Coins,
  Leaf,
  Plus,
  Sparkles,
  Check
} from 'lucide-react';
import { getSubjectTheme } from '../../theme/subjectPalette';
import { ALL_FET_PHASE_SUBJECTS, ALL_SENIOR_PHASE_SUBJECTS } from '../curriculum/SubjectManagerModal';

const SUBJECT_ICON_MAP = {
  accounting: BarChart3,
  mathematics: Calculator,
  technical_mathematics: Compass,
  mathematical_literacy: BookOpen,
  physical_sciences: FlaskConical,
  life_sciences: Dna,
  business_studies: Briefcase,
  ems: Coins,
  natural_sciences: Leaf,
};

/**
 * TodaysDeskView
 * Option A Dashboard: Self-Paced First Priority Studio + Decoupled School Classwork.
 * 
 * Invariants:
 * - Central Rotation Reel with springy "Genie out of the bottle" bloom effect.
 * - Saturated, vibrant jewel tones with explicit luminous box-shadow halos (no flat matte).
 * - Single-row solid color subject pills without inner containers or scrollbars.
 * - Authentic button copy: "Start Session" (if fresh / 0%) vs "Continue Session" (if prior progress).
 * - Decoupled School Classwork diary with contextual notification chip on the self-paced studio.
 */

const SUBJECT_DETAILS = {
  accounting: {
    topic: 'Cash Receipts Journal (VAT 15%)',
    stage: 'Stage 2: Practice',
    desc: 'Cash sales, 40% mark-up on cost, and debtor ledger posting.',
  },
  mathematics: {
    topic: 'Algebraic Trinomial Factorisation',
    stage: 'Stage 2: Practice',
    desc: 'Stepwise symbolic factoring & KaTeX procedure verification.',
  },
  technical_mathematics: {
    topic: 'Complex Numbers & Technical Trigonometry',
    stage: 'Stage 0: Diagnostic Required',
    desc: 'Applied engineering calculations & radian angular velocities.',
  },
  mathematical_literacy: {
    topic: 'Tariffs, Municipal Budgets & Break-Even Analysis',
    stage: 'Stage 2: Practice',
    desc: 'Real-world South African municipal sliding scale tariffs.',
  },
  physical_sciences: {
    topic: 'Motion in 1D & Constant Acceleration',
    stage: 'Stage 1: Scaffold',
    desc: 'Equations of motion, displacement vectors, acceleration.',
  },
  life_sciences: {
    topic: 'Cell Division: Mitosis & Microscope Slides',
    stage: 'Stage 0: Diagnostic Required',
    desc: 'Chromosome identification, prophase to telophase biological diagrams.',
  },
  business_studies: {
    topic: 'Micro, Market & Macro Environments',
    stage: 'Stage 2: Practice',
    desc: 'Legislation impact rubrics & PESTLE business analysis.',
  },
  ems: {
    topic: 'Financial Literacy & Cash Receipts',
    stage: 'Stage 2: Practice',
    desc: 'Accounting equation analysis and service enterprise ledgers.',
  },
  natural_sciences: {
    topic: 'Matter & Materials: Periodic Table',
    stage: 'Stage 1: Scaffold',
    desc: 'Atomic structure, chemical equations and particle model.',
  },
};

export default function TodaysDeskView({
  grade = 10,
  schoolName = 'Westville High School',
  currentUser = null,
  isIndependent: propIsIndependent = null,
  activeMode = 'self_paced', // 'self_paced' | 'classwork'
  onChangeActiveMode = () => {},
  activeReelSubjectId = 'accounting',
  onSelectReelSubject = () => {},
  enabledSubjects = ['accounting', 'mathematics', 'technical_mathematics', 'mathematical_literacy', 'physical_sciences', 'life_sciences', 'business_studies'],
  onOpenSubject = () => {},
  onOpenManageSubjects = null,
  onOpenJoinClassModal = () => {},
  onOpenLinkGuardian = () => {},
  onOpenOfflinePacks = () => {},
}) {
  const [storeState, setStoreState] = useState(() => studentStore.getState());
  const [animatingCard, setAnimatingCard] = useState(false);
  const cardRef = useRef(null);

  useEffect(() => {
    const unsub = studentStore.subscribe((newState) => {
      setStoreState({ ...newState });
    });
    return unsub;
  }, []);

  const isSeniorPhase = grade <= 9;
  const fullPhaseList = isSeniorPhase ? ALL_SENIOR_PHASE_SUBJECTS : ALL_FET_PHASE_SUBJECTS;
  const enrolledList = fullPhaseList.filter(s => enabledSubjects.includes(s.id));

  // Determine current active subject for the reel
  const currentSubjItem = enrolledList.find(s => s.id === activeReelSubjectId) || enrolledList[0] || fullPhaseList[0];
  const currentTheme = getSubjectTheme(currentSubjItem.id);
  const sessionTopic = (storeState?.activeSession?.subjectId === currentSubjItem.id && storeState?.activeSession?.topic) 
    ? storeState.activeSession.topic 
    : null;
  const currentDetails = {
    ...(SUBJECT_DETAILS[currentSubjItem.id] || {
      topic: 'Foundational Drill',
      stage: 'Stage 2: Practice',
      desc: 'Core procedural calculations and conceptual practice.'
    }),
    ...(sessionTopic ? { topic: sessionTopic } : {})
  };

  const currentSubData = studentStore.getSubject(currentSubjItem.id);
  const masteryScore = currentSubData?.formativeMastery || 0;
  const hasHistory = (currentSubData?.questionsAttempted || 0) > 0 || Boolean(sessionTopic);
  const isDiagnostic = (currentSubData?.status === 'diagnostic_required' || masteryScore === 0) && !hasHistory;

  // Authentic human button copy
  const ctaButtonText = isDiagnostic ? 'Start Session' : 'Continue Session';

  // Trigger springy genie bloom animation on subject change
  const triggerGenieAnimation = (newSubjId) => {
    onSelectReelSubject(newSubjId);
    setAnimatingCard(true);
    setTimeout(() => {
      setAnimatingCard(false);
    }, 360);
  };

  const stepReel = (direction) => {
    if (enrolledList.length === 0) return;
    const currentIndex = enrolledList.findIndex(s => s.id === currentSubjItem.id);
    const nextIndex = (currentIndex + direction + enrolledList.length) % enrolledList.length;
    triggerGenieAnimation(enrolledList[nextIndex].id);
  };

  const effectiveUser = currentUser || storeState.currentUser;
  const isIndependent = Boolean(propIsIndependent ?? effectiveUser?.isIndependent ?? storeState?.isIndependent);
  const assignedTasks = isIndependent
    ? []
    : (effectiveUser?.assignedTasks || storeState?.assignedTasks || []);

  // ═══════════════════════════════════════════════════════════════════════════
  // VIEW 1: SELF-PACED MASTERY STUDIO (PRIORITY DEFAULT VIEW)
  // ═══════════════════════════════════════════════════════════════════════════
  if (activeMode === 'self_paced') {
    return (
      <div className="p-4 sm:p-6 max-w-5xl mx-auto space-y-4 animate-fadeIn font-sans select-none">
        
        {/* Top Pacing & Notification Banner */}
        <div className="bg-white p-4 rounded-xl border border-slate-200/90 shadow-xs flex flex-wrap items-center justify-between gap-3">
          <div>
            <h3 className="text-base font-bold text-slate-900 tracking-tight font-display">
              Self-Paced Mastery Studio • Grade {grade} {isSeniorPhase ? 'Senior Phase' : 'FET'}
            </h3>
            <p className="text-xs text-slate-500">
              Autonomous concept drills calibrated for curriculum mastery.
            </p>
          </div>

          <div className="flex items-center gap-2.5">
            <button
              type="button"
              data-testid="btn-open-join-class-modal"
              onClick={onOpenJoinClassModal}
              className="inline-flex items-center gap-1.5 min-h-[36px] px-3.5 py-2 rounded-xl border border-emerald-300 bg-emerald-50 hover:bg-emerald-100 text-xs font-semibold text-emerald-800 transition cursor-pointer shadow-2xs"
              title="Join a Teacher's Class Code"
            >
              <span>🏫</span>
              <span>Join Class</span>
            </button>
            <button
              type="button"
              data-testid="btn-open-link-guardian-modal"
              onClick={onOpenLinkGuardian}
              className="inline-flex items-center gap-1.5 min-h-[36px] px-3.5 py-2 rounded-xl border border-blue-300 bg-blue-50 hover:bg-blue-100 text-xs font-semibold text-[#13519C] transition cursor-pointer shadow-2xs"
              title="Family & Guardian Link"
            >
              <span>🔗</span>
              <span>Link Parent</span>
            </button>
            <button
              type="button"
              data-testid="btn-open-offline-pack-modal"
              onClick={onOpenOfflinePacks}
              className="inline-flex items-center gap-1.5 min-h-[36px] px-3.5 py-2 rounded-xl border border-violet-300 bg-violet-50 hover:bg-violet-100 text-xs font-semibold text-violet-800 transition cursor-pointer shadow-2xs"
              title="Download 30-Day Offline Study Packs"
            >
              <span>📦</span>
              <span>Offline Packs</span>
            </button>
            {!isIndependent && assignedTasks.length > 0 && (
              <div className="flex items-center gap-2 bg-amber-50 border border-amber-200 px-3 py-1.5 rounded-xl text-xs text-amber-900 font-semibold shadow-2xs">
                <span className="w-2 h-2 rounded-full bg-rose-500 animate-pulse" />
                <span>{assignedTasks.length} School Assignments Due</span>
                <button
                  type="button"
                  onClick={() => onChangeActiveMode('classwork')}
                  className="ml-1 text-[11px] font-bold text-[#13519C] hover:text-blue-800 underline cursor-pointer"
                >
                  Switch to Classwork &rarr;
                </button>
              </div>
            )}
          </div>
        </div>

        {/* Pick Up Where You Left Off (Session Resumption Banner) */}
        {storeState?.activeSession?.topic && (
          <div className="bg-gradient-to-r from-blue-50/90 via-slate-50 to-emerald-50/70 p-3.5 rounded-xl border border-blue-200/80 shadow-2xs flex flex-wrap items-center justify-between gap-3 animate-fadeIn">
            <div className="flex items-center gap-3">
              <span 
                className="w-3 h-3 rounded-full shrink-0 shadow-xs" 
                style={{ 
                  backgroundColor: getSubjectTheme(storeState.activeSession.subjectId || 'accounting').base,
                  boxShadow: getSubjectTheme(storeState.activeSession.subjectId || 'accounting').glowSm
                }} 
              />
              <div>
                <span className="text-[10px] font-bold text-slate-500 uppercase tracking-wider block">
                  Pick Up Where You Left Off
                </span>
                <span className="text-xs sm:text-sm font-bold text-slate-900">
                  {fullPhaseList.find(s => s.id === storeState.activeSession.subjectId)?.name || 'Accounting'}: {storeState.activeSession.topic}
                </span>
              </div>
            </div>

            <button
              type="button"
              onClick={() => onOpenSubject(storeState.activeSession.subjectId, storeState.activeSession.topic)}
              className="px-3.5 py-1.5 rounded-xl text-white text-xs font-bold shadow-xs hover:opacity-95 active:scale-95 transition cursor-pointer flex items-center gap-1.5 shrink-0"
              style={{ 
                background: getSubjectTheme(storeState.activeSession.subjectId || 'accounting').gradient,
                boxShadow: getSubjectTheme(storeState.activeSession.subjectId || 'accounting').glow 
              }}
            >
              <span>Resume Session</span>
              <ArrowRight className="w-3.5 h-3.5" />
            </button>
          </div>
        )}

        {/* ═══════════════════════════════════════════════════════════════════════ */}
        {/* SCANNABLE HIGH-SCHOOL SUBJECT HUB GRID (All Enrolled Subjects at Once) */}
        {/* ═══════════════════════════════════════════════════════════════════════ */}
        <div className="bg-white p-5 sm:p-6 rounded-2xl border border-slate-200/90 shadow-xs space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-2 pb-2 border-b border-slate-100">
            <div>
              <h4 className="text-base sm:text-lg font-bold text-slate-900 font-display tracking-tight">
                Select a Subject
              </h4>
              <p className="text-xs text-slate-500">
                Grade {grade} {isSeniorPhase ? 'Senior Phase' : 'FET Phase'} • {enrolledList.length} of {fullPhaseList.length} school subjects active • 100% Aligned with South African National Curriculum Standards
              </p>
            </div>
            {onOpenManageSubjects && (
              <button
                type="button"
                onClick={onOpenManageSubjects}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl border border-slate-200 bg-slate-50 hover:bg-blue-50 hover:border-[#13519C]/40 text-xs font-bold text-[#13519C] transition cursor-pointer"
              >
                <Plus className="w-3.5 h-3.5" />
                <span>Manage Subjects</span>
              </button>
            )}
          </div>

          <div
            data-testid="subject-hub-grid"
            className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3.5"
          >
            {enrolledList.map((subj) => {
              const theme = getSubjectTheme(subj.id);
              const IconComp = SUBJECT_ICON_MAP[subj.id] || BookOpen;
              const subData = studentStore.getSubject(subj.id);
              const subMastery = subData?.formativeMastery || 0;
              const subSessionTopic = (storeState?.activeSession?.subjectId === subj.id && storeState?.activeSession?.topic)
                ? storeState.activeSession.topic
                : null;
              const baseDetails = SUBJECT_DETAILS[subj.id] || {
                topic: 'Foundational Drill',
                stage: 'Stage 2: Practice',
                desc: 'Core procedural calculations and conceptual practice.',
              };
              const subTopic = subSessionTopic || baseDetails.topic;
              const subHasHistory = (subData?.questionsAttempted || 0) > 0 || Boolean(subSessionTopic);
              const subIsDiag = (subData?.status === 'diagnostic_required' || subMastery === 0) && !subHasHistory;
              const isSelected = subj.id === currentSubjItem.id;

              const stagePill = subIsDiag
                ? { label: 'Diagnostic', cls: 'bg-amber-50 text-amber-800 border-amber-200' }
                : subMastery >= 80
                ? { label: 'Exam Ready', cls: 'bg-emerald-50 text-emerald-800 border-emerald-200' }
                : subMastery >= 60
                ? { label: 'Practice', cls: 'bg-blue-50 text-[#13519C] border-blue-200' }
                : { label: 'Scaffold', cls: 'bg-indigo-50 text-indigo-800 border-indigo-200' };

              return (
                <div
                  key={subj.id}
                  data-testid={`card-subject-${subj.id}`}
                  onClick={() => onSelectReelSubject(subj.id)}
                  className={`group rounded-2xl border p-4 flex flex-col justify-between gap-3 transition-all cursor-pointer relative ${
                    isSelected
                      ? 'bg-white border-[#FF9100] ring-2 ring-[#FF9100]/25 shadow-md'
                      : 'bg-white border-slate-200/90 hover:border-[#13519C]/50 hover:shadow-sm'
                  }`}
                >
                  {isSelected && (
                    <span
                      className="absolute -top-2 -right-2 w-5 h-5 rounded-full bg-[#FF9100] text-white flex items-center justify-center shadow-xs"
                      aria-label="Selected subject"
                    >
                      <Check className="w-3 h-3 stroke-[3]" />
                    </span>
                  )}

                  {/* Top Row: Subject Icon + Name + Stage Badge */}
                  <div className="flex items-start justify-between gap-2">
                    <div className="flex items-center gap-3 min-w-0">
                      <div
                        className="w-10 h-10 rounded-xl flex items-center justify-center shrink-0 border shadow-2xs transition-transform group-hover:scale-105"
                        style={{
                          backgroundColor: theme.soft,
                          borderColor: theme.border,
                          color: theme.base,
                        }}
                      >
                        <IconComp className="w-5 h-5" />
                      </div>
                      <div className="min-w-0">
                        <h5 className="text-sm font-bold text-slate-900 font-display truncate">
                          {subj.name}
                        </h5>
                        <span className="text-[11px] text-slate-500 block truncate">
                          {subj.domain}
                        </span>
                      </div>
                    </div>

                    <span className={`shrink-0 px-2 py-0.5 rounded-full border text-[10px] font-bold ${stagePill.cls}`}>
                      {stagePill.label}
                    </span>
                  </div>

                  {/* Active Topic & Mastery Bar */}
                  <div className="space-y-2">
                    <div className="bg-slate-50/90 rounded-xl px-3 py-2 border border-slate-100">
                      <span className="block text-[10px] font-bold uppercase tracking-wider text-slate-400">
                        Current Topic
                      </span>
                      <span className="text-xs font-semibold text-slate-800 line-clamp-1" title={subTopic}>
                        {subTopic}
                      </span>
                    </div>

                    <div className="space-y-1">
                      <div className="flex items-center justify-between text-[11px]">
                        <span className="text-slate-500 font-medium">Topic Mastery</span>
                        <span className="font-mono font-bold" style={{ color: theme.base }}>
                          {subIsDiag ? 'Baseline' : `${subMastery}%`}
                        </span>
                      </div>
                      <div className="h-1.5 w-full rounded-full bg-slate-100 overflow-hidden">
                        <div
                          className="h-full rounded-full transition-all duration-300"
                          style={{
                            width: `${subIsDiag ? 8 : Math.max(8, Math.min(100, subMastery))}%`,
                            background: theme.gradient,
                          }}
                        />
                      </div>
                    </div>
                  </div>

                  {/* 1-Click Launch CTA */}
                  <button
                    type="button"
                    data-testid={isSelected ? 'btn-open-subject-session' : `btn-open-subject-${subj.id}`}
                    onClick={(e) => {
                      e.stopPropagation();
                      onSelectReelSubject(subj.id);
                      onOpenSubject(subj.id, subTopic);
                    }}
                    className={`w-full min-h-[38px] py-2 px-3 rounded-xl text-xs font-bold transition flex items-center justify-center gap-1.5 cursor-pointer active:scale-98 ${
                      isSelected
                        ? 'bg-[#FF9100] hover:bg-amber-500 text-[#0B2545] shadow-xs'
                        : 'bg-[#13519C] hover:bg-[#0F4280] text-white shadow-2xs'
                    }`}
                  >
                    <span>{subIsDiag ? 'Start Diagnostic' : 'Continue Session'}</span>
                    <ArrowRight className="w-3.5 h-3.5" />
                  </button>
                </div>
              );
            })}

            {/* Final Tile: Browse / Manage Full School Subject List */}
            {onOpenManageSubjects && (
              <button
                type="button"
                data-testid="btn-manage-subjects-grid"
                onClick={onOpenManageSubjects}
                className="rounded-2xl border-2 border-dashed border-slate-200 hover:border-[#13519C]/50 bg-slate-50/70 hover:bg-blue-50/40 p-5 flex flex-col items-center justify-center text-center gap-2 transition cursor-pointer min-h-[190px] group"
              >
                <div className="w-11 h-11 rounded-2xl bg-white border border-slate-200 group-hover:border-[#13519C]/40 flex items-center justify-center text-[#13519C] shadow-2xs transition-transform group-hover:scale-105">
                  <Sparkles className="w-5 h-5" />
                </div>
                <div className="space-y-0.5">
                  <span className="block text-sm font-bold text-slate-800 font-display">
                    Manage School Subjects
                  </span>
                  <span className="block text-xs text-slate-500 max-w-[200px]">
                    Add or customize your Grade {grade} timetable ({enrolledList.length}/{fullPhaseList.length} active)
                  </span>
                </div>
              </button>
            )}
          </div>
        </div>

        {/* Targeted 5-Minute Pitstop Banner (Shown strictly when an authentic diagnostic/exam gap exists) */}
        {Boolean(storeState?.hasFailedExam || storeState?.triageRecord || (storeState?.strugglingTopics && storeState.strugglingTopics.length > 0)) && (
          <div className="bg-amber-50/80 p-3.5 rounded-xl border border-amber-300 text-xs flex items-center justify-between gap-4">
            <div className="flex items-center gap-3">
              <div className="w-8 h-8 rounded-lg bg-amber-200/60 text-amber-900 flex items-center justify-center shrink-0">
                <Lightbulb className="w-4 h-4 text-amber-800" />
              </div>
              <div>
                <span className="font-bold text-amber-900 text-sm block">
                  Post-Exam Triage Pitstop Available
                </span>
                <p className="text-[11px] text-amber-800">
                  {storeState?.triageRecord?.diagnosticSummary || 'Targeted atomic micro-drill available to close prerequisite concept gaps.'}
                </p>
              </div>
            </div>
            <button
              type="button"
              onClick={() => {
                const triageSubject = storeState?.triageRecord?.subject || currentSubjItem.id;
                const triageTopic = storeState?.triageRecord?.topic || currentDetails.topic;
                onOpenSubject(triageSubject, triageTopic);
              }}
              className="min-h-[36px] px-4 py-2 bg-[#FF9100] text-[#0B2545] font-bold rounded-lg shadow-sm hover:opacity-90 shrink-0 cursor-pointer text-xs"
            >
              Start 5-Min Fix &rarr;
            </button>
          </div>
        )}

        {/* Offline Cache Indicator */}
        <div className="bg-white p-3.5 rounded-xl border border-slate-200 shadow-2xs flex items-center justify-between text-xs">
          <div className="flex items-center gap-2.5">
            <CheckCircle2 className="w-4 h-4 text-emerald-600" />
            <span className="text-slate-700 font-medium">Offline Storage Ready • &lt; 2 MB Data • Instant Loading</span>
          </div>
          <span className="text-emerald-700 font-bold bg-emerald-50 px-2 py-0.5 rounded border border-emerald-200 text-[11px]">
            Ready ✓
          </span>
        </div>

      </div>
    );
  }

  // ═══════════════════════════════════════════════════════════════════════════
  // VIEW 2: SCHOOL CLASSWORK (FOCUSED & DECOUPLED HOMEWORK DIARY)
  // ═══════════════════════════════════════════════════════════════════════════
  return (
    <div className="p-4 sm:p-6 max-w-4xl mx-auto space-y-4 animate-fadeIn font-sans select-none">
      
      {/* Header with Return to Self-Paced Studio */}
      <div className="bg-white p-4 rounded-xl border border-slate-200/90 shadow-xs flex items-center justify-between">
        <div>
          <div className="flex items-center gap-2">
            <h3 className="text-base font-bold text-slate-900 tracking-tight font-display">
              {isIndependent ? 'Institutional Classwork' : 'School Classwork & Teacher Assignments'}
            </h3>
            {!isIndependent && assignedTasks.length > 0 && (
              <span className="text-[10px] font-extrabold px-2 py-0.5 rounded-full bg-rose-500 text-white">
                {assignedTasks.length} Due
              </span>
            )}
          </div>
          <p className="text-xs text-slate-500">
            {isIndependent 
              ? 'Independent Account • Not linked to any school or institution.'
              : `Tasks assigned by your educators at ${schoolName}.`}
          </p>
        </div>

        <button
          type="button"
          onClick={() => onChangeActiveMode('self_paced')}
          className="text-xs font-bold text-[#13519C] hover:underline cursor-pointer flex items-center gap-1"
        >
          <span>&larr; Return to Self-Paced Studio</span>
        </button>
      </div>

      {/* Homework Tasks List */}
      {isIndependent ? (
        <div className="bg-purple-50/90 border border-purple-200 p-8 rounded-2xl shadow-xs space-y-3 text-center">
          <div className="w-12 h-12 rounded-2xl bg-purple-100 text-purple-700 flex items-center justify-center text-2xl mx-auto shadow-2xs">
            🏡
          </div>
          <h4 className="text-base font-bold text-purple-900 font-display">
            Independent Account — No Institutional Affiliation
          </h4>
          <p className="text-xs text-purple-800 max-w-lg mx-auto leading-relaxed">
            You are registered as an Independent Learner and are not linked to any school or institution. You have no teacher-assigned homework or class deadlines. All curriculum topics, drills, and exam simulations are available directly through your <strong>Self-Paced Learning Studio</strong>.
          </p>
          <div className="pt-2 flex flex-wrap items-center justify-center gap-3">
            <button
              type="button"
              onClick={() => onChangeActiveMode('self_paced')}
              className="px-4 py-2 bg-[#13519C] hover:bg-blue-800 text-white text-xs font-bold rounded-xl shadow-xs cursor-pointer transition"
            >
              Open Self-Paced Studio &rarr;
            </button>
            {onOpenJoinClassModal && (
              <button
                type="button"
                data-testid="btn-link-class-code"
                onClick={onOpenJoinClassModal}
                className="px-4 py-2 bg-white hover:bg-slate-50 text-slate-700 border border-slate-300 text-xs font-semibold rounded-xl shadow-xs cursor-pointer transition"
              >
                🏫 Join a School Class
              </button>
            )}
          </div>
        </div>
      ) : assignedTasks.length === 0 ? (
        <div className="bg-emerald-50/80 border border-emerald-200 p-8 rounded-2xl shadow-xs text-center space-y-2">
          <div className="w-10 h-10 rounded-full bg-emerald-100 text-emerald-700 mx-auto flex items-center justify-center text-lg font-bold">
            ✓
          </div>
          <h4 className="text-base font-bold text-emerald-900 font-display">
            All Caught Up!
          </h4>
          <p className="text-xs text-emerald-700 max-w-md mx-auto">
            No pending school assignments right now. Return to Self-Paced Studio to keep your streak alive.
          </p>
        </div>
      ) : (
        <div className="space-y-3">
          {assignedTasks.map((task) => {
            const theme = getSubjectTheme(task.subject);
            const isAccounting = (task.subject || '').includes('accounting');

            return (
              <div
                key={task.id}
                data-testid="card-task-upcoming"
                className="bg-white p-5 rounded-2xl border border-slate-200 shadow-xs hover:shadow-md transition-all space-y-3"
                style={{ 
                  borderLeftWidth: '5px', 
                  borderLeftColor: theme.base,
                  boxShadow: `0 4px 16px -4px ${theme.shadowColor}`
                }}
              >
                <div className="flex items-center justify-between text-xs">
                  <span 
                    className="px-2.5 py-0.5 rounded-full text-[11px] font-extrabold text-white flex items-center gap-1.5 shadow-2xs"
                    style={{ backgroundColor: theme.base }}
                  >
                    {isAccounting ? <BookOpen className="w-3 h-3" /> : <Calculator className="w-3 h-3" />}
                    <span>{(task.subjectName || task.subject).toUpperCase()}</span>
                    <span>•</span>
                    <span>{task.dueText || 'DUE TODAY'}</span>
                  </span>

                  <div className="flex items-center gap-2">
                    <span className="text-[10px] font-bold text-rose-700 bg-rose-50 px-2 py-0.5 rounded border border-rose-200">
                      Pending
                    </span>
                    <span className="bg-rose-500 text-white font-extrabold px-2.5 py-0.5 rounded-full text-[11px] flex items-center gap-1">
                      <Clock className="w-3 h-3" />
                      <span>{task.dueTime || '17:00'}</span>
                    </span>
                  </div>
                </div>

                <div>
                  <h4 className="text-base font-bold text-slate-900 font-display">
                    {task.title}
                  </h4>
                  <p className="text-xs text-slate-600 mt-1">
                    Assigned by <strong>{task.assignedBy || 'Faculty'}</strong> • {task.marks || 10} Marks • {task.notes || 'Targeted practice.'}
                  </p>
                </div>

                <div className="pt-3 border-t border-slate-100 flex items-center justify-between">
                  <span 
                    className="text-xs font-semibold px-2.5 py-1 rounded"
                    style={{ backgroundColor: theme.soft, color: theme.text }}
                  >
                    Estimated: {task.estimatedMins || 15} mins
                  </span>

                  <button
                    type="button"
                    data-testid="btn-open-task-subject"
                    onClick={() => onOpenSubject(task.subject, task.title)}
                    className="px-5 py-2 text-white text-xs font-bold rounded-xl shadow-xs transition hover:opacity-95 active:scale-98 cursor-pointer flex items-center gap-1.5"
                    style={{ 
                      background: theme.gradient,
                      boxShadow: theme.glowSm
                    }}
                  >
                    <span>Start Assignment</span>
                    <ArrowRight className="w-3.5 h-3.5" />
                  </button>
                </div>
              </div>
            );
          })}
        </div>
      )}

    </div>
  );
}

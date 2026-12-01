import React, { useState, useRef, useEffect, useMemo } from 'react';
import {
  ArrowRight,
  BookOpen,
  Briefcase,
  CheckCircle2,
  Clock,
  Compass,
  Download,
  GraduationCap,
  Link2,
  School,
  Settings,
  Users,
} from 'lucide-react';
import studentStore from '../../services/studentStore';
import { getSubjectTheme } from '../../theme/subjectPalette';
import UniversalWorkspace from '../workspace/UniversalWorkspace';
import Header from '../ui/Header';
import { ALL_FET_PHASE_SUBJECTS, ALL_SENIOR_PHASE_SUBJECTS } from '../curriculum/SubjectManagerModal';
import {
  SUBJECT_ICON_MAP,
  normalizeSubjectTabId,
  getCanonicalDefaultTopic,
  resolveLearnerAssignedTasks,
} from '../../utils/learnerHubConfig';

export default function MobileWebApkView({
  activeTab = 'desk',
  onSelectTab = () => {},
  studentName = 'Learner',
  grade = 10,
  schoolName = 'Westville High School',
  currentUser = null,
  hasGlobalHeader = true,
  enabledSubjects = null,
  onOpenManageSubjects = null,
  onOpenOfflinePacks = null,
  question = null,
  activeTopic = '',
  isLoadingQuestion = false,
  isMarking = false,
  onSelectTopic = () => {},
  onCheckAnswer = () => {},
  onNextQuestion = () => {},
  onStartMicroDrill = null,
  onStartMathBridgeDrill = null,
  onPopRegressionReturn = null,
  onDismissClimbUpNotice = null,
  prerequisiteBanner = null,
  regressionStack = [],
  climbUpNotice = null,
  result = null,
  onOpenProfilePhoto = () => {},
  onOpenLinkGuardian = () => {},
  onOpenJoinClassModal = () => {},
  onOpenPersonaSwitcher = null,
  onOpenArchetypeWorkbench = null,
  onLogout = () => {},
  isGlobalChromePeekOpen = false,
  onToggleGlobalChromePeek = null,
}) {
  const bottomNavRef = useRef(null);
  const activeBtnRef = useRef(null);
  const contentScrollRef = useRef(null);

  const [storeState, setStoreState] = useState(() => studentStore.getState());
  useEffect(() => {
    const unsub = studentStore.subscribe((newState) => {
      setStoreState({ ...newState });
    });
    return unsub;
  }, []);

  const currentTab = normalizeSubjectTabId(activeTab);
  const userPhoto =
    currentUser?.photoURL ||
    storeState?.photoURL ||
    (typeof window !== 'undefined' ? localStorage.getItem('fundile_user_photoURL') : null);

  const resolvedStudentName =
    currentUser?.name || currentUser?.displayName || studentName || storeState?.studentName || 'Learner';
  const rawFirst = resolvedStudentName ? resolvedStudentName.split(' ')[0] : 'Learner';
  const firstName = rawFirst && rawFirst.toLowerCase() !== 'nqobile' ? rawFirst : 'Learner';
  const isIndependent = Boolean(currentUser?.isIndependent ?? storeState?.isIndependent ?? storeState?.currentUser?.isIndependent);
  const formattedSchool = isIndependent
    ? 'Independent Homeschool'
    : (schoolName || 'Independent Learner');

  const assignedTasks = useMemo(
    () => resolveLearnerAssignedTasks(currentUser, storeState, isIndependent),
    [currentUser, storeState, isIndependent]
  );
  const hasUnviewedTasks = assignedTasks.some((t) => studentStore.isTaskUnviewed(t.id));

  const [activeMobileDeskSection, setActiveMobileDeskSection] = useState(() =>
    assignedTasks.length > 0 ? 'school_work' : 'self_study'
  );

  const isSeniorPhase = Number(grade) <= 9;
  const fullPhaseList = isSeniorPhase ? ALL_SENIOR_PHASE_SUBJECTS : ALL_FET_PHASE_SUBJECTS;
  const enabledKeys =
    enabledSubjects && enabledSubjects.length > 0
      ? enabledSubjects
      : (storeState?.enabledSubjects ||
        (isSeniorPhase
          ? ['mathematics', 'ems', 'natural_sciences']
          : ['accounting', 'mathematics', 'physical_sciences', 'life_sciences']));

  const enrolledPhaseSubjects = useMemo(() => {
    return fullPhaseList
      .filter((s) => !enabledKeys || enabledKeys.length === 0 || enabledKeys.includes(s.id))
      .map((s) => ({
        ...s,
        label: s.short || s.name,
        IconComponent: SUBJECT_ICON_MAP[s.id] || BookOpen,
      }));
  }, [fullPhaseList, enabledKeys]);

  const navItems = useMemo(() => {
    return [
      { id: 'desk', label: 'Desk', IconComponent: SUBJECT_ICON_MAP.desk },
      ...enrolledPhaseSubjects,
    ];
  }, [enrolledPhaseSubjects]);

  const currentSubData = studentStore.getSubject(currentTab) || {
    formativeMastery: 0,
    evaluativeScore: 0,
    status: 'diagnostic_required',
  };

  const getDynamicBadge = (subId) => {
    const theme = getSubjectTheme(subId);
    if (subId === 'desk') {
      const dues = assignedTasks.length;
      return {
        text: dues > 0 ? `${dues} Due` : `${enrolledPhaseSubjects.length}`,
        className: dues > 0 ? 'bg-rose-500 text-white' : 'bg-slate-200 text-slate-700',
        style: {},
      };
    }
    const sub = studentStore.getSubject(subId);
    if (!sub || sub.status === 'diagnostic_required') {
      return {
        text: 'Start',
        className: 'border font-bold',
        style: {
          backgroundColor: theme.soft,
          color: theme.text,
          borderColor: theme.border,
        },
      };
    }
    const val = sub.formativeMastery ?? 0;
    return {
      text: `${val}%`,
      className: 'text-white font-bold shadow-2xs',
      style: {
        backgroundColor: theme.base,
      },
    };
  };

  useEffect(() => {
    if (contentScrollRef.current) {
      contentScrollRef.current.scrollTop = 0;
    }
  }, [currentTab]);

  useEffect(() => {
    if (activeBtnRef.current) {
      activeBtnRef.current.scrollIntoView({
        behavior: 'smooth',
        inline: 'center',
        block: 'nearest',
      });
    }
  }, [currentTab]);

  const effectiveHeaderUser = currentUser || {
    uid: 'sandbox_learner',
    name: resolvedStudentName,
    role: 'student',
    grade,
    schoolName: formattedSchool,
    paymentStatus: 'approved',
  };

  const isInsideWorkspace = currentTab !== 'desk';

  return (
    <div className="h-full min-h-0 flex flex-col overflow-hidden bg-slate-50 text-slate-800 font-sans select-none relative">
      {/* Single-Source Global Header when rendered inside standalone phone chassis without outer App.jsx Header */}
      {!hasGlobalHeader && (!isInsideWorkspace || isGlobalChromePeekOpen) && (
        <Header
          currentUser={effectiveHeaderUser}
          onLogout={onLogout}
          onOpenPersonaSwitcher={onOpenPersonaSwitcher}
          onOpenArchetypeWorkbench={onOpenArchetypeWorkbench}
        />
      )}

      {/* Main Scrollable Content Stage */}
      <div
        ref={contentScrollRef}
        className={`flex-1 bg-slate-50 overflow-y-auto overscroll-contain scroll-smooth ${
          isInsideWorkspace ? 'pb-[max(1rem,env(safe-area-inset-bottom))]' : 'pb-24'
        }`}
      >
        {/* ==================== VIEW 1: TODAY'S DESK ==================== */}
        {currentTab === 'desk' && (
          <div id="mob-content-desk" className="p-3.5 sm:p-4 space-y-3.5">
            {/* Clean 2-Row Responsive Learner Profile Card (Zero Name Clipping on Narrow Screens) */}
            <div className="bg-white p-3.5 rounded-2xl border border-slate-200/90 shadow-2xs space-y-3">
              <div className="flex items-center justify-between gap-3">
                <div className="flex items-center gap-3 min-w-0 flex-1">
                  <button
                    type="button"
                    data-testid="btn-open-user-profile"
                    onClick={() => onOpenProfilePhoto && onOpenProfilePhoto()}
                    className="w-10 h-10 rounded-full bg-[#13519C] text-white font-bold text-sm flex items-center justify-center shrink-0 shadow-2xs ring-2 ring-slate-100 hover:ring-[#FF9100] transition cursor-pointer overflow-hidden"
                    title="Profile & Settings"
                  >
                    {userPhoto ? (
                      <img src={userPhoto} alt={resolvedStudentName} className="h-full w-full object-cover rounded-full" />
                    ) : (
                      <span>{firstName ? firstName.charAt(0).toUpperCase() : 'L'}</span>
                    )}
                  </button>
                  <div className="min-w-0 flex-1">
                    <h2
                      data-testid="mobile-desk-learner-name"
                      className="text-sm sm:text-base font-bold text-slate-900 leading-tight truncate"
                      style={{ fontFamily: 'Afacad, sans-serif' }}
                    >
                      {resolvedStudentName}
                    </h2>
                    <span className="text-xs text-slate-500 font-medium block leading-tight truncate mt-0.5">
                      Grade {grade} · {formattedSchool}
                    </span>
                  </div>
                </div>

                {onOpenPersonaSwitcher && (
                  <button
                    type="button"
                    onClick={() => onOpenPersonaSwitcher()}
                    className="p-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 border border-slate-200 flex items-center justify-center transition cursor-pointer shrink-0"
                    title="Switch Test Persona"
                  >
                    <Users className="w-4 h-4" />
                  </button>
                )}
              </div>

              <div className="grid grid-cols-2 gap-2 pt-2.5 border-t border-slate-100">
                <button
                  type="button"
                  data-testid="btn-open-join-class-modal"
                  onClick={() => onOpenJoinClassModal && onOpenJoinClassModal()}
                  className="py-2 px-3 rounded-xl bg-emerald-50 hover:bg-emerald-100 text-emerald-900 text-xs font-semibold border border-emerald-200 flex items-center justify-center gap-1.5 transition cursor-pointer min-h-[38px]"
                >
                  <School className="w-3.5 h-3.5 text-emerald-700 shrink-0" />
                  <span>Join Class</span>
                </button>
                <button
                  type="button"
                  data-testid="btn-open-link-guardian-modal"
                  onClick={() => onOpenLinkGuardian && onOpenLinkGuardian()}
                  className="py-2 px-3 rounded-xl bg-blue-50 hover:bg-blue-100 text-[#13519C] text-xs font-semibold border border-blue-200 flex items-center justify-center gap-1.5 transition cursor-pointer min-h-[38px]"
                >
                  <Link2 className="w-3.5 h-3.5 text-[#13519C] shrink-0" />
                  <span>Link Guardian</span>
                </button>
              </div>
            </div>

            {/* Unified Desk Mode Switcher (Self-Paced Learning vs School Classwork) */}
            <div className="flex items-center gap-1.5 p-1 bg-slate-200/80 rounded-2xl">
              <button
                type="button"
                data-testid="mob-mode-self-paced"
                onClick={() => setActiveMobileDeskSection('self_study')}
                className={`flex-1 py-2 px-3 rounded-xl text-xs font-bold transition-all cursor-pointer flex items-center justify-center gap-1.5 ${
                  activeMobileDeskSection === 'self_study'
                    ? 'bg-white text-slate-900 shadow-xs'
                    : 'text-slate-600 hover:text-slate-900'
                }`}
              >
                <Compass className="w-3.5 h-3.5 text-emerald-700 shrink-0" />
                <span>Self-Paced</span>
                <span className="px-1.5 py-0.5 rounded-full bg-emerald-100 text-emerald-800 text-[10px] font-bold font-mono tabular-nums">
                  {enrolledPhaseSubjects.length}
                </span>
              </button>

              <button
                type="button"
                data-testid="mob-mode-classwork"
                onClick={() => setActiveMobileDeskSection('school_work')}
                className={`flex-1 py-2 px-3 rounded-xl text-xs font-bold transition-all cursor-pointer flex items-center justify-center gap-1.5 ${
                  activeMobileDeskSection === 'school_work'
                    ? 'bg-white text-[#13519C] shadow-xs'
                    : 'text-slate-600 hover:text-slate-900'
                }`}
              >
                <Briefcase className="w-3.5 h-3.5 text-[#13519C] shrink-0" />
                <span>Classwork</span>
                {assignedTasks.length > 0 && (
                  <span
                    className={`px-1.5 py-0.5 rounded-full text-[10px] font-bold font-mono tabular-nums ${
                      hasUnviewedTasks ? 'bg-rose-500 text-white' : 'bg-blue-100 text-[#13519C]'
                    }`}
                  >
                    {assignedTasks.length}
                  </span>
                )}
              </button>
            </div>

            {/* Section 1: School Classwork */}
            {activeMobileDeskSection === 'school_work' && (
              <section id="mob-upcoming-tasks-section" className="space-y-3 relative">
                {isIndependent ? (
                  <div className="bg-white border border-slate-200 p-4 rounded-2xl shadow-2xs text-center space-y-1.5">
                    <GraduationCap className="w-6 h-6 text-[#13519C] mx-auto" />
                    <h4 className="text-xs font-bold text-slate-900">Independent Homeschool Path Active</h4>
                    <p className="text-xs text-slate-600 leading-snug">
                      No school classwork deadlines assigned. Switch to Self-Paced to practice any curriculum topic.
                    </p>
                  </div>
                ) : assignedTasks.length === 0 ? (
                  <div className="bg-white border border-slate-200 p-4 rounded-2xl shadow-2xs text-center space-y-1.5">
                    <CheckCircle2 className="w-6 h-6 text-emerald-600 mx-auto" />
                    <h4 className="text-xs font-bold text-slate-900">All Caught Up</h4>
                    <p className="text-xs text-slate-600 leading-snug">
                      No educator classwork is due right now. Use Self-Paced mode or join a teacher class code above.
                    </p>
                  </div>
                ) : (
                  assignedTasks.map((task) => {
                    const tTheme = getSubjectTheme(task.subject);
                    const isUnviewed = studentStore.isTaskUnviewed(task.id);
                    return (
                      <div
                        key={task.id}
                        data-testid="card-task-upcoming"
                        className={`p-3.5 rounded-2xl shadow-2xs space-y-2 bg-white border ${
                          isUnviewed ? 'border-rose-300 ring-1 ring-rose-200' : 'border-slate-200/90'
                        }`}
                        style={{ borderLeftWidth: '4px', borderLeftColor: tTheme.base }}
                      >
                        <div className="flex justify-between items-center text-[10px] font-bold">
                          <span
                            className="text-white px-2.5 py-0.5 rounded-full"
                            style={{ backgroundColor: tTheme.base }}
                          >
                            {(task.subjectName || task.subject).toUpperCase()} · {task.dueText}
                          </span>
                          <span className="text-slate-600 font-mono flex items-center gap-1">
                            <Clock className="w-3 h-3" />
                            <span>{task.dueTime}</span>
                          </span>
                        </div>
                        <h4 className="text-xs font-bold text-slate-900">{task.title}</h4>
                        <p className="text-[11px] text-slate-600 leading-snug">
                          {task.assignedBy} · {task.marks} Marks · {task.estimatedMins || 15} mins
                        </p>
                        <button
                          type="button"
                          data-testid="btn-open-task-subject"
                          onClick={() => {
                            studentStore.markTaskViewed(task.id);
                            onSelectTab(task.subject, false, task.topic);
                          }}
                          className="mt-1.5 w-full py-2.5 text-white text-xs font-bold rounded-xl transition cursor-pointer min-h-[42px] flex items-center justify-center gap-1.5"
                          style={{ backgroundColor: tTheme.base }}
                        >
                          <span>Open in {task.subjectName || 'Subject'}</span>
                          <ArrowRight className="w-3.5 h-3.5" />
                        </button>
                      </div>
                    );
                  })
                )}
              </section>
            )}

            {/* Section 2: Self-Paced Learning */}
            {activeMobileDeskSection === 'self_study' && (
              <section id="mob-self-paced-mastery-section" className="space-y-3 relative">
                <div className="flex items-center justify-between px-0.5">
                  <span className="text-xs font-bold uppercase tracking-wider text-slate-600">
                    Enrolled Subjects ({enrolledPhaseSubjects.length})
                  </span>
                  {onOpenManageSubjects && (
                    <button
                      type="button"
                      data-testid="btn-mobile-manage-subjects"
                      onClick={onOpenManageSubjects}
                      className="text-xs font-semibold text-[#13519C] hover:underline flex items-center gap-1 cursor-pointer"
                    >
                      <Settings className="w-3.5 h-3.5" />
                      <span>Manage Subjects</span>
                    </button>
                  )}
                </div>

                {storeState?.activeSession?.topic && (
                  <div className="bg-blue-50/80 p-3.5 rounded-2xl border border-blue-200/90 shadow-2xs space-y-2">
                    <div className="flex items-center justify-between text-[10px] font-bold uppercase tracking-wider text-[#13519C]">
                      <span>Continue Active Session</span>
                      <span className="font-mono text-slate-500">Grade {grade}</span>
                    </div>
                    <div className="text-xs">
                      <span className="font-bold text-slate-900 block text-sm">
                        {enrolledPhaseSubjects.find((s) => s.id === storeState.activeSession.subjectId)?.name || 'Subject'}
                      </span>
                      <p className="text-xs text-slate-600 truncate mt-0.5">{storeState.activeSession.topic}</p>
                    </div>
                    <button
                      type="button"
                      data-testid="btn-open-subject-session"
                      onClick={() => onSelectTab(storeState.activeSession.subjectId)}
                      className="w-full py-2.5 bg-[#13519C] hover:bg-[#0f4280] text-white text-xs font-bold rounded-xl transition flex items-center justify-center gap-1.5 cursor-pointer"
                    >
                      <span>Resume Session</span>
                      <ArrowRight className="w-3.5 h-3.5" />
                    </button>
                  </div>
                )}

                <div className="space-y-2.5">
                  {enrolledPhaseSubjects.map((sub, idx) => {
                    const theme = getSubjectTheme(sub.id);
                    const SubIcon = sub.IconComponent || BookOpen;
                    const subData = studentStore.getSubject(sub.id) || {
                      formativeMastery: 0,
                      status: 'diagnostic_required',
                    };
                    const isDiagnostic = subData.status === 'diagnostic_required';
                    const mastery = subData.formativeMastery || 0;
                    const defaultTopic = getCanonicalDefaultTopic(sub.id, grade);

                    return (
                      <div
                        key={sub.id}
                        data-testid={`card-subject-${sub.id}`}
                        className="bg-white p-3.5 rounded-2xl border border-slate-200/90 shadow-2xs"
                        style={{ borderLeftWidth: '4px', borderLeftColor: theme.base }}
                      >
                        <div className="flex items-center justify-between gap-2 mb-2">
                          <div className="flex items-center gap-2.5 min-w-0">
                            <div
                              className="w-9 h-9 rounded-xl flex items-center justify-center shrink-0 border"
                              style={{ backgroundColor: theme.soft, borderColor: theme.border, color: theme.text }}
                            >
                              <SubIcon className="w-4 h-4" />
                            </div>
                            <div className="min-w-0">
                              <h3 className="text-sm font-bold text-slate-900 leading-tight truncate">{sub.name}</h3>
                              <span className="text-[11px] font-medium text-slate-500 block mt-0.5 truncate">
                                {defaultTopic}
                              </span>
                            </div>
                          </div>
                          <span
                            className="px-2.5 py-0.5 rounded-full font-bold text-[10px] font-mono tabular-nums shrink-0"
                            style={{
                              backgroundColor: isDiagnostic ? theme.soft : theme.base,
                              color: isDiagnostic ? theme.text : '#ffffff',
                            }}
                          >
                            {isDiagnostic ? 'Calibrate' : `${mastery}%`}
                          </span>
                        </div>
                        <button
                          type="button"
                          data-testid={
                            !storeState?.activeSession?.topic && idx === 0
                              ? 'btn-open-subject-session'
                              : `btn-launch-${sub.id}`
                          }
                          onClick={() => onSelectTab(sub.id)}
                          className="mt-1.5 w-full py-2.5 text-white text-xs font-bold rounded-xl transition cursor-pointer min-h-[42px] flex items-center justify-center gap-1.5 hover:opacity-95"
                          style={{ backgroundColor: theme.base }}
                        >
                          <span>{isDiagnostic ? `Start ${sub.short || sub.name}` : `Continue ${sub.short || sub.name}`}</span>
                          <ArrowRight className="w-3.5 h-3.5" />
                        </button>
                      </div>
                    );
                  })}
                </div>

                {onOpenOfflinePacks && (
                  <button
                    type="button"
                    data-testid="btn-mobile-offline-packs"
                    onClick={onOpenOfflinePacks}
                    className="w-full p-3 rounded-2xl bg-white border border-slate-200 hover:border-[#13519C]/40 flex items-center justify-between text-left transition cursor-pointer shadow-2xs"
                  >
                    <div className="flex items-center gap-2.5">
                      <div className="w-8 h-8 rounded-xl bg-blue-50 text-[#13519C] flex items-center justify-center shrink-0">
                        <Download className="w-4 h-4" />
                      </div>
                      <div>
                        <span className="text-xs font-bold text-slate-900 block">Offline Study Packs</span>
                        <span className="text-[11px] text-slate-500">Download topics for zero-data offline practice</span>
                      </div>
                    </div>
                    <ArrowRight className="w-4 h-4 text-slate-400 shrink-0" />
                  </button>
                )}
              </section>
            )}
          </div>
        )}

        {/* ==================== VIEW 2: UNIFIED QUESTION WORKSPACE (Single Sticky Bar) ==================== */}
        {isInsideWorkspace && (
          <div className="p-2.5 sm:p-4 space-y-3">
            <UniversalWorkspace
              grade={grade}
              subject={currentTab}
              topic={activeTopic}
              question={question}
              isGenerating={isLoadingQuestion}
              isChecking={isMarking}
              onBack={() => onSelectTab('desk')}
              onCheck={onCheckAnswer}
              onNext={onNextQuestion}
              onSelectTopic={onSelectTopic}
              onStartMicroDrill={onStartMicroDrill}
              onStartMathBridgeDrill={onStartMathBridgeDrill}
              onPopRegressionReturn={onPopRegressionReturn}
              onDismissClimbUpNotice={onDismissClimbUpNotice}
              prerequisiteBanner={prerequisiteBanner}
              regressionStack={regressionStack}
              climbUpNotice={climbUpNotice}
              result={result}
              isEmbedded={true}
              formativeMastery={currentSubData?.formativeMastery || 0}
              evaluativeScore={currentSubData?.evaluativeScore || 0}
              studentFirstName={firstName}
              currentUser={effectiveHeaderUser}
              onLogout={onLogout}
              onOpenProfileModal={onOpenProfilePhoto}
              onOpenPersonaSwitcher={onOpenPersonaSwitcher}
              onOpenArchetypeWorkbench={onOpenArchetypeWorkbench}
              isGlobalChromePeekOpen={isGlobalChromePeekOpen}
              onToggleGlobalChromePeek={onToggleGlobalChromePeek}
            />
          </div>
        )}
      </div>

      {/* Bottom Subject Rail (Shown on Desk so Active Question Workspace Gets Full Mobile Height) */}
      {!isInsideWorkspace && (
        <nav
          id="mob-bottom-nav"
          ref={bottomNavRef}
          className="fixed bottom-0 left-0 right-0 z-40 bg-white/95 backdrop-blur-md border-t border-slate-200 px-3 pt-2 pb-[calc(0.5rem+env(safe-area-inset-bottom))] shadow-lg flex items-center gap-2 overflow-x-auto scrollbar-none [&::-webkit-scrollbar]:hidden"
        >
          {navItems.map((sub) => {
            const isActive = currentTab === sub.id;
            const theme = getSubjectTheme(sub.id);
            const SubIcon = sub.IconComponent || BookOpen;
            const b = getDynamicBadge(sub.id);

            return (
              <button
                key={sub.id}
                id={`mob-tab-${sub.id}`}
                data-testid={`tab-${sub.id}`}
                ref={isActive ? activeBtnRef : null}
                type="button"
                onClick={() => {
                  if (isActive && sub.id === 'desk') {
                    contentScrollRef.current?.scrollTo({ top: 0, behavior: 'smooth' });
                  } else {
                    onSelectTab(sub.id);
                  }
                }}
                className={`flex items-center gap-1.5 px-3 py-2 rounded-xl text-xs transition shrink-0 whitespace-nowrap min-h-[42px] cursor-pointer font-bold ${
                  isActive
                    ? 'border-2 shadow-2xs'
                    : 'bg-slate-50 text-slate-600 border border-slate-200 hover:text-slate-900 font-medium'
                }`}
                style={{
                  backgroundColor: isActive ? theme.soft : undefined,
                  borderColor: isActive ? theme.base : undefined,
                  color: isActive ? theme.text : undefined,
                }}
              >
                <SubIcon className="w-3.5 h-3.5 shrink-0" />
                <span className="leading-none">{sub.label}</span>
                <span className={`px-1.5 py-0.5 rounded-full text-[9px] font-mono tabular-nums ${b.className}`} style={b.style}>
                  {b.text}
                </span>
              </button>
            );
          })}
        </nav>
      )}
    </div>
  );
}

import React, { useState, useEffect } from 'react';
import {
    ChevronLeft,
    CheckCircle2,
    ArrowLeftRight,
    ArrowRight,
    Loader2,
    GraduationCap,
    GitBranch,
    X,
    Lightbulb,
    Clock,
    ShieldCheck,
    AlertTriangle,
    Sparkles,
    Settings,
    Lock,
    CheckSquare,
    ChevronDown,
    ChevronUp,
    Activity,
    RotateCcw,
    Play,
    Flag,
    PanelTopOpen,
    PanelTopClose,
    Compass,
    FileSpreadsheet,
    LogOut,
    User
} from 'lucide-react';
import MathText from './shared/mathx/MathText';
import DiagramRenderer from './shared/mathx/DiagramRenderer';
import {
    renderFormattedPrompt,
    formatHumanSubskill
} from './shared/PromptMarkdownRenderer';
import WorkspaceVerdictAndMemo from './shared/WorkspaceVerdictAndMemo';
import ReportQuestionIssueModal from './shared/ReportQuestionIssueModal';
import { getBankedDiagramComponent } from './modalities/diagram_bank';
import MathModalityRenderer from './modalities/MathModalityRenderer';
import LedgerModalityRenderer from './modalities/LedgerModalityRenderer';
import RubricModalityRenderer from './modalities/RubricModalityRenderer';
import DiagramModalityRenderer from './modalities/DiagramModalityRenderer';
import ArithmeticGridModalityRenderer from './modalities/ArithmeticGridModalityRenderer';
import CircuitModalityRenderer from './modalities/CircuitModalityRenderer';
import PunnettSquareModalityRenderer from './modalities/PunnettSquareModalityRenderer';
import BioDiagramModalityRenderer from './modalities/BioDiagramModalityRenderer';
import FbdModalityRenderer from './modalities/FbdModalityRenderer';
import OpticsRayModalityRenderer from './modalities/OpticsRayModalityRenderer';
import MasteryDial from '../student/MasteryDial';
import TopicScopeModal from '../curriculum/TopicScopeModal';
import RegressionClimbBanner from './RegressionClimbBanner';
import studentStore from '../../services/studentStore';

import CognitiveSidecarDrawer from './visual_aids/CognitiveSidecarDrawer';
import { getAvailableVisualAids } from './visual_aids/visualAidRegistry';
import AccountMenuPopover from '../ui/AccountMenuPopover';
import { isStandaloneApp } from '../../hooks/useCoreState';
const SuperAdminProgressResetModal = React.lazy(() => import('../admin/SuperAdminProgressResetModal'));
const SimuLearnPlayer = React.lazy(() => import('../simulearn/SimuLearnPlayer'));
const PostExamTriageModal = React.lazy(() => import('../exam/PostExamTriageModal'));

/**
 * UniversalWorkspace — Single unified cognitive question workspace for all Grades 7–12.
 *
 * Mode-Adaptive Canvas:
 * - Diagnostic / Scaffold / Practice: Paper-Light Digital Studio (crisp white card on slate-50).
 * - Timed Exam Mode (Assessment): Formal Exam-Paper Register (monochrome high-contrast header,
 *   countdown timer, zero hints/distractions).
 *
 * Modular Architecture (< 2,000 lines per Rule 4):
 * - Prompt & Markdown Table Renderer: ./shared/PromptMarkdownRenderer.jsx
 * - 3-State Verdict, Side-by-Side Comparison & Memo Card: ./shared/WorkspaceVerdictAndMemo.jsx
 */
export default function UniversalWorkspace({
    grade,
    subject,
    topic,
    question,
    isGenerating = false,
    isChecking = false,
    onBack,
    onCheck,
    onCompare,
    onNext,
    onStartMicroDrill,
    onStartMathBridgeDrill,
    onPopRegressionReturn,
    onDismissClimbUpNotice,
    onSelectTopic,
    prerequisiteBanner,
    regressionStack = [],
    climbUpNotice = null,
    generationError,
    result,
    isEmbedded = false,
    formativeMastery = 0,
    evaluativeScore = 0,
    initialProgressionMode,
    onProgressionModeChange,
    forceShowMemo = false,
    studentFirstName = '',
    currentUser = null,
    onLogout = null,
    onOpenProfileModal = null,
    onOpenPersonaSwitcher = null,
    onOpenArchetypeWorkbench = null,
    isGlobalChromePeekOpen = false,
    onToggleGlobalChromePeek = null,
}) {
    const [showWorkspaceAccountMenu, setShowWorkspaceAccountMenu] = useState(false);
    const [showWorkspaceLogoutModal, setShowWorkspaceLogoutModal] = useState(false);
    const subjectTitle = typeof subject === 'string' ? subject : subject?.name || 'Subject';
    const normalizedSubId = String(subjectTitle).toLowerCase().replace(/\s+/g, '_');

    // Subscribe to studentStore to reflect active live mastery
    const [storeState, setStoreState] = useState(() => studentStore.getState());
    useEffect(() => {
        const unsub = studentStore.subscribe((newState) => {
            setStoreState({ ...newState });
        });
        return unsub;
    }, []);

    const subData = storeState?.subjects?.[normalizedSubId] || studentStore.getSubject(normalizedSubId);
    const currentFormative = subData.formativeMastery ?? formativeMastery;
    const currentEvaluative = subData.evaluativeScore ?? evaluativeScore;
    
    // Diagnostic requirement check: status is 'diagnostic_required' AND 0 attempts (unless explicit non-diagnostic initialProgressionMode is passed)
    const isDiagnosticRequired =
        (!initialProgressionMode || initialProgressionMode === 'diagnostic') &&
        subData.status === 'diagnostic_required' &&
        (subData.questionsAttempted || 0) === 0;

    // Initial progression mode resolution:
    // If diagnostic is required, active mode MUST be 'diagnostic', NOT 'practice'
    const getComputedProgressionMode = () => {
        if (initialProgressionMode) return initialProgressionMode;
        if (isDiagnosticRequired) return 'diagnostic';
        if (currentFormative >= 80) return 'assessment';
        if (currentFormative >= 60) return 'practice';
        return 'scaffold';
    };

    const [progressionMode, setProgressionMode] = useState(getComputedProgressionMode);
    useEffect(() => {
        if (initialProgressionMode) {
            setProgressionMode(initialProgressionMode);
        }
    }, [initialProgressionMode]);
    const [gateNotice, setGateNotice] = useState(null);
    const [showAdminResetModal, setShowAdminResetModal] = useState(false);
    const [showTopicModal, setShowTopicModal] = useState(false);
    const [isChecked, setIsChecked] = useState(false);
    const [isComparing, setIsComparing] = useState(false);
    const [showHints, setShowHints] = useState(false);
    const [showGuidelines, setShowGuidelines] = useState(false);
    const [diagnosticIndex, setDiagnosticIndex] = useState(1); // 1, 2, or 3 of 3-question diagnostic cluster
    const [diagnosticScores, setDiagnosticScores] = useState([]);
    const [diagnosticDebrief, setDiagnosticDebrief] = useState(null);
    const [examUnlockedDismissed, setExamUnlockedDismissed] = useState(false);
    const [activeHintTier, setActiveHintTier] = useState(1);
    const [examTimer, setExamTimer] = useState(600); // 10 minutes in seconds
    const [showMasteryDial, setShowMasteryDial] = useState(false);
    const [showSimuLearn, setShowSimuLearn] = useState(false);
    const [showTriageModal, setShowTriageModal] = useState(false);
    const [remedialRepaired, setRemedialRepaired] = useState(false);
    const [showFullMemo, setShowFullMemo] = useState(forceShowMemo);
    useEffect(() => {
        setShowFullMemo(Boolean(forceShowMemo));
    }, [forceShowMemo]);
    const [isSidecarOpen, setIsSidecarOpen] = useState(false);
    const [activeSidecarAidId, setActiveSidecarAidId] = useState(null);
    const [sidecarCompanionTab, setSidecarCompanionTab] = useState('atlas');
    const [tiersViewed, setTiersViewed] = useState([]);
    const [simulearnOpenedPreSubmit, setSimulearnOpenedPreSubmit] = useState(false);
    const [pendingSimuLearnRetry, setPendingSimuLearnRetry] = useState(null);
    const [attemptNo, setAttemptNo] = useState(1);
    const [practiceRetryMode, setPracticeRetryMode] = useState(false);
    const [unassistedPracticeWins, setUnassistedPracticeWins] = useState(0);
    const [lastSubmittedAnswer, setLastSubmittedAnswer] = useState(null);
    const [sessionQuestionCount, setSessionQuestionCount] = useState(1);
    const [showIssueModal, setShowIssueModal] = useState(false);

    const resolvedFirstName = (() => {
        if (studentFirstName && studentFirstName.trim()) return studentFirstName.trim();
        const raw = String(storeState?.studentName || '').trim().split(/\s+/)[0] || '';
        return raw && raw.toLowerCase() !== 'nqobile' ? raw : '';
    })();

    // Resolve canonical SimuLearn script based on subject and topic
    const getSimuLearnKey = () => {
        const s = String(normalizedSubId).toLowerCase();
        const t = String(topic || '').toLowerCase();
        const img = String(question?.diagram_spec?.image_type || question?.diagram?.master || question?.diagram_meta?.master || '').toLowerCase();
        if (img === 'alveolus_gas_exchange' || t.includes('gaseous exchange') || t.includes('alveol')) return 'alveolus_gas_exchange';
        if (img === 'particle_model' || img === 'particle_model_matter' || t.includes('particle model') || t.includes('states of matter')) return 'particle_model_matter';
        if (img === 'geyser_heating_element' || t.includes('geyser') || t.includes('heat transfer')) return 'geyser_heating_element';
        if (img === 'optical_telescopes' || t.includes('telescope') || t.includes('visible light')) return 'optical_telescopes';
        if (img === 'human_heart' || img === 'heart' || t.includes('heart') || t.includes('cardiac') || t.includes('transport system') || t.includes('circulat')) return 'cardiac_cycle';
        if (s.includes('acc') || s.includes('ems') || t.includes('crj') || t.includes('vat')) return 'accounting_crj_vat';
        if (s.includes('phys') || s.includes('chem') || t.includes('kinematic')) return 'physics_kinematics_dx';
        if (s.includes('life')) return 'lifesci_genetics_punnett';
        if (s.includes('tech')) return 'techmaths_mensuration_circle';
        return 'math_quadratic_trinomial';
    };

    // Desktop ergonomics: during active problem solving, keep question surface clean & full-width.
    const isAnswered = isChecked || Boolean(result);

    // Synchronize mode whenever subject or mastery status changes
    const prevStatusRef = React.useRef(subData.status);
    useEffect(() => {
        if (initialProgressionMode) {
            setProgressionMode(initialProgressionMode);
            return;
        }
        if (isDiagnosticRequired) {
            setProgressionMode('diagnostic');
            setShowHints(false);
            setDiagnosticIndex(1);
            setDiagnosticScores([]);
            setDiagnosticDebrief(null);
            prevStatusRef.current = 'diagnostic_required';
            return;
        }
        if (subData.prerequisiteGapDetected && progressionMode !== 'scaffold') {
            setProgressionMode('scaffold');
        } else if (prevStatusRef.current !== subData.status) {
            if (subData.status === 'exam_ready') {
                if (progressionMode === 'practice') {
                    // Learner unlocked Exam Mode while practicing: do not auto-force timed exam
                    setExamUnlockedDismissed(false);
                } else if (progressionMode !== 'assessment') {
                    setProgressionMode('assessment');
                }
            } else if (subData.status === 'practice') {
                setProgressionMode('practice');
            } else if (subData.status === 'scaffold') {
                setProgressionMode('scaffold');
            }
        }
        prevStatusRef.current = subData.status;
    }, [normalizedSubId, isDiagnosticRequired, subData.status, subData.prerequisiteGapDetected, progressionMode]);

    useEffect(() => {
        setIsChecked(false);
        setIsComparing(false);
        setShowHints(false);
        setShowGuidelines(false);
        setShowMasteryDial(false);
        setShowFullMemo(Boolean(forceShowMemo));
        setRemedialRepaired(false);
        setDiagnosticDebrief(null);
        setActiveHintTier(1);
        setTiersViewed([]);
        setSimulearnOpenedPreSubmit(false);
        setAttemptNo(1);
        setPracticeRetryMode(false);
        setLastSubmittedAnswer(null);
        if (typeof window !== 'undefined') {
            window.__FUNDILE_ACTIVE_QUESTION__ = question || null;
        }
    }, [question, forceShowMemo]);

    // Exam countdown timer
    useEffect(() => {
        if (progressionMode !== 'assessment') return;
        const interval = setInterval(() => {
            setExamTimer((prev) => (prev > 0 ? prev - 1 : 0));
        }, 1000);
        return () => clearInterval(interval);
    }, [progressionMode]);

    const formatTimer = (seconds) => {
        const m = Math.floor(seconds / 60);
        const s = seconds % 60;
        return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
    };

    const handleCheckWrapper = async (userAnswer) => {
        setLastSubmittedAnswer(userAnswer);
        const hintTierMax = tiersViewed.length > 0 ? Math.max(...tiersViewed) : 0;
        const hintTelemetry = {
            hint_tier_max: hintTierMax,
            tiers_viewed: tiersViewed,
            cell_hints_viewed: 0,
            simulearn_opened_pre_submit: simulearnOpenedPreSubmit,
            attempt_no: attemptNo,
            is_unassisted_success: hintTierMax === 0 && !simulearnOpenedPreSubmit && attemptNo === 1,
        };
        if (typeof window !== 'undefined') {
            window.__FUNDILE_LAST_HINT_TELEMETRY__ = hintTelemetry;
        }
        const payloadWithTelemetry =
            userAnswer && typeof userAnswer === 'object' && !Array.isArray(userAnswer)
                ? { ...userAnswer, hint_telemetry: hintTelemetry }
                : userAnswer;
        let evalResult = null;
        if (onCheck) {
            evalResult = await onCheck(payloadWithTelemetry, hintTelemetry);

            // Practice Mode 1-Retry with Hint State Machine (MV-10)
            if (progressionMode === 'practice' && attemptNo === 1 && !practiceRetryMode) {
                const rawScore = typeof evalResult?.score === 'number'
                    ? evalResult.score
                    : (typeof result?.score === 'number' ? result.score : null);
                const rawTotal = evalResult?.max_score ?? evalResult?.total ?? result?.max_score ?? result?.total ?? question?.marks ?? 10;
                const isFail = evalResult?.is_correct === false || (rawScore !== null && rawTotal > 0 && (rawScore / rawTotal) < 0.6);

                if (isFail) {
                    setPracticeRetryMode(true);
                    setAttemptNo(2);
                    setIsChecked(false);
                    setShowHints(true);
                    setActiveHintTier(1);
                    setTiersViewed([1, 2]); // Tiers 1 and 2 unlocked for guided retry
                    return evalResult;
                }
            }

            setIsChecked(true);
            setPracticeRetryMode(false);
            if (progressionMode === 'practice' && hintTelemetry.is_unassisted_success) {
                setUnassistedPracticeWins((prev) => prev + 1);
            }
            // Auto-expand worked memo & Key Takeaway immediately when learner misses marks (< 100%)
            const finalEarned = Number(
                typeof evalResult?.earned_marks === 'number'
                    ? evalResult.earned_marks
                    : (typeof evalResult?.score === 'number' ? evalResult.score : (evalResult?.is_correct ? (evalResult?.total ?? question?.marks ?? 1) : 0))
            );
            const finalMax = Number(evalResult?.max_marks ?? evalResult?.max_score ?? evalResult?.total ?? question?.marks ?? 1);
            const achievedFullMarks = (finalMax > 0 && finalEarned >= finalMax) || (evalResult?.is_correct === true && finalEarned >= finalMax);
            if (!achievedFullMarks && !forceShowMemo) {
                setShowFullMemo(true);
            }
        }
        // If in diagnostic mode, calibrate baseline across 3-question cluster
        if (isDiagnosticRequired) {
            const rawScore = typeof evalResult?.score === 'number' 
                ? evalResult.score 
                : (typeof result?.score === 'number' ? result.score : null);
            const rawTotal = evalResult?.max_score ?? evalResult?.total ?? result?.max_score ?? result?.total ?? question?.marks ?? 10;
            const currentItemPct = (rawScore !== null && rawScore >= 0 && rawTotal > 0) 
                ? Math.round((rawScore / rawTotal) * 100) 
                : (evalResult?.is_correct ? 100 : 0);
            
            if (diagnosticIndex >= 3) {
                // Completed the full 3-question diagnostic probe! Aggregate all 3 items.
                const allScores = [...diagnosticScores, currentItemPct];
                const aggregatedScorePct = Math.round(allScores.reduce((acc, val) => acc + val, 0) / allScores.length);
                const updated = studentStore.completeDiagnostic(normalizedSubId, aggregatedScorePct);
                setGateNotice(null);
                const targetMode =
                    updated?.status === 'exam_ready' ? 'assessment' :
                    updated?.status === 'practice' ? 'practice' : 'scaffold';
                const targetTitle =
                    targetMode === 'assessment' ? '3. Exam Mode (Fast-Track)' :
                    targetMode === 'practice' ? '2. Practice Mode' : '1. Guided Scaffold';
                const rationale =
                    targetMode === 'assessment'
                        ? 'Outstanding baseline! You demonstrated total mastery across foundational definitions, procedural rules, and synthesis problem solving. You have fast-tracked straight to the timed examination.'
                        : targetMode === 'practice'
                        ? 'Strong baseline! You demonstrated solid foundational comprehension. You have unlocked unassisted Practice Mode to sharpen your speed and procedural consistency.'
                        : 'Diagnostic calibrated. You will start with 1. Guided Scaffold, utilizing 3-tier hints and step-by-step SimuLearn worked solutions to build solid procedural mastery.';
                setDiagnosticDebrief({
                    scorePct: aggregatedScorePct,
                    itemScores: allScores,
                    targetMode,
                    targetTitle,
                    rationale
                });
            } else {
                setDiagnosticScores((prev) => [...prev, currentItemPct]);
            }
        }
    };

    const handleProceedFromDiagnostic = (targetMode) => {
        setDiagnosticDebrief(null);
        setProgressionMode(targetMode);
        if (onProgressionModeChange) onProgressionModeChange(targetMode);
        if (onNext) {
            onNext({ stage: targetMode, diagnosticStep: 1 });
        }
    };

    const handleCompareToggle = () => {
        if (onCompare) {
            onCompare();
        }
        setIsComparing((prev) => !prev);
    };

    const handleModeSwitch = (modeId) => {
        if (isGenerating) return;
        // If diagnostic is required, gated stages 1, 2, 3 show gentle guidance
        if (isDiagnosticRequired && modeId !== 'diagnostic') {
            setGateNotice("Complete your diagnostic baseline first to calibrate your learning path.");
            setTimeout(() => setGateNotice(null), 4500);
            return;
        }

        // If exam mode is selected before reaching 80% BKT mastery
        if (modeId === 'assessment' && currentFormative < 80) {
            setGateNotice("Reach 80% Topic Mastery in Practice to unlock Timed Exam Mode.");
            setTimeout(() => setGateNotice(null), 4500);
            return;
        }

        setGateNotice(null);
        setProgressionMode(modeId);
        if (onProgressionModeChange) onProgressionModeChange(modeId);
        setShowHints(false);
    };

    const handleCalibrateBaseline = (startingScore = 55) => {
        const updated = studentStore.completeDiagnostic(normalizedSubId, startingScore);
        setGateNotice(null);
        setDiagnosticDebrief(null);
        const nextMode =
            updated?.status === 'exam_ready' ? 'assessment' :
            updated?.status === 'practice' ? 'practice' : 'scaffold';
        setProgressionMode(nextMode);
    };

    // Extract deterministic 3-tier hints (Strict Rule 3 & Hint Spec §5: never fall back to explanation/worked_solution)
    const rawHints = question?.hints;
    const defaultHints = {
        tier_1: 'Carefully inspect the parameters given in the question and identify what is being asked.',
        tier_2: 'Identify the governing formula, theorem, or curriculum classification rule that applies.',
        tier_3: 'Set up the first step using the given values and eliminate options that contradict the governing principle.'
    };

    const sanitizeHint = (hintText, tierNum, fallbackText) => {
        if (!hintText || typeof hintText !== 'string' || hintText.trim().length < 12) {
            return fallbackText;
        }
        const clean = hintText.trim();
        const expl = String(question?.explanation || '').trim();
        const worked = String(question?.worked_solution || '').trim();
        const ans = String(question?.correct_answer || question?.answer || '').trim();

        // Contamination check 1: identical to explanation or worked solution
        if ((expl && clean === expl) || (worked && clean === worked)) {
            return fallbackText;
        }
        // Contamination check 2: for tier 1 and tier 2, direct answer leaks
        if (ans && ans.length >= 3 && tierNum < 3 && clean.toLowerCase().includes(ans.toLowerCase())) {
            return fallbackText;
        }
        // Contamination check 3: "Select <answer>" spoiler
        if (/^(?:select|choose|pick|the correct (?:answer|option) is)\b/i.test(clean)) {
            return fallbackText;
        }
        return clean;
    };

    const hints = {
        tier_1: sanitizeHint(
            (typeof rawHints === 'object' && (rawHints?.tier_1 || rawHints?.tier1)) || rawHints?.[0],
            1,
            defaultHints.tier_1
        ),
        tier_2: sanitizeHint(
            (typeof rawHints === 'object' && (rawHints?.tier_2 || rawHints?.tier2)) || rawHints?.[1],
            2,
            defaultHints.tier_2
        ),
        tier_3: sanitizeHint(
            (typeof rawHints === 'object' && (rawHints?.tier_3 || rawHints?.tier3)) || rawHints?.[2],
            3,
            defaultHints.tier_3
        )
    };

    // Determine cognitive modality from question payload or subject domain
    const modality = (() => {
        const topLower = String(topic || '').toLowerCase();

        // 1. SOTA Visual Modalities (AI Blackboard showcase)
        if (
            question?.modality === 'geometric_nets' ||
            Boolean(question?.diagram_spec?.kind?.includes('net'))
        ) return 'geometric_nets';
        if (question?.modality === 'electrodynamics') return 'electrodynamics';
        if (question?.modality === 'organic_chemistry') return 'organic_chemistry';

        // 2. Science Visual Modalities
        if (
            question?.modality === 'circuit' ||
            Boolean(question?.circuit_spec)
        ) return 'circuit';

        if (
            question?.modality === 'punnett_square' ||
            question?.modality === 'punnett' ||
            Boolean(question?.punnett_spec)
        ) return 'punnett_square';

        if (
            question?.modality === 'bio_diagram' ||
            question?.modality === 'biological_labeling' ||
            Boolean(question?.diagram_spec?.image_type) ||
            Boolean(question?.diagram?.master) ||
            Boolean(question?.diagram_meta?.master)
        ) return 'bio_diagram';

        if (
            question?.modality === 'free_body_diagram' ||
            Boolean(question?.fbd_spec)
        ) return 'free_body_diagram';

        if (
            question?.modality === 'optics_ray' ||
            Boolean(question?.optics_spec)
        ) return 'optics_ray';

        // 3. Fundamental & Standard Modalities
        if (
            question?.modality === 'arithmetic_grid' || 
            Boolean(question?.arithmetic_grid) || 
            topLower.includes('long division')
        ) return 'arithmetic_grid';

        if (question?.modality === 'ledger' || question?.journal || question?.table_schema || Boolean(question?.headers && question?.rows)) return 'ledger';
        const isExplicitInteractiveDiagram = question?.question_type === 'diagram_select' || Boolean(question?.correct_edge) || question?.modality === 'diagram';
        const isContextDiagram = question?.diagram_role === 'context' || question?.diagram_spec?.role === 'context' || question?.diagram_spec?.diagram_role === 'context' || ['supply_demand', 'circular_flow', 'production_chain'].includes(question?.diagram_spec?.kind);
        if (isExplicitInteractiveDiagram && !isContextDiagram) return 'diagram';
        if (question?.options || question?.options_latex || question?.question_type === 'mcq') return 'math';

        // 3. Respect explicit backend modality when normalized ('math', 'semantic', 'rubric')
        if (question?.modality === 'math') return 'math';
        if (question?.modality === 'semantic' || question?.modality === 'rubric') return 'semantic';

        // 4. Fallback heuristic when modality is not explicitly set on question
        if (
            ['rubric', 'essay', 'short_answer', 'conceptual'].includes(question?.question_type) ||
            Boolean(question?.content_rubric || question?.marking_points)
        ) {
            return 'semantic';
        }

        if (question?.modality) return question.modality;
        return 'math';
    })();

    // Calculate available cognitive visual aids for this topic and modality
    const availableAids = React.useMemo(() => {
        return getAvailableVisualAids(normalizedSubId, topic, modality, question);
    }, [normalizedSubId, topic, modality, question]);
    const primaryAid = availableAids[0];

    // Never auto-open the visual aid drawer on question load (Maths #28, #29, #31).
    // Visual aids are strictly user-invoked and gated by progression stage.
    useEffect(() => {
        setIsSidecarOpen(false);
        if (modality === 'geometric_nets') setActiveSidecarAidId('aid_geometric_nets_3d');
        else if (modality === 'electrodynamics') setActiveSidecarAidId('aid_electrodynamics_motor');
        else if (modality === 'organic_chemistry') setActiveSidecarAidId('aid_organic_chemistry_3d');
        else if (availableAids.length > 0 && (!activeSidecarAidId || !availableAids.some(a => a.id === activeSidecarAidId))) {
            setActiveSidecarAidId(availableAids[0].id);
        }
    }, [modality, topic, question?.id, availableAids]);

    const effectivePrerequisiteBanner = prerequisiteBanner || (
        subData.prerequisiteGapDetected && (!Array.isArray(regressionStack) || regressionStack.length === 0)
            ? {
                target_grade: Math.max(7, (Number(grade) || 10) - 1),
                expected_grade: Math.max(7, (Number(grade) || 10) - 1),
                target_topic: topic || 'Foundational Micro-Drill',
                explanation: `Repeated difficulty detected in ${topic || 'current topic'}. A 5-minute foundational micro-drill is recommended to rebuild the prerequisite schema.`
            }
            : null
    );

    // Extract authentic prompt text across all backend generator schemas
    const promptText = question?.prompt || question?.question || question?.question_text || question?.instruction || question?.prompt_latex || '';

    const isExamReady = currentFormative >= 80;
    const isExamMode = progressionMode === 'assessment';
    const humanizedSubskill = formatHumanSubskill(question?.subskill);
    const totalProgressDots = isDiagnosticRequired ? 3 : 5;
    const activeProgressDot = isDiagnosticRequired
        ? diagnosticIndex
        : ((sessionQuestionCount - 1) % 5) + 1;

    const handleTrySimilarVariant = () => {
        const activeSubskill = question?.subskill || question?.archetype || question?.subskill_id || null;
        const previousSeed = question?.seed ?? null;
        const baseSeed = typeof previousSeed === 'number' && Number.isFinite(previousSeed) ? previousSeed : 101;
        const nextSeed = baseSeed + 23 + (Date.now() % 89) + 1;
        if (onNext) {
            setIsChecked(false);
            setIsComparing(false);
            setShowHints(false);
            setShowFullMemo(false);
            setSessionQuestionCount((c) => c + 1);
            onNext({
                stage: progressionMode,
                subskill: activeSubskill || undefined,
                seed: nextSeed,
                excludeSeed: previousSeed,
            });
        }
    };

    return (
        <div className={isEmbedded ? "w-full max-w-full overflow-x-clip h-full relative font-sans" : "min-h-screen w-full max-w-full overflow-x-clip bg-slate-50 relative font-sans"}>
            
            {/* ── UNIFIED DISTRACTION-FREE WORKSPACE HEADER ── */}
            <div className={`sticky top-0 z-30 backdrop-blur-xs rounded-xl border px-3 sm:px-3.5 pt-[max(0.5rem,env(safe-area-inset-top))] pb-2 flex flex-wrap items-center justify-between gap-2 shadow-xs text-xs font-sans transition-colors ${
                isExamMode
                    ? 'bg-slate-900 border-slate-800 text-white'
                    : 'bg-white/95 border-slate-200/90 text-slate-900'
            }`}>
                
                {/* Left: Subjects Return & Humanized Curriculum Breadcrumb */}
                <div className="flex items-center gap-2 min-w-0">
                    {onBack && (
                        <button
                            type="button"
                            data-testid="tab-desk"
                            onClick={onBack}
                            className={`inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border transition font-bold text-xs cursor-pointer shrink-0 ${
                                isExamMode
                                    ? 'border-slate-700 bg-slate-800 hover:bg-slate-700 text-slate-100'
                                    : 'border-slate-200 bg-slate-50 hover:bg-blue-50 text-[#13519C] hover:border-[#13519C]/40'
                            }`}
                            title="Return to Subject Hub"
                        >
                            <ChevronLeft className="w-3.5 h-3.5" />
                            <span>Subjects</span>
                        </button>
                    )}

                    <span className={`hidden md:inline-flex items-center px-2 py-0.5 rounded-md text-[11px] font-bold shrink-0 ${
                        isExamMode
                            ? 'bg-slate-800 text-slate-200 border border-slate-700'
                            : 'bg-blue-50 text-[#13519C] border border-blue-200/70'
                    }`}>
                        Grade {(Array.isArray(regressionStack) && regressionStack.length > 0 ? regressionStack[regressionStack.length - 1]?.repairGrade : null) || grade || 10} · {subjectTitle}
                    </span>

                    <button
                        type="button"
                        data-testid="btn-topic-scope"
                        onClick={() => setShowTopicModal(true)}
                        className={`inline-flex items-center gap-1.5 px-2.5 py-1 rounded-lg border transition cursor-pointer font-bold truncate max-w-[210px] sm:max-w-xs text-xs ${
                            isExamMode
                                ? 'border-slate-700 bg-slate-800 hover:bg-slate-700 text-white'
                                : 'border-slate-200 hover:border-[#13519C] bg-white hover:bg-blue-50/60 text-slate-900'
                        }`}
                        title="Click to Change Topic or Scope"
                    >
                        <span className="truncate">{topic || 'Problem Solving'}</span>
                        <ChevronDown className={`w-3 h-3 shrink-0 ${isExamMode ? 'text-slate-300' : 'text-slate-500'}`} />
                    </button>

                    {question?.subskill && (
                        <span
                            data-testid="badge-subskill-header"
                            title={question.subskill}
                            className={`hidden xl:inline-flex items-center px-2 py-0.5 rounded-full border text-[10px] font-semibold truncate max-w-[200px] ${
                                isExamMode
                                    ? 'bg-slate-800 text-slate-300 border-slate-700'
                                    : 'bg-slate-100 text-slate-600 border-slate-200'
                            }`}
                        >
                            {humanizedSubskill || question.subskill}
                        </span>
                    )}

                    {isDiagnosticRequired && (
                        <div className="flex items-center gap-1.5 shrink-0">
                            <span className="hidden md:inline-flex items-center gap-1 px-2 py-0.5 rounded-full bg-amber-100 text-amber-900 border border-amber-300 font-extrabold text-[10px] font-mono">
                                Diagnostic ({diagnosticIndex}/3)
                            </span>
                            <button
                                type="button"
                                data-testid="btn-calibrate-baseline"
                                onClick={() => handleCalibrateBaseline(55)}
                                className="px-2 py-0.5 rounded-md bg-amber-600 hover:bg-amber-700 text-white font-bold text-[10px] transition cursor-pointer shadow-2xs"
                                title="Calibrate diagnostic baseline (55%)"
                            >
                                Calibrate
                            </button>
                        </div>
                    )}
                </div>

                {/* Center: Progression Mode Switcher (0. Diag only when active/required, then 1. Guided, 2. Practice, 3. Exam) */}
                <div className={`flex items-center gap-1 p-0.5 rounded-lg border text-[11px] font-bold shadow-2xs max-w-full overflow-x-auto ${
                    isExamMode
                        ? 'bg-slate-800 border-slate-700'
                        : 'bg-slate-100 border-slate-200'
                } ${isGenerating ? 'opacity-70 pointer-events-none' : ''}`}>
                    {(isDiagnosticRequired || progressionMode === 'diagnostic') && (
                        <button
                            type="button"
                            disabled={isGenerating}
                            data-testid="btn-mode-diagnostic"
                            onClick={() => handleModeSwitch('diagnostic')}
                            className={`px-2 py-0.5 rounded-md transition cursor-pointer flex items-center gap-1 shrink-0 ${
                                progressionMode === 'diagnostic'
                                    ? 'bg-[#13519C] text-white shadow-2xs'
                                    : 'bg-amber-100 text-amber-900'
                            }`}
                            title="Entry Calibration (3-question baseline check)"
                        >
                            <span>0. Diag</span>
                            {isDiagnosticRequired ? (
                                <span className="text-[8px] bg-[#FF9100] text-white px-1 rounded font-extrabold">Req</span>
                            ) : (
                                <span className="text-emerald-300">✓</span>
                            )}
                        </button>
                    )}

                    <button
                        type="button"
                        data-testid="btn-mode-scaffold"
                        onClick={() => handleModeSwitch('scaffold')}
                        className={`px-2 py-0.5 rounded-md transition flex items-center gap-1 cursor-pointer shrink-0 ${
                            progressionMode === 'scaffold'
                                ? 'bg-[#13519C] text-white shadow-2xs'
                                : isDiagnosticRequired
                                ? 'text-slate-400 opacity-60'
                                : isExamMode
                                ? 'text-slate-300 hover:text-white'
                                : 'text-slate-600 hover:text-slate-900'
                        }`}
                        title="1. Guided Mode: Worked example & step-by-step hints available upfront"
                    >
                        <span>1. Guided</span>
                        {isDiagnosticRequired && <Lock className="w-2.5 h-2.5 text-slate-400" />}
                    </button>

                    <button
                        type="button"
                        data-testid="btn-mode-practice"
                        onClick={() => handleModeSwitch('practice')}
                        className={`px-2 py-0.5 rounded-md transition flex items-center gap-1 cursor-pointer shrink-0 ${
                            progressionMode === 'practice'
                                ? 'bg-[#13519C] text-white shadow-2xs'
                                : isDiagnosticRequired
                                ? 'text-slate-400 opacity-60'
                                : isExamMode
                                ? 'text-slate-300 hover:text-white'
                                : 'text-slate-600 hover:text-slate-900'
                        }`}
                        title="2. Practice Mode: Autonomous problem solving"
                    >
                        <span>2. Practice</span>
                        {isDiagnosticRequired && <Lock className="w-2.5 h-2.5 text-slate-400" />}
                    </button>

                    <button
                        type="button"
                        data-testid="btn-mode-assessment"
                        onClick={() => handleModeSwitch('assessment')}
                        className={`px-2 py-0.5 rounded-md transition flex items-center gap-1 cursor-pointer shrink-0 ${
                            progressionMode === 'assessment'
                                ? 'bg-rose-600 text-white shadow-2xs'
                                : isDiagnosticRequired || currentFormative < 80
                                ? 'text-slate-400 opacity-60'
                                : isExamMode
                                ? 'text-slate-300 hover:text-white'
                                : 'text-slate-600 hover:text-slate-900'
                        }`}
                        title="3. Exam Mode: Timed formal assessment"
                    >
                        <span>3. Exam</span>
                        {(isDiagnosticRequired || currentFormative < 80) && <Lock className="w-2.5 h-2.5 text-slate-400" />}
                    </button>
                </div>

                {/* Right: Marks, Hints, Official Exam Data Sheet (Sci/Math only) & Subtle Top-Right Chrome Toggle */}
                <div className="flex flex-wrap items-center gap-2 max-w-full">
                    {progressionMode === 'assessment' ? (
                        <div data-testid="exam-timer-display" className="flex items-center gap-1 px-2.5 py-0.5 rounded-lg bg-rose-50 border border-rose-200 text-rose-700 font-bold font-mono text-xs">
                            <Clock className="w-3 h-3 text-rose-600 animate-pulse" />
                            <span>{formatTimer(examTimer)}</span>
                        </div>
                    ) : (
                        progressionMode !== 'diagnostic' && (
                            <button
                                type="button"
                                data-testid="btn-toggle-hints"
                                onClick={() => {
                                    if (progressionMode === 'practice' && attemptNo === 1 && !practiceRetryMode && !isChecked && !result) {
                                        setGateNotice("Practice Mode is unassisted on Attempt 1. Hints unlock if a guided retry is needed.");
                                        setTimeout(() => setGateNotice(null), 4000);
                                        return;
                                    }
                                    const nextOpen = !showHints;
                                    setShowHints(nextOpen);
                                }}
                                className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-lg text-xs font-bold transition cursor-pointer ${
                                    showHints
                                        ? 'bg-[#FF9100] text-white shadow-2xs'
                                        : 'bg-amber-50 text-amber-900 border border-amber-300 hover:bg-amber-100'
                                }`}
                                title={
                                    progressionMode === 'practice' && attemptNo === 1 && !practiceRetryMode && !isChecked && !result
                                        ? 'Practice Mode is unassisted on Attempt 1 (Hints unlock on guided retry)'
                                        : 'Toggle 3-Tier Pre-calculated Hints'
                                }
                            >
                                {progressionMode === 'practice' && attemptNo === 1 && !practiceRetryMode && !isChecked && !result ? (
                                    <Lock className="w-3 h-3 text-amber-700" />
                                ) : (
                                    <Lightbulb className="w-3 h-3 text-amber-600" />
                                )}
                                <span>{showHints ? 'Hide Hints' : 'Hints'}</span>
                            </button>
                        )
                    )}

                    {/* Official Exam Data / Formula Sheet (Sci/Math) — calm top bar; Interactive Models open inline on the Question Card (Scaffold) or Verdict Bar (Practice) */}
                    {(() => {
                        const sNorm = String(subject || '').toLowerCase();
                        const isExamDataSheetSubject =
                            sNorm === 'physical_sciences' ||
                            sNorm === 'physical sciences' ||
                            sNorm === 'mathematics' ||
                            sNorm === 'technical_mathematics' ||
                            sNorm === 'technical mathematics' ||
                            ((sNorm === 'natural_sciences' || sNorm === 'natural sciences') && primaryAid?.id === 'aid_periodic_table');
                        const canShowRefSheet =
                            progressionMode !== 'diagnostic' &&
                            availableAids.length > 0 &&
                            isExamDataSheetSubject;
                        if (!canShowRefSheet) return null;
                        const sheetLabel =
                            primaryAid?.id === 'aid_periodic_table'
                                ? 'Periodic Table'
                                : (sNorm.includes('math') && !sNorm.includes('literacy'))
                                ? 'Formula Sheet'
                                : 'Data Sheet';
                        return (
                            <button
                                type="button"
                                data-testid="btn-toggle-visual-aid"
                                onClick={() => {
                                    setSidecarCompanionTab('atlas');
                                    setIsSidecarOpen((prev) => !prev);
                                }}
                                className={`inline-flex items-center gap-1 px-2.5 py-0.5 rounded-lg text-xs font-bold transition cursor-pointer ${
                                    isSidecarOpen
                                        ? 'bg-[#13519C] text-white shadow-2xs'
                                        : 'bg-slate-100 text-slate-700 border border-slate-200 hover:bg-slate-200/80'
                                }`}
                                title={`Open ${sheetLabel}`}
                            >
                                <FileSpreadsheet className="w-3 h-3 text-[#13519C]" />
                                <span>{sheetLabel}</span>
                            </button>
                        );
                    })()}

                    {question?.calculator_allowed === false && (
                        <span data-testid="badge-no-calculator" className="hidden sm:inline-flex items-center gap-1 px-2 py-0.5 rounded-lg bg-rose-50 text-rose-700 border border-rose-200 font-mono text-[10px] font-bold">
                            <span>🚫 No Calculator</span>
                        </span>
                    )}

                    <div className="flex items-center gap-2 pl-1 border-l border-slate-200 text-xs">
                        <span className="font-bold text-amber-700 font-mono">
                            {question?.marks || 6} Marks
                        </span>
                        <span className="text-[11px] font-semibold text-slate-500 font-mono hidden sm:inline">
                            • {currentFormative}% Mastery
                        </span>
                    </div>

                    {typeof onToggleGlobalChromePeek === 'function' && (
                        <button
                            type="button"
                            data-testid="btn-toggle-global-chrome"
                            onClick={onToggleGlobalChromePeek}
                            className={`p-1.5 rounded-lg border transition cursor-pointer shrink-0 ${
                                isGlobalChromePeekOpen
                                    ? 'bg-blue-50 border-blue-200 text-[#13519C]'
                                    : isExamMode
                                    ? 'border-slate-700 text-slate-400 hover:text-white hover:bg-slate-800'
                                    : 'border-transparent text-slate-400 hover:text-slate-700 hover:bg-slate-100'
                            }`}
                            title={isGlobalChromePeekOpen ? 'Hide Top Navigation & Sidebar' : 'Show Top Navigation & Sidebar'}
                            aria-label={isGlobalChromePeekOpen ? 'Hide Top Navigation & Sidebar' : 'Show Top Navigation & Sidebar'}
                        >
                            {isGlobalChromePeekOpen ? (
                                <PanelTopClose className="w-3.5 h-3.5" />
                            ) : (
                                <PanelTopOpen className="w-3.5 h-3.5" />
                            )}
                        </button>
                    )}

                    {/* Persistent Compact Account & Sign-Out Controls When Global Chrome Is Collapsed */}
                    {!isGlobalChromePeekOpen && (currentUser || onOpenProfileModal || onLogout) && (
                        <div className="relative flex items-center gap-1 pl-1 border-l border-slate-200">
                            {currentUser ? (
                                <>
                                    <button
                                        type="button"
                                        data-testid="btn-workspace-account"
                                        onClick={() => setShowWorkspaceAccountMenu((v) => !v)}
                                        className={`h-7 w-7 rounded-full flex items-center justify-center font-bold text-[11px] border transition cursor-pointer shrink-0 ${
                                            isExamMode
                                                ? 'bg-slate-800 border-slate-600 text-white hover:bg-slate-700'
                                                : 'bg-[#13519C]/10 border-[#13519C]/25 text-[#13519C] hover:bg-[#13519C]/20'
                                        }`}
                                        title="Account & Profile Settings"
                                    >
                                        {(currentUser.name || currentUser.displayName || studentFirstName || 'L').charAt(0).toUpperCase()}
                                    </button>
                                    <AccountMenuPopover
                                        isOpen={showWorkspaceAccountMenu}
                                        onClose={() => setShowWorkspaceAccountMenu(false)}
                                        currentUser={currentUser}
                                        isStandalone={isStandaloneApp()}
                                        onOpenProfile={onOpenProfileModal}
                                        onOpenArchetypeWorkbench={onOpenArchetypeWorkbench}
                                        onOpenPersonaSwitcher={onOpenPersonaSwitcher}
                                        onRequestLogout={() => setShowWorkspaceLogoutModal(true)}
                                    />
                                </>
                            ) : onOpenProfileModal ? (
                                <button
                                    type="button"
                                    data-testid="btn-workspace-account"
                                    onClick={onOpenProfileModal}
                                    className="p-1.5 rounded-lg text-slate-500 hover:text-slate-900 hover:bg-slate-100 transition cursor-pointer"
                                    title="Profile & Settings"
                                >
                                    <User className="w-3.5 h-3.5" />
                                </button>
                            ) : null}

                            {onLogout && (
                                <button
                                    type="button"
                                    data-testid="btn-workspace-logout"
                                    onClick={() => setShowWorkspaceLogoutModal(true)}
                                    className={`p-1.5 rounded-lg transition cursor-pointer shrink-0 ${
                                        isExamMode
                                            ? 'text-slate-300 hover:text-white hover:bg-slate-800'
                                            : 'text-slate-500 hover:text-rose-600 hover:bg-rose-50'
                                    }`}
                                    title="Sign Out"
                                >
                                    <LogOut className="w-3.5 h-3.5" />
                                </button>
                            )}
                        </div>
                    )}
                </div>
            </div>

            {/* ── Gated Stage Notification Banner ── */}
            {gateNotice && (
                <div className="mt-2 px-4 py-2 bg-amber-50 border border-amber-300 rounded-xl flex items-center justify-between text-xs text-amber-900 shadow-2xs animate-in fade-in">
                    <div className="flex items-center gap-2">
                        <AlertTriangle className="w-4 h-4 text-amber-600 shrink-0" />
                        <span className="font-semibold">{gateNotice}</span>
                    </div>
                    <button
                        type="button"
                        onClick={() => setGateNotice(null)}
                        className="text-amber-700 hover:text-amber-900 font-bold cursor-pointer text-xs"
                    >
                        Dismiss
                    </button>
                </div>
            )}

            {/* ── SIMULEARN FRESH-VARIANT RETRY BANNER (PED-4) ── */}
            {pendingSimuLearnRetry && !isChecked && !result && (
                <div data-testid="banner-simulearn-fresh-variant" className="mt-2 px-4 py-2 bg-indigo-50 border border-indigo-200 rounded-xl flex items-center justify-between text-xs text-indigo-900 shadow-2xs">
                    <span className="font-semibold">
                        Fresh variant loaded for <code className="font-mono text-[11px] bg-white px-1.5 py-0.5 rounded border border-indigo-200">{pendingSimuLearnRetry.subskill}</code> — solve unassisted to prove mastery.
                    </span>
                    <button
                        type="button"
                        onClick={() => setPendingSimuLearnRetry(null)}
                        className="text-indigo-700 hover:text-indigo-900 font-bold cursor-pointer text-xs ml-2"
                    >
                        Dismiss
                    </button>
                </div>
            )}

            {/* ── PRACTICE MODE 1-RETRY GUIDED REPAIR BANNER (MV-10) ── */}
            {practiceRetryMode && (
                <div data-testid="banner-practice-retry" className="mt-2 px-4 py-2.5 bg-amber-50 border border-amber-300 rounded-xl flex items-center justify-between text-xs text-amber-900 shadow-2xs animate-in fade-in">
                    <div className="flex items-center gap-2">
                        <RotateCcw className="w-4 h-4 text-amber-600 shrink-0" />
                        <span className="font-semibold">
                            Not quite right on Attempt 1 — Review Hint Tier 1/2 below and try 1 Guided Retry before viewing the Memorandum.
                        </span>
                    </div>
                    <span className="text-[10px] uppercase font-bold bg-amber-200/80 text-amber-900 px-2 py-0.5 rounded font-mono">
                        Attempt 2 of 2
                    </span>
                </div>
            )}

            {/* ── 3-TIER PRE-BAKED HINTS DRAWER (Scaffold & Practice Mode) ── */}
            {showHints && progressionMode !== 'assessment' && progressionMode !== 'diagnostic' && (
                <div className="mt-2 px-4 py-3 bg-amber-50/80 border border-amber-300 rounded-xl space-y-2 text-xs font-sans animate-in fade-in">
                    <div className="flex items-center justify-between">
                        <div className="flex items-center gap-2">
                            <span className="text-[10px] font-bold uppercase tracking-wider text-amber-900 bg-amber-200/60 border border-amber-300 px-2 py-0.5 rounded font-mono">
                                DETERMINISTIC 3-TIER HINT ENGINE
                            </span>
                            <span className="text-amber-800 text-[11px] hidden sm:inline">
                                Pre-calculated ahead of time with zero token cost
                            </span>
                        </div>
                        <div className="flex gap-1 bg-white p-0.5 rounded-lg border border-amber-200 text-[10px] font-bold shadow-2xs">
                            {[1, 2, 3].map((tier) => {
                                const isLocked =
                                    progressionMode === 'scaffold'
                                        ? (tier === 2 && !tiersViewed.includes(1)) || (tier === 3 && !tiersViewed.includes(2))
                                        : (progressionMode === 'practice' && practiceRetryMode && tier === 3);

                                return (
                                    <button
                                        key={tier}
                                        type="button"
                                        data-testid={`btn-hint-tier-${tier}`}
                                        disabled={isLocked}
                                        onClick={() => {
                                            if (isLocked) return;
                                            setActiveHintTier(tier);
                                            if (!isChecked && !result) {
                                                setTiersViewed((prev) => (prev.includes(tier) ? prev : [...prev, tier]));
                                            }
                                        }}
                                        className={`px-2.5 py-0.5 rounded transition ${
                                            isLocked
                                                ? 'opacity-40 cursor-not-allowed bg-slate-100 text-slate-400'
                                                : activeHintTier === tier
                                                ? 'bg-[#13519C] text-white font-bold cursor-pointer'
                                                : 'text-slate-600 hover:text-slate-900 cursor-pointer'
                                        }`}
                                        title={isLocked ? `Complete Tier ${tier - 1} first to unlock Tier ${tier}` : `View Hint Tier ${tier}`}
                                    >
                                        {isLocked ? '🔒 ' : ''}Tier {tier}: {tier === 1 ? 'Nudge' : tier === 2 ? 'Rule' : 'Worked Step'}
                                    </button>
                                );
                            })}
                        </div>
                    </div>

                    <div className="p-3 bg-white border border-amber-200 rounded-xl text-slate-800 text-xs leading-relaxed shadow-2xs">
                        {activeHintTier === 1 && (
                            <div>
                                <strong className="text-amber-800 font-bold">Tier 1 (Location / Nudge):</strong> {hints.tier_1}
                            </div>
                        )}
                        {activeHintTier === 2 && (
                            <div>
                                <strong className="text-amber-800 font-bold">Tier 2 (Directional Rule):</strong> {hints.tier_2}
                            </div>
                        )}
                        {activeHintTier === 3 && (
                            <div>
                                <strong className="text-amber-800 font-bold">Tier 3 (Worked Step Calculation):</strong> {hints.tier_3}
                            </div>
                        )}
                    </div>
                </div>
            )}

            {/* Concept-DAG v2.0 Active Regression Climb-Back Trail */}
            <RegressionClimbBanner
                regressionStack={regressionStack}
                climbUpNotice={climbUpNotice}
                onDismissClimbUpNotice={onDismissClimbUpNotice}
                onPopRegressionReturn={onPopRegressionReturn}
                prerequisiteBanner={(!isChecked && !result) ? effectivePrerequisiteBanner : null}
                onStartMicroDrill={onStartMicroDrill}
                onStartMathBridgeDrill={onStartMathBridgeDrill}
                onLaunchSimuLearn={() => setShowSimuLearn(true)}
            />

            {/* ── MAIN QUESTION WORKSPACE (Mode-Adaptive Canvas: Paper-Light Studio vs Formal Exam Paper) ── */}
            <div className="mt-3 w-full max-w-5xl mx-auto space-y-4">
                <div 
                    data-testid="question-surface"
                    data-question-id={question?.id || ''}
                    data-modality={modality}
                    data-canvas-register={isExamMode ? 'exam_paper' : 'paper_light_studio'}
                    data-source={question?.source || (question ? 'deterministic_generator' : 'none')}
                    className={
                        isExamMode
                            ? 'rounded-xl border-2 border-slate-300 bg-white p-4 sm:p-6 space-y-4 shadow-sm font-sans text-slate-900'
                            : 'rounded-2xl border border-slate-200/90 bg-white p-4 sm:p-6 space-y-5 shadow-xs font-sans text-slate-900'
                    }
                >

                        {/* Formal Exam-Paper Header Strip (Stage 3 Assessment Only) */}
                        {isExamMode && (
                            <div
                                data-testid="exam-paper-register-header"
                                className="pb-3 border-b-2 border-slate-900 flex flex-wrap items-center justify-between gap-2 text-xs font-mono uppercase tracking-wider text-slate-900"
                            >
                                <div className="font-extrabold">
                                    FORMAL TIMED ASSESSMENT • GRADE {grade || 10} {subjectTitle}
                                </div>
                                <div className="flex items-center gap-3 font-bold">
                                    <span>QUESTION {sessionQuestionCount}</span>
                                    <span className="px-2 py-0.5 border border-slate-900 text-slate-900">
                                        [{question?.marks || 6} MARKS]
                                    </span>
                                    <button
                                        type="button"
                                        data-testid="btn-report-question-issue"
                                        onClick={() => setShowIssueModal(true)}
                                        className="inline-flex items-center gap-1 px-2 py-0.5 rounded border border-slate-300 bg-slate-50 hover:bg-slate-100 text-[10px] font-sans font-semibold text-slate-600 normal-case tracking-normal cursor-pointer"
                                        title="Report an issue with this question seed"
                                    >
                                        <Flag className="w-3 h-3 text-[#FF9100]" />
                                        <span>Report Issue</span>
                                    </button>
                                </div>
                            </div>
                        )}

                        {/* Question Prompt */}
                        {isGenerating ? (
                            <div className="rounded-xl border border-blue-200 bg-blue-50/70 px-6 py-10 flex flex-col items-center justify-center text-center space-y-3">
                                <Loader2 className="w-8 h-8 text-[#13519C] animate-spin" />
                                <p className="text-sm font-semibold text-slate-900">Generating authentic question...</p>
                                <p className="text-xs text-slate-600">Deterministic values calibrated to your mastery level.</p>
                            </div>
                        ) : generationError ? (
                            <div className="rounded-xl border border-rose-200 bg-rose-50 p-4 text-xs font-semibold text-rose-800">
                                {generationError}
                            </div>
                        ) : (
                            <div
                                data-testid="question-card"
                                className={
                                    isExamMode
                                        ? 'p-1 sm:p-2 space-y-3 font-sans text-slate-900'
                                        : 'p-1 sm:p-2 space-y-3.5 font-sans text-slate-900'
                                }
                            >
                                {!isExamMode && (
                                    <div className="pb-2.5 border-b border-slate-100 flex flex-wrap items-center justify-between gap-2">
                                        <div className="flex items-center gap-2">
                                            <span className="w-6 h-6 rounded-full bg-[#13519C] text-white inline-flex items-center justify-center text-xs font-extrabold shadow-2xs">
                                                ?
                                            </span>
                                            <span className="text-sm font-bold text-[#13519C] tracking-tight" style={{ fontFamily: 'Afacad, sans-serif' }}>
                                                Question
                                            </span>
                                            {isDiagnosticRequired && (
                                                <span className="text-[11px] font-semibold text-amber-800 bg-amber-50 border border-amber-200 px-2 py-0.5 rounded-full">
                                                    Diagnostic Baseline • Hints Locked
                                                </span>
                                            )}
                                        </div>

                                        <div className="flex items-center gap-3">
                                            {/* Clean Session Progress Dots */}
                                            <div className="hidden sm:flex items-center gap-1.5" aria-label={`Question ${activeProgressDot} of ${totalProgressDots}`}>
                                                <span className="text-[11px] font-semibold text-slate-500 mr-1">
                                                    {isDiagnosticRequired ? `Step ${diagnosticIndex} of 3` : `Item ${sessionQuestionCount}`}
                                                </span>
                                                {Array.from({ length: totalProgressDots }).map((_, dotIdx) => {
                                                    const dotNum = dotIdx + 1;
                                                    const isCurrent = dotNum === activeProgressDot;
                                                    const isDone = dotNum < activeProgressDot;
                                                    return (
                                                        <span
                                                            key={dotIdx}
                                                            className={`h-2 rounded-full transition-all ${
                                                                isCurrent
                                                                    ? 'w-4 bg-[#13519C]'
                                                                    : isDone
                                                                    ? 'w-2 bg-emerald-500'
                                                                    : 'w-2 bg-slate-200'
                                                            }`}
                                                        />
                                                    );
                                                })}
                                            </div>
                                            <span className="px-2.5 py-0.5 rounded-full bg-amber-50 border border-amber-200 text-amber-900 font-mono tabular-nums text-[11px] font-bold">
                                                [{question?.marks || 6} Mark{(question?.marks || 6) === 1 ? '' : 's'}]
                                            </span>
                                            {progressionMode === 'scaffold' && (
                                                <button
                                                    type="button"
                                                    data-testid="btn-inline-worked-example"
                                                    onClick={() => setShowSimuLearn(true)}
                                                    className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full border border-purple-200 bg-purple-50/90 hover:bg-purple-100 text-[11px] font-semibold text-purple-800 transition cursor-pointer"
                                                    title="Watch step-by-step worked example before attempting this guided question"
                                                >
                                                    <Play className="w-3 h-3 fill-current" />
                                                    <span>Watch Worked Example</span>
                                                </button>
                                            )}
                                            {progressionMode === 'scaffold' && availableAids.length > 0 && (
                                                <button
                                                    type="button"
                                                    data-testid="btn-inline-explore-model"
                                                    onClick={() => {
                                                        setSidecarCompanionTab('atlas');
                                                        setIsSidecarOpen(true);
                                                    }}
                                                    className="inline-flex items-center gap-1 px-2.5 py-0.5 rounded-full border border-indigo-200 bg-indigo-50/80 hover:bg-indigo-100 text-[11px] font-semibold text-[#13519C] transition cursor-pointer"
                                                    title="Open Interactive Reference Lab anytime in Guided Mode"
                                                >
                                                    <Compass className="w-3 h-3 text-[#13519C]" />
                                                    <span>{primaryAid?.buttonLabel || primaryAid?.shortTitle || 'Open Interactive Lab'}</span>
                                                </button>
                                            )}
                                            <button
                                                type="button"
                                                data-testid="btn-report-question-issue"
                                                onClick={() => setShowIssueModal(true)}
                                                className="inline-flex items-center gap-1 px-2 py-0.5 rounded-full border border-slate-200 bg-slate-50 hover:bg-amber-50 hover:border-amber-200 text-[11px] font-semibold text-slate-500 hover:text-amber-900 transition cursor-pointer"
                                                title="Report an issue with this question"
                                            >
                                                <Flag className="w-3 h-3 text-[#FF9100]" />
                                                <span className="hidden sm:inline">Report Issue</span>
                                            </button>
                                        </div>
                                    </div>
                                )}

                                {renderFormattedPrompt(promptText)}

                                {/* Stimulus Diagram / Graph / Apparatus inside the Question Card (Maths #27, #30 & NS #14) */}
                                {(() => {
                                    const bioSpec = question?.diagram_spec || question?.diagram || question?.diagram_meta || {};
                                    const bioType = String(bioSpec.image_type || bioSpec.master || '').toLowerCase();
                                    const BankedComp = bioType ? getBankedDiagramComponent(bioType) : null;
                                    if (modality === 'bio_diagram' && BankedComp) {
                                        const isContextOnly = bioSpec.diagram_role === 'context' || bioSpec.role === 'context' || question?.diagram_role === 'context';
                                        const rawPins = Array.isArray(bioSpec.pins) ? bioSpec.pins : [];
                                        const pins = isContextOnly ? [] : rawPins;
                                        const landmarks = Array.isArray(bioSpec.landmarks) ? bioSpec.landmarks : [];
                                        const labels = isContextOnly ? [] : (Array.isArray(bioSpec.labels) && bioSpec.labels.length > 0)
                                            ? bioSpec.labels
                                            : (pins.length > 0 ? pins.map((p) => ({ id: p.pin, name: p.name || `Pin ${p.pin}` })) : []);
                                        return (
                                            <div data-testid="bio-diagram-canvas" className="mt-3 p-4 bg-white rounded-xl border border-slate-200 shadow-2xs flex flex-col items-center space-y-2">
                                                <BankedComp
                                                    {...bioSpec}
                                                    pins={pins}
                                                    landmarks={landmarks}
                                                    labels={labels}
                                                    state={bioSpec.state || 'static'}
                                                    viewBox={bioSpec.viewBox || '0 0 600 480'}
                                                    gradeMask={bioSpec.grade_mask || `g${grade || 7}`}
                                                    anodeMetal={bioSpec.anode_metal}
                                                    cathodeMetal={bioSpec.cathode_metal}
                                                    voltmeterReading={bioSpec.voltmeter_reading}
                                                />
                                            </div>
                                        );
                                    }
                                    if (modality === 'circuit') {
                                        return (
                                            <div className="mt-3">
                                                <CircuitModalityRenderer question={question} topic={topic} stimulusOnly={true} />
                                            </div>
                                        );
                                    }
                                    if (modality === 'free_body_diagram') {
                                        return (
                                            <div className="mt-3">
                                                <FbdModalityRenderer question={question} topic={topic} stimulusOnly={true} />
                                            </div>
                                        );
                                    }
                                    if (modality === 'optics_ray') {
                                        return (
                                            <div className="mt-3">
                                                <OpticsRayModalityRenderer question={question} topic={topic} stimulusOnly={true} />
                                            </div>
                                        );
                                    }
                                    const mathDiagSpec = question?.diagram_spec || question?.diagram || question?.graph || question?.function_graph;
                                    const isInteractiveEdgeSelect = question?.question_type === 'diagram_select' || Boolean(question?.correct_edge);
                                    if (mathDiagSpec && !isInteractiveEdgeSelect && modality !== 'bio_diagram') {
                                        return (
                                            <div data-testid="question-stimulus-diagram" className="mt-3 p-3 bg-white rounded-xl border border-slate-200 shadow-2xs flex justify-center">
                                                <DiagramRenderer spec={mathDiagSpec} interactive={false} />
                                            </div>
                                        );
                                    }
                                    return null;
                                })()}

                                {/* Transactions Stimulus for Accounting & EMS */}
                                {Array.isArray(question?.transactions) && question.transactions.length > 0 && (
                                    <div data-testid="question-transactions-stimulus" className="mt-3 p-3.5 bg-white rounded-xl border border-blue-200/80 shadow-2xs space-y-2">
                                        <div className="flex items-center gap-2 pb-1.5 border-b border-slate-100">
                                            <span className="w-5 h-5 rounded-md bg-blue-50 text-[#13519C] flex items-center justify-center text-xs font-bold font-mono">
                                                📝
                                            </span>
                                            <span className="text-xs font-bold text-slate-800 uppercase tracking-wide font-sans">
                                                Transactions / Information
                                            </span>
                                            <span className="text-[10px] font-bold px-1.5 py-0.5 rounded bg-blue-50 text-[#13519C] font-mono">
                                                {question.transactions.length} {question.transactions.length === 1 ? 'item' : 'items'}
                                            </span>
                                        </div>
                                        <div className="space-y-1.5 text-xs sm:text-sm text-slate-700">
                                            {question.transactions.map((tx, txIdx) => {
                                                const txText = typeof tx === 'object' ? (tx.text || tx.description || JSON.stringify(tx)) : String(tx);
                                                const hasExplicitDay = typeof tx === 'object' && tx?.day;
                                                return (
                                                    <div key={txIdx} className="flex items-start gap-2 bg-slate-50/80 p-2.5 rounded-lg border border-slate-200/60 shadow-2xs">
                                                        <span className="font-semibold text-[#13519C] shrink-0 font-mono text-xs mt-0.5">
                                                            {hasExplicitDay ? `Day ${tx.day}:` : `•`}
                                                        </span>
                                                        <div className="leading-relaxed flex-1">
                                                            <MathText text={txText} />
                                                        </div>
                                                    </div>
                                                );
                                            })}
                                        </div>
                                    </div>
                                )}

                                {/* Account Balances Stimulus for Trial Balance & Ledgers */}
                                {Array.isArray(question?.account_balances) && question.account_balances.length > 0 && (
                                    <div data-testid="question-balances-stimulus" className="mt-3 p-3.5 bg-white rounded-xl border border-indigo-200/80 shadow-2xs space-y-2">
                                        <div className="flex items-center gap-2 pb-1.5 border-b border-slate-100">
                                            <span className="w-5 h-5 rounded-md bg-indigo-50 text-indigo-700 flex items-center justify-center text-xs font-bold font-mono">
                                                ⚖️
                                            </span>
                                            <span className="text-xs font-bold text-slate-800 uppercase tracking-wide font-sans">
                                                Account Balances
                                            </span>
                                            <span className="text-[10px] font-bold px-1.5 py-0.5 rounded bg-indigo-50 text-indigo-700 font-mono">
                                                {question.account_balances.length} accounts
                                            </span>
                                        </div>
                                        <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs text-slate-700">
                                            {question.account_balances.map((b, bIdx) => (
                                                <div key={bIdx} className="flex items-center justify-between bg-slate-50/80 p-2 rounded-lg border border-slate-200/50">
                                                    <span className="font-medium text-slate-800">{typeof b === 'object' ? (b.account || b.name) : String(b)}</span>
                                                    {typeof b === 'object' && b.amount !== undefined && (
                                                        <span className="font-mono font-semibold text-slate-900">{typeof b.amount === 'number' ? `R${b.amount.toLocaleString()}` : b.amount}</span>
                                                    )}
                                                </div>
                                            ))}
                                        </div>
                                    </div>
                                )}

                                {(() => {
                                    const rawGuidelines = Array.isArray(question?.guidelines) ? question.guidelines : [];
                                    const ansNorm = String(question?.correct_answer || question?.answer || question?.expected_answer || '').trim().toLowerCase();
                                    const safeGuidelines = (isChecked || Boolean(result))
                                        ? rawGuidelines
                                        : rawGuidelines.filter((g) => {
                                              const gStr = String(g || '').trim();
                                              if (!gStr) return false;
                                              if (gStr.includes('=')) return false;
                                              if (ansNorm && ansNorm.length >= 4 && gStr.toLowerCase().includes(ansNorm)) return false;
                                              return true;
                                          });
                                    if (safeGuidelines.length === 0) return null;
                                    return (
                                        <div className="rounded-xl border border-slate-200 bg-white p-3 space-y-2 mt-3 font-sans shadow-2xs">
                                            <div className="flex items-center justify-between">
                                                <div className="flex items-center gap-2">
                                                    <span className="w-5 h-5 rounded-md bg-[#13519C]/10 text-[#13519C] flex items-center justify-center text-xs font-bold font-mono">
                                                        📋
                                                    </span>
                                                    <span className="text-xs font-bold text-slate-800 uppercase tracking-wide font-sans">
                                                        Exam Guidelines &amp; Criteria
                                                    </span>
                                                    <span className="text-[10px] font-bold px-1.5 py-0.5 rounded bg-blue-100 text-[#13519C] font-mono">
                                                        {safeGuidelines.length} {safeGuidelines.length === 1 ? 'rule' : 'rules'}
                                                    </span>
                                                </div>
                                                <button
                                                    type="button"
                                                    data-testid="btn-toggle-guidelines"
                                                    onClick={() => setShowGuidelines((prev) => !prev)}
                                                    className="text-xs font-semibold text-[#13519C] hover:underline cursor-pointer flex items-center gap-1 font-sans"
                                                >
                                                    {showGuidelines ? (
                                                        <>Hide Criteria <ChevronUp className="w-3.5 h-3.5" /></>
                                                    ) : (
                                                        <>View Criteria <ChevronDown className="w-3.5 h-3.5" /></>
                                                    )}
                                                </button>
                                            </div>

                                            {showGuidelines && (
                                                <div className="pt-2 border-t border-slate-200/60 grid sm:grid-cols-2 gap-2 text-xs text-slate-700">
                                                    {safeGuidelines.map((guideline, gIdx) => (
                                                        <div key={gIdx} className="flex items-start gap-2 bg-slate-50 p-2.5 rounded-lg border border-slate-200/60 shadow-2xs">
                                                            <CheckSquare className="w-3.5 h-3.5 text-emerald-600 shrink-0 mt-0.5" />
                                                            <span className="leading-snug flex-1">
                                                                <MathText text={guideline} />
                                                            </span>
                                                        </div>
                                                    ))}
                                                </div>
                                            )}
                                        </div>
                                    );
                                })()}
                            </div>
                        )}

                        {/* Modality Interaction Slot (Ledger, Math, Rubric, Diagram) */}
                        {!isGenerating && question && (
                            <div className="rounded-xl border border-slate-200/90 bg-white p-4 sm:p-5 shadow-2xs font-sans transition-all space-y-4">
                                <div className="pb-2 border-b border-slate-200/70">
                                    <span className="text-xs font-bold text-slate-800 uppercase tracking-wider font-mono">
                                        Answer
                                    </span>
                                </div>
                                {modality === 'ledger' && (
                                    <LedgerModalityRenderer
                                        question={question}
                                        topic={topic}
                                        onCheck={handleCheckWrapper}
                                        result={result}
                                        isChecking={isChecking}
                                        showDynamicScaffold={showHints}
                                        onToggleScaffold={() => setShowHints((prev) => !prev)}
                                        progressionMode={progressionMode}
                                        practiceRetryMode={practiceRetryMode}
                                    />
                                )}
                                {(modality === 'rubric' || modality === 'semantic') && (
                                    <RubricModalityRenderer
                                        question={question}
                                        topic={topic}
                                        onCheck={handleCheckWrapper}
                                        result={result}
                                        isChecking={isChecking}
                                        showDynamicScaffold={showHints}
                                        onToggleScaffold={() => setShowHints((prev) => !prev)}
                                        hideStimulusDiagram={true}
                                    />
                                )}
                                {modality === 'diagram' && (
                                    <DiagramModalityRenderer
                                        question={question}
                                        topic={topic}
                                        onCheck={handleCheckWrapper}
                                        result={result}
                                        isChecking={isChecking}
                                        showDynamicScaffold={showHints}
                                        onToggleScaffold={() => setShowHints((prev) => !prev)}
                                        hideStimulusDiagram={true}
                                    />
                                )}
                                {modality === 'arithmetic_grid' && (
                                    <ArithmeticGridModalityRenderer
                                        question={question}
                                        topic={topic}
                                        onCheck={handleCheckWrapper}
                                        result={result}
                                        isChecking={isChecking}
                                        showDynamicScaffold={showHints}
                                        onToggleScaffold={() => setShowHints((prev) => !prev)}
                                    />
                                )}
                                {modality === 'circuit' && (
                                    <CircuitModalityRenderer
                                        question={question}
                                        topic={topic}
                                        onCheck={handleCheckWrapper}
                                        result={result}
                                        isChecking={isChecking}
                                        showDynamicScaffold={showHints}
                                        onToggleScaffold={() => setShowHints((prev) => !prev)}
                                        hideStimulusDiagram={true}
                                    />
                                )}
                                {modality === 'punnett_square' && (
                                    <PunnettSquareModalityRenderer
                                        question={question}
                                        topic={topic}
                                        onCheck={handleCheckWrapper}
                                        result={result}
                                        isChecking={isChecking}
                                        showDynamicScaffold={showHints}
                                        onToggleScaffold={() => setShowHints((prev) => !prev)}
                                    />
                                )}
                                {modality === 'bio_diagram' && (
                                    <BioDiagramModalityRenderer
                                        question={question}
                                        topic={topic}
                                        onCheck={handleCheckWrapper}
                                        result={result}
                                        isChecking={isChecking}
                                        showDynamicScaffold={showHints}
                                        onToggleScaffold={() => setShowHints((prev) => !prev)}
                                        hideStimulusDiagram={true}
                                    />
                                )}
                                {modality === 'free_body_diagram' && (
                                    <FbdModalityRenderer
                                        question={question}
                                        topic={topic}
                                        onCheck={handleCheckWrapper}
                                        result={result}
                                        isChecking={isChecking}
                                        showDynamicScaffold={showHints}
                                        onToggleScaffold={() => setShowHints((prev) => !prev)}
                                        hideStimulusDiagram={true}
                                    />
                                )}
                                {modality === 'optics_ray' && (
                                    <OpticsRayModalityRenderer
                                        question={question}
                                        topic={topic}
                                        onCheck={handleCheckWrapper}
                                        result={result}
                                        isChecking={isChecking}
                                        showDynamicScaffold={showHints}
                                        onToggleScaffold={() => setShowHints((prev) => !prev)}
                                        hideStimulusDiagram={true}
                                    />
                                )}
                                {(modality === 'math' ||
                                  modality === 'geometric_nets' ||
                                  modality === 'electrodynamics' ||
                                  modality === 'organic_chemistry') && (
                                    <MathModalityRenderer
                                        question={question}
                                        topic={topic}
                                        onCheck={handleCheckWrapper}
                                        result={result}
                                        isChecking={isChecking}
                                        showDynamicScaffold={showHints}
                                        onToggleScaffold={() => setShowHints((prev) => !prev)}
                                        hideStimulusDiagram={true}
                                        hideResultBanner={true}
                                    />
                                )}

                                {/* 3-State Verdict, Side-by-Side Comparison, Part-Mark Breakdown & Smart Memo */}
                                <WorkspaceVerdictAndMemo
                                    question={question}
                                    result={result}
                                    isChecked={isChecked}
                                    practiceRetryMode={practiceRetryMode}
                                    progressionMode={progressionMode}
                                    modality={modality}
                                    lastSubmittedAnswer={lastSubmittedAnswer}
                                    studentFirstName={resolvedFirstName}
                                    hints={hints}
                                    showFullMemo={showFullMemo}
                                    onToggleMemo={() => setShowFullMemo((prev) => !prev)}
                                    remedialRepaired={remedialRepaired}
                                    onOpenTriageModal={() => setShowTriageModal(true)}
                                    onOpenSimuLearn={() => setShowSimuLearn(true)}
                                    onTrySimilarVariant={onNext ? handleTrySimilarVariant : null}
                                    availableAids={availableAids}
                                    onExploreInteractiveModel={() => {
                                        setSidecarCompanionTab('atlas');
                                        setIsSidecarOpen(true);
                                    }}
                                />

                                {/* Urgent 2-Strike Foundation Booster (placed directly at the post-attempt decision zone) */}
                                {(isChecked || Boolean(result)) && effectivePrerequisiteBanner && (
                                    <RegressionClimbBanner
                                        regressionStack={[]}
                                        climbUpNotice={null}
                                        prerequisiteBanner={effectivePrerequisiteBanner}
                                        onStartMicroDrill={onStartMicroDrill}
                                        onStartMathBridgeDrill={onStartMathBridgeDrill}
                                        onLaunchSimuLearn={() => setShowSimuLearn(true)}
                                    />
                                )}

                                {/* 🎯 Diagnostic Calibration Complete Milestone Card */}
                                {diagnosticDebrief && (
                                    <div data-testid="diagnostic-debrief-card" className="p-4 sm:p-5 rounded-xl border border-blue-300 bg-blue-50/90 text-slate-900 shadow-xs space-y-3 animate-in fade-in">
                                        <div className="flex items-start justify-between gap-3">
                                            <div className="flex items-center gap-2.5">
                                                <div className="w-9 h-9 rounded-xl bg-[#13519C] text-white flex items-center justify-center font-bold text-base shadow-2xs shrink-0">
                                                    🎯
                                                </div>
                                                <div>
                                                    <div className="flex items-center gap-2">
                                                        <h4 className="font-bold text-slate-900 text-sm sm:text-base" style={{ fontFamily: 'Afacad, sans-serif' }}>
                                                            Diagnostic Calibration Complete!
                                                        </h4>
                                                        <span className="px-2 py-0.5 rounded-full bg-blue-100 text-[#13519C] font-mono font-bold text-[11px] border border-blue-200">
                                                            {diagnosticDebrief.scorePct}% Baseline
                                                        </span>
                                                    </div>
                                                    <p className="text-xs text-slate-600 mt-0.5">
                                                        3-Question Cluster Evaluated: Foundations, Operations, and Synthesis items analyzed.
                                                    </p>
                                                </div>
                                            </div>
                                            <span className="text-xs font-mono font-bold text-slate-500 hidden sm:inline">
                                                {diagnosticDebrief.itemScores.join('% • ')}%
                                            </span>
                                        </div>

                                        <div className="p-3 bg-white rounded-lg border border-blue-200/80 text-xs text-slate-700 space-y-1.5 leading-relaxed">
                                            <div className="flex items-center gap-2 font-semibold text-slate-900">
                                                <span className="text-emerald-600 font-bold">✓ Calibrated Path:</span>
                                                <span className="font-bold text-[#13519C]">{diagnosticDebrief.targetTitle}</span>
                                            </div>
                                            <p className="text-slate-600">
                                                {diagnosticDebrief.rationale}
                                            </p>
                                        </div>

                                        <div className="flex flex-wrap items-center justify-end gap-2.5 pt-1">
                                            <button
                                                type="button"
                                                data-testid="btn-proceed-calibrated-stage"
                                                onClick={() => handleProceedFromDiagnostic(diagnosticDebrief.targetMode)}
                                                className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl text-xs font-bold bg-[#13519C] hover:bg-[#0F4280] text-white transition shadow-xs cursor-pointer active:scale-98"
                                            >
                                                <span>
                                                    {diagnosticDebrief.targetMode === 'assessment'
                                                        ? 'Launch Timed Exam (10 min) ⏱️'
                                                        : `Proceed to ${diagnosticDebrief.targetTitle}`}
                                                </span>
                                                <ArrowRight className="w-3.5 h-3.5" />
                                            </button>
                                        </div>
                                    </div>
                                )}

                                {/* 🎓 Exam Mode Unlocked Milestone Card (Optional Switching in Practice Mode) */}
                                {progressionMode === 'practice' && (currentFormative >= 80 || unassistedPracticeWins >= 2) && !examUnlockedDismissed && (
                                    <div data-testid="banner-exam-unlocked" className="p-4 sm:p-5 rounded-xl border border-rose-300 bg-rose-50/90 text-rose-950 shadow-xs space-y-3 animate-in fade-in">
                                        <div className="flex items-start justify-between gap-3">
                                            <div className="flex items-center gap-2.5">
                                                <div className="w-9 h-9 rounded-xl bg-rose-600 text-white flex items-center justify-center font-bold text-base shadow-2xs shrink-0">
                                                    🎓
                                                </div>
                                                <div>
                                                    <h4 className="font-bold text-slate-900 text-sm sm:text-base" style={{ fontFamily: 'Afacad, sans-serif' }}>
                                                        Exam Mode Unlocked! ({currentFormative}% Topic Mastery Achieved)
                                                    </h4>
                                                    <p className="text-xs text-slate-600 mt-0.5">
                                                        You have mastered the foundational and practice competencies for this topic. You are fully prepared to take the 10-minute Timed Exam.
                                                    </p>
                                                </div>
                                            </div>
                                            <button
                                                type="button"
                                                onClick={() => setExamUnlockedDismissed(true)}
                                                className="text-slate-400 hover:text-slate-600 font-bold text-xs cursor-pointer p-1"
                                                title="Dismiss notification"
                                            >
                                                ✕
                                            </button>
                                        </div>

                                        <div className="flex flex-wrap items-center gap-3 pt-1 border-t border-rose-200/70">
                                            <button
                                                type="button"
                                                data-testid="btn-start-timed-exam"
                                                onClick={() => {
                                                    setExamUnlockedDismissed(true);
                                                    handleModeSwitch('assessment');
                                                    if (onNext) onNext({ stage: 'assessment' });
                                                }}
                                                className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl bg-rose-600 hover:bg-rose-700 text-white font-bold text-xs shadow-xs transition cursor-pointer active:scale-98"
                                            >
                                                <Clock className="w-3.5 h-3.5" />
                                                <span>Start Timed Exam (10 min) ⏱️</span>
                                            </button>
                                            <button
                                                type="button"
                                                data-testid="btn-keep-practicing"
                                                onClick={() => setExamUnlockedDismissed(true)}
                                                className="inline-flex items-center gap-1.5 px-4 py-2.5 rounded-xl bg-white hover:bg-slate-50 border border-slate-300 text-slate-700 font-bold text-xs shadow-2xs transition cursor-pointer active:scale-98"
                                            >
                                                <RotateCcw className="w-3.5 h-3.5 text-slate-500" />
                                                <span>Keep Practicing at My Own Pace 🔁</span>
                                            </button>
                                        </div>
                                    </div>
                                )}

                                {/* Interactive Action Footer */}
                                <div className="border-t border-slate-100 pt-3 flex flex-wrap items-center justify-between gap-3">
                                    <div>
                                        {onCompare && isChecked && (
                                            <button
                                                type="button"
                                                onClick={handleCompareToggle}
                                                className={`flex items-center gap-2 px-3.5 py-2 rounded-xl text-xs font-semibold transition cursor-pointer ${
                                                    isComparing
                                                        ? 'bg-amber-600 text-white'
                                                        : 'bg-white text-[#13519C] border border-[#13519C]/30 hover:bg-blue-50'
                                                }`}
                                            >
                                                <ArrowLeftRight className="w-3.5 h-3.5" />
                                                <span>{isComparing ? 'Hide Memo' : 'Compare Memo'}</span>
                                            </button>
                                        )}
                                    </div>

                                    {onNext && (
                                        <button
                                            type="button"
                                            data-testid="btn-next-question"
                                            onClick={() => {
                                                 setIsChecked(false);
                                                 setIsComparing(false);
                                                 setShowHints(false);
                                                 setShowFullMemo(false);
                                                 setSessionQuestionCount((c) => c + 1);
                                                 if (diagnosticDebrief) {
                                                     handleProceedFromDiagnostic(diagnosticDebrief.targetMode);
                                                     return;
                                                 }
                                                 const nextDiagStep = isDiagnosticRequired && diagnosticIndex < 3 ? diagnosticIndex + 1 : 1;
                                                 const nextStage = isDiagnosticRequired && diagnosticIndex < 3 ? 'diagnostic' : progressionMode;
                                                 if (isDiagnosticRequired && diagnosticIndex < 3) {
                                                     setDiagnosticIndex(nextDiagStep);
                                                 }
                                                 onNext({ stage: nextStage, diagnosticStep: nextDiagStep });
                                            }}
                                            className={
                                                (isChecked || Boolean(result)) && effectivePrerequisiteBanner
                                                    ? 'ml-auto flex items-center gap-1.5 px-3.5 py-2 rounded-xl text-xs font-semibold bg-slate-100 text-slate-600 border border-slate-200 hover:bg-slate-200 transition cursor-pointer'
                                                    : 'ml-auto flex items-center gap-2 px-5 py-2.5 rounded-xl text-xs font-bold bg-[#FF9100] text-[#0B2545] hover:bg-amber-500 transition shadow-xs cursor-pointer active:scale-98'
                                            }
                                        >
                                            <span>
                                                {diagnosticDebrief
                                                    ? (diagnosticDebrief.targetMode === 'assessment' ? 'Launch Timed Exam ⏱️' : `Proceed to ${diagnosticDebrief.targetTitle}`)
                                                    : isDiagnosticRequired && diagnosticIndex < 3
                                                    ? `Next Diagnostic Item (${diagnosticIndex + 1} of 3)`
                                                    : (isChecked || Boolean(result)) && effectivePrerequisiteBanner
                                                    ? 'Skip booster for now'
                                                    : 'Next Question'}
                                            </span>
                                            <ArrowRight className="w-3.5 h-3.5" />
                                        </button>
                                    )}
                                </div>
                            </div>
                        )}
                    </div>
                </div>

            {/* Super Admin Reset Modal */}
            <React.Suspense fallback={null}>
                {showAdminResetModal && (
                    <SuperAdminProgressResetModal
                        isOpen={showAdminResetModal}
                        onClose={() => setShowAdminResetModal(false)}
                        activeSubject={normalizedSubId}
                    />
                )}
            </React.Suspense>

            {/* Interactive Topic & Exam Scope Modal */}
            <TopicScopeModal
                isOpen={showTopicModal}
                onClose={() => setShowTopicModal(false)}
                subject={subjectTitle}
                grade={grade}
                currentTopic={topic}
                onSelectTopic={(newTopic) => {
                    if (onSelectTopic) {
                        onSelectTopic(newTopic);
                    }
                }}
                onRecalibrateDiagnostic={() => {
                    setShowTopicModal(false);
                    handleModeSwitch('diagnostic');
                }}
            />

            {/* SimuLearn Step Replay Modal */}
            <React.Suspense fallback={null}>
                {showSimuLearn && (
                    <SimuLearnPlayer
                        isOpen={showSimuLearn}
                        archetypeKey={getSimuLearnKey()}
                        activeQuestion={question}
                        subject={subjectTitle}
                        grade={grade}
                        topic={topic}
                        onClose={() => setShowSimuLearn(false)}
                        onComplete={() => {
                            setShowSimuLearn(false);
                            const activeSubskill = question?.subskill || question?.archetype || question?.subskill_id || null;
                            const previousSeed = question?.seed ?? null;
                            const baseSeed = typeof previousSeed === 'number' && Number.isFinite(previousSeed) ? previousSeed : 101;
                            const nextSeed = baseSeed + 17 + (Date.now() % 89) + 1;
                            const retryMeta = {
                                subskill: activeSubskill,
                                previousSeed,
                                seed: nextSeed,
                                simulearnRetry: true,
                            };
                            setPendingSimuLearnRetry(retryMeta);
                            if (typeof window !== 'undefined') {
                                window.__FUNDILE_LAST_SIMULEARN_RETRY__ = retryMeta;
                            }
                            if (onNext && activeSubskill) {
                                setIsChecked(false);
                                setIsComparing(false);
                                setShowHints(false);
                                setShowFullMemo(false);
                                onNext({
                                    stage: progressionMode,
                                    subskill: activeSubskill,
                                    seed: nextSeed,
                                    excludeSeed: previousSeed,
                                    simulearnRetry: true,
                                });
                            }
                        }}
                    />
                )}
            </React.Suspense>

            {/* Post-Exam Triage & 3-Step Cognitive Repair Modal */}
            <React.Suspense fallback={null}>
                {showTriageModal && (
                    <PostExamTriageModal
                        isOpen={showTriageModal}
                        onClose={() => setShowTriageModal(false)}
                        examTitle={`${subjectTitle} • ${topic || 'Assessment'}`}
                        earnedMarks={result?.score ?? 4}
                        totalMarks={result?.total ?? question?.marks ?? 6}
                        missedQuestions={[
                            {
                                id: question?.id || 'q-eval-1',
                                text: promptText || 'Calculations and journal entries',
                                lostMarks: Math.max(1, (result?.total ?? question?.marks ?? 6) - (result?.score ?? 4)),
                                misconceptionTag: question?.misconception_tags?.[0] || question?.misconception_tag || 'general_procedural_error',
                                topic: topic || 'Core Methodology',
                                worked_solution: question?.worked_solution || question?.explanation || '',
                            }
                        ]}
                        onRemedialComplete={(repairData) => {
                            setRemedialRepaired(true);
                            studentStore.awardXP(repairData?.xpAwarded || 50);
                        }}
                    />
                )}
            </React.Suspense>

            {/* Per-Question Issue Triage & Deterministic Seed Flag Modal */}
            <ReportQuestionIssueModal
                isOpen={showIssueModal}
                onClose={() => setShowIssueModal(false)}
                question={question}
                grade={grade}
                subject={subjectTitle}
                topic={topic}
                progressionMode={progressionMode}
                modality={modality}
                lastSubmittedAnswer={lastSubmittedAnswer}
                result={result}
                onSkipToFreshVariant={onNext && !isExamMode ? handleTrySimilarVariant : null}
            />

            {/* Cognitive Visual Aid & SimuLearn Companion Drawer */}
            <CognitiveSidecarDrawer
                isOpen={isSidecarOpen}
                onClose={() => setIsSidecarOpen(false)}
                availableAids={availableAids}
                activeAidId={activeSidecarAidId}
                onSelectAid={(aidId) => setActiveSidecarAidId(aidId)}
                activeQuestion={question}
                grade={grade}
                subject={subjectTitle}
                topic={topic}
                simuLearnKey={getSimuLearnKey()}
                initialCompanionTab={sidecarCompanionTab}
                progressionMode={progressionMode}
                isSubmitted={isChecked || Boolean(result)}
            />

            {/* Workspace-Level Sign Out Confirmation Modal */}
            {showWorkspaceLogoutModal && (
                <div className="fixed inset-0 bg-slate-950/50 flex items-center justify-center z-[110] px-4">
                    <div className="bg-white rounded-2xl p-6 max-w-sm w-full shadow-xl border border-slate-200 font-sans">
                        <h3 className="text-lg font-bold text-slate-900 mb-1.5">Sign Out</h3>
                        <p className="text-sm text-slate-600 mb-5">
                            Sign out and clear local session data from this device?
                        </p>
                        <div className="flex justify-end gap-2.5">
                            <button
                                type="button"
                                onClick={() => setShowWorkspaceLogoutModal(false)}
                                className="px-4 py-2 text-xs font-semibold text-slate-700 hover:bg-slate-100 rounded-xl transition cursor-pointer"
                            >
                                Cancel
                            </button>
                            <button
                                type="button"
                                data-testid="btn-confirm-logout"
                                onClick={() => {
                                    setShowWorkspaceLogoutModal(false);
                                    if (typeof onLogout === 'function') onLogout();
                                }}
                                className="px-4 py-2 text-xs font-semibold bg-rose-600 text-white hover:bg-rose-700 rounded-xl transition cursor-pointer"
                            >
                                Sign Out
                            </button>
                        </div>
                    </div>
                </div>
            )}

        </div>
    );
}

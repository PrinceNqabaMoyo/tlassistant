import React from 'react';
import {
    CheckCircle2,
    AlertTriangle,
    XCircle,
    BookOpen,
    Sparkles,
    Play,
    RotateCcw,
    Lightbulb,
    Award,
    Compass,
    X
} from 'lucide-react';
import MathText from './mathx/MathText';
import { renderFormattedPrompt, extractMemorandumContent } from './PromptMarkdownRenderer';

/**
 * Formats a learner's submitted answer cleanly for side-by-side comparison.
 * Returns null for complex 2D ledger/grid payloads (which show inline cell feedback).
 */
function formatSubmittedAnswer(userAnswer, question) {
    if (userAnswer === null || userAnswer === undefined) return null;
    const opts = Array.isArray(question?.options_latex) && question.options_latex.length > 0
        ? question.options_latex
        : (Array.isArray(question?.options) ? question.options : null);

    if (typeof userAnswer === 'string') {
        const trimmed = userAnswer.trim();
        if (!trimmed) return null;
        if (opts && /^\d+$/.test(trimmed)) {
            const idx = parseInt(trimmed, 10);
            if (idx >= 0 && idx < opts.length) {
                return `${String.fromCharCode(65 + idx)}. ${String(opts[idx]).replace(/^[A-D][.)]\s*/i, '').trim()}`;
            }
        }
        return trimmed;
    }

    if (typeof userAnswer === 'number') {
        if (opts && userAnswer >= 0 && userAnswer < opts.length) {
            return `${String.fromCharCode(65 + userAnswer)}. ${String(opts[userAnswer]).replace(/^[A-D][.)]\s*/i, '').trim()}`;
        }
        return String(userAnswer);
    }

    if (typeof userAnswer === 'object' && !Array.isArray(userAnswer)) {
        // Skip 2D ledger / cell-map payloads
        if (userAnswer.cells || userAnswer.entries || userAnswer.rows || userAnswer.grid) return null;

        if (userAnswer.selected_index !== undefined && opts) {
            const idx = parseInt(userAnswer.selected_index, 10);
            if (!isNaN(idx) && idx >= 0 && idx < opts.length) {
                return `${String.fromCharCode(65 + idx)}. ${String(opts[idx]).replace(/^[A-D][.)]\s*/i, '').trim()}`;
            }
        }
        if (typeof userAnswer.selected_option === 'string' && userAnswer.selected_option.trim()) {
            return userAnswer.selected_option.trim();
        }
        if (typeof userAnswer.answer === 'string' && userAnswer.answer.trim()) {
            return userAnswer.answer.trim();
        }
        if (typeof userAnswer.text === 'string' && userAnswer.text.trim()) {
            return userAnswer.text.trim();
        }
        if (Array.isArray(userAnswer.parts) && userAnswer.parts.length > 0) {
            const joined = userAnswer.parts
                .map((p, i) => (p ? `(${i + 1}) ${String(p).trim()}` : null))
                .filter(Boolean)
                .join('  •  ');
            return joined || null;
        }
        // Check shallow string key/value pairs (ignoring hint_telemetry)
        const entries = Object.entries(userAnswer)
            .filter(([k, v]) => k !== 'hint_telemetry' && (typeof v === 'string' || typeof v === 'number') && String(v).trim() !== '');
        if (entries.length > 0 && entries.length <= 4) {
            return entries.map(([k, v]) => `${k}: ${String(v).trim()}`).join('  •  ');
        }
    }
    return null;
}

/**
 * Extracts a crisp single-line expected answer summary for side-by-side comparison.
 */
function formatExpectedSummary(question, result) {
    if (!question) return null;
    const opts = Array.isArray(question?.options_latex) && question.options_latex.length > 0
        ? question.options_latex
        : (Array.isArray(question?.options) ? question.options : null);

    if (opts && opts.length > 0) {
        const parsedIdx = parseInt(question.correct_index, 10);
        if (!isNaN(parsedIdx) && parsedIdx >= 0 && parsedIdx < opts.length) {
            const letter = String.fromCharCode(65 + parsedIdx);
            const cleanText = String(opts[parsedIdx]).replace(/^[A-D][.)]\s*/i, '').trim();
            return `${letter}. ${cleanText}`;
        }
    }

    const raw =
        result?.expected_answer ||
        result?.correct_answer ||
        question?.canonical_solution?.final_latex ||
        question?.answer_latex ||
        question?.correct_answer ||
        question?.expected_answer ||
        question?.sample_answer ||
        null;

    if (!raw || typeof raw === 'object') return null;
    const str = String(raw).trim();
    if (!str) return null;
    return str.length > 220 ? `${str.slice(0, 217).trimEnd()}…` : str;
}

/**
 * Derives a deterministic, curriculum-safe Key Takeaway without calling an LLM.
 */
function deriveKeyTakeaway(question, hints) {
    const candidates = [
        hints?.tier_2,
        Array.isArray(question?.marking_schema?.marking_points) && question.marking_schema.marking_points[0]?.desc,
        Array.isArray(question?.guidelines) && question.guidelines[0],
        hints?.tier_1,
    ];
    for (const c of candidates) {
        if (typeof c === 'string') {
            const cleaned = c
                .replace(/\b(CAPS|IEB|SACAI|DBE|NSC)\b/gi, 'National Curriculum')
                .replace(/\*\*/g, '')
                .trim();
            if (cleaned.length >= 16) {
                return cleaned.length > 180 ? `${cleaned.slice(0, 177).trimEnd()}…` : cleaned;
            }
        }
    }
    return 'Check the governing formula or rule first, show each step clearly, and verify units and signs before concluding.';
}

export default function WorkspaceVerdictAndMemo({
    question,
    result,
    isChecked = false,
    practiceRetryMode = false,
    progressionMode = 'practice',
    modality = 'math',
    lastSubmittedAnswer = null,
    studentFirstName = '',
    hints = {},
    showFullMemo = false,
    onToggleMemo = () => {},
    remedialRepaired = false,
    onOpenTriageModal = () => {},
    onOpenSimuLearn = () => {},
    onTrySimilarVariant = null,
    availableAids = [],
    onExploreInteractiveModel = null,
}) {
    const isVisible = !practiceRetryMode && (isChecked || Boolean(result));
    const maxMarks = Number(result?.max_marks ?? result?.max_score ?? result?.total ?? question?.marks ?? 6);
    const earnedMarks = Number(
        typeof result?.earned_marks === 'number'
            ? result.earned_marks
            : (typeof result?.score === 'number' ? result.score : (result?.is_correct ? maxMarks : 0))
    );

    const isFullMarks = (maxMarks > 0 && earnedMarks >= maxMarks) || (result?.is_correct === true && earnedMarks >= maxMarks);
    const isPartialMarks = !isFullMarks && earnedMarks > 0;
    const verdictState = isFullMarks ? 'full' : isPartialMarks ? 'partial' : 'missed';

    const themeMap = {
        full: {
            card: 'bg-emerald-50/90 border-emerald-300 text-emerald-950',
            iconWrap: 'bg-emerald-600 text-white',
            Icon: CheckCircle2,
            badgeBox: 'bg-white/95 border-emerald-200 text-emerald-700',
            title: `Correct! Well done${studentFirstName ? `, ${studentFirstName}` : ''}!`,
            subcopy: result?.feedback || 'Full marks achieved — accurate method and verified final answer.',
        },
        partial: {
            card: 'bg-amber-50/90 border-amber-300 text-amber-950',
            iconWrap: 'bg-amber-500 text-white',
            Icon: AlertTriangle,
            badgeBox: 'bg-white/95 border-amber-200 text-amber-800',
            title: 'Partial Credit Awarded — Check Missed Steps',
            subcopy: result?.feedback || 'You earned method credit. Review the breakdown and worked memo below to capture every mark.',
        },
        missed: {
            card: 'bg-rose-50/90 border-rose-300 text-rose-950',
            iconWrap: 'bg-rose-600 text-white',
            Icon: XCircle,
            badgeBox: 'bg-white/95 border-rose-200 text-rose-700',
            title: "Not Quite — Let's Review the Worked Method",
            subcopy: result?.feedback || 'Compare your response against the official marking steps below, then try a fresh variant.',
        },
    };

    const activeTheme = themeMap[verdictState];
    const VerdictIcon = activeTheme.Icon;

    const submittedDisplay = modality !== 'ledger' ? formatSubmittedAnswer(lastSubmittedAnswer, question) : null;
    const expectedDisplay = modality !== 'ledger' ? formatExpectedSummary(question, result) : null;
    const showSideBySide = isVisible && modality !== 'ledger' && (submittedDisplay || expectedDisplay);
    const keyTakeaway = deriveKeyTakeaway(question, hints);

    return (
        <div className="space-y-3">
            {/* 1. True 3-State Verdict Card (Panel 3 Pattern + Fundile Marks Engine) */}
            {isVisible && (
                <div
                    data-testid="banner-marks-awarded"
                    data-verdict-state={verdictState}
                    className={`rounded-2xl border p-4 shadow-2xs space-y-3 animate-in fade-in ${activeTheme.card}`}
                >
                    <div className="flex flex-wrap items-center justify-between gap-3">
                        <div className="flex items-start sm:items-center gap-3 min-w-0 flex-1">
                            <div className={`w-10 h-10 rounded-full flex items-center justify-center shrink-0 shadow-xs ${activeTheme.iconWrap}`}>
                                <VerdictIcon className="w-5 h-5" />
                            </div>
                            <div className="min-w-0">
                                <h4 className="text-sm sm:text-base font-bold tracking-tight" style={{ fontFamily: 'Afacad, sans-serif' }}>
                                    {activeTheme.title}
                                </h4>
                                <p className="text-xs opacity-90 leading-snug mt-0.5">
                                    {activeTheme.subcopy}
                                </p>
                            </div>
                        </div>

                        {/* Right-side Marks Awarded Pill */}
                        <div className={`px-3.5 py-2 rounded-xl border text-center shrink-0 shadow-2xs ${activeTheme.badgeBox}`}>
                            <span className="block text-[10px] font-bold uppercase tracking-wider opacity-75">
                                Mark Awarded
                            </span>
                            <span className="text-base sm:text-lg font-extrabold font-mono leading-tight">
                                {earnedMarks} / {maxMarks}
                            </span>
                        </div>
                    </div>

                    {/* Side-by-Side Your Answer vs Correct Answer (Non-Ledger Modalities) */}
                    {showSideBySide && (
                        <div
                            data-testid="verdict-answer-comparison"
                            className="grid grid-cols-1 sm:grid-cols-2 gap-2.5 pt-2 border-t border-black/10"
                        >
                            <div className="bg-white/95 rounded-xl border border-slate-200/90 p-3 space-y-1 shadow-2xs">
                                <span className="text-[10px] font-bold uppercase tracking-wider text-slate-500 block">
                                    Your Answer
                                </span>
                                <div className="text-xs sm:text-sm font-semibold text-slate-900 break-words flex items-center gap-1.5">
                                    {submittedDisplay ? (
                                        <MathText text={submittedDisplay} />
                                    ) : (
                                        <span className="italic text-slate-400">Submitted in workspace above</span>
                                    )}
                                </div>
                            </div>
                            <div className="bg-white/95 rounded-xl border border-slate-200/90 p-3 space-y-1 shadow-2xs">
                                <span className="text-[10px] font-bold uppercase tracking-wider text-[#13519C] block">
                                    Correct Answer (Full Marks)
                                </span>
                                <div className="text-xs sm:text-sm font-semibold text-slate-900 break-words">
                                    {expectedDisplay ? (
                                        <MathText text={expectedDisplay} />
                                    ) : (
                                        <span className="italic text-slate-500">See official marking steps below</span>
                                    )}
                                </div>
                            </div>
                        </div>
                    )}

                    {/* Action Row inside Verdict Banner */}
                    <div className="flex flex-wrap items-center justify-between gap-2 pt-1">
                        <div className="flex items-center gap-1.5 text-xs font-semibold opacity-90">
                            {isFullMarks && (
                                <>
                                    <Award className="w-4 h-4 text-amber-600 shrink-0" />
                                    <span>Great work! Mastery score updated.</span>
                                </>
                            )}
                        </div>

                        <div className="flex flex-wrap items-center gap-2">
                            {remedialRepaired ? (
                                <div data-testid="badge-remedial-repaired" className="px-2.5 py-1 rounded-lg bg-emerald-100 text-emerald-800 border border-emerald-300 text-xs font-bold flex items-center gap-1 font-mono">
                                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600" />
                                    <span>Concept Repaired</span>
                                </div>
                            ) : (
                                progressionMode === 'assessment' && !isFullMarks && (
                                    <button
                                        type="button"
                                        data-testid="btn-open-triage-modal"
                                        onClick={onOpenTriageModal}
                                        className="inline-flex items-center gap-1 px-3 py-1.5 rounded-xl bg-amber-500 hover:bg-amber-600 text-white font-bold text-xs shadow-2xs transition cursor-pointer"
                                        title="Launch 5-min cognitive triage and repair for missed marks"
                                    >
                                        <Sparkles className="w-3.5 h-3.5" />
                                        <span>5-Min Triage &amp; Repair</span>
                                    </button>
                                )
                            )}

                            {progressionMode === 'practice' && Array.isArray(availableAids) && availableAids.length > 0 && typeof onExploreInteractiveModel === 'function' && (
                                <button
                                    type="button"
                                    data-testid="btn-verdict-explore-model"
                                    onClick={onExploreInteractiveModel}
                                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-indigo-50 hover:bg-indigo-100 text-[#13519C] border border-indigo-200 text-xs font-bold shadow-2xs transition cursor-pointer"
                                    title="Open Interactive Reference Lab & Simulation (Available whether right or wrong)"
                                >
                                    <Compass className="w-3.5 h-3.5 text-[#13519C]" />
                                    <span>{availableAids[0]?.buttonLabel || availableAids[0]?.shortTitle || 'Open Interactive Lab'}</span>
                                </button>
                            )}

                            {!isFullMarks && (
                                <button
                                    type="button"
                                    data-testid="btn-verdict-simulearn"
                                    onClick={onOpenSimuLearn}
                                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-purple-600 hover:bg-purple-700 text-white text-xs font-bold shadow-2xs transition cursor-pointer"
                                >
                                    <Play className="w-3 h-3 fill-white" />
                                    <span>Watch Worked Example</span>
                                </button>
                            )}

                            {Boolean(question) && (
                                <button
                                    type="button"
                                    data-testid="btn-view-full-memo"
                                    onClick={onToggleMemo}
                                    className={`inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl text-xs font-bold transition cursor-pointer shadow-2xs ${
                                        showFullMemo
                                            ? 'bg-[#13519C] text-white hover:bg-[#0F4280]'
                                            : 'bg-white text-[#13519C] border border-[#13519C]/35 hover:bg-blue-50'
                                    }`}
                                >
                                    <BookOpen className="w-3.5 h-3.5" />
                                    <span>{showFullMemo ? 'Hide Memo' : 'View Memo'}</span>
                                </button>
                            )}
                        </div>
                    </div>
                </div>
            )}

            {/* 2. Step-by-Step & Marking-Point Part-Mark Breakdown (PED-7) */}
            {isVisible && Array.isArray(result?.marking_breakdown) && result.marking_breakdown.length > 0 && (
                <div data-testid="marking-breakdown-panel" className="p-3.5 bg-white border border-slate-200 rounded-2xl space-y-2 text-xs shadow-2xs">
                    <div className="flex items-center justify-between border-b border-slate-100 pb-2">
                        <span className="font-bold text-slate-800 uppercase tracking-wider text-[10px]">
                            Step-by-Step Mark Allocation Breakdown
                        </span>
                        <span className="font-mono font-bold text-slate-700 text-[11px]">
                            {earnedMarks} / {maxMarks} Marks
                        </span>
                    </div>
                    <div className="space-y-1.5">
                        {result.marking_breakdown.map((pt, idx) => {
                            const st = pt.status || (pt.earned_marks >= pt.max_marks ? 'full' : pt.earned_marks > 0 ? 'partial' : 'missed');
                            const badgeCls =
                                st === 'full'
                                    ? 'bg-emerald-100 text-emerald-800 border-emerald-300'
                                    : st === 'partial'
                                    ? 'bg-amber-100 text-amber-900 border-amber-300'
                                    : 'bg-rose-100 text-rose-800 border-rose-300';
                            const iconChar = st === 'full' ? '✓' : st === 'partial' ? '◐' : '✗';
                            return (
                                <div key={pt.id || idx} data-testid={`marking-point-${pt.id || idx}`} className="flex items-start justify-between gap-2 p-2.5 rounded-xl bg-slate-50/90 border border-slate-100">
                                    <div className="space-y-0.5 min-w-0">
                                        <div className="flex items-center gap-1.5 flex-wrap">
                                            <span className="px-1.5 py-0.5 rounded bg-indigo-100 text-indigo-800 font-mono font-bold text-[10px]">
                                                [{pt.mark_type || 'M'}]
                                            </span>
                                            <span className="font-semibold text-slate-800">{pt.label}</span>
                                        </div>
                                        {pt.feedback && (
                                            <p className="text-[11px] text-slate-500">{pt.feedback}</p>
                                        )}
                                    </div>
                                    <span className={`shrink-0 px-2 py-0.5 rounded-md border font-mono font-bold text-[11px] ${badgeCls}`}>
                                        {iconChar} {pt.earned_marks}/{pt.max_marks}
                                    </span>
                                </div>
                            );
                        })}
                    </div>
                </div>
            )}

            {/* 3. Structured Solution / Memo + Amber Key Takeaway Card (Panel 4 Pattern) */}
            {showFullMemo && (
                <div
                    data-testid="panel-full-memo"
                    className="rounded-2xl border border-blue-200 bg-white overflow-hidden shadow-xs animate-in fade-in"
                >
                    <div className="bg-[#13519C] text-white px-4 py-2.5 flex items-center justify-between">
                        <div className="flex items-center gap-2 text-xs font-bold uppercase tracking-wider">
                            <BookOpen className="w-4 h-4 text-amber-300" />
                            <span>Solution / Official Marking Memorandum</span>
                        </div>
                        <button
                            type="button"
                            onClick={onToggleMemo}
                            className="p-1 rounded-lg hover:bg-white/15 text-white/90 hover:text-white transition cursor-pointer"
                            title="Close Memorandum"
                            aria-label="Close Memorandum"
                        >
                            <X className="w-4 h-4" />
                        </button>
                    </div>

                    <div className="p-4 sm:p-5 grid grid-cols-1 lg:grid-cols-12 gap-4 items-start">
                        {/* Left (8 cols): Full Worked Solution & Marking Steps */}
                        <div className="lg:col-span-8 bg-slate-50/70 border border-slate-200/80 rounded-xl p-4 text-xs sm:text-sm text-slate-800 leading-relaxed">
                            {renderFormattedPrompt(extractMemorandumContent(question))}
                        </div>

                        {/* Right (4 cols): Warm Amber Key Takeaway + Actionable Repair */}
                        <div className="lg:col-span-4 space-y-3">
                            <div
                                data-testid="memo-key-takeaway"
                                className="rounded-xl border border-amber-200 bg-amber-50/90 p-4 space-y-2 shadow-2xs"
                            >
                                <div className="flex items-center gap-2 text-amber-900 font-bold text-xs uppercase tracking-wider">
                                    <Lightbulb className="w-4 h-4 text-amber-600 shrink-0" />
                                    <span>Key Takeaway</span>
                                </div>
                                <p className="text-xs text-amber-950/90 leading-relaxed">
                                    <MathText text={keyTakeaway} />
                                </p>
                                <div className="pt-1 flex items-center gap-1.5 text-[11px] font-bold text-emerald-700 font-mono">
                                    <CheckCircle2 className="w-3.5 h-3.5 text-emerald-600 shrink-0" />
                                    <span>Full Marks: {maxMarks} mark{maxMarks === 1 ? '' : 's'}</span>
                                </div>
                            </div>

                            {onTrySimilarVariant && (
                                <div className="flex flex-col gap-2">
                                    <button
                                        type="button"
                                        data-testid="btn-try-similar-variant"
                                        onClick={onTrySimilarVariant}
                                        className="w-full py-2 px-3 rounded-xl bg-white hover:bg-slate-50 text-slate-700 border border-slate-300 text-xs font-bold transition flex items-center justify-center gap-1.5 cursor-pointer shadow-2xs"
                                    >
                                        <RotateCcw className="w-3.5 h-3.5 text-slate-500" />
                                        <span>Try Similar Question</span>
                                    </button>
                                </div>
                            )}
                        </div>
                    </div>
                </div>
            )}
        </div>
    );
}

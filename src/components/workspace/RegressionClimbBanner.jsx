import React from 'react';
import { GitBranch, ArrowUpRight, Calculator, Play } from 'lucide-react';

/**
 * RegressionClimbBanner — Concept-DAG v2.0 Prerequisite Decomposition & Return-Stack UI (CDG-14).
 *
 * Displays:
 * 1. Active Regression Climb-Back Trail (`banner-regression-climb-trail`) when `regressionStack.length > 0`,
 *    showing `{consecutiveWins}/{requiredWins} Mastered` toward returning to Grade G, plus `[Return Now]`.
 * 2. Decomposed Prerequisite Brick Banner (`banner-prerequisite-gap`) with explicit `Expected in Grade X`
 *    badge (`badge-expected-grade`), specific `concept_label`, primary Prerequisite Drill CTA, and optional
 *    secondary Mathematics Tool Bridge CTA (`btn-start-math-bridge-drill`) for Science & Commerce topics.
 */
export default function RegressionClimbBanner({
  regressionStack = [],
  climbUpNotice = null,
  onDismissClimbUpNotice = null,
  onPopRegressionReturn = null,
  prerequisiteBanner = null,
  onStartMicroDrill = null,
  onStartMathBridgeDrill = null,
  onLaunchSimuLearn = null,
}) {
  const topFrame = Array.isArray(regressionStack) && regressionStack.length > 0
    ? regressionStack[regressionStack.length - 1]
    : null;

  const expectedGrade =
    prerequisiteBanner?.expected_grade ||
    prerequisiteBanner?.prerequisite?.expected_grade ||
    prerequisiteBanner?.target_grade ||
    null;

  const rawConceptLabel =
    prerequisiteBanner?.concept_label ||
    prerequisiteBanner?.prerequisite?.concept_label ||
    prerequisiteBanner?.gap_title ||
    prerequisiteBanner?.target_topic ||
    'Foundational Concept';
  const conceptLabel = String(rawConceptLabel)
    .replace(/\s*\(Expected in Grade\s*\d+\)\s*$/i, '')
    .trim();

  const mathBridge =
    prerequisiteBanner?.math_tool_bridge ||
    prerequisiteBanner?.prerequisite?.math_tool_bridge ||
    null;

  return (
    <>
      {climbUpNotice && (
        <div
          data-testid="banner-climb-up-complete"
          className="mt-2 rounded-xl border border-emerald-300 bg-emerald-50/90 px-4 py-2.5 flex items-center justify-between gap-3 text-xs text-emerald-950 shadow-2xs font-sans"
        >
          <div className="flex items-center gap-2">
            <ArrowUpRight className="w-4 h-4 text-emerald-700 shrink-0" />
            <span className="font-semibold">{climbUpNotice}</span>
          </div>
          {onDismissClimbUpNotice && (
            <button
              type="button"
              onClick={onDismissClimbUpNotice}
              className="text-emerald-800 hover:text-emerald-950 font-bold cursor-pointer"
            >
              Dismiss
            </button>
          )}
        </div>
      )}

      {topFrame && (
        <div
          data-testid="banner-regression-climb-trail"
          className="mt-2 rounded-xl border border-blue-200 bg-blue-50/85 px-4 py-2.5 flex flex-wrap items-center justify-between gap-2.5 text-xs text-slate-900 shadow-2xs font-sans"
        >
          <div className="flex flex-wrap items-center gap-2 min-w-0">
            <span className="inline-flex items-center px-2 py-0.5 rounded-full bg-[#13519C] text-white font-bold text-[10px] font-mono shrink-0">
              {topFrame.consecutiveWins || 0} / {topFrame.requiredWins || 2} Mastered
            </span>
            <span className="font-semibold text-slate-900 truncate">
              Repairing Grade {topFrame.expectedGrade || topFrame.repairGrade} Foundation: {topFrame.conceptLabel}
            </span>
            <span className="text-slate-600 hidden sm:inline">
              &rarr; Returning to Grade {topFrame.returnGrade} {topFrame.returnTopic}
            </span>
          </div>

          {onPopRegressionReturn && (
            <button
              type="button"
              data-testid="btn-pop-regression-return"
              onClick={onPopRegressionReturn}
              className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg border border-blue-300 bg-white hover:bg-blue-100/70 text-[#13519C] font-bold text-[11px] transition cursor-pointer shrink-0"
            >
              <ArrowUpRight className="w-3.5 h-3.5" />
              <span>Return Now</span>
            </button>
          )}
        </div>
      )}

      {prerequisiteBanner && (
        <div
          data-testid="banner-prerequisite-gap"
          className="mt-2 rounded-2xl border-2 border-[#13519C] bg-gradient-to-r from-blue-50 via-indigo-50/80 to-amber-50/70 p-4 sm:p-5 space-y-3 text-xs shadow-sm font-sans"
        >
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex flex-wrap items-center gap-2">
              <span className="inline-flex items-center gap-1 px-2 py-0.5 rounded-md bg-[#FF9100] text-slate-950 font-extrabold text-[10px] uppercase tracking-wider font-mono">
                <GitBranch className="w-3 h-3" />
                2-Step Foundation Booster
              </span>
              <span
                className="font-bold text-slate-950 text-sm sm:text-base"
                style={{ fontFamily: 'Afacad, sans-serif' }}
              >
                Foundation Booster Needed: {conceptLabel}
              </span>
            </div>

            {expectedGrade && (
              <span
                data-testid="badge-expected-grade"
                className="inline-flex items-center px-2.5 py-0.5 rounded-full bg-amber-200/90 border border-amber-400 text-amber-950 font-bold text-[11px] font-mono shrink-0"
              >
                Expected in Grade {expectedGrade}
              </span>
            )}
          </div>

          <p className="text-slate-700 leading-relaxed text-xs sm:text-sm">
            {prerequisiteBanner.explanation ||
              `Pause here for ~2 minutes to lock in this Grade ${expectedGrade || 'prior'} building block. Get 2 quick steps right in a row and you will return automatically to a fresh variant of this question.`}
          </p>

          <div className="flex flex-wrap items-center gap-2.5 pt-1">
            <button
              type="button"
              data-testid="btn-start-micro-drill"
              onClick={() => onStartMicroDrill && onStartMicroDrill(prerequisiteBanner)}
              className="px-4 py-2.5 rounded-xl bg-[#13519C] hover:bg-[#0f3f7a] text-white text-xs sm:text-sm font-extrabold inline-flex items-center gap-2 cursor-pointer transition shadow-xs"
            >
              <span>Master 2-Step Foundation Booster (~2 min) &rarr;</span>
            </button>

            {mathBridge && onStartMathBridgeDrill && (
              <button
                type="button"
                data-testid="btn-start-math-bridge-drill"
                onClick={() => onStartMathBridgeDrill(mathBridge)}
                className="px-3.5 py-2 rounded-xl border border-teal-300 bg-white hover:bg-teal-50 text-teal-900 text-xs font-bold inline-flex items-center gap-1.5 cursor-pointer transition shadow-2xs"
                title={mathBridge.reason || 'Practice the underlying Mathematics skill'}
              >
                <Calculator className="w-3.5 h-3.5 text-teal-700" />
                <span>
                  Practice Grade {mathBridge.expected_grade || mathBridge.target_grade} Maths Skill: {mathBridge.title}
                </span>
              </button>
            )}

            {onLaunchSimuLearn && (
              <button
                type="button"
                data-testid="btn-launch-simulearn"
                onClick={onLaunchSimuLearn}
                className="text-xs font-bold text-indigo-800 bg-white hover:bg-indigo-50 border border-indigo-200 px-3 py-2 rounded-xl inline-flex items-center gap-1.5 cursor-pointer transition shadow-2xs"
              >
                <Play className="w-3 h-3 fill-current" />
                <span>Watch Worked Example</span>
              </button>
            )}
          </div>
        </div>
      )}
    </>
  );
}

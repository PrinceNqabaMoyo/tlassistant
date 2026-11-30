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

  const conceptLabel =
    prerequisiteBanner?.concept_label ||
    prerequisiteBanner?.prerequisite?.concept_label ||
    prerequisiteBanner?.gap_title ||
    prerequisiteBanner?.target_topic ||
    'Foundational Concept';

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
          className="mt-2 rounded-2xl border border-amber-300 bg-amber-50/85 p-4 space-y-2.5 text-xs shadow-xs font-sans"
        >
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex flex-wrap items-center gap-2">
              <GitBranch className="w-4 h-4 text-amber-600 shrink-0" />
              <span
                className="font-bold text-slate-900 text-sm"
                style={{ fontFamily: 'Afacad, sans-serif' }}
              >
                Prerequisite Concept Brick: {conceptLabel}
              </span>
            </div>

            {expectedGrade && (
              <span
                data-testid="badge-expected-grade"
                className="inline-flex items-center px-2.5 py-0.5 rounded-full bg-amber-200/80 border border-amber-400 text-amber-950 font-bold text-[11px] font-mono shrink-0"
              >
                Expected in Grade {expectedGrade}
              </span>
            )}
          </div>

          <p className="text-slate-700 leading-relaxed">
            {prerequisiteBanner.explanation ||
              'Master 2 quick prerequisite questions in a row to climb straight back up to your current topic.'}
          </p>

          <div className="flex flex-wrap items-center gap-2.5 pt-1">
            <button
              type="button"
              data-testid="btn-start-micro-drill"
              onClick={() => onStartMicroDrill && onStartMicroDrill(prerequisiteBanner)}
              className="px-3 py-1.5 rounded-lg bg-[#13519C] hover:bg-[#0f3f7a] text-white text-xs font-bold inline-flex items-center gap-1.5 cursor-pointer transition shadow-2xs"
            >
              <span>Start 5-Min Prerequisite Drill &rarr;</span>
            </button>

            {mathBridge && onStartMathBridgeDrill && (
              <button
                type="button"
                data-testid="btn-start-math-bridge-drill"
                onClick={() => onStartMathBridgeDrill(mathBridge)}
                className="px-3 py-1.5 rounded-lg border border-teal-300 bg-teal-50 hover:bg-teal-100 text-teal-900 text-xs font-bold inline-flex items-center gap-1.5 cursor-pointer transition shadow-2xs"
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
                className="text-xs font-bold text-indigo-700 bg-indigo-100/90 hover:bg-indigo-200/90 px-2.5 py-1.5 rounded-lg inline-flex items-center gap-1 cursor-pointer transition shadow-2xs"
              >
                <Play className="w-3 h-3 fill-current" />
                <span>Watch SimuLearn Worked Solution</span>
              </button>
            )}
          </div>
        </div>
      )}
    </>
  );
}

import React from 'react';
import MathText from '../workspace/shared/mathx/MathText';

/**
 * AccountingTableSimStage
 * Paper-Light 2D Accounting & EMS Stationery Simulation Stage for SimuLearn.
 *
 * Pedagogical Design:
 * - Renders the ACTUAL question's journal, ledger, trial balance, or financial statement stationery.
 * - Pre-fills 'given' cells in crisp slate ink at t = 0.
 * - Moves a visual pen focus ring across each 'required' cell in authentic bookkeeping sequence,
 *   displaying a synchronized Procedural Thinking & Formula Callout Bubble above the stationery
 *   and stamping official curriculum mark ticks (✓, ✓✓, ☑) as each entry completes.
 */
export default function AccountingTableSimStage({
  script,
  currentFrame,
  tableValues = {},
}) {
  const headers = Array.isArray(script?.headers) ? script.headers : [];
  const initialRows = Array.isArray(script?.initial_rows) ? script.initial_rows : [];
  const businessTitle = script?.business_title || '';
  const isDeriveStep = currentFrame?.action === 'derive_cell';
  const workingSteps = Array.isArray(currentFrame?.working_steps) ? currentFrame.working_steps : [];

  return (
    <div
      data-testid="simulearn-accounting-table-stage"
      className="w-full space-y-3 text-slate-900 font-sans"
    >
      {/* Synchronized Procedural Thinking & Calculation Callout Bubble */}
      <div
        data-testid="simulearn-cell-callout"
        className="rounded-xl border border-blue-200 bg-blue-50/90 px-4 py-3 shadow-2xs flex flex-col sm:flex-row sm:items-center justify-between gap-2"
      >
        <div className="space-y-0.5">
          <div className="flex items-center gap-2 flex-wrap">
            <span className="px-2 py-0.5 rounded-md bg-[#13519C] text-white font-mono text-[10px] font-bold uppercase tracking-wider">
              {currentFrame?.operation_badge || 'Bookkeeping Step'}
            </span>
            {currentFrame?.target_header && (
              <span className="px-2 py-0.5 rounded-md bg-amber-100 text-amber-900 border border-amber-300 font-mono text-[10px] font-bold">
                Column: {currentFrame.target_header}
              </span>
            )}
            {currentFrame?.mark_badge && (
              <span className="px-2 py-0.5 rounded-md bg-emerald-100 text-emerald-900 border border-emerald-300 font-mono text-[10px] font-bold">
                {currentFrame.mark_badge}
              </span>
            )}
          </div>
          {currentFrame?.formula_note && !isDeriveStep && (
            <div className="text-xs sm:text-sm font-semibold text-slate-800 pt-0.5">
              <MathText text={currentFrame.formula_note} />
            </div>
          )}
        </div>
      </div>

      {/* Dedicated Rough Calculation Scratchpad (shown BEFORE posting derived figures into stationery) */}
      {isDeriveStep && (
        <div
          data-testid="simulearn-working-scratchpad"
          className="rounded-xl border-2 border-amber-300 bg-amber-50/95 px-4 py-3 shadow-2xs space-y-1.5"
        >
          <div className="flex items-center justify-between gap-2 flex-wrap">
            <span className="text-[11px] font-bold uppercase tracking-wider text-amber-950 font-mono">
              {currentFrame?.working_title || 'Rough Calculation Scratchpad'}
            </span>
            <span className="text-[10px] font-semibold text-amber-800 bg-white/80 px-2 py-0.5 rounded border border-amber-200">
              Derive first → Post clean figure next
            </span>
          </div>
          {workingSteps.length > 0 ? (
            <div className="space-y-1">
              {workingSteps.map((stepLine, idx) => (
                <div
                  key={idx}
                  className={`text-xs sm:text-sm ${
                    idx === workingSteps.length - 1
                      ? 'font-mono font-bold text-slate-950 bg-white px-2.5 py-1.5 rounded-lg border border-amber-200'
                      : 'text-slate-700 font-medium'
                  }`}
                >
                  <MathText text={stepLine} />
                </div>
              ))}
            </div>
          ) : (
            currentFrame?.formula_note && (
              <div className="text-xs sm:text-sm font-mono font-bold text-slate-950 bg-white px-2.5 py-1.5 rounded-lg border border-amber-200">
                <MathText text={currentFrame.formula_note} />
              </div>
            )
          )}
        </div>
      )}

      {/* Authentic Paper-Light Accounting Stationery Sheet */}
      <div className="rounded-xl border-2 border-slate-300 bg-white shadow-xs overflow-hidden">
        {businessTitle && (
          <div className="bg-slate-100 border-b border-slate-300 px-4 py-2 text-xs font-bold text-slate-800 uppercase tracking-wide flex items-center justify-between">
            <span>{businessTitle}</span>
            <span className="text-[10px] font-mono text-slate-500">Official Accounting Stationery</span>
          </div>
        )}

        <div className="w-full overflow-x-auto">
          <table className="w-full text-xs text-left border-collapse">
            <thead className="bg-slate-100/95 text-slate-800 text-[11px] uppercase tracking-wider border-b-2 border-slate-300">
              <tr>
                {headers.map((h, idx) => (
                  <th
                    key={idx}
                    className="px-3 py-2.5 border-r last:border-r-0 border-slate-300 font-bold whitespace-nowrap"
                  >
                    {h}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {initialRows.map((row, rIdx) => (
                <tr
                  key={rIdx}
                  className="border-b last:border-b-0 border-slate-200 bg-white hover:bg-slate-50/60"
                >
                  {row.map((cell, cIdx) => {
                    const cellId = cell.cell_id || `r${rIdx}_c${cIdx}`;
                    const isRequired = Boolean(cell.is_required);
                    const isActive = currentFrame?.cell_id === cellId;
                    const filledValue = tableValues[cellId];
                    const isFilled = filledValue !== undefined && filledValue !== '';

                    const displayValue = isRequired
                      ? isFilled
                        ? filledValue
                        : isActive
                        ? isDeriveStep
                          ? '✎ Calculating...'
                          : '✎ ...'
                        : ''
                      : cell.given_value || '';

                    const isNumericLike = /^[-R$€£(\s]*\d/.test(String(displayValue || cell.expected || ''));

                    return (
                      <td
                        key={cellId}
                        data-testid={`sim-cell-${cellId}`}
                        className={`px-3 py-2.5 border-r last:border-r-0 border-slate-200 transition-all duration-300 ${
                          isNumericLike ? 'font-mono text-right' : 'font-sans text-left'
                        } ${
                          isActive
                            ? 'bg-amber-50 text-amber-950 font-extrabold ring-2 ring-inset ring-[#FF9100]'
                            : isRequired && isFilled
                            ? 'bg-emerald-50/80 text-emerald-950 font-bold'
                            : isRequired
                            ? 'bg-slate-50/70 text-slate-400 italic'
                            : 'text-slate-700 font-medium'
                        }`}
                      >
                        <span>{displayValue}</span>
                        {isRequired && isFilled && (
                          <span className="ml-1.5 text-emerald-600 font-bold text-[11px]">
                            {cell.tick || '✓'}
                          </span>
                        )}
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}

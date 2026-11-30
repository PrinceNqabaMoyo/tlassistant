import React, { useState } from 'react';
import { RefreshCw, Code, Check, CheckCircle2, BookOpen } from 'lucide-react';
import MathText from '../workspace/shared/mathx/MathText';
import DiagramRenderer from '../workspace/shared/mathx/DiagramRenderer';
import LedgerModalityRenderer from '../workspace/modalities/LedgerModalityRenderer';

/**
 * WorkbenchIterationCard
 * Renders the active archetype preview card inside SuperAdminArchetypeWorkbench (Tab 1: Archetype Iteration Studio),
 * supporting MCQs, Math/Symbolic prompts, 2D Static Diagrams, and interactive 2D Accounting/EMS Ledger tables.
 */
export default function WorkbenchIterationCard({
  activeQuestion,
  generatingKey,
  errorMsg,
  iterationTopicName,
  iterationSubskills,
  iterationIndex,
  iterationCycle,
  seed,
  showRawJson,
  setShowRawJson,
  onGenerateNow,
  formatQuestionSolutionText,
}) {
  const [previewLedgerAnswer, setPreviewLedgerAnswer] = useState({});

  if (!activeQuestion) {
    if (generatingKey) {
      return (
        <div className="bg-white rounded-2xl border border-slate-200 p-12 text-center shadow-sm">
          <RefreshCw className="w-8 h-8 text-purple-600 animate-spin mx-auto mb-3" />
          <h3 className="text-base font-bold text-slate-800 mb-1">Generating Question...</h3>
          <p className="text-xs text-slate-500">
            Executing deterministic generator for <code className="font-mono text-purple-700">{iterationTopicName}</code> ({iterationSubskills[iterationIndex] || 'default'})
          </p>
        </div>
      );
    }

    return (
      <div className="bg-white rounded-2xl border border-slate-200 p-10 text-center shadow-sm space-y-3">
        <h3 className="text-base font-bold text-slate-800">Ready to Inspect Archetype</h3>
        <p className="text-xs text-slate-500 max-w-md mx-auto">
          {errorMsg
            ? `Generation failed: ${errorMsg}`
            : `Click below to generate Step ${iterationIndex + 1} for ${iterationTopicName || 'the selected topic'}.`}
        </p>
        {onGenerateNow && (
          <button
            type="button"
            data-testid="btn-workbench-generate-now"
            onClick={onGenerateNow}
            className="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-purple-600 hover:bg-purple-700 text-white text-xs font-bold shadow-xs transition cursor-pointer"
          >
            <RefreshCw className="w-3.5 h-3.5" />
            <span>Generate Archetype Now</span>
          </button>
        )}
      </div>
    );
  }

  const isLedgerModality = Boolean(
    activeQuestion.modality === 'ledger' ||
    activeQuestion.journal ||
    activeQuestion.table_schema ||
    (Array.isArray(activeQuestion.rows) && activeQuestion.rows.length > 0)
  );

  return (
    <div data-testid="workbench-question-card" className="bg-white rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
      {/* Card Status Header */}
      <div data-testid="iteration-status-badge" className="bg-purple-50/80 border-b border-purple-100 p-4 flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2">
          <span className="px-2.5 py-1 rounded-md bg-purple-200/70 text-purple-900 font-mono text-xs font-bold">
            Step {iterationIndex + 1} of {iterationSubskills.length || 1}
          </span>
          <span className="px-2.5 py-1 rounded-md bg-white border border-purple-200 text-purple-800 font-mono text-xs font-semibold">
            {activeQuestion.subskill || iterationSubskills[iterationIndex] || 'default'}
          </span>
          <span className="px-2.5 py-1 rounded-md bg-white border border-slate-200 text-slate-700 font-mono text-xs">
            Seed: {seed}
          </span>
          <span className="px-2 py-0.5 rounded text-[11px] bg-purple-100 text-purple-900 font-bold">
            Cycle {iterationCycle}
          </span>
        </div>

        <div className="flex items-center gap-2">
          <span className="px-3 py-1 rounded-full text-xs font-bold bg-blue-100 text-blue-900">
            {activeQuestion.marks || 2} Marks
          </span>
          <span className="px-2.5 py-1 rounded-full font-medium bg-slate-100 text-slate-600 uppercase tracking-wider text-[10px]">
            {isLedgerModality ? '2D Ledger / Journal' : (activeQuestion.question_type || 'Multiple Choice')}
          </span>
          <button
            type="button"
            onClick={() => setShowRawJson(!showRawJson)}
            className="px-2.5 py-1 rounded-lg text-xs font-medium text-slate-500 hover:text-slate-800 hover:bg-slate-100 transition flex items-center gap-1 cursor-pointer"
            title="Toggle Raw JSON Payload"
          >
            <Code className="w-3.5 h-3.5" />
            <span>JSON</span>
          </button>
        </div>
      </div>

      <div className="p-8 space-y-8">
        {/* Question Prompt */}
        <div>
          <span className="text-[11px] font-bold text-slate-400 uppercase tracking-wider block mb-2">Question Prompt</span>
          <div
            data-testid="workbench-question-prompt"
            className="text-base leading-relaxed text-slate-900 font-sans whitespace-pre-line p-5 rounded-xl bg-slate-50/70 border border-slate-200"
          >
            <MathText text={activeQuestion.prompt || activeQuestion.question || 'No prompt available'} />
          </div>
        </div>

        {/* Attached Diagram Stimulus */}
        {Boolean(activeQuestion.diagram_spec || activeQuestion.diagram || activeQuestion.svg_data) && (
          <div data-testid="workbench-iteration-diagram-container" className="p-4 rounded-xl bg-white border border-slate-200 shadow-2xs flex flex-col items-center justify-center">
            <DiagramRenderer
              spec={activeQuestion.diagram_spec || activeQuestion.diagram || { kind: 'inline_svg', svg: activeQuestion.svg_data }}
              interactive={false}
            />
          </div>
        )}

        {/* Interactive 2D Ledger / Journal Stationery Preview */}
        {isLedgerModality && (
          <div data-testid="workbench-ledger-preview" className="space-y-2">
            <span className="text-[11px] font-bold text-slate-400 uppercase tracking-wider block">
              2D Accounting / EMS Stationery Surface
            </span>
            <LedgerModalityRenderer
              question={activeQuestion}
              onAnswerChange={setPreviewLedgerAnswer}
              userAnswer={previewLedgerAnswer}
              progressionMode="scaffold"
              isChecked={false}
            />
          </div>
        )}

        {/* Options Matrix (if MCQ options present) */}
        {Array.isArray(activeQuestion.options) && activeQuestion.options.length > 0 && !isLedgerModality && (
          <div>
            <span className="text-[11px] font-bold text-slate-400 uppercase tracking-wider block mb-2.5">
              Multiple Choice Options (4 Distractors Calibrated)
            </span>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-3">
              {activeQuestion.options.map((opt, idx) => {
                const isCorrect =
                  (activeQuestion.correct_answer && String(opt).trim() === String(activeQuestion.correct_answer).trim()) ||
                  activeQuestion.correct_index === idx;
                return (
                  <div
                    key={idx}
                    className={`p-3.5 rounded-xl border text-sm font-medium flex items-center justify-between transition ${
                      isCorrect
                        ? 'bg-emerald-50 border-emerald-300 text-emerald-950 font-bold ring-1 ring-emerald-400 shadow-2xs'
                        : 'bg-white border-slate-200 text-slate-700'
                    }`}
                  >
                    <div className="flex items-center gap-2.5">
                      <span
                        className={`w-6 h-6 rounded-lg text-xs font-bold flex items-center justify-center shrink-0 ${
                          isCorrect ? 'bg-emerald-600 text-white' : 'bg-slate-100 text-slate-600'
                        }`}
                      >
                        {String.fromCharCode(65 + idx)}
                      </span>
                      <MathText text={String(opt)} />
                    </div>
                    {isCorrect && (
                      <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-emerald-200/80 text-emerald-900 flex items-center gap-1">
                        <Check className="w-3 h-3" /> Correct Answer
                      </span>
                    )}
                  </div>
                );
              })}
            </div>
          </div>
        )}

        {/* Expected Answer Badge */}
        {!isLedgerModality && (
          <div>
            <span className="text-[11px] font-bold text-slate-400 uppercase tracking-wider block mb-2">Expected Correct Answer</span>
            <div className="inline-flex items-center gap-2 p-3 rounded-xl bg-emerald-100/70 border border-emerald-300 text-emerald-950 font-mono text-sm font-bold shadow-2xs">
              <CheckCircle2 className="w-4 h-4 text-emerald-700" />
              <MathText text={String(activeQuestion.correct_answer || activeQuestion.expected_answer || 'N/A')} />
            </div>
          </div>
        )}

        {/* Unified Official Examination Memo */}
        <div>
          <div className="flex items-center justify-between mb-2">
            <span className="text-[11px] font-bold text-slate-400 uppercase tracking-wider flex items-center gap-1.5">
              <BookOpen className="w-3.5 h-3.5 text-amber-600" />
              Official Memorandum: Step-by-Step Worked Procedure &amp; Mark Breakdown
            </span>
            <span className="px-2.5 py-0.5 rounded-full text-[11px] font-bold bg-amber-100 text-amber-900 border border-amber-200">
              Total: {activeQuestion.marks || activeQuestion.total_marks || 2} Marks
            </span>
          </div>

          <div className="p-5 rounded-xl bg-slate-50 border border-slate-200 text-sm leading-relaxed text-slate-900 whitespace-pre-line shadow-2xs font-sans">
            <MathText text={formatQuestionSolutionText(activeQuestion)} />
          </div>
        </div>

        {/* 3-Tier Pre-baked Hints */}
        {activeQuestion.hints && (
          <div>
            <span className="text-[11px] font-bold text-slate-400 uppercase tracking-wider block mb-2.5">
              3-Tier Diagnostic Hints (Pedagogical Scaffolding)
            </span>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
              <div className="p-4 rounded-xl bg-blue-50/60 border border-blue-200 text-xs">
                <span className="font-bold text-blue-900 block mb-1">Tier 1: Conceptual</span>
                <p className="text-slate-700 leading-relaxed">{activeQuestion.hints.tier_1 || activeQuestion.hints.tier1 || 'N/A'}</p>
              </div>
              <div className="p-4 rounded-xl bg-indigo-50/60 border border-indigo-200 text-xs">
                <span className="font-bold text-indigo-900 block mb-1">Tier 2: Operational</span>
                <p className="text-slate-700 leading-relaxed">{activeQuestion.hints.tier_2 || activeQuestion.hints.tier2 || 'N/A'}</p>
              </div>
              <div className="p-4 rounded-xl bg-purple-50/60 border border-purple-200 text-xs">
                <span className="font-bold text-purple-900 block mb-1">Tier 3: Step-by-Step</span>
                <p className="text-slate-700 leading-relaxed">{activeQuestion.hints.tier_3 || activeQuestion.hints.tier3 || 'N/A'}</p>
              </div>
            </div>
          </div>
        )}

        {/* Collapsible JSON Inspector */}
        {showRawJson && (
          <div>
            <span className="text-[11px] font-bold text-slate-400 uppercase tracking-wider block mb-2">Raw Question Contract Payload</span>
            <pre className="p-4 rounded-xl bg-slate-900 text-emerald-400 font-mono text-xs overflow-x-auto max-h-96">
              {JSON.stringify(activeQuestion, null, 2)}
            </pre>
          </div>
        )}
      </div>
    </div>
  );
}

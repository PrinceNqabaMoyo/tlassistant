import React, { useState } from 'react';
import { Flag, X, CheckCircle2, ArrowRight, ShieldCheck } from 'lucide-react';
import {
  QUESTION_ISSUE_CATEGORIES,
  extractQuestionCoordinates,
  submitQuestionIssueReport,
} from '../../../services/questionIssueService';

export default function ReportQuestionIssueModal({
  isOpen,
  onClose,
  question,
  grade,
  subject,
  topic,
  progressionMode = 'practice',
  modality = 'math',
  lastSubmittedAnswer = null,
  result = null,
  currentUser = null,
  onSkipToFreshVariant = null,
}) {
  const [category, setCategory] = useState('answer_or_memo_error');
  const [note, setNote] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [submittedData, setSubmittedData] = useState(null);

  if (!isOpen) return null;

  const coords = extractQuestionCoordinates(question, {
    grade,
    subject,
    topic,
    progressionMode,
    modality,
  });

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (isSubmitting) return;
    setIsSubmitting(true);
    try {
      const res = await submitQuestionIssueReport({
        question,
        grade,
        subject,
        topic,
        progressionMode,
        modality,
        lastSubmittedAnswer,
        result,
        category,
        note,
        currentUser,
      });
      setSubmittedData(res);
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleResetAndClose = () => {
    setSubmittedData(null);
    setNote('');
    setCategory('answer_or_memo_error');
    onClose();
  };

  const handleSkipVariant = () => {
    handleResetAndClose();
    if (onSkipToFreshVariant) {
      onSkipToFreshVariant();
    }
  };

  return (
    <div
      data-testid="modal-report-question-issue"
      className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/45 backdrop-blur-xs p-4"
      role="dialog"
      aria-modal="true"
      aria-labelledby="report-issue-modal-title"
    >
      <div className="w-full max-w-md rounded-2xl border border-slate-200 bg-white shadow-2xl overflow-hidden animate-in fade-in">
        {/* Header */}
        <div className="px-5 py-3.5 bg-[#F8FAFC] border-b border-slate-200 flex items-center justify-between gap-3">
          <div className="flex items-center gap-2.5 min-w-0">
            <span className="w-8 h-8 rounded-xl bg-amber-50 border border-amber-200 text-[#FF9100] flex items-center justify-center shrink-0">
              <Flag className="w-4 h-4" />
            </span>
            <div className="min-w-0">
              <h3
                id="report-issue-modal-title"
                style={{ fontFamily: 'Afacad, sans-serif' }}
                className="text-lg font-bold text-[#0B2E5A] leading-tight"
              >
                Report Question Issue
              </h3>
              <p className="text-[11px] font-mono text-slate-500 truncate">
                Gr {coords.grade} · {coords.subject} · Seed #{coords.seed ?? 'local'}
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={handleResetAndClose}
            aria-label="Close issue modal"
            className="p-1.5 rounded-lg text-slate-400 hover:text-slate-700 hover:bg-slate-100 transition cursor-pointer"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {submittedData ? (
          <div data-testid="issue-report-confirmed" className="p-5 space-y-4">
            <div className="rounded-xl border border-emerald-200 bg-emerald-50/80 p-4 flex items-start gap-3">
              <CheckCircle2 className="w-5 h-5 text-emerald-600 shrink-0 mt-0.5" />
              <div className="space-y-1 text-xs text-emerald-950">
                <p className="font-bold text-sm" style={{ fontFamily: 'Afacad, sans-serif' }}>
                  {submittedData.queuedOffline
                    ? 'Saved Offline — Will Sync Automatically'
                    : 'Exact Question Seed Logged for Review'}
                </p>
                <p className="leading-relaxed text-emerald-900/90">
                  Reference <span className="font-mono font-bold">Seed #{coords.seed ?? 'local'}</span> ({coords.subskill}) has been pinned so our engineering team can reproduce this exact question.
                </p>
              </div>
            </div>

            <div className="flex flex-col sm:flex-row items-center justify-end gap-2.5 pt-1">
              <button
                type="button"
                data-testid="btn-issue-back-to-question"
                onClick={handleResetAndClose}
                className="w-full sm:w-auto px-4 py-2.5 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-slate-700 text-xs font-bold transition cursor-pointer"
              >
                Back to Question
              </button>
              {onSkipToFreshVariant && (
                <button
                  type="button"
                  data-testid="btn-issue-load-fresh-variant"
                  onClick={handleSkipVariant}
                  className="w-full sm:w-auto inline-flex items-center justify-center gap-1.5 px-4 py-2.5 rounded-xl bg-[#13519C] hover:bg-[#0F4280] text-white text-xs font-bold shadow-xs transition cursor-pointer"
                >
                  <span>Skip &amp; Load Fresh Variant</span>
                  <ArrowRight className="w-3.5 h-3.5" />
                </button>
              )}
            </div>
          </div>
        ) : (
          <form onSubmit={handleSubmit} className="p-5 space-y-4">
            <div className="space-y-2">
              <span className="block text-xs font-bold text-slate-700">
                What looks wrong with this question?
              </span>
              <div className="grid grid-cols-1 gap-2">
                {QUESTION_ISSUE_CATEGORIES.map((cat) => {
                  const selected = category === cat.id;
                  return (
                    <button
                      key={cat.id}
                      type="button"
                      data-testid={`issue-cat-${cat.id}`}
                      onClick={() => setCategory(cat.id)}
                      className={`w-full text-left px-3.5 py-2.5 rounded-xl border transition cursor-pointer ${
                        selected
                          ? 'border-[#13519C] bg-[#F4F8FD] ring-1 ring-[#13519C]'
                          : 'border-slate-200 bg-white hover:border-slate-300'
                      }`}
                    >
                      <div className="flex items-center justify-between gap-2">
                        <span className="text-xs font-bold text-[#0B2E5A]">{cat.label}</span>
                        <span
                          className={`w-3.5 h-3.5 rounded-full border flex items-center justify-center ${
                            selected ? 'border-[#13519C] bg-[#13519C]' : 'border-slate-300'
                          }`}
                        >
                          {selected && <span className="w-1.5 h-1.5 rounded-full bg-white" />}
                        </span>
                      </div>
                      <p className="text-[11px] text-slate-500 mt-0.5">{cat.description}</p>
                    </button>
                  );
                })}
              </div>
            </div>

            <div className="space-y-1.5">
              <div className="flex items-center justify-between">
                <label htmlFor="issue-optional-note" className="text-xs font-bold text-slate-700">
                  Optional detail <span className="font-normal text-slate-400">(max 280 chars)</span>
                </label>
                <span className="text-[10px] font-mono text-slate-400">{note.length}/280</span>
              </div>
              <textarea
                id="issue-optional-note"
                data-testid="input-issue-note"
                rows={2}
                maxLength={280}
                value={note}
                onChange={(e) => setNote(e.target.value)}
                placeholder="Briefly describe what looked off (do not enter personal information)..."
                className="w-full rounded-xl border border-slate-200 bg-slate-50/70 px-3 py-2 text-xs text-slate-800 focus:bg-white focus:border-[#13519C] focus:outline-none"
              />
              <div className="flex items-center gap-1.5 text-[10px] text-slate-500">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-600 shrink-0" />
                <span>Automatically attaches deterministic Seed #{coords.seed ?? 'local'} &amp; subskill ID.</span>
              </div>
            </div>

            <div className="flex items-center justify-end gap-2 pt-1 border-t border-slate-100">
              <button
                type="button"
                onClick={handleResetAndClose}
                className="px-4 py-2 rounded-xl text-xs font-semibold text-slate-600 hover:bg-slate-100 transition cursor-pointer"
              >
                Cancel
              </button>
              <button
                type="submit"
                disabled={isSubmitting}
                data-testid="btn-submit-question-issue"
                className="px-4 py-2 rounded-xl bg-[#FF9100] hover:brightness-95 text-white text-xs font-bold shadow-xs transition cursor-pointer disabled:opacity-60"
              >
                {isSubmitting ? 'Logging Seed...' : 'Submit Report'}
              </button>
            </div>
          </form>
        )}
      </div>
    </div>
  );
}

import React, { useState, useEffect, useMemo } from 'react';
import {
  ChevronLeft,
  Flag,
  Play,
  CheckCircle2,
  XCircle,
  RefreshCw,
  Filter,
} from 'lucide-react';
import {
  QUESTION_ISSUE_CATEGORIES,
  listQuestionIssueReports,
  updateQuestionIssueStatus,
} from '../../services/questionIssueService';

const CATEGORY_LABEL_MAP = Object.fromEntries(
  QUESTION_ISSUE_CATEGORIES.map((c) => [c.id, c.label])
);

export default function SuperAdminIssueReportsView({
  currentUser,
  db,
  onBack,
  onReplaySeed,
}) {
  const [reports, setReports] = useState([]);
  const [loading, setLoading] = useState(true);
  const [statusFilter, setStatusFilter] = useState('open');
  const [categoryFilter, setCategoryFilter] = useState('ALL');
  const [subjectFilter, setSubjectFilter] = useState('ALL');
  const [busyId, setBusyId] = useState(null);

  const loadReports = async () => {
    setLoading(true);
    try {
      const items = await listQuestionIssueReports(db);
      setReports(items);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadReports();
  }, [db, currentUser?.uid]);

  const subjectsAvailable = useMemo(() => {
    const s = new Set(reports.map((r) => r.subject).filter(Boolean));
    return ['ALL', ...Array.from(s).sort()];
  }, [reports]);

  const filteredReports = useMemo(() => {
    return reports.filter((r) => {
      if (statusFilter !== 'ALL' && (r.status || 'open') !== statusFilter) return false;
      if (categoryFilter !== 'ALL' && r.category !== categoryFilter) return false;
      if (subjectFilter !== 'ALL' && r.subject !== subjectFilter) return false;
      return true;
    });
  }, [reports, statusFilter, categoryFilter, subjectFilter]);

  const openCount = reports.filter((r) => (r.status || 'open') === 'open').length;
  const diagramCount = reports.filter((r) => r.category === 'diagram_glitch' && (r.status || 'open') === 'open').length;
  const memoCount = reports.filter((r) => r.category === 'answer_or_memo_error' && (r.status || 'open') === 'open').length;
  const resolvedCount = reports.filter((r) => r.status === 'resolved').length;

  const handleStatusChange = async (report, nextStatus) => {
    const id = report.clientReportId || report.firestoreDocId;
    setBusyId(id);
    try {
      await updateQuestionIssueStatus(db, report, { status: nextStatus });
      setReports((prev) =>
        prev.map((item) =>
          (item.clientReportId || item.firestoreDocId) === id
            ? { ...item, status: nextStatus }
            : item
        )
      );
    } finally {
      setBusyId(null);
    }
  };

  return (
    <div data-testid="superadmin-issue-reports-view" className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-6 space-y-6">
      {/* Header */}
      <div className="rounded-2xl border border-slate-200 bg-white p-5 shadow-2xs flex flex-wrap items-center justify-between gap-4">
        <div className="flex items-center gap-3">
          <button
            type="button"
            onClick={onBack}
            className="inline-flex items-center gap-1.5 px-3 py-2 rounded-xl border border-slate-200 bg-slate-50 hover:bg-slate-100 text-xs font-bold text-[#13519C] transition cursor-pointer"
          >
            <ChevronLeft className="w-4 h-4" />
            <span>Dashboard</span>
          </button>
          <div>
            <h1
              style={{ fontFamily: 'Afacad, sans-serif' }}
              className="text-2xl sm:text-3xl font-bold text-[#0B2E5A] leading-tight"
            >
              Question Issue Triage &amp; Seed Replay
            </h1>
            <p className="text-xs text-slate-500">
              Deterministic learner question flags with 1-click PRNG seed reproduction in Archetype Workbench.
            </p>
          </div>
        </div>

        <button
          type="button"
          onClick={loadReports}
          className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl border border-slate-200 bg-white hover:bg-[#F4F8FD] text-xs font-bold text-[#13519C] transition cursor-pointer"
        >
          <RefreshCw className={`w-3.5 h-3.5 ${loading ? 'animate-spin' : ''}`} />
          <span>Refresh Queue</span>
        </button>
      </div>

      {/* KPI Summary Strip */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          { label: 'Open Reports', val: openCount, accent: 'text-[#FF9100]' },
          { label: 'Open Diagram Flags', val: diagramCount, accent: 'text-[#13519C]' },
          { label: 'Open Answer / Memo Flags', val: memoCount, accent: 'text-rose-600' },
          { label: 'Resolved Seeds', val: resolvedCount, accent: 'text-emerald-600' },
        ].map((kpi) => (
          <div key={kpi.label} className="rounded-2xl border border-slate-200 bg-white p-4 shadow-2xs">
            <span className="text-[11px] font-bold uppercase tracking-wider text-slate-400 block">
              {kpi.label}
            </span>
            <span
              style={{ fontFamily: 'Afacad, sans-serif' }}
              className={`text-3xl font-bold ${kpi.accent}`}
            >
              {kpi.val}
            </span>
          </div>
        ))}
      </div>

      {/* Filters */}
      <div className="rounded-2xl border border-slate-200 bg-white p-4 shadow-2xs flex flex-wrap items-center justify-between gap-3">
        <div className="flex flex-wrap items-center gap-2">
          <Filter className="w-4 h-4 text-slate-400" />
          {[
            { id: 'open', label: 'Open' },
            { id: 'resolved', label: 'Resolved' },
            { id: 'dismissed', label: 'Dismissed' },
            { id: 'ALL', label: 'All' },
          ].map((st) => (
            <button
              key={st.id}
              type="button"
              onClick={() => setStatusFilter(st.id)}
              className={`px-3 py-1.5 rounded-xl text-xs font-bold transition cursor-pointer ${
                statusFilter === st.id
                  ? 'bg-[#13519C] text-white'
                  : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
              }`}
            >
              {st.label}
            </button>
          ))}
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <select
            value={categoryFilter}
            onChange={(e) => setCategoryFilter(e.target.value)}
            className="rounded-xl border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700"
          >
            <option value="ALL">All Categories</option>
            {QUESTION_ISSUE_CATEGORIES.map((c) => (
              <option key={c.id} value={c.id}>
                {c.label}
              </option>
            ))}
          </select>

          <select
            value={subjectFilter}
            onChange={(e) => setSubjectFilter(e.target.value)}
            className="rounded-xl border border-slate-200 bg-white px-3 py-1.5 text-xs font-semibold text-slate-700"
          >
            {subjectsAvailable.map((subj) => (
              <option key={subj} value={subj}>
                {subj === 'ALL' ? 'All Subjects' : subj}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Issue Cards */}
      {loading ? (
        <div className="rounded-2xl border border-slate-200 bg-white p-10 text-center text-sm text-slate-500">
          Loading reported question seeds...
        </div>
      ) : filteredReports.length === 0 ? (
        <div className="rounded-2xl border border-slate-200 bg-white p-10 text-center space-y-2">
          <Flag className="w-7 h-7 text-slate-300 mx-auto" />
          <p className="text-sm font-bold text-slate-700">No matching question issue reports</p>
          <p className="text-xs text-slate-500">
            Reports submitted via the workspace Report Issue flag appear here with exact seed coordinates.
          </p>
        </div>
      ) : (
        <div className="space-y-3">
          {filteredReports.map((rep) => {
            const rowKey = rep.clientReportId || rep.firestoreDocId;
            const isBusy = busyId === rowKey;
            return (
              <div
                key={rowKey}
                data-testid={`issue-report-card-${rowKey}`}
                className="rounded-2xl border border-slate-200 bg-white p-5 shadow-2xs space-y-3"
              >
                <div className="flex flex-wrap items-start justify-between gap-3">
                  <div className="space-y-1">
                    <div className="flex flex-wrap items-center gap-2">
                      <span className="px-2.5 py-0.5 rounded-full bg-[#FFF6EB] border border-[#FF9100]/30 text-[#FF9100] text-[11px] font-bold">
                        {CATEGORY_LABEL_MAP[rep.category] || rep.category}
                      </span>
                      <span className="px-2.5 py-0.5 rounded-full bg-[#F4F8FD] border border-blue-200 text-[#13519C] text-[11px] font-bold">
                        Grade {rep.grade} · {rep.subject}
                      </span>
                      <span className="px-2.5 py-0.5 rounded-full bg-slate-100 border border-slate-200 font-mono text-[11px] font-bold text-slate-800">
                        Seed #{rep.seed ?? 'N/A'}
                      </span>
                      <span className="font-mono text-[11px] text-slate-500">
                        {rep.topic} → {rep.subskill}
                      </span>
                    </div>
                    <p className="text-xs text-slate-700 leading-relaxed pt-1">
                      <strong className="text-slate-900">Prompt Snapshot:</strong>{' '}
                      {rep.promptExcerpt || 'Generated question prompt'}
                    </p>
                    {rep.submittedSummary && (
                      <p className="text-xs text-slate-600 font-mono">
                        <strong className="font-sans text-slate-800">Learner Input:</strong> {rep.submittedSummary}
                        {typeof rep.earnedMarks === 'number' && typeof rep.maxMarks === 'number'
                          ? ` (${rep.earnedMarks}/${rep.maxMarks} marks)`
                          : ''}
                      </p>
                    )}
                    {rep.note && (
                      <p className="text-xs text-amber-900 bg-amber-50/80 border border-amber-200 rounded-xl px-3 py-2 mt-1">
                        <strong>Learner Note:</strong> {rep.note}
                      </p>
                    )}
                  </div>

                  <div className="flex flex-wrap items-center gap-2 shrink-0">
                    <button
                      type="button"
                      data-testid="btn-replay-reported-seed"
                      onClick={() =>
                        onReplaySeed &&
                        onReplaySeed({
                          grade: rep.grade,
                          subject: rep.subject,
                          topic: rep.topic,
                          generatorKey: rep.generatorKey,
                          subskill: rep.subskill,
                          seed: rep.seed ?? 101,
                          reportId: rowKey,
                          category: rep.category,
                        })
                      }
                      className="inline-flex items-center gap-1.5 px-3.5 py-2 rounded-xl bg-[#13519C] hover:bg-[#0F4280] text-white text-xs font-bold shadow-xs transition cursor-pointer"
                    >
                      <Play className="w-3.5 h-3.5 fill-white" />
                      <span>Replay Exact Seed in Workbench</span>
                    </button>

                    {(rep.status || 'open') !== 'resolved' && (
                      <button
                        type="button"
                        disabled={isBusy}
                        onClick={() => handleStatusChange(rep, 'resolved')}
                        className="inline-flex items-center gap-1 px-3 py-2 rounded-xl border border-emerald-200 bg-emerald-50 hover:bg-emerald-100 text-emerald-800 text-xs font-bold transition cursor-pointer"
                      >
                        <CheckCircle2 className="w-3.5 h-3.5" />
                        <span>Mark Resolved</span>
                      </button>
                    )}

                    {(rep.status || 'open') === 'open' && (
                      <button
                        type="button"
                        disabled={isBusy}
                        onClick={() => handleStatusChange(rep, 'dismissed')}
                        className="inline-flex items-center gap-1 px-3 py-2 rounded-xl border border-slate-200 bg-white hover:bg-slate-50 text-slate-600 text-xs font-semibold transition cursor-pointer"
                      >
                        <XCircle className="w-3.5 h-3.5" />
                        <span>Dismiss</span>
                      </button>
                    )}
                  </div>
                </div>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}
